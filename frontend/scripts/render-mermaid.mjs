#!/usr/bin/env node
import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { access, mkdtemp, mkdir, readFile, readdir, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import { tmpdir } from "node:os";
import { fileURLToPath } from "node:url";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const FRONTEND = path.resolve(SCRIPT_DIR, "..");
const DOC_ROOTS = [
  { path: path.join(FRONTEND, "src", "content", "docs"), locale: "en" },
  { path: path.join(FRONTEND, "src", "content", "ru"), locale: "ru" }
];
const OUTPUT_DIR = path.join(FRONTEND, "public", "assets", "diagrams");
const MERMAID_CONFIG = path.join(FRONTEND, "mermaid.config.json");
const PUPPETEER_CONFIG = path.join(FRONTEND, "puppeteer.config.json");
const ASTRO_CONFIG = path.join(FRONTEND, "astro.config.mjs");
const MMD_BIN = path.join(FRONTEND, "node_modules", ".bin", process.platform === "win32" ? "mmdc.cmd" : "mmdc");
const MERMAID_FENCE_RE = new RegExp(
  "^([ \\\\t]{0,3})(\\\\x60{3,}|~{3,})[ \\\\t]*mermaid(?:[ \\\\t]+[^\\\\r\\\\n]*)?[ \\\\t]*\\\\r?\\\\n([\\\\s\\\\S]*?)^\\\\1\\\\2[ \\\\t]*$",
  "gim"
);

const astroConfig = await readFile(ASTRO_CONFIG, "utf8");
const baseMatch = astroConfig.match(/base\\s*:\\s*["']([^"']+)["']/);
if (!baseMatch) throw new Error("Astro base path not found in astro.config.mjs.");
const BASE_PATH = baseMatch[1].replace(/\\/+$/, "");
if (!BASE_PATH.startsWith("/")) throw new Error("Astro base path must start with '/'.");

async function exists(file) {
  try {
    await access(file);
    return true;
  } catch {
    return false;
  }
}

async function walkMarkdown(directory) {
  const entries = await readdir(directory, { withFileTypes: true });
  const found = [];
  for (const entry of entries.sort((a, b) => a.name.localeCompare(b.name))) {
    const fullPath = path.join(directory, entry.name);
    if (entry.isDirectory()) found.push(...await walkMarkdown(fullPath));
    else if (entry.isFile() && entry.name.toLowerCase().endsWith(".md")) found.push(fullPath);
  }
  return found;
}

function extractDiagrams(markdown) {
  return [...markdown.matchAll(MERMAID_FENCE_RE)].map((match) => ({
    source: match[3].trim()
  }));
}

function escapeHtml(value) {
  return value.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");
}

function setAttribute(tag, name, value) {
  const attribute = new RegExp("\\\\s" + name + "\\\\s*=\\\\s*(?:\\"[^\\"]*\\"|'[^']*'|[^\\\\s>]+)", "i");
  if (attribute.test(tag)) return tag.replace(attribute, " " + name + "=\\"" + value + "\\"");
  return tag.replace(/\\\\/?>$/, (close) => " " + name + "=\\"" + value + "\\"" + close);
}

function normalizeSvg(svg, sourceLabel) {
  const rootMatch = svg.match(/<svg\\\\b[^>]*>/i);
  if (!rootMatch) throw new Error("Mermaid CLI output has no SVG root for " + sourceLabel + ".");
  let root = rootMatch[0];
  const viewBoxMatch = root.match(/\\\\bviewBox\\\\s*=\\\\s*(["'])(.*?)\\\\1/i);
  if (!viewBoxMatch) throw new Error("Mermaid CLI output has no viewBox for " + sourceLabel + ".");
  const viewBoxValues = viewBoxMatch[2].trim().split(/[ ,\\\\t\\\\r\\\\n]+/).map(Number);
  if (viewBoxValues.length !== 4 || !viewBoxValues.every(Number.isFinite) || viewBoxValues[2] <= 0 || viewBoxValues[3] <= 0) {
    throw new Error("Mermaid CLI output has an invalid viewBox for " + sourceLabel + ".");
  }
  const width = Math.ceil(viewBoxValues[2]);
  const height = Math.ceil(viewBoxValues[3]);

  const styleMatch = root.match(/\\\\bstyle\\\\s*=\\\\s*(["'])(.*?)\\\\1/i);
  if (styleMatch) {
    const cleanedStyle = styleMatch[2]
      .split(";")
      .filter((rule) => !/^\\\\s*(?:width|height|max-width|max-height)\\\\s*:/i.test(rule))
      .join(";")
      .trim();
    root = setAttribute(root, "style", cleanedStyle);
  }
  root = setAttribute(root, "width", String(width));
  root = setAttribute(root, "height", String(height));
  root = setAttribute(root, "preserveAspectRatio", "xMinYMin meet");

  return {
    svg: svg.replace(rootMatch[0], root),
    width,
    height
  };
}

function makeFilename(locale, relativePath, index) {
  const stem = relativePath
    .replace(/\\\\.md$/i, "")
    .replace(/[^a-zA-Z0-9._-]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 64) || "document";
  const digest = createHash("sha256").update(locale + "/" + relativePath).digest("hex").slice(0, 10);
  return locale + "-" + stem + "-" + digest + "-" + String(index + 1).padStart(3, "0") + ".svg";
}

function makeFigure(item, locale) {
  const isRu = locale === "ru";
  const alt = isRu ? "Инженерная диаграмма" : "Engineering diagram";
  const canvasLabel = isRu ? "Область диаграммы; доступна горизонтальная прокрутка" : "Diagram canvas; horizontal scrolling available";
  const summary = isRu ? "Исходный код Mermaid" : "Mermaid source";
  return [
    '<figure class="diagram-card" data-renderer="build-time">',
    '  <div class="diagram-canvas" role="region" aria-label="' + canvasLabel + '" tabindex="0">',
    '    <img class="diagram-image" src="' + BASE_PATH + '/assets/diagrams/' + item.filename + '" width="' + item.width + '" height="' + item.height + '" alt="' + alt + '" loading="lazy" decoding="async" />',
    "  </div>",
    '  <details class="diagram-source">',
    "    <summary>" + summary + "</summary>",
    "    <pre><code>" + escapeHtml(item.source) + "</code></pre>",
    "  </details>",
    "</figure>"
  ].join("\\n");
}

async function runRenderer(args) {
  await new Promise((resolve, reject) => {
    const child = spawn(MMD_BIN, args, { cwd: FRONTEND, env: process.env, windowsHide: true });
    let stdout = "";
    let stderr = "";
    child.stdout?.on("data", (chunk) => { stdout += chunk.toString(); });
    child.stderr?.on("data", (chunk) => { stderr += chunk.toString(); });
    child.on("error", (error) => reject(new Error("Unable to start Mermaid CLI: " + error.message)));
    child.on("close", (code) => {
      if (code === 0) resolve();
      else reject(new Error("Mermaid CLI exited with status " + code + ".\\n" + stdout + "\\n" + stderr));
    });
  });
}

async function main() {
  const documents = [];
  for (const root of DOC_ROOTS) {
    if (!await exists(root.path)) continue;
    const markdownFiles = await walkMarkdown(root.path);
    for (const file of markdownFiles) {
      const markdown = await readFile(file, "utf8");
      const diagrams = extractDiagrams(markdown);
      if (!diagrams.length) continue;
      documents.push({
        file,
        locale: root.locale,
        relativePath: path.relative(root.path, file).split(path.sep).join("/"),
        markdown,
        diagrams,
        rendered: []
      });
    }
  }

  const totalDiagrams = documents.reduce((sum, document) => sum + document.diagrams.length, 0);
  await rm(OUTPUT_DIR, { recursive: true, force: true });
  if (!totalDiagrams) {
    console.log("Build-time Mermaid rendering: no Mermaid blocks found.");
    return;
  }

  const tempDir = await mkdtemp(path.join(tmpdir(), "sep-mermaid-"));
  try {
    const inputFile = path.join(tempDir, "all-diagrams.md");
    const outputFile = path.join(tempDir, "all-diagrams-rendered.md");
    const artefactsDir = path.join(tempDir, "svg");
    await mkdir(artefactsDir, { recursive: true });

    let sequence = 0;
    const fence = String.fromCharCode(96).repeat(3);
    const masterMarkdown = documents.flatMap((document) => document.diagrams.map((diagram) => {
      sequence += 1;
      return "<!-- SEP diagram " + sequence + " -->\\n" + fence + "mermaid\\n" + diagram.source + "\\n" + fence;
    })).join("\\n\\n") + "\\n";
    await writeFile(inputFile, masterMarkdown, "utf8");

    await runRenderer([
      "--input", inputFile,
      "--output", outputFile,
      "--artefacts", artefactsDir,
      "--configFile", MERMAID_CONFIG,
      "--puppeteerConfigFile", PUPPETEER_CONFIG,
      "--jobs", "1",
      "--backgroundColor", "transparent",
      "--quiet"
    ]);

    const svgFiles = (await readdir(artefactsDir))
      .filter((name) => name.toLowerCase().endsWith(".svg"))
      .sort((a, b) => {
        const ai = Number((a.match(/-(\\\\d+)\\\\.svg$/i) || [])[1] || 0);
        const bi = Number((b.match(/-(\\\\d+)\\\\.svg$/i) || [])[1] || 0);
        return ai - bi || a.localeCompare(b);
      });
    if (svgFiles.length !== totalDiagrams) {
      throw new Error("Mermaid CLI generated " + svgFiles.length + " SVG files for " + totalDiagrams + " fenced diagrams.");
    }
    if (!await exists(outputFile)) throw new Error("Mermaid CLI did not produce its transformed Markdown output.");

    await mkdir(OUTPUT_DIR, { recursive: true });
    let globalIndex = 0;
    for (const document of documents) {
      for (let index = 0; index < document.diagrams.length; index += 1) {
        const source = document.diagrams[index].source;
        const artifactPath = path.join(artefactsDir, svgFiles[globalIndex]);
        const rendered = normalizeSvg(await readFile(artifactPath, "utf8"), document.relativePath + "#" + (index + 1));
        const filename = makeFilename(document.locale, document.relativePath, index);
        await writeFile(path.join(OUTPUT_DIR, filename), rendered.svg, "utf8");
        document.rendered.push({ filename, width: rendered.width, height: rendered.height, source });
        globalIndex += 1;
      }
    }

    for (const document of documents) {
      let localIndex = 0;
      const processed = document.markdown.replace(MERMAID_FENCE_RE, () => {
        const item = document.rendered[localIndex];
        if (!item) throw new Error("Missing rendered SVG for " + document.relativePath + ".");
        localIndex += 1;
        return makeFigure(item, document.locale) + "\\n";
      });
      if (localIndex !== document.diagrams.length) {
        throw new Error("Markdown replacement count mismatch in " + document.relativePath + ".");
      }
      await writeFile(document.file, processed, "utf8");
    }

    console.log("Build-time Mermaid rendering passed: " + totalDiagrams + " diagrams across " + documents.length + " Markdown documents; SVGs preserve viewBox dimensions and source blocks.");
  } finally {
    await rm(tempDir, { recursive: true, force: true });
  }
}

main().catch((error) => {
  console.error("ERROR: build-time Mermaid rendering failed:", error);
  process.exitCode = 1;
});

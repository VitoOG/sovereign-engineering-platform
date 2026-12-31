#!/usr/bin/env node
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { run } from '@mermaid-js/mermaid-cli';
import puppeteer from 'puppeteer';

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const FRONTEND_ROOT = path.resolve(SCRIPT_DIR, '..');
const CONTENT_ROOTS = [
  { path: path.join(FRONTEND_ROOT, 'src', 'content', 'docs'), locale: 'en' },
  { path: path.join(FRONTEND_ROOT, 'src', 'content', 'ru'), locale: 'ru' },
];
const ASSET_ROOT = path.join(FRONTEND_ROOT, 'public', 'assets', 'mermaid');
const FENCE = String.fromCharCode(96).repeat(3);

const MERMAID_CONFIG = {
  startOnLoad: false,
  securityLevel: 'strict',
  theme: 'base',
  look: 'classic',
  layout: 'dagre',
  nodeSpacing: 18,
  rankSpacing: 24,
  diagramPadding: 8,
  fontFamily: 'Arial, Helvetica, sans-serif',
  fontSize: '18px',
  themeVariables: {
    background: 'transparent',
    primaryColor: '#253321',
    primaryBorderColor: '#91ad72',
    primaryTextColor: '#f0f4e9',
    lineColor: '#c5df9d',
    secondaryColor: '#1c281d',
    tertiaryColor: '#151e15',
    textColor: '#edf2e8',
    mainBkg: '#253321',
    nodeBorder: '#91ad72',
    clusterBkg: '#172117',
    clusterBorder: '#86a66c',
    edgeLabelBackground: '#11180f',
    fontFamily: 'Arial, Helvetica, sans-serif',
    fontSize: '18px',
  },
  themeCSS: '.cluster rect{fill:transparent!important;stroke:transparent!important;stroke-width:0!important}.cluster-label text{fill:#c5df9d!important;font-weight:600!important}.edgeLabel rect{fill:#11180f!important;opacity:1!important}',
  flowchart: {
    useMaxWidth: false,
    htmlLabels: false,
    nodeSpacing: 18,
    rankSpacing: 24,
    diagramPadding: 8,
    minNodeWidth: 180,
    wrappingWidth: 180,
    curve: 'linear',
  },
  sequence: { useMaxWidth: false },
};

function splitLines(text) {
  return text.match(/[^\n]*\n|[^\n]+$/g) ?? [];
}

function scanMarkdown(markdown, label) {
  const lines = splitLines(markdown);
  const segments = [];
  let textBuffer = '';

  const flushText = () => {
    if (textBuffer) {
      segments.push({ type: 'text', value: textBuffer });
      textBuffer = '';
    }
  };

  for (let index = 0; index < lines.length;) {
    const content = lines[index].replace(/\r?\n$/, '');
    const opening = content.match(/^([ \t]{0,3})(\x60{3,}|~{3,})(.*)$/);
    if (!opening) {
      textBuffer += lines[index];
      index += 1;
      continue;
    }

    const indent = opening[1];
    const fence = opening[2];
    const info = opening[3].trim().split(/\s+/, 1)[0].toLowerCase();
    let closingIndex = -1;

    for (let cursor = index + 1; cursor < lines.length; cursor += 1) {
      const closingContent = lines[cursor].replace(/\r?\n$/, '');
      const closing = closingContent.match(/^([ \t]{0,3})(\x60{3,}|~{3,})[ \t]*$/);
      if (closing && closing[2][0] === fence[0] && closing[2].length >= fence.length) {
        closingIndex = cursor;
        break;
      }
    }

    if (closingIndex < 0) {
      if (info === 'mermaid') {
        throw new Error('Unclosed Mermaid fence in ' + label + ' at line ' + (index + 1));
      }
      textBuffer += lines.slice(index).join('');
      break;
    }

    if (info !== 'mermaid') {
      textBuffer += lines.slice(index, closingIndex + 1).join('');
      index = closingIndex + 1;
      continue;
    }

    flushText();
    const rawSource = lines.slice(index + 1, closingIndex).join('');
    const source = rawSource.replace(/\r?\n$/, '');
    segments.push({ type: 'diagram', source, indent });
    index = closingIndex + 1;
  }

  flushText();
  return segments;
}

function normalizedFromSegments(segments) {
  return segments.map((segment) => {
    if (segment.type === 'text') return segment.value;
    const source = segment.source;
    return FENCE + 'mermaid\n' + (source ? source + '\n' : '') + FENCE + '\n';
  }).join('');
}

function escapeHtml(value) {
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;');
}

function escapeAttribute(value) {
  return escapeHtml(value).replaceAll('"', '&quot;');
}

function createLimiter(maximum) {
  let active = 0;
  const queue = [];
  return async (operation, ...args) => {
    if (active >= maximum) {
      await new Promise((resolve) => queue.push(resolve));
    }
    active += 1;
    try {
      return await operation(...args);
    } finally {
      active -= 1;
      queue.shift()?.();
    }
  };
}

function replaceRootAttribute(rootTag, name, value) {
  const doubleQuoted = new RegExp('\\s' + name + '="[^"]*"', 'i');
  const singleQuoted = new RegExp("\\s" + name + "='[^']*'", 'i');
  const replacement = ' ' + name + '="' + value + '"';
  if (doubleQuoted.test(rootTag)) return rootTag.replace(doubleQuoted, replacement);
  if (singleQuoted.test(rootTag)) return rootTag.replace(singleQuoted, replacement);
  return rootTag.slice(0, -1) + replacement + '>';
}

function normalizeSvg(svg, label) {
  const rootMatch = svg.match(/<svg\b[^>]*>/i);
  if (!rootMatch) throw new Error('Generated artifact is not an SVG: ' + label);

  let rootTag = rootMatch[0];
  const viewBoxMatch = rootTag.match(/\bviewBox="([^"]+)"/i) || rootTag.match(/\bviewBox='([^']+)'/i);
  if (!viewBoxMatch) throw new Error('Generated SVG has no viewBox: ' + label);

  const dimensions = viewBoxMatch[1].trim().replaceAll(',', ' ').split(/\s+/).map(Number);
  if (dimensions.length !== 4 || !dimensions.every(Number.isFinite) || dimensions[2] <= 0 || dimensions[3] <= 0) {
    throw new Error('Generated SVG has an invalid viewBox: ' + label);
  }

  const width = Math.ceil(dimensions[2]);
  const height = Math.ceil(dimensions[3]);

  rootTag = rootTag.replace(/\sstyle="([^"]*)"/i, (_match, style) => {
    const retained = style.split(';').filter((part) => !/^\s*max-width\s*:/i.test(part)).join(';').trim();
    return retained ? ' style="' + retained + '"' : '';
  });
  rootTag = replaceRootAttribute(rootTag, 'width', String(width));
  rootTag = replaceRootAttribute(rootTag, 'height', String(height));
  rootTag = replaceRootAttribute(rootTag, 'preserveAspectRatio', 'xMinYMin meet');

  return { svg: svg.replace(rootMatch[0], rootTag), width, height };
}

async function listMarkdownFiles(root) {
  const result = [];
  async function visit(directory) {
    let entries;
    try {
      entries = await fs.readdir(directory, { withFileTypes: true });
    } catch (error) {
      if (error.code === 'ENOENT') return;
      throw error;
    }
    for (const entry of entries) {
      const target = path.join(directory, entry.name);
      if (entry.isDirectory()) await visit(target);
      else if (entry.isFile() && /\.md$/i.test(entry.name)) result.push(target);
    }
  }
  await visit(root);
  return result.sort();
}

async function basePathFromAstroConfig() {
  const config = path.join(FRONTEND_ROOT, 'astro.config.mjs');
  const source = await fs.readFile(config, 'utf8');
  const match = source.match(/\bbase\s*:\s*["']([^"']+)["']/);
  if (!match) throw new Error('Cannot resolve Astro base path from ' + config);
  return match[1].replace(/\/+$/, '');
}

async function main() {
  const basePath = await basePathFromAstroConfig();
  const documents = [];

  for (const root of CONTENT_ROOTS) {
    for (const file of await listMarkdownFiles(root.path)) {
      const markdown = await fs.readFile(file, 'utf8');
      const relativePath = path.relative(root.path, file).split(path.sep).join('/');
      const segments = scanMarkdown(markdown, root.locale + '/' + relativePath);
      const diagrams = segments.filter((segment) => segment.type === 'diagram');
      if (!diagrams.length) continue;
      documents.push({
        file,
        locale: root.locale,
        relativePath,
        hash: crypto.createHash('sha256').update(root.locale + '/' + relativePath).digest('hex').slice(0, 20),
        segments,
        normalizedMarkdown: normalizedFromSegments(segments),
        diagrams,
      });
    }
  }

  await fs.rm(ASSET_ROOT, { recursive: true, force: true });
  await fs.mkdir(ASSET_ROOT, { recursive: true });

  if (!documents.length) {
    console.log('Static Mermaid rendering: no Mermaid diagrams found.');
    return;
  }

  const browser = await puppeteer.launch({
    headless: 'shell',
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  let renderedDiagrams = 0;
  try {
    for (const document of documents) {
      const assetDirectory = path.join(ASSET_ROOT, document.hash);
      await fs.mkdir(assetDirectory, { recursive: true });
      const temporaryDirectory = await fs.mkdtemp(path.join(os.tmpdir(), 'sep-mermaid-'));
      const inputFile = path.join(temporaryDirectory, 'source.md');
      const outputFile = path.join(temporaryDirectory, 'rendered.md');

      try {
        await fs.writeFile(inputFile, document.normalizedMarkdown, 'utf8');
        await run(inputFile, outputFile, {
          browser,
          quiet: true,
          artefacts: assetDirectory,
          parseMMDOptions: {
            mermaidConfig: MERMAID_CONFIG,
            backgroundColor: 'transparent',
            fontEmbed: false,
            viewport: { width: 1600, height: 1000, deviceScaleFactor: 1 },
          },
          limiter: createLimiter(2),
        });

        const convertedMarkdown = await fs.readFile(outputFile, 'utf8');
        const imageMatches = [...convertedMarkdown.matchAll(/!\[([^\]]*)\]\(([^)\r\n]*?\.svg)(?:\s+"([^"]*)")?\)/g)];
        if (imageMatches.length !== document.diagrams.length) {
          throw new Error('Mermaid CLI returned ' + imageMatches.length + ' SVG references for ' + document.diagrams.length + ' source blocks.');
        }

        const imageData = [];
        for (let index = 0; index < document.diagrams.length; index += 1) {
          const filename = 'rendered-' + (index + 1) + '.svg';
          const svgPath = path.join(assetDirectory, filename);
          const rawSvg = await fs.readFile(svgPath, 'utf8');
          const normalized = normalizeSvg(rawSvg, document.locale + '/' + document.relativePath + '#' + (index + 1));
          await fs.writeFile(svgPath, normalized.svg, 'utf8');

          const rawAlt = imageMatches[index][1].replaceAll('\\[', '[').replaceAll('\\]', ']').trim();
          const alt = !rawAlt || rawAlt.toLowerCase() === 'diagram'
            ? (document.locale === 'ru' ? 'Инженерная диаграмма' : 'Engineering diagram')
            : rawAlt;
          const title = imageMatches[index][3] || '';
          imageData.push({ filename, width: normalized.width, height: normalized.height, alt, title });
        }

        let diagramIndex = 0;
        const finalMarkdown = document.segments.map((segment) => {
          if (segment.type === 'text') return segment.value;
          const image = imageData[diagramIndex];
          const sourceLabel = document.locale === 'ru' ? 'Исходный код Mermaid' : 'Mermaid source';
          const scrollLabel = document.locale === 'ru' ? 'Прокручиваемая область диаграммы' : 'Scrollable diagram area';
          const src = basePath + '/assets/mermaid/' + document.hash + '/' + image.filename;
          const titleAttribute = image.title ? ' title="' + escapeAttribute(image.title) + '"' : '';
          diagramIndex += 1;
          return '\n<figure class="diagram-card" data-diagram-renderer="static-svg">\n' +
            '  <div class="diagram-canvas" role="region" tabindex="0" aria-label="' + scrollLabel + '">\n' +
            '    <img class="diagram-image" src="' + src + '" alt="' + escapeAttribute(image.alt) + '"' +
            ' width="' + image.width + '" height="' + image.height + '"' +
            ' loading="eager" decoding="async"' + titleAttribute + ' />\n' +
            '  </div>\n' +
            '  <details class="diagram-source"><summary>' + sourceLabel + '</summary>\n' +
            '    <pre><code>' + escapeHtml(segment.source) + '</code></pre>\n' +
            '  </details>\n' +
            '</figure>\n\n';
        }).join('');

        if (diagramIndex !== imageData.length) throw new Error('Not all rendered SVGs were inserted into the Markdown document.');
        await fs.writeFile(document.file, finalMarkdown, 'utf8');
        renderedDiagrams += imageData.length;
      } catch (error) {
        throw new Error('Static Mermaid rendering failed for ' + document.locale + '/' + document.relativePath + ': ' + error.message, { cause: error });
      } finally {
        await fs.rm(temporaryDirectory, { recursive: true, force: true });
      }
    }
  } finally {
    await browser.close();
  }

  console.log('Static Mermaid rendering passed: ' + renderedDiagrams + ' diagrams in ' + documents.length + ' Markdown documents; one shared Chromium browser.');
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});

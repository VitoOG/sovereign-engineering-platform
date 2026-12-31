#!/usr/bin/env node
import { createServer } from "node:http";
import { readFile, mkdir, readdir } from "node:fs/promises";
import { readFileSync, existsSync } from "node:fs";
import path from "node:path";
import puppeteer from "puppeteer";
import { fileURLToPath } from "node:url";

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const FRONTEND = path.resolve(SCRIPT_DIR, "..");
const ROOT = path.resolve(FRONTEND, "..");
const DIST = path.join(FRONTEND, "dist");
const SCREENSHOT_DIR = path.join(ROOT, ".artifacts", "mermaid-browser");
const astroConfig = readFileSync(path.join(FRONTEND, "astro.config.mjs"), "utf8");
const baseMatch = astroConfig.match(/base:\s*["']([^"']+)["']/);
if (!baseMatch) throw new Error("Astro base path not found.");
const BASE_PATH = baseMatch[1].replace(/\/+$/, "");

const mime = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".webp": "image/webp",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".json": "application/json; charset=utf-8"
};

function makeStaticServer() {
  return createServer(async (request, response) => {
    try {
      const pathname = decodeURIComponent(new URL(request.url || "/", "http://127.0.0.1").pathname);
      if (pathname !== BASE_PATH && pathname !== BASE_PATH + "/" && !pathname.startsWith(BASE_PATH + "/")) {
        response.writeHead(404);
        response.end("Not found");
        return;
      }
      let relative = pathname === BASE_PATH || pathname === BASE_PATH + "/"
        ? "index.html"
        : pathname.slice(BASE_PATH.length + 1);
      if (relative.endsWith("/")) relative += "index.html";
      const filePath = path.resolve(DIST, relative);
      if (!filePath.startsWith(DIST + path.sep)) {
        response.writeHead(403);
        response.end("Forbidden");
        return;
      }
      if (!existsSync(filePath)) {
        response.writeHead(404);
        response.end("Not found");
        return;
      }
      const body = await readFile(filePath);
      response.writeHead(200, {
        "Content-Type": mime[path.extname(filePath).toLowerCase()] || "application/octet-stream",
        "Content-Length": body.length,
        "Cache-Control": "no-store"
      });
      response.end(body);
    } catch (error) {
      response.writeHead(500);
      response.end(String(error));
    }
  });
}

async function inspectPage(browserInstance, url, locale, viewport, label, assetFiles, includeAssetSweep) {
  const page = await browserInstance.newPage();
  try {
    await page.setViewport({ width: viewport.width, height: viewport.height, deviceScaleFactor: 1 });
    const response = await page.goto(url, { waitUntil: "networkidle0", timeout: 90000 });
    if (!response || response.status() !== 200) {
      throw new Error(locale + " " + label + " page returned " + (response ? response.status() : "no response"));
    }

    const cards = await page.$$(".diagram-card");
    if (cards.length < 2) throw new Error(locale + " page contains fewer than two rendered diagrams.");

    const pageMetrics = [];
    for (const card of cards) {
      const image = await card.$("img.diagram-image");
      if (!image) throw new Error(locale + " diagram card has no static SVG image.");
      const source = await card.$eval("details.diagram-source pre code", (element) => element.textContent || "");
      if (!source.trim()) throw new Error(locale + " diagram has no preserved Mermaid source.");

      await image.evaluate((element) => element.scrollIntoView({ block: "center" }));
      await image.evaluate((element) => element.decode());
      const metrics = await image.evaluate((element) => {
        const rect = element.getBoundingClientRect();
        const style = getComputedStyle(element);
        const canvas = element.closest(".diagram-canvas");
        const borderWidth = (parseFloat(style.borderLeftWidth) || 0) + (parseFloat(style.borderRightWidth) || 0);
        const borderHeight = (parseFloat(style.borderTopWidth) || 0) + (parseFloat(style.borderBottomWidth) || 0);
        return {
          naturalWidth: element.naturalWidth,
          naturalHeight: element.naturalHeight,
          renderedWidth: rect.width,
          renderedHeight: rect.height,
          contentWidth: rect.width - borderWidth,
          contentHeight: rect.height - borderHeight,
          borderWidth,
          canvasClientWidth: canvas.clientWidth,
          canvasScrollWidth: canvas.scrollWidth,
          maxWidth: style.maxWidth,
          complete: element.complete
        };
      });

      if (!metrics.complete || metrics.naturalWidth <= 0 || metrics.naturalHeight <= 0) {
        throw new Error(locale + " " + label + " SVG image did not load: " + JSON.stringify(metrics));
      }
      if (metrics.maxWidth !== "none") {
        throw new Error(locale + " " + label + " SVG remains constrained by CSS max-width: " + metrics.maxWidth);
      }
      if (Math.abs(metrics.contentWidth - metrics.naturalWidth) > 1 || Math.abs(metrics.contentHeight - metrics.naturalHeight) > 1) {
        throw new Error(locale + " " + label + " SVG was scaled instead of displayed at intrinsic size: " + JSON.stringify(metrics));
      }
      if (metrics.naturalWidth + metrics.borderWidth > metrics.canvasClientWidth + 1 && metrics.canvasScrollWidth < metrics.naturalWidth + metrics.borderWidth - 1) {
        throw new Error(locale + " " + label + " canvas does not scroll horizontally: " + JSON.stringify(metrics));
      }
      pageMetrics.push(metrics);
    }

    if (includeAssetSweep) {
      const probe = await cards[0].$("img.diagram-image");
      const originalSource = await probe.evaluate((element) => element.getAttribute("src"));
      await probe.evaluate((element) => { element.loading = "eager"; });
      for (const filename of assetFiles) {
        const source = BASE_PATH + "/assets/diagrams/" + encodeURIComponent(filename);
        const metrics = await probe.evaluate(async (element, nextSource) => {
          element.src = nextSource;
          await element.decode();
          const rect = element.getBoundingClientRect();
          const style = getComputedStyle(element);
          const canvas = element.closest(".diagram-canvas");
          const borderWidth = (parseFloat(style.borderLeftWidth) || 0) + (parseFloat(style.borderRightWidth) || 0);
          const borderHeight = (parseFloat(style.borderTopWidth) || 0) + (parseFloat(style.borderBottomWidth) || 0);
          return {
            naturalWidth: element.naturalWidth,
            naturalHeight: element.naturalHeight,
            contentWidth: rect.width - borderWidth,
            contentHeight: rect.height - borderHeight,
            borderWidth,
            canvasClientWidth: canvas.clientWidth,
            canvasScrollWidth: canvas.scrollWidth,
            maxWidth: style.maxWidth,
            complete: element.complete
          };
        }, source);

        if (!metrics.complete || metrics.naturalWidth <= 0 || metrics.naturalHeight <= 0) {
          throw new Error(locale + " " + label + " asset " + filename + " did not load: " + JSON.stringify(metrics));
        }
        if (metrics.maxWidth !== "none" ||
            Math.abs(metrics.contentWidth - metrics.naturalWidth) > 1 ||
            Math.abs(metrics.contentHeight - metrics.naturalHeight) > 1) {
          throw new Error(locale + " " + label + " asset " + filename + " is not displayed at intrinsic size: " + JSON.stringify(metrics));
        }
        if (metrics.naturalWidth + metrics.borderWidth > metrics.canvasClientWidth + 1 &&
            metrics.canvasScrollWidth < metrics.naturalWidth + metrics.borderWidth - 1) {
          throw new Error(locale + " " + label + " asset " + filename + " has no horizontal scroll path: " + JSON.stringify(metrics));
        }
      }
      await probe.evaluate(async (element, original) => {
        element.src = original;
        await element.decode();
      }, originalSource);
    }

    await page.evaluate(() => window.scrollTo(0, 0));
    const screenshot = path.join(SCREENSHOT_DIR, locale + "-" + label + ".png");
    await page.screenshot({ path: screenshot, fullPage: true });
    return { locale, viewport: label, diagramCount: cards.length, images: pageMetrics, screenshot };
  } finally {
    await page.close();
  }
}

async function main() {
  if (!existsSync(path.join(DIST, "index.html"))) throw new Error("Astro dist output is missing.");
  await mkdir(SCREENSHOT_DIR, { recursive: true });
  const assetDirectory = path.join(DIST, "assets", "diagrams");
  if (!existsSync(assetDirectory)) throw new Error("Static Mermaid SVG asset directory is missing.");
  const assetFiles = (await readdir(assetDirectory)).filter((name) => name.toLowerCase().endsWith(".svg")).sort();
  if (!assetFiles.length) throw new Error("No static Mermaid SVG assets are available for browser verification.");
  const server = makeStaticServer();
  await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", resolve);
  });
  const address = server.address();
  const origin = "http://127.0.0.1:" + address.port + BASE_PATH;
  let browserInstance;
  try {
    browserInstance = await puppeteer.launch({
      headless: "shell",
      args: ["--no-sandbox", "--disable-setuid-sandbox"]
    });
    const results = [];
    for (const locale of ["en", "ru"]) {
      const route = locale === "ru"
        ? "/ru/architecture/CANONICAL_ARCHITECTURE/"
        : "/architecture/CANONICAL_ARCHITECTURE/";
      results.push(await inspectPage(browserInstance, origin + route, locale, { width: 1440, height: 1000 }, "desktop", assetFiles, locale === "en"));
      results.push(await inspectPage(browserInstance, origin + route, locale, { width: 390, height: 844 }, "mobile", assetFiles, locale === "en"));
    }
    console.log("Browser verification passed: " + results.length + " locale/viewport combinations; " + assetFiles.length + " unique SVG assets were swept at desktop and mobile sizes.");
    for (const result of results) console.log(JSON.stringify(result));
  } finally {
    if (browserInstance) await browserInstance.close();
    await new Promise((resolve) => server.close(resolve));
  }
}

main().catch((error) => {
  console.error("ERROR: Mermaid browser verification failed:", error);
  process.exitCode = 1;
});

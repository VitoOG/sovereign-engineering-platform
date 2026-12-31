#!/usr/bin/env node
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import puppeteer from 'puppeteer';

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const FRONTEND_ROOT = path.resolve(SCRIPT_DIR, '..');
const DIST = path.join(FRONTEND_ROOT, 'dist');
const ARTIFACTS = path.join(FRONTEND_ROOT, '.artifacts', 'mermaid-visual-check');
const BASE_PATH = '/sovereign-engineering-platform';
const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.json': 'application/json; charset=utf-8',
};

async function serveStatic() {
  const server = http.createServer(async (request, response) => {
    try {
      const pathname = decodeURIComponent(new URL(request.url, 'http://127.0.0.1').pathname);
      if (!pathname.startsWith(BASE_PATH)) {
        response.writeHead(404);
        response.end('Not found');
        return;
      }

      const relative = pathname.slice(BASE_PATH.length).replace(/^\/+/, '') || 'index.html';
      let filePath = path.resolve(DIST, relative);
      if (filePath !== DIST && !filePath.startsWith(DIST + path.sep)) {
        response.writeHead(403);
        response.end('Forbidden');
        return;
      }

      let stat;
      try {
        stat = await fs.stat(filePath);
      } catch {
        if (!path.extname(filePath)) {
          filePath = path.join(filePath, 'index.html');
          stat = await fs.stat(filePath);
        } else {
          throw new Error('Static file not found: ' + relative);
        }
      }
      if (stat.isDirectory()) filePath = path.join(filePath, 'index.html');

      const body = await fs.readFile(filePath);
      response.writeHead(200, {
        'content-type': MIME_TYPES[path.extname(filePath).toLowerCase()] || 'application/octet-stream',
        'cache-control': 'no-store',
      });
      response.end(body);
    } catch (error) {
      response.writeHead(404);
      response.end(error.message);
    }
  });

  await new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', resolve);
  });
  const address = server.address();
  return { server, origin: 'http://127.0.0.1:' + address.port };
}

async function inspectPage(browser, origin, pageCase) {
  const page = await browser.newPage();
  await page.setViewport({
    width: pageCase.width,
    height: pageCase.height,
    deviceScaleFactor: 1,
  });

  const pageErrors = [];
  page.on('pageerror', (error) => pageErrors.push(error.message));

  try {
    const response = await page.goto(origin + BASE_PATH + '/' + pageCase.route, {
      waitUntil: 'networkidle0',
      timeout: 45000,
    });
    assert(response && response.ok(), pageCase.name + ': page request failed.');

    await page.waitForFunction(() => {
      const images = [...document.querySelectorAll('figure[data-diagram-renderer="static-svg"] img.diagram-image')];
      return images.length > 0 && images.every((image) => image.complete && image.naturalWidth > 0 && image.naturalHeight > 0);
    }, { timeout: 30000 });

    const report = await page.evaluate(() => {
      const figures = [...document.querySelectorAll('figure[data-diagram-renderer="static-svg"]')];
      return figures.map((figure) => {
        const image = figure.querySelector('img.diagram-image');
        const canvas = figure.querySelector('.diagram-canvas');
        const rect = image.getBoundingClientRect();
        const style = getComputedStyle(image);
        return {
          src: image.currentSrc,
          alt: image.alt,
          naturalWidth: image.naturalWidth,
          naturalHeight: image.naturalHeight,
          renderedWidth: rect.width,
          renderedHeight: rect.height,
          canvasClientWidth: canvas.clientWidth,
          canvasScrollWidth: canvas.scrollWidth,
          overflowX: getComputedStyle(canvas).overflowX,
          cssMaxWidth: style.maxWidth,
          cssWidth: style.width,
          hasSource: Boolean(figure.querySelector('details.diagram-source pre code')?.textContent?.trim()),
        };
      });
    });

    assert(report.length >= 2, pageCase.name + ': expected at least two static Mermaid diagrams.');
    for (const item of report) {
      assert(item.naturalWidth >= 200 && item.naturalHeight >= 80, pageCase.name + ': SVG intrinsic dimensions are unexpectedly small: ' + JSON.stringify(item));
      assert(Math.abs(item.renderedWidth - item.naturalWidth) < 2, pageCase.name + ': CSS scaled the SVG image away from its intrinsic width: ' + JSON.stringify(item));
      assert(item.cssMaxWidth === 'none', pageCase.name + ': max-width is constraining the natural SVG width: ' + JSON.stringify(item));
      assert(item.canvasScrollWidth + 1 >= item.renderedWidth, pageCase.name + ': the diagram canvas does not contain its full natural width.');
      assert(item.hasSource, pageCase.name + ': Mermaid source details are missing.');
      if (item.renderedWidth > item.canvasClientWidth + 1) {
        assert(item.overflowX === 'auto' || item.overflowX === 'scroll', pageCase.name + ': overflowing diagram has no horizontal scroll.');
      }
    }

    assert.equal(pageErrors.length, 0, pageCase.name + ': browser runtime errors: ' + pageErrors.join('; '));
    await fs.mkdir(ARTIFACTS, { recursive: true });
    await page.screenshot({
      path: path.join(ARTIFACTS, pageCase.name + '.png'),
      fullPage: true,
    });

    console.log(JSON.stringify({ case: pageCase.name, viewport: pageCase.width + 'x' + pageCase.height, diagrams: report }));
  } finally {
    await page.close();
  }
}

async function main() {
  await fs.access(path.join(DIST, 'architecture', 'CANONICAL_ARCHITECTURE', 'index.html'));
  await fs.access(path.join(DIST, 'ru', 'architecture', 'CANONICAL_ARCHITECTURE', 'index.html'));
  await fs.rm(ARTIFACTS, { recursive: true, force: true });
  await fs.mkdir(ARTIFACTS, { recursive: true });

  const { server, origin } = await serveStatic();
  const browser = await puppeteer.launch({
    headless: 'shell',
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });

  const cases = [
    { name: 'canonical-en-desktop', route: 'architecture/CANONICAL_ARCHITECTURE/', width: 1440, height: 1100 },
    { name: 'canonical-en-mobile', route: 'architecture/CANONICAL_ARCHITECTURE/', width: 390, height: 844 },
    { name: 'canonical-ru-desktop', route: 'ru/architecture/CANONICAL_ARCHITECTURE/', width: 1440, height: 1100 },
    { name: 'canonical-ru-mobile', route: 'ru/architecture/CANONICAL_ARCHITECTURE/', width: 390, height: 844 },
  ];

  try {
    for (const pageCase of cases) await inspectPage(browser, origin, pageCase);
  } finally {
    await browser.close();
    await new Promise((resolve, reject) => server.close((error) => error ? reject(error) : resolve()));
  }

  console.log('Mermaid Chromium validation passed; screenshots: frontend/.artifacts/mermaid-visual-check/');
}

main().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
});

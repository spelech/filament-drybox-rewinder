import { expect, test, type Page } from '@playwright/test';
import fs from 'node:fs';
import path from 'node:path';

interface CanvasSampleStats {
  width: number;
  height: number;
  nonEmptyRatio: number;
  distinctBuckets: number;
  signature: number[];
}

async function sampleViewerCanvas(page: Page): Promise<CanvasSampleStats> {
  return page.evaluate(() => {
    const src = document.querySelector('[data-testid="cad-canvas"]') as HTMLCanvasElement | null;
    if (!src || src.width === 0 || src.height === 0) {
      return { width: 0, height: 0, nonEmptyRatio: 0, distinctBuckets: 0, signature: [] };
    }
    const probeW = 96;
    const probeH = 64;
    const offscreen = document.createElement('canvas');
    offscreen.width = probeW;
    offscreen.height = probeH;
    const ctx = offscreen.getContext('2d');
    if (!ctx) {
      return { width: src.width, height: src.height, nonEmptyRatio: 0, distinctBuckets: 0, signature: [] };
    }
    ctx.drawImage(src, 0, 0, probeW, probeH);
    const { data } = ctx.getImageData(0, 0, probeW, probeH);
    let nonEmpty = 0;
    const buckets = new Set<number>();
    const signature: number[] = [];

    for (let i = 0; i < data.length; i += 4) {
      const r = data[i];
      const g = data[i + 1];
      const b = data[i + 2];
      const a = data[i + 3];
      if (a > 12) {
        nonEmpty++;
        buckets.add(((r >> 5) << 6) | ((g >> 5) << 3) | (b >> 5));
      }
      if ((i / 4) % 16 === 0) {
        signature.push(r + g + b + a);
      }
    }
    return {
      width: src.width,
      height: src.height,
      nonEmptyRatio: nonEmpty / (probeW * probeH),
      distinctBuckets: buckets.size,
      signature
    };
  });
}

function signatureDiffRatio(a: number[], b: number[]): number {
  const len = Math.min(a.length, b.length);
  if (len === 0) {
    return 0;
  }
  let changed = 0;
  for (let i = 0; i < len; i++) {
    if (Math.abs(a[i] - b[i]) > 18) {
      changed++;
    }
  }
  return changed / len;
}

test.describe('VitePress Docs & Interactive 3D WebGL CAD Showcase', () => {
  test('renders interactive 3D WebGL canvas, explodes parts, survives hard reload, and passes desktop layout audit', async ({ page, browserName }) => {
    const errors: string[] = [];
    page.on('pageerror', (err) => errors.push(err.message));
    page.on('console', (msg) => {
      if (msg.type() === 'error') {
        errors.push(msg.text());
      }
    });

    await page.setViewportSize({ width: 1280, height: 860 });
    await page.goto('/');

    const viewer = page.getByTestId('cad-viewer');
    await expect(viewer).toBeVisible();
    await expect(viewer).toHaveAttribute('data-loaded', 'true', { timeout: 25000 });
    await expect(page.getByTestId('cad-stats')).toContainText('33 meshes');

    const baseSample = await sampleViewerCanvas(page);
    expect(baseSample.width).toBeGreaterThan(400);
    expect(baseSample.nonEmptyRatio).toBeGreaterThan(0.05);
    expect(baseSample.distinctBuckets).toBeGreaterThanOrEqual(4);

    // Drag explode slider to 80% and verify canvas pixel buffer updates
    const slider = page.getByTestId('explode-slider');
    await slider.fill('80');
    await slider.dispatchEvent('input');
    await page.waitForTimeout(150);

    const explodedSample = await sampleViewerCanvas(page);
    expect(explodedSample.nonEmptyRatio).toBeGreaterThan(0.04);
    expect(signatureDiffRatio(baseSample.signature, explodedSample.signature)).toBeGreaterThan(0.02);

    // Switch to Plate 1 preset and verify 16 meshes load cleanly
    await page.getByTestId('preset-plate1').click();
    await expect(viewer).toHaveAttribute('data-preset', 'plate1');
    await expect(viewer).toHaveAttribute('data-loaded', 'true', { timeout: 15000 });
    await expect(page.getByTestId('cad-stats')).toContainText('16 meshes');

    const plateSample = await sampleViewerCanvas(page);
    expect(plateSample.nonEmptyRatio).toBeGreaterThan(0.03);

    // Hard reload verification (mandatory per engineering rules)
    await page.reload();
    await expect(viewer).toHaveAttribute('data-loaded', 'true', { timeout: 25000 });
    const reloadSample = await sampleViewerCanvas(page);
    expect(reloadSample.nonEmptyRatio).toBeGreaterThan(0.05);

    // Desktop zero horizontal overflow & touch target height check
    const noOverflow = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    expect(noOverflow).toBe(true);

    const tabBox = await page.getByTestId('preset-full').boundingBox();
    expect(tabBox).not.toBeNull();
    expect(tabBox!.height).toBeGreaterThanOrEqual(24);

    const outDir = path.resolve('test-results', 'visual');
    fs.mkdirSync(outDir, { recursive: true });
    await page.screenshot({ path: path.join(outDir, `home-desktop-${browserName}.png`), fullPage: true });

    expect(errors).toEqual([]);
  });

  test('passes mobile viewport layout audit and verifies Assembly Manual, DFA, BOM, Downloads, and Architecture pages', async ({ page, browserName }) => {
    const errors: string[] = [];
    page.on('pageerror', (err) => errors.push(err.message));

    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto('/');
    await expect(page.getByTestId('cad-viewer')).toHaveAttribute('data-loaded', 'true', { timeout: 25000 });

    const mobileNoOverflow = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    expect(mobileNoOverflow).toBe(true);

    const outDir = path.resolve('test-results', 'visual');
    fs.mkdirSync(outDir, { recursive: true });
    await page.screenshot({ path: path.join(outDir, `home-mobile-${browserName}.png`), fullPage: true });

    await page.setViewportSize({ width: 1280, height: 860 });
    await page.goto('/assembly');
    await expect(page.locator('h1')).toContainText('Assembly Manual');
    await expect(page.getByTestId('asm-gif-core')).toBeVisible();
    await expect(page.getByTestId('asm-step-01')).toBeVisible();
    await expect(page.getByTestId('asm-step-06')).toBeVisible();
    const asmLoaded = await page.getByTestId('asm-step-01').evaluate((el: HTMLImageElement) => el.complete && el.naturalWidth >= 1000);
    expect(asmLoaded).toBe(true);
    const asmNoOverflow = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    expect(asmNoOverflow).toBe(true);
    await page.screenshot({ path: path.join(outDir, `assembly-desktop-${browserName}.png`), fullPage: true });

    await page.goto('/dfa');
    await expect(page.locator('h1')).toContainText('Design for Assembly');
    await page.waitForTimeout(400);
    await expect(page.getByText('Syntax error in text')).toHaveCount(0);
    await expect(page.locator('.mermaid svg')).toBeVisible();
    const dfaNoOverflow = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    expect(dfaNoOverflow).toBe(true);
    await page.screenshot({ path: path.join(outDir, `dfa-desktop-${browserName}.png`), fullPage: true });

    await page.goto('/bom');
    await expect(page.locator('h1')).toContainText('Bill of Materials');

    await page.goto('/downloads');
    await expect(page.getByTestId('dl-bundle-plates')).toBeVisible();
    await expect(page.getByTestId('dl-bundle-bgcode')).toBeVisible();
    await expect(page.getByTestId('dl-bundle-step')).toBeVisible();

    await page.goto('/architecture');
    await expect(page.locator('h1')).toContainText('System Architecture');
    await page.waitForTimeout(400);
    await expect(page.getByText('Syntax error in text')).toHaveCount(0);

    expect(errors).toEqual([]);
  });
});

import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';
import { i18n } from '../src/i18n';

describe('PWA Configuration and Manifest Verification', () => {
  const publicDir = path.resolve(__dirname, '../public');
  const indexHtmlPath = path.resolve(__dirname, '../index.html');
  const distDir = path.resolve(__dirname, '../dist');

  it('ensures all required PWA icon assets exist with non-zero size', () => {
    const requiredIcons = [
      'pwa-192x192.png',
      'pwa-512x512.png',
      'pwa-maskable-512x512.png',
      'apple-touch-icon.png',
      'favicon.svg',
    ];

    for (const icon of requiredIcons) {
      const fullPath = path.join(publicDir, icon);
      expect(fs.existsSync(fullPath), `Icon ${icon} missing from public/`).toBe(true);
      const stat = fs.statSync(fullPath);
      expect(stat.size, `Icon ${icon} has 0 bytes`).toBeGreaterThan(100);
    }
  });

  it('validates index.html contains Apple and PWA mobile meta tags', () => {
    const html = fs.readFileSync(indexHtmlPath, 'utf-8');
    expect(html).toContain('meta name="theme-color" content="#184554"');
    expect(html).toContain('meta name="apple-mobile-web-app-capable" content="yes"');
    expect(html).toContain('meta name="apple-mobile-web-app-status-bar-style"');
    expect(html).toContain('meta name="apple-mobile-web-app-title" content="CodeKid"');
    expect(html).toContain('link rel="apple-touch-icon" href="/apple-touch-icon.png"');
  });

  it('validates generated manifest.webmanifest parameters', () => {
    const manifestPath = path.join(distDir, 'manifest.webmanifest');
    expect(fs.existsSync(manifestPath), 'dist/manifest.webmanifest must exist after build').toBe(true);

    const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf-8'));
    expect(manifest.name).toBe('CodeKid');
    expect(manifest.short_name).toBe('CodeKid');
    expect(manifest.display).toBe('standalone');
    expect(manifest.start_url).toBe('/');
    expect(manifest.theme_color).toBe('#184554');
    expect(manifest.background_color).toBe('#0b1f2b');
    expect(manifest.scope).toBe('/');

    // Check icons
    const icons = manifest.icons || [];
    expect(icons.length).toBeGreaterThanOrEqual(3);

    const has192 = icons.some((i: any) => i.sizes === '192x192');
    const has512 = icons.some((i: any) => i.sizes === '512x512' && (!i.purpose || i.purpose === 'any'));
    const hasMaskable = icons.some((i: any) => i.sizes === '512x512' && i.purpose === 'maskable');

    expect(has192, 'Missing 192x192 icon in manifest').toBe(true);
    expect(has512, 'Missing 512x512 icon in manifest').toBe(true);
    expect(hasMaskable, 'Missing maskable 512x512 icon in manifest').toBe(true);
  });

  it('verifies bilingual i18n keys for PWA installation and update notification', () => {
    const pwaKeys = [
      'install_app',
      'install_desc',
      'install_btn',
      'install_ios_title',
      'install_ios_step1',
      'install_ios_step2',
      'install_ios_step3',
      'app_update_ready',
      'update_btn',
      'dismiss',
    ];

    const enMessages = (i18n.global.messages as any).value?.en || (i18n.global.messages as any).en;
    const arMessages = (i18n.global.messages as any).value?.ar || (i18n.global.messages as any).ar;

    pwaKeys.forEach(k => {
      expect(enMessages[k], `Missing EN key: ${k}`).toBeDefined();
      expect(arMessages[k], `Missing AR key: ${k}`).toBeDefined();
    });
  });

  it('verifies service worker registration script in dist/sw.js and safe API bypass', () => {
    const swPath = path.join(distDir, 'sw.js');
    expect(fs.existsSync(swPath), 'dist/sw.js must exist').toBe(true);

    const swContent = fs.readFileSync(swPath, 'utf-8');
    // Ensure API routes use NetworkOnly and are denylisted from NavigationRoute
    expect(swContent).toContain('/api');
    expect(swContent).toContain('NetworkOnly');
    expect(swContent).toContain('denylist');
  });
});

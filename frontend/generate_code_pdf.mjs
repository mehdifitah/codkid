import fs from 'fs';
import path from 'path';
import { chromium } from 'playwright';

const ROOT_DIR = 'C:/codkid';
const OUT_DESKTOP = 'C:/Users/user/Desktop';

function escapeHtml(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

function getFilesRecursively(dir, extensions) {
  let results = [];
  if (!fs.existsSync(dir)) return results;
  const list = fs.readdirSync(dir);
  for (const file of list) {
    const fullPath = path.join(dir, file);
    const stat = fs.statSync(fullPath);
    if (stat && stat.isDirectory()) {
      results = results.concat(getFilesRecursively(fullPath, extensions));
    } else {
      const ext = path.extname(file).toLowerCase();
      if (extensions.includes(ext) && !file.endsWith('.d.ts')) {
        results.push(fullPath);
      }
    }
  }
  return results;
}

// Collect Backend Files
const backendFiles = [
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/routes'), ['.php']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/app/Http/Controllers'), ['.php']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/app/Models'), ['.php']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/app/Services'), ['.php']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/app/Providers'), ['.php']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'backend/database/migrations'), ['.php'])
];

// Collect Frontend Files
const frontendFiles = [
  path.join(ROOT_DIR, 'frontend/src/main.ts'),
  path.join(ROOT_DIR, 'frontend/src/App.vue'),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/router'), ['.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/stores'), ['.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/coding-engine'), ['.ts', '.js', '.vue']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/services'), ['.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/views'), ['.vue', '.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/components'), ['.vue', '.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/layouts'), ['.vue', '.ts', '.js']),
  ...getFilesRecursively(path.join(ROOT_DIR, 'frontend/src/games'), ['.vue', '.ts', '.js'])
].filter(f => fs.existsSync(f));

function buildHtml(title, subtitle, files) {
  let fileSections = '';
  for (const filePath of files) {
    const relPath = path.relative(ROOT_DIR, filePath).replace(/\\/g, '/');
    let content = '';
    try {
      content = fs.readFileSync(filePath, 'utf-8');
    } catch (e) {
      content = `// Error reading file: ${e.message}`;
    }

    fileSections += `
    <div class="file-container">
      <div class="file-header">
        <span class="file-badge">FILE</span>
        <span class="file-name">${escapeHtml(relPath)}</span>
      </div>
      <pre><code>${escapeHtml(content)}</code></pre>
    </div>
    `;
  }

  return `<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>${escapeHtml(title)}</title>
<style>
  @page {
    size: A4;
    margin: 15mm 12mm 15mm 12mm;
  }
  body {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8.5pt;
    line-height: 1.35;
    color: #111;
    margin: 0;
    padding: 0;
  }
  .cover {
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    page-break-after: always;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  }
  .cover h1 {
    font-size: 26pt;
    margin-bottom: 10px;
    color: #1E4933;
  }
  .cover h2 {
    font-size: 14pt;
    font-weight: normal;
    color: #555;
    margin-bottom: 25px;
  }
  .cover .meta {
    font-size: 11pt;
    color: #777;
    margin-top: 15px;
  }
  .file-container {
    page-break-after: always;
    margin-bottom: 20px;
  }
  .file-header {
    background: #e9ecef;
    border-bottom: 2px solid #1E4933;
    padding: 6px 10px;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    font-size: 10.5pt;
    font-weight: bold;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
  }
  .file-badge {
    background: #1E4933;
    color: #fff;
    padding: 2px 6px;
    border-radius: 3px;
    font-size: 8pt;
    letter-spacing: 0.5px;
  }
  .file-name {
    color: #212529;
    word-break: break-all;
  }
  pre {
    margin: 0;
    padding: 0 4px;
    white-space: pre-wrap;
    word-break: break-all;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 8.2pt;
    line-height: 1.3;
  }
  code {
    font-family: inherit;
  }
</style>
</head>
<body>
  <div class="cover">
    <h1>${escapeHtml(title)}</h1>
    <h2>${escapeHtml(subtitle)}</h2>
    <div class="meta">
      <strong>CodeKid Platform</strong> &bull; University of Tabuk &bull; 2026<br>
      Total Source Files Included: ${files.length}
    </div>
  </div>
  ${fileSections}
</body>
</html>`;
}

async function renderPdf(htmlContent, outPaths) {
  const browser = await chromium.launch({
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    headless: true
  });
  const page = await browser.newPage();
  await page.setContent(htmlContent, { waitUntil: 'load' });

  for (const outPath of outPaths) {
    console.log(`Generating PDF: ${outPath}...`);
    await page.pdf({
      path: outPath,
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: '<div></div>',
      footerTemplate: `
        <div style="font-size: 8pt; font-family: monospace; width: 100%; text-align: right; padding-right: 15mm; color: #888;">
          <span class="pageNumber"></span> / <span class="totalPages"></span>
        </div>
      `,
      margin: {
        top: '15mm',
        bottom: '15mm',
        left: '12mm',
        right: '12mm'
      }
    });
  }
  await browser.close();
}

async function main() {
  console.log(`Discovered ${backendFiles.length} Backend files and ${frontendFiles.length} Frontend files.`);

  // 1. Unified Full Source Code PDF
  console.log('Building Complete Unified PDF (Frontend + Backend)...');
  const allFiles = [...backendFiles, ...frontendFiles];
  const fullHtml = buildHtml(
    'CodeKid — Complete Project Source Code',
    'Comprehensive Source Code Excerpts: Backend (Laravel) & Frontend (Vue / TypeScript)',
    allFiles
  );
  await renderPdf(fullHtml, [
    path.join(ROOT_DIR, 'CodeKid_Source_Code_Complete.pdf'),
    path.join(OUT_DESKTOP, 'CodeKid_Source_Code_Complete.pdf')
  ]);

  // 2. Separate Backend PDF
  console.log('Building Backend PDF...');
  const backendHtml = buildHtml(
    'CodeKid — Backend Source Code (Laravel / PHP)',
    'Controllers, Services, Models, Routes, and Database Migrations',
    backendFiles
  );
  await renderPdf(backendHtml, [
    path.join(ROOT_DIR, 'CodeKid_Backend_Code.pdf'),
    path.join(OUT_DESKTOP, 'CodeKid_Backend_Code.pdf')
  ]);

  // 3. Separate Frontend PDF
  console.log('Building Frontend PDF...');
  const frontendHtml = buildHtml(
    'CodeKid — Frontend Source Code (Vue 3 / TypeScript)',
    'Views, Components, Coding Engine, Router, Stores, and Services',
    frontendFiles
  );
  await renderPdf(frontendHtml, [
    path.join(ROOT_DIR, 'CodeKid_Frontend_Code.pdf'),
    path.join(OUT_DESKTOP, 'CodeKid_Frontend_Code.pdf')
  ]);

  console.log('ALL PDFS COMPLETED SUCCESSFULLY!');
}

main().catch(err => {
  console.error('Fatal error during PDF generation:', err);
  process.exit(1);
});

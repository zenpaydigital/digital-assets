// Exporta slides HTML da ZenPay para PNG no tamanho exato do slide.
//
// Instalação (uma vez, dentro de scripts/):
//   npm install
//   npx playwright install chromium
//
// Uso:
//   node scripts/render.mjs <saida-dir> arquivo1.html [arquivo2.html ...]
//
// As fontes são embutidas a partir do @fontsource, porque o Google Fonts
// muitas vezes não carrega em ambiente sem acesso à internet.
import { chromium } from 'playwright';
import { readFileSync, writeFileSync, unlinkSync, mkdirSync, existsSync } from 'node:fs';
import { resolve, dirname, basename, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const [, , outDir, ...files] = process.argv;
if (!outDir || files.length === 0) {
  console.error('Uso: node scripts/render.mjs <saida-dir> arquivo1.html [...]');
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });

const fonts = [
  ['Roboto Slab', 600, 'roboto-slab/files/roboto-slab-latin-600-normal.woff2'],
  ['Roboto Slab', 700, 'roboto-slab/files/roboto-slab-latin-700-normal.woff2'],
  ['Nunito Sans', 400, 'nunito-sans/files/nunito-sans-latin-400-normal.woff2'],
  ['Nunito Sans', 600, 'nunito-sans/files/nunito-sans-latin-600-normal.woff2'],
  ['JetBrains Mono', 500, 'jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2'],
];
const fontCss = fonts
  .map(([fam, w, p]) => {
    const f = join(here, 'node_modules/@fontsource', p);
    if (!existsSync(f)) return '';
    const b64 = readFileSync(f).toString('base64');
    return `@font-face{font-family:'${fam}';font-weight:${w};font-style:normal;src:url(data:font/woff2;base64,${b64}) format('woff2');}`;
  })
  .join('');
if (!fontCss) console.warn('Aviso: @fontsource não instalado; usando Google Fonts (pode falhar offline).');

// Usa o Chromium do Playwright; se não estiver instalado, tenta um Chrome do sistema
// (ou o caminho em CHROME_PATH).
const candidates = [
  process.env.CHROME_PATH,
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
].filter(Boolean);
let browser;
try {
  browser = await chromium.launch();
} catch {
  const exe = candidates.find((p) => existsSync(p));
  if (!exe) throw new Error('Nenhum navegador encontrado. Rode "npx playwright install chromium" ou defina CHROME_PATH.');
  browser = await chromium.launch({ executablePath: exe });
}
for (const file of files) {
  const abs = resolve(file);
  let html = readFileSync(abs, 'utf8');
  if (fontCss) html = html.replace(/<link[^>]*fonts\.googleapis[^>]*>/g, '').replace('<head>', `<head><style>${fontCss}</style>`);
  // Arquivo temporário ao lado do original, para a logo (caminho relativo) carregar
  const tmp = abs.replace(/\.html$/, '.__render.html');
  writeFileSync(tmp, html);
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await page.goto(pathToFileURL(tmp).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  unlinkSync(tmp);
  const el = await page.$('body > div');
  const box = await el.boundingBox();
  await page.setViewportSize({ width: Math.round(box.width), height: Math.round(box.height) });
  const out = join(outDir, basename(abs).replace(/\.html$/, '.png'));
  await el.screenshot({ path: out });
  console.log('ok', out, `${Math.round(box.width)}x${Math.round(box.height)}`);
  await page.close();
}
await browser.close();

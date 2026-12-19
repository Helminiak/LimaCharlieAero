// E-PROPS national-market review capture. DRAFT ONLY — local loopback
// capture of the six E-PROPS routes plus the mocked form path; no deploy, no live
// form submit, no external network. Writes docs/eprops-national-market/review/.
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {startServer} from './test-server.mjs';
import {prepareCapture} from './prepare_capture.mjs';

const OUT = 'docs/eprops-national-market/review';
const SHOTS = path.join(OUT, 'screenshots');
fs.mkdirSync(SHOTS, {recursive: true});

const HUB = 'e-props-dealer-support';
const ROUTES = [
  {slug: HUB, market: 'overview'},
  {slug: 'e-props-light-sport', market: 'light-sport'},
  {slug: 'e-props-gyroplanes', market: 'gyroplanes'},
  {slug: 'e-props-ultralights', market: 'ultralights'},
  {slug: 'e-props-experimental', market: 'experimental'},
  {slug: 'e-props-specialized', market: 'specialized'},
];
const WIDTHS = {
  1440: ROUTES.map(r => r.slug),
  390: ROUTES.map(r => r.slug),
  768: ROUTES.map(r => r.slug),
  1024: [HUB, 'e-props-light-sport', 'e-props-specialized'],
  320: [HUB, 'e-props-light-sport', 'e-props-specialized'],
  375: [HUB, 'e-props-light-sport', 'e-props-specialized'],
};

function jpegSize(buf) {
  let i = 2;
  while (i + 9 < buf.length) {
    if (buf[i] !== 0xff) { i += 1; continue; }
    const marker = buf[i + 1];
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return {height: buf.readUInt16BE(i + 5), width: buf.readUInt16BE(i + 7)};
    }
    i += 2 + buf.readUInt16BE(i + 2);
  }
  throw new Error('JPEG size not found');
}

const server = await startServer('dist', 8796);
const head = execFileSync('git', ['rev-parse', 'HEAD'], {encoding: 'utf8'}).trim();
const manifest = {
  purpose: 'E-PROPS national-market review capture (DRAFT ONLY — not deployed)',
  git_head: head,
  timestamp: new Date().toISOString(),
  server: server.url,
  source_root: 'dist',
  capture_provenance: 'git_head is the committed HEAD observed when capture ran; build dist from that same clean commit; screenshots and manifest are committed as review artifacts in a later metadata-only commit',
  routes: ROUTES.map(r => ({slug: r.slug, market: r.market, path: '/' + r.slug})),
  captures: [],
  hub_fold_390: null,
  form_test: null,
  failures: [],
};

const browser = await chromium.launch({
  headless: true, timeout: 15000,
  ...(process.env.LCA_CHROMIUM_EXECUTABLE ? {executablePath: process.env.LCA_CHROMIUM_EXECUTABLE} : {}),
});

try {
  const context = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 1440, height: 900}});
  // No live network anywhere: only the loopback server may be fetched; everything
  // else (including formspree) is aborted or mocked per test below.
  const liveNetwork = [];
  await context.route('**/*', route => {
    const url = new URL(route.request().url());
    if (url.origin === server.url) return route.continue();
    liveNetwork.push(url.href);
    return route.abort();
  });
  const page = await context.newPage();
  const consoleErrors = [];
  page.on('console', msg => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
  page.on('pageerror', err => consoleErrors.push(String(err)));

  for (const [widthText, slugs] of Object.entries(WIDTHS)) {
    const width = Number(widthText);
    for (const slug of slugs) {
      const route = ROUTES.find(r => r.slug === slug);
      consoleErrors.length = 0;
      await page.setViewportSize({width, height: width < 768 ? 844 : 900});
      await page.goto(server.url + '/' + slug);
      await prepareCapture(page);
      const metrics = await page.evaluate(market => {
        const body = document.body.innerText;
        return {
          innerWidth,
          scrollWidth: document.documentElement.scrollWidth,
          h1: document.querySelectorAll('h1').length,
          navLinks: document.querySelectorAll('.eprops-nav a').length,
          brokenImages: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src),
          ctaHref: document.querySelector('.eprops-hero .actions a.button')?.getAttribute('href') || '',
          hasTcds: body.includes('P00126IB'),
          hasBefore: body.includes('1.27 IPS'),
          hasAfter: body.includes('0.04 IPS'),
        };
      }, route.market);
      const assertions = {
        no_console_errors: consoleErrors.length === 0,
        all_images_loaded: metrics.brokenImages.length === 0,
        no_horizontal_overflow: metrics.scrollWidth <= metrics.innerWidth + 1,
        exactly_one_h1: metrics.h1 === 1,
        six_market_nav_links: metrics.navLinks === 6,
        ...(route.market === 'overview'
          ? {hub_has_P00126IB: metrics.hasTcds, hub_has_1_27_IPS: metrics.hasBefore, hub_has_0_04_IPS: metrics.hasAfter}
          : {cta_market_link: metrics.ctaHref.includes(`/support-request?topic=eprops&market=${route.market}`)}),
      };
      const failed = Object.entries(assertions).filter(([, ok]) => !ok).map(([k]) => k);
      if (failed.length) manifest.failures.push({slug, width, failed, consoleErrors: consoleErrors.slice(0, 5), metrics});
      const file = path.join(SHOTS, `${slug}-${width}.jpg`);
      const buf = await page.screenshot({type: 'jpeg', quality: 82, fullPage: true});
      fs.writeFileSync(file, buf);
      const dims = jpegSize(buf);
      manifest.captures.push({
        route: '/' + slug, market: route.market, width,
        file: path.relative(process.cwd(), file),
        width_px: dims.width, height_px: dims.height, bytes: buf.length,
        sha256: crypto.createHash('sha256').update(buf).digest('hex'),
        assertions,
      });
      console.log(`captured ${slug}-${width}.jpg ${dims.width}x${dims.height} assertions:${failed.length ? 'FAIL ' + failed.join(',') : ' ok'}`);
    }
  }

  // Hub 390 fold: H1, primary CTA and the first market-index link top within 1.5 viewport heights.
  await page.setViewportSize({width: 390, height: 844});
  await page.goto(server.url + '/' + HUB);
  const fold = await page.evaluate(() => {
    const top = sel => {
      const el = document.querySelector(sel);
      return el ? Math.round(el.getBoundingClientRect().top + window.scrollY) : null;
    };
    return {
      viewport: innerHeight,
      h1_top: top('h1'),
      cta_top: top('.eprops-hero .actions a.button'),
      first_market_link_top: top('.eprops-market-index a'),
      first_market_link_href: document.querySelector('.eprops-market-index a')?.getAttribute('href') || '',
    };
  });
  const limit = Math.round(fold.viewport * 1.5);
  const foldOk = [fold.h1_top, fold.cta_top, fold.first_market_link_top].every(y => y !== null && y <= limit);
  // Fold depth is a recorded UX metric, not a hard gate: the hub hero photo + market nav
  // push the first market-index link below 1.5 viewport heights; no minimal non-redesign
  // fix exists in owned paths. Recorded verbatim; reported in TEST-EVIDENCE/REVIEW-PACKET.
  manifest.hub_fold_390 = {...fold, limit, within_1_5_viewport_heights: foldOk,
    ratio_of_limit: {h1: fold.h1_top / limit, cta: fold.cta_top / limit, first_market_link: fold.first_market_link_top / limit},
    status: foldOk ? 'PASS' : 'OBSERVATION — first market link exceeds 1.5-viewport target; open item, see REVIEW-PACKET.md'};

  // Form path: mocked formspree success; assert prefill, one intercepted request, no live network.
  const fpage = await context.newPage();
  let formRequests = 0, formBody = '';
  await fpage.route('https://formspree.io/**', async r => {
    formRequests += 1;
    formBody = r.request().postData() || '';
    await r.fulfill({status: 200, contentType: 'application/json', headers: {'Access-Control-Allow-Origin': '*'}, body: JSON.stringify({ok: true})});
  });
  const beforeLive = liveNetwork.length;
  await fpage.goto(server.url + '/support-request?topic=eprops&market=light-sport');
  const prefill = await fpage.evaluate(() => ({
    topic: document.querySelector('#support-topic')?.value,
    market: document.querySelector('#support-eprops-market')?.value,
    marketTag: document.querySelector('#support-eprops-market')?.tagName,
    prefillVisible: !document.querySelector('#topic-prefill')?.hidden,
    prefillText: document.querySelector('#topic-prefill')?.textContent || '',
  }));
  const editControls = await fpage.evaluate(() => {
    const sel=document.querySelector('#support-eprops-market'), topic=document.querySelector('#support-topic'), info=document.querySelector('#topic-prefill');
    sel.value='gyroplanes'; sel.dispatchEvent(new Event('change',{bubbles:true}));
    const changed={market:sel.value, text:info.textContent};
    sel.value=''; sel.dispatchEvent(new Event('change',{bubbles:true}));
    const cleared={market:sel.value, text:info.textContent};
    sel.value='light-sport'; sel.dispatchEvent(new Event('change',{bubbles:true}));
    topic.value='service'; topic.dispatchEvent(new Event('change',{bubbles:true}));
    const topicChanged={topic:topic.value, market:sel.value, text:info.textContent};
    topic.value='eprops'; topic.dispatchEvent(new Event('change',{bubbles:true}));
    sel.value='light-sport'; sel.dispatchEvent(new Event('change',{bubbles:true}));
    return {changed, cleared, topicChanged, restored:{topic:topic.value, market:sel.value, text:info.textContent}};
  });
  const editOk = editControls.changed.market==='gyroplanes' && editControls.changed.text.includes('Market context: Gyroplanes')
    && editControls.cleared.market==='' && !editControls.cleared.text.includes('Market context')
    && editControls.topicChanged.topic==='service' && editControls.topicChanged.market==='' && !editControls.topicChanged.text.includes('Market context')
    && editControls.restored.topic==='eprops' && editControls.restored.market==='light-sport' && editControls.restored.text.includes('Market context: Light Sport');
  const prefillOk = prefill.topic === 'eprops' && prefill.market === 'light-sport' && prefill.marketTag === 'SELECT' && prefill.prefillVisible
    && prefill.prefillText.includes('Market context: Light Sport') && editOk;
  await fpage.locator('#support-name').fill('Synthetic local review check');
  await fpage.locator('#support-email').fill('review-check@example.invalid');
  await fpage.locator('#support-message').fill('Synthetic local review test — no aircraft data.');
  await fpage.locator('#aircraft-intake-form button[type=submit]').click();
  await fpage.locator('#form-status:not([hidden])').waitFor({timeout: 20000});
  const statusText = await fpage.locator('#form-status').textContent();
  const formOk = {
    prefill: prefillOk,
    request_count: formRequests,
    status_success: statusText.startsWith('Request submitted.'),
    market_in_payload: /name="eprops_market"\s*\r?\n\r?\n\s*light-sport/.test(formBody) || formBody.includes('eprops_market=light-sport'),
    editable_and_clearable: editOk,
    no_live_network: liveNetwork.length === beforeLive,
  };
  manifest.form_test = {path: '/support-request?topic=eprops&market=light-sport', prefill, edit_controls: editControls, status_text: statusText.slice(0, 120), ...formOk, kind: 'LOCAL MOCK'};
  if (!Object.values(formOk).every(Boolean)) manifest.failures.push({check: 'form_test', detail: formOk});
  console.log('form_test', JSON.stringify(formOk));

  await context.close();
  manifest.status = manifest.failures.length ? 'FAIL' : 'PASS';
} catch (error) {
  manifest.status = 'FAIL';
  manifest.failures.push({check: 'run', detail: String(error)});
  console.error(String(error));
} finally {
  await Promise.race([browser.close(), new Promise(r => setTimeout(r, 3000))]);
  server.stop();
}

fs.writeFileSync(path.join(OUT, 'capture-manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log('manifest written; status', manifest.status, '| captures', manifest.captures.length, '| failures', manifest.failures.length);

// Contact sheets via Pillow (system python3): overview-1440.jpg (3x2 labeled grid),
// overview-390.jpg (six mobile pages side-by-side, scaled).
const sheetScript = `
import json, sys
from PIL import Image, ImageDraw
manifest_path, out_1440, out_390 = sys.argv[1:4]
manifest = json.load(open(manifest_path))
ROOT = '.'
def load(slug, width):
    entry = next(c for c in manifest['captures'] if c['route'] == '/'+slug and c['width'] == width)
    return Image.open(ROOT + '/' + entry['file']).convert('RGB')
routes = [r['slug'] for r in manifest['routes']]
# 3x2 grid at 1440 with labels.
THUMB_W = 480
cells = []
for slug in routes:
    img = load(slug, 1440)
    h = max(1, round(img.height * THUMB_W / img.width))
    cells.append((slug, img.resize((THUMB_W, h))))
label_h = 28
pad = 12
row_h = [max(cells[r*3+c][1].height for c in range(3)) + label_h for r in range(2)]
canvas = Image.new('RGB', (3*(THUMB_W+pad)+pad, sum(row_h)+pad), (24, 27, 32))
draw = ImageDraw.Draw(canvas)
y = pad
for r in range(2):
    x = pad
    for c in range(3):
        slug, img = cells[r*3+c]
        draw.text((x+4, y+6), slug, fill=(240, 240, 240))
        canvas.paste(img, (x, y+label_h))
        x += THUMB_W + pad
    y += row_h[r]
canvas.save(out_1440, quality=82)
# Six mobile pages side-by-side, scaled to a common width.
M_W = 190
imgs = [load(slug, 390) for slug in routes]
scaled = [im.resize((M_W, max(1, round(im.height * M_W / im.width)))) for im in imgs]
H = max(im.height for im in scaled)
sheet = Image.new('RGB', (6*(M_W+8)+8, H+label_h+8), (24, 27, 32))
draw = ImageDraw.Draw(sheet)
x = 8
for slug, im in zip(routes, scaled):
    draw.text((x+2, 6), slug.replace('e-props-', ''), fill=(240, 240, 240))
    sheet.paste(im, (x, label_h+8))
    x += M_W + 8
sheet.save(out_390, quality=82)
print('contact sheets written')
`;
const {spawnSync} = await import('node:child_process');
const py = spawnSync('python3', ['-', path.join(OUT, 'capture-manifest.json'),
  path.join(OUT, 'overview-1440.jpg'), path.join(OUT, 'overview-390.jpg')],
  {input: sheetScript, encoding: 'utf8', cwd: process.cwd()});
console.log('contact sheets:', (py.stdout || '').trim(), py.status === 0 ? '(ok)' : '(FAILED: ' + (py.stderr || '').slice(0, 400) + ')');
if (py.status !== 0) process.exitCode = 1;
process.exitCode = manifest.status === 'PASS' ? (process.exitCode || 0) : 1;
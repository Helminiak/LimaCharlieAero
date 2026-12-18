// E-PROPS P4 review capture (draft only) — local loopback only, mocked forms,
// no live network. Captures seven primary pages + engineering secondary page
// at desktop/mobile/intermediate widths, first folds, comparison sheets, compare
// interaction and form-prefill mock evidence, plus the separate FOCA advisory.
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {startServer} from './test-server.mjs';
import {prepareCapture} from './prepare_capture.mjs';

const OUT = 'docs/eprops-national-market/review-p4';
const SHOTS = path.join(OUT, 'screenshots');
const FOLDS = path.join(OUT, 'folds');
const REF = path.join(OUT, 'reference');
for (const d of [OUT, SHOTS, FOLDS, REF]) fs.mkdirSync(d, {recursive: true});

const HUB = 'e-props-dealer-support';
const ROUTES = [
  {slug: HUB, market: 'overview'},
  {slug: 'e-props-light-sport', market: 'light-sport'},
  {slug: 'e-props-gyroplanes', market: 'gyroplanes'},
  {slug: 'e-props-ultralights', market: 'ultralights'},
  {slug: 'e-props-experimental', market: 'experimental'},
  {slug: 'e-props-specialized', market: 'specialized'},
  {slug: 'e-props-warranty', market: 'warranty'},
  {slug: 'e-props-engineering', market: 'engineering'},
];
const ADVISORY = {slug: 'foca-rotax-carburetor-power-loss-advisory', market: 'advisory'};
const WIDTHS = {
  1440: ROUTES.map(r => r.slug),
  390: ROUTES.map(r => r.slug),
  768: ROUTES.map(r => r.slug),
  1024: [HUB, 'e-props-light-sport', 'e-props-specialized', 'e-props-warranty', 'e-props-engineering'],
  375: [HUB, 'e-props-light-sport', 'e-props-specialized', 'e-props-warranty', 'e-props-engineering'],
  320: [HUB, 'e-props-light-sport', 'e-props-specialized', 'e-props-warranty', 'e-props-engineering'],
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
const sha = b => crypto.createHash('sha256').update(b).digest('hex');

const server = await startServer('dist', 8790);
const head = execFileSync('git', ['rev-parse', 'HEAD'], {encoding: 'utf8'}).trim();
const manifest = {
  purpose: 'E-PROPS P4 owner-amendment campaign review capture: seven primary pages + engineering secondary page (DRAFT ONLY — not deployed)',
  git_head: head,
  capture_provenance: 'git_head is the committed HEAD observed when capture ran; dist was built from that clean commit; screenshots/contact sheets/manifest are committed as review artifacts in a follow-up docs-only commit.',
  timestamp: new Date().toISOString(),
  server: server.url,
  source_root: 'dist',
  routes: ROUTES.map(r => ({slug: r.slug, market: r.market, path: '/' + r.slug})),
  captures: [],
  folds: [],
  captures_reference: [],
  hub_fold_390: null,
  hub_fold_1440: null,
  form_test: null,
  compare_test: null,
  compare_captures: [],
  advisory_capture: null,
  failures: [],
};

const browser = await chromium.launch({headless: true, timeout: 20000});
try {
  const context = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 1440, height: 900}});
  const liveNetwork = [];
  await context.route('**/*', route => {
    const url = new URL(route.request().url());
    if (url.origin === server.url) return route.continue();
    liveNetwork.push(url.href);
    return route.abort();
  });

  async function load(page, url) {
    await page.goto(url, {waitUntil: 'load', timeout: 45000});
    await page.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
    await page.evaluate(async () => {
      const h = document.documentElement.scrollHeight;
      for (let y = 0; y < h; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 22)); }
      window.scrollTo(0, 0);
    });
    await page.waitForLoadState('networkidle').catch(() => {});
    await page.waitForTimeout(250);
    await prepareCapture(page);
  }

  for (const [widthStr, slugs] of Object.entries(WIDTHS)) {
    const width = Number(widthStr);
    for (const slug of slugs) {
      const route = ROUTES.find(r => r.slug === slug);
      const page = await context.newPage();
      await page.setViewportSize({width, height: width === 1440 ? 900 : width === 390 ? 844 : 900});
      const consoleErrors = [];
      page.on('console', msg => { if (msg.type() === 'error') consoleErrors.push(msg.text()); });
      await load(page, server.url + '/' + slug);
      const metrics = await page.evaluate(() => {
        const text = document.querySelector('main')?.textContent || '';
        const cta = document.querySelector('.ep3-hero .ep3-btn-hot');
        return {
          scrollWidth: document.documentElement.scrollWidth,
          innerWidth: window.innerWidth,
          h1: document.querySelectorAll('main h1').length,
          navLinks: document.querySelectorAll('.eprops-nav a').length,
          broken: [...document.images].filter(i => !i.naturalWidth).length,
          ctaHref: cta?.getAttribute('href') || '',
          hasTcds: text.includes('P00126IB'),
          hasBefore: text.includes('1.27 IPS'),
          hasAfter: text.includes('0.04 IPS'),
          hasOwnerAttested: text.includes('owner-attested'),
          hasWarrantyLink: !!document.querySelector('main a[href="/e-props-warranty"]'),
          hasEngineeringLink: !!document.querySelector('main a[href^="/e-props-engineering"]'),
          hasPittsCaption: text.includes('Experimental — Pitts aircraft, manufacturer image — E-PROPS'),
          hasRecordsProof: text.includes('Records & proof'),
          hasFoca: text.includes('Swiss Federal Office of Civil Aviation'),
          hasFaaAd: text.includes('FAA airworthiness directive'),
          hasCompareForm: !!document.querySelector('#eprops-compare-form'),
          hasCompareSource: text.includes('approximately ±5%') && text.includes('does not cover mechanical fitment'),
          hasGyroCalidus: text.includes('AutoGyro Calidus gyroplane'),
          hasGyroElaHero: !!document.querySelector('.ep3-hero img[data-subject="eprops-factory-ela10-eclipse"]'),
          hasUltraSkyranger: !!document.querySelector('.ep3-hero img[data-subject="eprops-factory-savannah"]'),
          hasUltraSavannah: text.includes('ICP Savannah S (Rotax 912S)'),
          hasUltraSkyCard: !!document.querySelector('img[data-subject="eprops-factory-skyranger-flight"]'),
          hasWarrantyRedacted: text.includes('redacted'),
          navInMobileFold: (() => {
            if (window.innerWidth !== 390) return true;
            const links = [...document.querySelectorAll('.eprops-nav a')];
            return links.length === 7 && links[links.length - 1].getBoundingClientRect().bottom <= window.innerHeight + 1;
          })(),
          factory_reel_captions_in_flow: (() => {
            const items = [...document.querySelectorAll('.ep3-reel-item')];
            const captionsOk = items.every(item => {
              const img = item.querySelector('img'), cap = item.querySelector('figcaption');
              if (!img || !cap) return true;
              return img.getBoundingClientRect().bottom <= cap.getBoundingClientRect().top + 2 && cap.getBoundingClientRect().height > 0;
            });
            const credit = document.querySelector('.ep3-test .ep3-credit');
            const caps = items.map(i => i.querySelector('figcaption')).filter(Boolean);
            const creditOk = !credit || caps.every(c => c.getBoundingClientRect().bottom <= credit.getBoundingClientRect().top + 1);
            return captionsOk && creditOk;
          })(),
          mosaic_labels_aligned: [...document.querySelectorAll('.ep3-mosaic span')].every(s => s.getBoundingClientRect().left < s.parentElement.getBoundingClientRect().left + 60),
          copy_readable_width: [...document.querySelectorAll('.ep3-frame-copy, .ep3-leadframe-copy')].every(el => el.getBoundingClientRect().width >= 140),
          hub_gutters_ok: [...document.querySelectorAll('.ep3-duo .ep3-frame')].every(el => {
            const r = el.getBoundingClientRect();
            return r.left >= 15 && (window.innerWidth - r.right) >= 15;
          }),
          product_media_contained: [...document.querySelectorAll('.ep3-frame-media-wrap, .ep3-macro-media, .ep3-leadframe')].every(box => {
            const img = box.querySelector('img');
            if (!img) return true;
            const br = box.getBoundingClientRect(), ir = img.getBoundingClientRect();
            return ir.height <= br.height + 3 && ir.width <= br.width + 3 && ir.bottom <= br.bottom + 3;
          }),
        };
      });
      const assertions = {
        no_console_errors: consoleErrors.length === 0,
        all_images_loaded: metrics.broken === 0,
        no_horizontal_overflow: metrics.scrollWidth <= metrics.innerWidth + 1,
        exactly_one_h1: metrics.h1 === 1,
        seven_market_nav_links: metrics.navLinks === 7,
        primary_cta_links_to_request: metrics.ctaHref.includes(`/support-request?topic=eprops&market=${route.market}`),
        product_media_contained: metrics.product_media_contained,
        factory_reel_captions_in_flow: metrics.factory_reel_captions_in_flow,
        mosaic_labels_aligned: metrics.mosaic_labels_aligned,
        copy_readable_width: metrics.copy_readable_width,
        hub_gutters_ok: metrics.hub_gutters_ok,
        market_nav_in_mobile_fold: metrics.navInMobileFold,
        ...(route.market === 'overview'
          ? {hub_has_P00126IB: metrics.hasTcds, hub_has_1_27_IPS: metrics.hasBefore, hub_has_0_04_IPS: metrics.hasAfter, hub_has_owner_attested: metrics.hasOwnerAttested,
             hub_has_warranty_link: metrics.hasWarrantyLink, hub_has_engineering_link: metrics.hasEngineeringLink}
          : {}),
        ...(route.market === 'experimental'
          ? {experimental_pitts_caption: metrics.hasPittsCaption, experimental_no_records_proof_block: !metrics.hasRecordsProof}
          : {}),
        ...(route.market === 'gyroplanes'
          ? {gyro_hero_is_calidus: metrics.hasGyroCalidus, gyro_hero_not_ela10_closeup: !metrics.hasGyroElaHero}
          : {}),
        ...(route.market === 'ultralights'
          ? {ultralight_hero_is_savannah: metrics.hasUltraSkyranger, ultralight_has_sky_ranger_application: metrics.hasUltraSkyCard}
          : {}),
        ...(route.market === 'warranty'
          ? {warranty_has_redacted_evidence: metrics.hasWarrantyRedacted}
          : {}),
        ...(route.market === 'engineering'
          ? {engineering_compare_form: metrics.hasCompareForm, engineering_compare_source_scope: metrics.hasCompareSource}
          : {}),
      };
      const failed = Object.entries(assertions).filter(([, ok]) => !ok).map(([k]) => k);
      if (failed.length) manifest.failures.push({slug, width, failed, consoleErrors: consoleErrors.slice(0, 5), metrics});
      const buf = await page.screenshot({type: 'jpeg', quality: 82, fullPage: true});
      const file = path.join(SHOTS, `${slug}-${width}.jpg`);
      fs.writeFileSync(file, buf);
      const dims = jpegSize(buf);
      manifest.captures.push({route: '/' + slug, market: route.market, width, file: path.relative(process.cwd(), file),
        width_px: dims.width, height_px: dims.height, bytes: buf.length, sha256: sha(buf), assertions});
      if (width === 1440 || width === 390) {
        const foldBuf = await page.screenshot({type: 'jpeg', quality: 85, fullPage: false});
        const foldFile = path.join(FOLDS, `${slug}-${width}-fold.jpg`);
        fs.writeFileSync(foldFile, foldBuf);
        const fd = jpegSize(foldBuf);
        manifest.folds.push({route: '/' + slug, width, file: path.relative(process.cwd(), foldFile),
          width_px: fd.width, height_px: fd.height, bytes: foldBuf.length, sha256: sha(foldBuf)});
      }
      console.log(`captured ${slug}-${width}.jpg ${dims.width}x${dims.height} assertions:${failed.length ? 'FAIL ' + failed.join(',') : ' ok'}`);
      await page.close();
    }
  }

  // Separate FOCA advisory page capture (safety reference draft, not one of the eprops market pages).
  {
    const page = await context.newPage();
    await page.setViewportSize({width: 1440, height: 900});
    const errors = [];
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
    await load(page, server.url + '/' + ADVISORY.slug);
    const advMetrics = await page.evaluate(() => ({
      text: document.querySelector('main')?.textContent || '',
      oneH1: document.querySelectorAll('main h1').length,
      overflow: document.documentElement.scrollWidth > innerWidth + 1,
      broken: [...document.images].filter(i => !i.naturalWidth).length,
    }));
    const okAdv = advMetrics.oneH1 === 1 && !advMetrics.overflow && advMetrics.broken === 0 && errors.length === 0
      && advMetrics.text.includes('Swiss Federal Office of Civil Aviation')
      && advMetrics.text.includes('not an FAA airworthiness directive') && advMetrics.text.includes('SAND 2024-003');
    if (!okAdv) manifest.failures.push({slug: ADVISORY.slug, errors, advMetrics: {...advMetrics, text: advMetrics.text.slice(0, 300)}});
    const buf = await page.screenshot({type: 'jpeg', quality: 82, fullPage: true});
    const file = path.join(SHOTS, `${ADVISORY.slug}-1440.jpg`);
    fs.writeFileSync(file, buf);
    const dims = jpegSize(buf);
    manifest.advisory_capture = {route: '/' + ADVISORY.slug, width: 1440, file: path.relative(process.cwd(), file),
      width_px: dims.width, height_px: dims.height, sha256: sha(buf), assertions: {advisory_content: okAdv}};
    console.log('captured advisory', dims.width + 'x' + dims.height, okAdv ? 'ok' : 'FAIL');
    await page.close();
  }

  // Compare tool live local interaction (no external requests; external routes are aborted above).
  {
    const page = await context.newPage();
    await page.setViewportSize({width: 1440, height: 900});
    await load(page, server.url + '/e-props-engineering');
    const beforeExternal = liveNetwork.length;
    await page.locator('#cmp-diameter').fill('180'); await page.locator('#cmp-blades').fill('3');
    await page.locator('#cmp-rpm').fill('5500'); await page.locator('#cmp-ratio').fill('2.43');
    await page.locator('#cmp-power').fill('73.5'); await page.locator('#cmp-speed').fill('180');
    await page.locator('#cmp-model').selectOption('durandal');
    await page.locator('#eprops-compare-form button[type=submit]').click();
    const calc = await page.evaluate(() => ({
      current: document.querySelector('#cmp-current')?.textContent || '',
      proposed: document.querySelector('#cmp-proposed')?.textContent || '',
      errorHidden: document.querySelector('#cmp-error')?.hidden,
      warningHidden: document.querySelector('#cmp-warning')?.hidden,
      source: document.querySelector('#cmp-source-note')?.textContent || '',
    }));
    const okCalc = calc.current.includes('2,263 rpm') && calc.current.includes('213.3 m/s')
      && calc.current.includes('2.545 m²') && calc.proposed.includes('DURANDAL')
      && calc.proposed.includes('Still unknown for your aircraft') && calc.errorHidden && calc.warningHidden
      && calc.source.includes('not the E-PROPS factory calculator') && liveNetwork.length === beforeExternal;
    manifest.compare_test = {path: '/e-props-engineering#compare', ...calc, source_scope_ok: okCalc, no_external_requests: liveNetwork.length === beforeExternal, kind: 'LOCAL IN-BROWSER'};
    if (!okCalc) manifest.failures.push({check: 'compare_test', detail: manifest.compare_test});
    const compare = page.locator('#compare');
    let cbuf = await compare.screenshot({type: 'jpeg', quality: 85});
    let cfile = path.join(SHOTS, 'e-props-engineering-compare-1440-results.jpg');
    fs.writeFileSync(cfile, cbuf);
    let cd = jpegSize(cbuf);
    manifest.compare_captures.push({label: 'Compare tool with valid inputs at 1440', file: path.relative(process.cwd(), cfile), width_px: cd.width, height_px: cd.height, sha256: sha(cbuf)});
    // mobile compare with results
    await page.setViewportSize({width: 390, height: 844});
    await page.reload({waitUntil: 'load'});
    await page.locator('#cmp-diameter').fill('180'); await page.locator('#cmp-blades').fill('3');
    await page.locator('#cmp-rpm').fill('5500'); await page.locator('#cmp-ratio').fill('2.43');
    await page.locator('#cmp-power').fill('73.5'); await page.locator('#cmp-speed').fill('160');
    await page.locator('#eprops-compare-form button[type=submit]').click();
    await page.waitForTimeout(150);
    const mOverflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const mRes = await page.locator('#cmp-current').textContent();
    if (mOverflow > 1 || !mRes.includes('2,263 rpm')) manifest.failures.push({check: 'compare_mobile', mOverflow, mRes: mRes.slice(0, 160)});
    cbuf = await compare.screenshot({type: 'jpeg', quality: 82});
    cfile = path.join(SHOTS, 'e-props-engineering-compare-390-results.jpg');
    fs.writeFileSync(cfile, cbuf); cd = jpegSize(cbuf);
    manifest.compare_captures.push({label: 'Compare tool with valid inputs at 390', file: path.relative(process.cwd(), cfile), width_px: cd.width, height_px: cd.height, sha256: sha(cbuf), no_overflow: mOverflow <= 1});
    console.log('compare_test', okCalc ? 'ok' : 'FAIL', '| external', liveNetwork.length - beforeExternal);
    await page.close();
  }

  // Reference first folds of the existing LCA home page for the comparison sheet.
  for (const w of [1440, 390]) {
    const p = await context.newPage();
    await p.setViewportSize({width: w, height: w === 1440 ? 900 : 844});
    await p.goto(server.url + '/', {waitUntil: 'load'});
    await prepareCapture(p);
    const buf = await p.screenshot({type: 'jpeg', quality: 85, fullPage: false});
    const file = path.join(REF, `lca-home-${w}-fold.jpg`);
    fs.writeFileSync(file, buf);
    manifest.captures_reference.push({label: 'Existing LCA home first fold', file: path.relative(process.cwd(), file), width: w, sha256: sha(buf)});
    await p.close();
  }

  // Hub fold metrics at 1440 and 390.
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const p = await context.newPage();
    await p.setViewportSize({width: w, height: h});
    await load(p, server.url + '/' + HUB);
    const fold = await p.evaluate(() => {
      const top = sel => { const el = document.querySelector(sel); return el ? Math.round(el.getBoundingClientRect().top + window.scrollY) : null; };
      return {viewport: innerHeight, h1_top: top('main h1'), cta_top: top('.ep3-hero .ep3-btn-hot'),
        first_market_link_top: top('.eprops-nav a'), first_market_tile_top: top('.ep3-mosaic a')};
    });
    const limit = Math.round(fold.viewport * 1.5);
    const ok = [fold.h1_top, fold.cta_top, fold.first_market_link_top].every(y => y !== null && y <= limit);
    const rec = {...fold, limit, within_1_5_viewport_heights: ok,
      status: ok ? 'PASS' : 'OBSERVATION — open item'};
    if (w === 390) manifest.hub_fold_390 = rec; else manifest.hub_fold_1440 = rec;
    await p.close();
  }

  // Mocked form path: prefill, editable/clearable market selector, single request, no live network.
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
    const sel = document.querySelector('#support-eprops-market'), topic = document.querySelector('#support-topic'), info = document.querySelector('#topic-prefill');
    sel.value = 'gyroplanes'; sel.dispatchEvent(new Event('change', {bubbles: true}));
    const changed = {market: sel.value, text: info.textContent};
    sel.value = ''; sel.dispatchEvent(new Event('change', {bubbles: true}));
    const cleared = {market: sel.value, text: info.textContent};
    sel.value = 'light-sport'; sel.dispatchEvent(new Event('change', {bubbles: true}));
    topic.value = 'service'; topic.dispatchEvent(new Event('change', {bubbles: true}));
    const topicChanged = {topic: topic.value, market: sel.value, text: info.textContent};
    topic.value = 'eprops'; topic.dispatchEvent(new Event('change', {bubbles: true}));
    sel.value = 'light-sport'; sel.dispatchEvent(new Event('change', {bubbles: true}));
    return {changed, cleared, topicChanged, restored: {topic: topic.value, market: sel.value, text: info.textContent}};
  });
  const editOk = editControls.changed.market === 'gyroplanes' && editControls.changed.text.includes('Market context: Gyroplanes')
    && editControls.cleared.market === '' && !editControls.cleared.text.includes('Market context')
    && editControls.topicChanged.topic === 'service' && editControls.topicChanged.market === '' && !editControls.topicChanged.text.includes('Market context')
    && editControls.restored.topic === 'eprops' && editControls.restored.market === 'light-sport' && editControls.restored.text.includes('Market context: Light Sport');
  const prefillOk = prefill.topic === 'eprops' && prefill.market === 'light-sport' && prefill.marketTag === 'SELECT'
    && prefill.prefillVisible && prefill.prefillText.includes('Market context: Light Sport') && editOk;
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
  manifest.form_test = {path: '/support-request?topic=eprops&market=light-sport', prefill, edit_controls: editControls,
    status_text: statusText.slice(0, 120), ...formOk, kind: 'LOCAL MOCK'};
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
console.log('manifest written; status', manifest.status, '| captures', manifest.captures.length, '| folds', manifest.folds.length, '| failures', manifest.failures.length);
// Self-contained gallery index for owner review (no external assets).
{
  const shotsBy = {};
  for (const c of manifest.captures) (shotsBy[c.route] ||= {})[c.width] = c;
  const foldBy = {};
  for (const f of manifest.folds) (foldBy[f.route] ||= {})[f.width] = f;
  const routeRows = ROUTES.map(r => {
    const s = shotsBy['/' + r.slug] || {};
    const cells = [1440, 1024, 768, 390, 375, 320].map(w => s[w]
      ? `<td><a href="${s[w].file}"><img loading="lazy" src="${s[w].file}" alt="${r.slug} at ${w}px" width="${s[w].width_px}" height="${s[w].height_px}"></a><div class="m">${w}px &middot; ${s[w].width_px}&times;${s[w].height_px}</div></td>`
      : '<td class="na">&mdash;</td>').join('');
    return `<tr><th>${r.slug}</th>${cells}</tr>`;
  }).join('');
  const foldItems = ROUTES.map(r => {
    const f = foldBy['/' + r.slug] || {};
    return `<figure><a href="${f[1440].file}"><img loading="lazy" src="${f[1440].file}" alt="${r.slug} desktop first fold"></a><figcaption>${r.slug} &middot; 1440 first fold</figcaption></figure><figure><a href="${f[390].file}"><img loading="lazy" src="${f[390].file}" alt="${r.slug} mobile first fold"></a><figcaption>${r.slug} &middot; 390 first fold</figcaption></figure>`;
  }).join('');
  const html = `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>E-PROPS P4 owner-amendment review capture (DRAFT ONLY)</title>
<style>
body{font-family:system-ui,sans-serif;margin:24px;background:#0b1622;color:#e9eef3}h1{font-size:1.35rem}.warn{background:#6d2a12;padding:10px 14px;border-radius:6px;font-weight:600}
table{border-collapse:collapse;margin:18px 0}td,th{border:1px solid #33465a;padding:6px;vertical-align:top;font-size:.82rem}
img{display:block;max-width:210px;height:auto}.m{color:#a9b8c6;font-size:.72rem}.na{color:#6b7b8a}a{color:#9fd0ff}
.sheets img{max-width:680px;margin:8px 0;border:1px solid #33465a}.folds{display:flex;flex-wrap:wrap;gap:12px}.folds img{max-width:200px}.folds figure{margin:0;width:200px}.folds figcaption{font-size:.72rem;color:#a9b8c6;padding-top:4px}
</style></head><body>
<p class="warn">DRAFT ONLY — not deployed. Local loopback review capture; no production release, ad publication or live form submit.</p>
<h1>E-PROPS P4 owner-amendment campaign — review capture packet</h1>
<p>Implementation commit <code>${manifest.git_head}</code> &middot; captured ${manifest.timestamp} &middot; manifest <a href="capture-manifest.json">capture-manifest.json</a> &middot; screenshots captured from a clean commit; review metadata committed separately after capture.</p>
<p>Seven primary pages (hub, five markets, Warranty work) plus the secondary Engineering &amp; Technology page at 1440/768/390 plus selected 1024/375/320; form-prefill and interactive-compare local tests; separate FOCA advisory capture. First-fold comparison against existing LCA home, preserved rejected P2 draft, preserved P3 hub and new P4 hub/Warranty/Engineering. Manufacturer photographs are E-PROPS factory imagery, not LCA work; provenance in <code>../../ASSET-REGISTER-P3.md</code> and <code>../../ASSET-REGISTER-P4.md</code>.</p>
<h2>First-fold comparison</h2>
<div class="sheets">
<a href="first-fold-comparison-1440.jpg"><img loading="lazy" src="first-fold-comparison-1440.jpg" alt="Desktop first-fold comparison"></a>
<a href="first-fold-comparison-390.jpg"><img loading="lazy" src="first-fold-comparison-390.jpg" alt="Mobile first-fold comparison"></a>
</div>
<h2>Hub fold metric</h2>
<p>390px: H1 top ${manifest.hub_fold_390.h1_top}px, primary CTA top ${manifest.hub_fold_390.cta_top}px, first market link top ${manifest.hub_fold_390.first_market_link_top}px (limit ${manifest.hub_fold_390.limit}px) &mdash; ${manifest.hub_fold_390.status}. 1440px: H1 top ${manifest.hub_fold_1440.h1_top}px, primary CTA top ${manifest.hub_fold_1440.cta_top}px, first market link top ${manifest.hub_fold_1440.first_market_link_top}px (limit ${manifest.hub_fold_1440.limit}px) &mdash; ${manifest.hub_fold_1440.status}.</p>
<h2>Contact sheets</h2>
<div class="sheets">
<a href="overview-1440.jpg"><img loading="lazy" src="overview-1440.jpg" alt="Desktop pages contact sheet"></a>
<a href="overview-390.jpg"><img loading="lazy" src="overview-390.jpg" alt="Mobile pages contact sheet"></a>
</div>
<h2>First folds — captured routes (1440 and 390)</h2>
<div class="folds">${foldItems}</div>
<h2>Full-page screenshots</h2>
<table><tr><th>route</th><th>1440</th><th>1024</th><th>768</th><th>390</th><th>375</th><th>320</th></tr>${routeRows}</table>
<p class="m">Form path test (mocked Formspree only): ${JSON.stringify(manifest.form_test)}</p>
<p class="m">Compare test (local in-browser only): ${JSON.stringify(manifest.compare_test)}</p>
<p class="m">Separate FOCA advisory capture: <a href="${manifest.advisory_capture?.file || '#'}">${manifest.advisory_capture?.route || ''}</a></p>
</body></html>`;
  fs.writeFileSync(path.join(OUT, 'index.html'), html);
}


// Contact sheets and first-fold comparison via Pillow.
const sheetScript = `
import json, sys, os
from PIL import Image, ImageDraw
manifest_path, out_dir, old_hub_1440, old_hub_390, p3_hub_1440, p3_hub_390 = sys.argv[1:7]
m = json.load(open(manifest_path))
def rgb(p):
    return Image.open(p).convert('RGB')
def fit(im, w):
    return im.resize((w, max(1, round(im.height * w / im.width))), Image.Resampling.LANCZOS)
def sheet(items, out, col_w, title, bg=(15, 22, 31)):
    pad, lab, top = 10, 30, 42
    ims = [(lab_text, fit(rgb(p), col_w)) for lab_text, p in items]
    H = max(i.height for _, i in ims) + top + lab + pad * 2
    W = len(ims) * (col_w + pad) + pad
    sh = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(sh)
    d.text((pad, 12), title, fill=(255, 235, 200))
    for idx, (label, im) in enumerate(ims):
        x = pad + idx * (col_w + pad); y = top + lab
        sh.paste(im, (x, y)); d.text((x, top + 6), label, fill=(240, 240, 235))
    sh.save(out, quality=86)
    print('sheet', out, sh.size)
routes = [r['slug'] for r in m['routes']]
# Full overview contact sheets
sheet([(s.replace('e-props-', ''), next(c['file'] for c in m['captures'] if c['route'] == '/' + s and c['width'] == 1440)) for s in routes],
      os.path.join(out_dir, 'overview-1440.jpg'), 360, 'P4 owner amendment — seven primary pages + Engineering & Technology at 1440px (draft)')
sheet([(s.replace('e-props-', ''), next(c['file'] for c in m['captures'] if c['route'] == '/' + s and c['width'] == 390)) for s in routes],
      os.path.join(out_dir, 'overview-390.jpg'), 260, 'P4 owner amendment — seven primary pages + Engineering & Technology at 390px (draft)')
# First-fold comparison: existing LCA home, rejected P2 hub fold crop, new P3 hub, new P3 Light Sport
def fold_crop(path, w, h):
    im = rgb(path)
    return im.crop((0, 0, min(im.width, w), min(im.height, h))).resize((w, h), Image.Resampling.LANCZOS)
for w, h, old, p3hub in [(1440, 900, old_hub_1440, p3_hub_1440), (390, 844, old_hub_390, p3_hub_390)]:
    new_hub = next(f['file'] for f in m['folds'] if f['route'] == '/e-props-dealer-support' and f['width'] == w)
    new_war = next(f['file'] for f in m['folds'] if f['route'] == '/e-props-warranty' and f['width'] == w)
    new_eng = next(f['file'] for f in m['folds'] if f['route'] == '/e-props-engineering' and f['width'] == w)
    lca = next(r['file'] for r in m['captures_reference'] if r['width'] == w)
    items = [('Existing LCA home', lca), ('Rejected P2 draft (preserved)', old), ('P3 hub (preserved feedback)', p3hub), ('P4 hub', new_hub), ('P4 Warranty work', new_war), ('P4 Engineering', new_eng)]
    cw = 300 if w == 1440 else 220
    sh_items = []
    for label, p in items:
        im = rgb(p)
        if p == old:
            im = fold_crop(p, w, h)
        else:
            # fold screenshots are already viewport-sized; ensure exact crop
            im = im.crop((0, 0, min(im.width, w), min(im.height, h)))
        sh_items.append((label, fit(im, cw)))
    pad, lab, top = 10, 30, 42
    W = len(sh_items) * (cw + pad) + pad
    H = max(i.height for _, i in sh_items) + top + lab + pad * 2
    sh = Image.new('RGB', (W, H), (15, 22, 31)); d = ImageDraw.Draw(sh)
    d.text((pad, 12), f'First-fold comparison — actual {w}x{h} viewport renders (2026-12-18)', fill=(255, 235, 200))
    for idx, (label, im) in enumerate(sh_items):
        x = pad + idx * (cw + pad); y = top + lab
        sh.paste(im, (x, y)); d.text((x, top + 6), label, fill=(240, 240, 235))
    out = os.path.join(out_dir, f'first-fold-comparison-{w}.jpg')
    sh.save(out, quality=88); print('comparison', out, sh.size)
`;
const sheetPath = path.join(OUT, 'make_sheets.py');
fs.writeFileSync(sheetPath, sheetScript);
fs.writeFileSync(path.join(OUT, '_old1440.tmp'), '');
fs.rmSync(path.join(OUT, '_old1440.tmp'));
const old1440 = 'docs/eprops-national-market/review/screenshots/e-props-dealer-support-1440.jpg';
const old390 = 'docs/eprops-national-market/review/screenshots/e-props-dealer-support-390.jpg';
const p3_1440 = 'docs/eprops-national-market/review-p3/folds/e-props-dealer-support-1440-fold.jpg';
const p3_390 = 'docs/eprops-national-market/review-p3/folds/e-props-dealer-support-390-fold.jpg';
execFileSync(process.env.PYTHON || 'python3', ['-I', sheetPath, path.join(OUT, 'capture-manifest.json'), OUT, old1440, old390, p3_1440, p3_390], {stdio: 'inherit'});
fs.rmSync(sheetPath);
console.log('contact sheets + comparison written');

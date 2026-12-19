// P5 focused owner-targeted capture + click/archive/hero checks (no live network).
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {execFileSync} from 'node:child_process';
import {startServer} from './test-server.mjs';

const OUT = '/home/joe/.local/state/lca-epr-01/p5/renders';
fs.mkdirSync(OUT, {recursive: true});
const OFFLINE = '/home/joe/.local/state/lca-epr-01/p5/offline-draft';
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
const checks = [];
const ok = (name, cond, detail = '') => { checks.push({name, pass: !!cond, detail: String(detail)}); if (!cond) throw new Error(name + ': ' + detail); };
const server = await startServer('dist', 8792);
const head = execFileSync('git', ['rev-parse', 'HEAD'], {encoding: 'utf8'}).trim();
const browser = await chromium.launch({headless: true, timeout: 20000});
const manifest = {git_head: head, timestamp: new Date().toISOString(), screenshots: [], checks, offline: {}};
try {
  const ctx = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 1440, height: 900}});
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const shot = async (name, full = false) => {
    const file = path.join(OUT, name + '.png');
    await page.screenshot({path: file, fullPage: full});
    manifest.screenshots.push({name, file, sha256: sha(fs.readFileSync(file))});
  };
  const load = async url => {
    await page.goto(url, {waitUntil: 'load', timeout: 45000});
    await page.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
    await page.waitForLoadState('networkidle').catch(() => {});
    await page.waitForTimeout(150);
  };

  // Hub desktop + mobile: exact headline, flow order, engineering topic links and click path.
  await load(server.url + '/e-props-dealer-support');
  ok('hub exact headline', (await page.locator('main h1').innerText()).replace(/\s+/g, ' ').trim() === 'Light is right. Carbon-titanium is the why.');
  ok('hub factory directly after prop-feel', await page.evaluate(() => {
    const macro = document.querySelector('.ep3-macro'), test = document.querySelector('.ep3-test'), range = document.querySelector('#range');
    return !!(macro && test && range && (macro.compareDocumentPosition(test) & Node.DOCUMENT_POSITION_FOLLOWING) && (test.compareDocumentPosition(range) & Node.DOCUMENT_POSITION_FOLLOWING));
  }));
  const topics = await page.locator('.ep3-topic-card').evaluateAll(els => els.map(e => ({text: e.innerText.split('\n')[0].trim(), href: e.getAttribute('href')})));
  ok('hub five engineering/compare links', topics.length === 5 && topics.some(t => t.href === '/e-props-engineering#design') && topics.some(t => t.href === '/e-props-engineering#testing') && topics.some(t => t.href === '/e-props-engineering#inertia') && topics.some(t => t.href === '/e-props-engineering#materials') && topics.some(t => t.href === '/e-props-engineering#compare'), JSON.stringify(topics));
  await shot('hub-1440-fold');
  await page.locator('.ep3-eng-topics').scrollIntoViewIfNeeded();
  await shot('hub-factory-engineering-nav-1440');
  // Click from hub to engineering compare.
  await page.locator('.ep3-topic-compare').click();
  await page.waitForLoadState('load');
  ok('hub compare click lands on engineering #compare', page.url().endsWith('/e-props-engineering#compare') && await page.locator('#eprops-compare-form').count() === 1, page.url());
  for (const id of ['design', 'testing', 'method', 'inertia', 'materials', 'compare']) ok('engineering anchor #' + id, await page.locator('#' + id).count() === 1);
  await page.locator('#eprops-compare-form').scrollIntoViewIfNeeded();
  await shot('engineering-compare-1440');

  // Owner notices desktop: visible dates/partial flags and FOCA cross-links.
  await load(server.url + '/owner-notices');
  const archiveText = await page.locator('#in-effect').locator('..').innerText();
  ok('archive shows 18 Dec check partial', /18 December 2026 check · partial/.test(archiveText));
  ok('archive retains prior review date', /21 November 2026 review dates are retained/.test(archiveText));
  ok('archive has FOCA advisory cross-links', await page.locator('#external-advisories a[href="/foca-rotax-carburetor-power-loss-advisory"]').count() >= 1);
  await page.locator('h2:has-text("Reference archive")').scrollIntoViewIfNeeded();
  await shot('owner-notices-archive-1440');
  await load(server.url + '/rotax-gearbox-propeller-vibration');
  ok('rotax hero is FIG05 pocket wear', await page.locator('.hero-figure img').getAttribute('data-subject') === 'gearbox-pocket-wear-3-800');
  ok('rotax has no SkyRanger hero', !(await page.locator('.hero-figure').innerText()).includes('SkyRanger'));
  const rtext = await page.locator('main').innerText();
  for (const f of ['FIG. 03', 'FIG. 04', 'FIG. 05', 'FIG. 06']) ok('rotax label ' + f, rtext.includes(f));
  await shot('rotax-hero-1440-fold');
  await page.locator('h2:has-text("Documented gearbox inspection sequence")').scrollIntoViewIfNeeded();
  await shot('rotax-documented-sequence-1440');
  await load(server.url + '/e-props-specialized');
  ok('specialized has ICON A5 hero', await page.locator('.ep3-hero img').getAttribute('data-subject') === 'eprops-factory-icon-a5');
  const spImgs = await page.locator('img').evaluateAll(els => els.map(e => e.getAttribute('data-subject')));
  ok('specialized has Taurus and no generic plane', spImgs.includes('eprops-factory-taurus') && !spImgs.includes('eprops-factory-j24c') && !spImgs.includes('eprops-factory-savannah'), JSON.stringify(spImgs));
  await shot('specialized-1440-fold');
  await load(server.url + '/e-props-ultralights');
  ok('ultralights hero DAR SOLO', await page.locator('.ep3-hero img').getAttribute('data-subject') === 'eprops-factory-dar-solo');
  ok('ultralights separates ULM from Part 103', (await page.locator('main').innerText()).includes('US Part 103 is a separate US regulatory category'));
  await shot('ultralights-1440-fold');
  await load(server.url + '/e-props-warranty');
  const wt = await page.locator('#service-benefit').textContent();
  ok('warranty benefit + separate DynaVibe', wt.includes('individual damaged blade') && wt.includes('Separate DynaVibe measurement benefit'), wt.slice(0, 200));
  await page.locator('#service-benefit').scrollIntoViewIfNeeded();
  await shot('warranty-benefit-1440');

  // Mobile 390 folds for hub, rotax, specialized, ultralights.
  const mctx = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 390, height: 844}});
  const mp = await mctx.newPage();
  for (const [slug, name] of [['e-props-dealer-support', 'hub-390-fold'], ['rotax-gearbox-propeller-vibration', 'rotax-hero-390-fold'], ['e-props-specialized', 'specialized-390-fold'], ['e-props-ultralights', 'ultralights-390-fold'], ['owner-notices', 'owner-notices-archive-390']]) {
    await mp.goto(server.url + '/' + slug, {waitUntil: 'load', timeout: 45000});
    await mp.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
    await mp.waitForLoadState('networkidle').catch(() => {});
    await mp.waitForTimeout(150);
    const file = path.join(OUT, name + '.png');
    await mp.screenshot({path: file, fullPage: false});
    manifest.screenshots.push({name, file, sha256: sha(fs.readFileSync(file))});
    if (slug === 'e-props-dealer-support') {
      const ov = await mp.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      ok('hub mobile no horizontal overflow', ov <= 1, ov);
    }
  }
  await mctx.close();

  // Offline file:// direct click path + actual visible archive date + hero checks.
  const octx = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 1440, height: 900}});
  const op = await octx.newPage();
  const net = [];
  octx.on('request', r => { if (/^https?:/i.test(r.url())) net.push(r.url()); });
  await op.goto(pathToFileURL(path.join(OFFLINE, 'e-props-dealer-support.html')).href, {waitUntil: 'load'});
  const offHrefs = await op.locator('.ep3-topic-card').evaluateAll(els => els.map(e => e.getAttribute('href')));
  ok('offline hub topic links local files', offHrefs.length === 5 && offHrefs.every(h => h.startsWith('e-props-engineering.html#')), JSON.stringify(offHrefs));
  await op.locator('.ep3-topic-compare').click();
  await op.waitForLoadState('load');
  ok('offline compare click loads engineering form', op.url().endsWith('e-props-engineering.html#compare') && await op.locator('#eprops-compare-form').count() === 1, op.url());
  await op.locator('#cmp-diameter').fill('180'); await op.locator('#cmp-blades').fill('3');
  await op.locator('#cmp-rpm').fill('5500'); await op.locator('#cmp-ratio').fill('2.43');
  await op.locator('#cmp-power').fill('73.5'); await op.locator('#cmp-speed').fill('180');
  await op.locator('#eprops-compare-form button[type=submit]').click();
  ok('offline compare runs', (await op.locator('#cmp-current').innerText()).includes('2,263 rpm'));
  await op.goto(pathToFileURL(path.join(OFFLINE, 'owner-notices.html')).href, {waitUntil: 'load'});
  const offArchive = await op.locator('body').innerText();
  ok('offline owner-notices shows 18 Dec partial + prior review', /18 December 2026 check · partial/.test(offArchive) && /21 November 2026/.test(offArchive));
  ok('offline owner-notices FOCA link local', await op.locator('a[href="foca-rotax-carburetor-power-loss-advisory.html"]').count() >= 1);
  await op.goto(pathToFileURL(path.join(OFFLINE, 'rotax-gearbox-propeller-vibration.html')).href, {waitUntil: 'load'});
  ok('offline rotax hero FIG05 wear', await op.locator('.hero-figure img').getAttribute('data-subject') === 'gearbox-pocket-wear-3-800');
  ok('offline no active external links', await op.evaluate(() => [...document.querySelectorAll('a[href]')].every(a => !/^(https?:|mailto:|tel:|sms:)/i.test(a.getAttribute('href') || ''))));
  ok('offline no http/https requests', net.length === 0, net.slice(0, 3).join(' | '));
  await octx.close();
  ok('no console errors', errors.length === 0, errors.slice(0, 3).join(' | '));
  manifest.offline = {root: OFFLINE, topic_hrefs: offHrefs, network_requests: net};
} finally {
  await browser.close();
  try { server.stop(); } catch {}
}
fs.writeFileSync(path.join(OUT, 'p5-focus-manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(JSON.stringify({status: 'PASS', git_head: head, checks: checks.length, screenshots: manifest.screenshots.length, out: OUT}, null, 2));

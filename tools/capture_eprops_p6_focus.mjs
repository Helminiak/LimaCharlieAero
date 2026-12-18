// P6 focused owner-targeted capture + route/anchor/archive/imagery checks (no live network).
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {execFileSync} from 'node:child_process';
import {startServer} from './test-server.mjs';

const OUT = '/home/joe/.local/state/lca-epr-01/p6/renders';
fs.mkdirSync(OUT, {recursive: true});
const OFFLINE = '/home/joe/.local/state/lca-epr-01/p6/offline-draft';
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

  // Hub: no prop-feel section, hero → factory → markets → range, five engineering links.
  await load(server.url + '/e-props-dealer-support');
  ok('hub exact headline', (await page.locator('main h1').innerText()).replace(/\s+/g, ' ').trim() === 'Light is right. Carbon-titanium is the why.');
  ok('hub prop-feel section removed', await page.locator('.ep3-macro').count() === 0);
  ok('hub flow factory → markets → range', await page.evaluate(() => {
    const test = document.querySelector('.ep3-test'), markets = document.querySelector('#markets'), range = document.querySelector('#range');
    return !!(test && markets && range && (test.compareDocumentPosition(markets) & Node.DOCUMENT_POSITION_FOLLOWING) && (markets.compareDocumentPosition(range) & Node.DOCUMENT_POSITION_FOLLOWING));
  }));
  ok('hub no macro blade image', !(await page.locator('main img').evaluateAll(els => els.map(e => e.getAttribute('data-subject')))).includes('eprops-factory-glorieuse-blades'));
  const topics = await page.locator('.ep3-topic-card').evaluateAll(els => els.map(e => ({text: e.innerText.split('\n')[0].trim(), href: e.getAttribute('href')})));
  ok('hub five engineering/compare links', topics.length === 5 && ['design','testing','inertia','materials','compare'].every(a => topics.some(t => t.href === '/e-props-engineering#' + a)), JSON.stringify(topics));
  await shot('hub-1440-fold');
  await page.locator('.ep3-test').scrollIntoViewIfNeeded();
  await shot('hub-factory-1440');
  await page.locator('#markets').scrollIntoViewIfNeeded();
  await shot('hub-markets-1440');
  await page.locator('#range').scrollIntoViewIfNeeded();
  await shot('hub-range-1440');

  // Ultralights: trike hero, DAR SOLO secondary EU context, Part 103 facts/links, REV vs REV X.
  await load(server.url + '/e-props-ultralights');
  ok('ultralights hero is Air Creation GTE trike', await page.locator('.ep3-hero img').getAttribute('data-subject') === 'eprops-factory-air-creation-gte');
  const uimgs = await page.locator('img').evaluateAll(els => els.map(e => e.getAttribute('data-subject')));
  ok('ultralights DAR SOLO secondary present', uimgs.includes('eprops-factory-dar-solo'), JSON.stringify(uimgs));
  ok('ultralights hero image loaded', await page.locator('.ep3-hero img').evaluate(i => i.naturalWidth > 0));
  const ut = await page.locator('main').innerText();
  for (const phrase of ['U.S. ultralights (Part 103 context)', '14 CFR 103.1', '14 CFR 103.7', '254 lb', '5 U.S. gallons', '55 knots', '24 knots', 'REV X', '251 lb', 'Polini Thor 250', 'European ULM', 'not merely the absence of an N-number']) ok('ultralights text: ' + phrase, ut.includes(phrase));
  const ulinks = await page.locator('main a[href]').evaluateAll(els => els.map(e => e.getAttribute('href')));
  for (const href of [
    'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-103/subpart-A/section-103.1',
    'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-103/subpart-A/section-103.7',
    'https://evolutiontrikes.com/rev/', 'https://evolutiontrikes.com/rev-engine/', 'https://evolutiontrikes.com/rev-dimensions-specs/',
    'https://evolutiontrikes.com/rev-x/',
    'https://blogen.e-props.fr/archives/9864/evolution-trikes-rev-x-single-seat-rotax-582-4-blade-e-props/',
    'https://aircraft.e-props.fr/index.php?cPath=1_44&language=en'
  ]) ok('ultralights link ' + href, ulinks.includes(href));
  await shot('ultralights-1440-fold');
  await page.locator('.ep3-why-market').scrollIntoViewIfNeeded();
  await shot('ultralights-why-1440');

  // Owner notices: new MML reference row with visible dates, index result and limits.
  await load(server.url + '/owner-notices');
  const arch = await page.locator('main').innerText();
  for (const phrase of ['Reference archive', 'MML-916 i A/C24 Edition 0 Rev 3', 'Manual revision (not AD/SB)', '16 December 2026', '1 December 2026', '626 primary records plus 11 related dated rows', '494 records', 'authority indexes were not queried', '18 December 2026 check', '21 November 2026']) ok('owner-notices text: ' + phrase, arch.includes(phrase));
  const mml = await page.locator('a[href*="068Mm00000i3garIAA"]').first();
  ok('owner-notices MML official link', await mml.count() === 1 && (await mml.getAttribute('href')).includes('rotax.my.salesforce-sites.com'));
  await page.locator('h2:has-text("Reference archive")').scrollIntoViewIfNeeded();
  await shot('owner-notices-archive-1440-full', true);

  // Mobile 390 checks and screenshots for all three routes.
  const mctx = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 390, height: 844}});
  const mp = await mctx.newPage();
  for (const [slug, name] of [['e-props-dealer-support','hub-390-fold'], ['e-props-ultralights','ultralights-390-fold'], ['owner-notices','owner-notices-archive-390']]) {
    await mp.goto(server.url + '/' + slug, {waitUntil: 'load', timeout: 45000});
    await mp.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
    await mp.waitForLoadState('networkidle').catch(() => {});
    await mp.waitForTimeout(150);
    const file = path.join(OUT, name + '.png');
    await mp.screenshot({path: file, fullPage: false});
    manifest.screenshots.push({name, file, sha256: sha(fs.readFileSync(file))});
    ok(slug + ' mobile no horizontal overflow', await mp.evaluate(() => document.documentElement.scrollWidth - innerWidth <= 1));
    ok(slug + ' mobile images load', await mp.evaluate(() => [...document.images].every(i => i.complete && i.naturalWidth > 0)));
  }
  await mctx.close();

  // Offline file:// checks for the three updated routes.
  const octx = await browser.newContext({reducedMotion: 'reduce', viewport: {width: 1440, height: 900}});
  const op = await octx.newPage();
  const net = [];
  octx.on('request', r => { if (/^https?:/i.test(r.url())) net.push(r.url()); });
  await op.goto(pathToFileURL(path.join(OFFLINE, 'e-props-dealer-support.html')).href, {waitUntil: 'load'});
  ok('offline hub no macro', await op.locator('.ep3-macro').count() === 0);
  const offTopics = await op.locator('.ep3-topic-card').evaluateAll(els => els.map(e => e.getAttribute('href')));
  ok('offline hub five local engineering links', offTopics.length === 5 && offTopics.every(h => h.startsWith('e-props-engineering.html#')), JSON.stringify(offTopics));
  await op.goto(pathToFileURL(path.join(OFFLINE, 'e-props-ultralights.html')).href, {waitUntil: 'load'});
  await op.evaluate(() => document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; }));
  await op.waitForLoadState('networkidle').catch(() => {});
  await op.waitForTimeout(300);
  ok('offline ultralights trike hero', await op.locator('.ep3-hero img').getAttribute('data-subject') === 'eprops-factory-air-creation-gte');
  ok('offline ultralights images load', await op.evaluate(() => [...document.images].every(i => i.complete && i.naturalWidth > 0)));
  ok('offline ultralights external links disabled', await op.evaluate(() => [...document.querySelectorAll('a[data-offline-url]')].every(a => !a.hasAttribute('href'))));
  await op.goto(pathToFileURL(path.join(OFFLINE, 'owner-notices.html')).href, {waitUntil: 'load'});
  const offArch = await op.locator('body').innerText();
  ok('offline owner-notices MML + dates', offArch.includes('MML-916 i A/C24 Edition 0 Rev 3') && offArch.includes('16 December 2026') && offArch.includes('626 primary records'));
  ok('offline no active external links', await op.evaluate(() => [...document.querySelectorAll('a[href]')].every(a => !/^(https?:|mailto:|tel:|sms:)/i.test(a.getAttribute('href') || ''))));
  ok('offline no http/https requests', net.length === 0, net.slice(0, 3).join(' | '));
  await octx.close();
  ok('no console errors', errors.length === 0, errors.slice(0, 3).join(' | '));
  manifest.offline = {root: OFFLINE, topic_hrefs: offTopics, network_requests: net};
} finally {
  await browser.close();
  try { server.stop(); } catch {}
}
fs.writeFileSync(path.join(OUT, 'p6-focus-manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(JSON.stringify({status: 'PASS', git_head: head, checks: checks.length, screenshots: manifest.screenshots.length, out: OUT}, null, 2));

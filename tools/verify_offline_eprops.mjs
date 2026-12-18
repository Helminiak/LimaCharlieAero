// Verify the self-contained offline E-PROPS draft (file://, no network).
import {chromium} from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const root = process.argv[2] || '/home/joe/.local/state/lca-epr-01/p5/offline-draft';
const failures = [], checks = [];
const ok = (name, cond, detail = '') => { checks.push({name, pass: !!cond, detail}); if (!cond) failures.push({name, detail}); };
const browser = await chromium.launch({headless: true, timeout: 20000});
let evidence = {offline_root: root, checks, failures};
try {
  const context = await browser.newContext({viewport: {width: 1440, height: 900}, reducedMotion: 'reduce'});
  const networkRequests = [];
  context.on('request', r => {
    const u = r.url();
    if (/^https?:/i.test(u)) networkRequests.push(u);
  });
  const page = await context.newPage();
  const loadAll = async () => {
    await page.evaluate(async () => {
      document.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
      const h = document.documentElement.scrollHeight;
      for (let y = 0; y < h; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 20)); }
      scrollTo(0, 0);
    });
    await page.waitForLoadState('networkidle').catch(() => {});
    await page.waitForTimeout(250);
  };
  const consoleErrors = [];
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });

  // Hub from file://
  const hubUrl = pathToFileURL(path.join(root, 'e-props-dealer-support.html')).href;
  await page.goto(hubUrl, {waitUntil: 'load'});
  await loadAll();
  ok('hub file:// loads', (await page.locator('main h1').textContent()).includes('Light is right'));
  ok('hub images load offline', await page.evaluate(() => [...document.images].every(i => i.naturalWidth > 0) && document.images.length > 0));
  ok('hub offline banner visible', await page.locator('.offline-draft-banner').isVisible());
  ok('hub external source links have no href', await page.evaluate(() => [...document.querySelectorAll('a[data-offline-url]')].every(a => !a.hasAttribute('href'))));
  ok('hub local navigation link rewritten', await page.locator('a[href="e-props-warranty.html"]').count() > 0);
  ok('offline has no active http/mailto/tel/sms links', await page.evaluate(() => [...document.querySelectorAll('a[href]')].every(a => !/^(https?:|mailto:|tel:|sms:)/i.test(a.getAttribute('href') || ''))));

  // Navigate to Warranty work locally
  await page.locator('a[href="e-props-warranty.html"]').first().click();
  await page.waitForLoadState('load');
  await loadAll();
  ok('warranty page opens from offline link', page.url().includes('e-props-warranty.html') && (await page.title()).toLowerCase().includes('warranty') && (await page.locator('main h1').textContent()).length > 10);
  ok('warranty images load offline', await page.evaluate(() => [...document.images].every(i => i.naturalWidth > 0)));

  // Engineering compare offline
  const engUrl = pathToFileURL(path.join(root, 'e-props-engineering.html')).href;
  await page.goto(engUrl, {waitUntil: 'load'});
  await page.waitForSelector('#eprops-compare-form');
  await loadAll();
  ok('engineering images load offline', await page.evaluate(() => [...document.images].every(i => i.naturalWidth > 0)));
  ok('factory calculator external link disabled offline', await page.evaluate(() => document.querySelector('#cmp-ext-wrap')?.hidden === true && document.querySelector('#cmp-ext-offline')?.hidden === false));
  await page.locator('#cmp-diameter').fill('180'); await page.locator('#cmp-blades').fill('3');
  await page.locator('#cmp-rpm').fill('5500'); await page.locator('#cmp-ratio').fill('2.43');
  await page.locator('#cmp-power').fill('73.5'); await page.locator('#cmp-speed').fill('180');
  await page.locator('#eprops-compare-form button[type=submit]').click();
  const cmp = await page.locator('#cmp-current').textContent();
  ok('compare works offline with no network', cmp.includes('2,263 rpm') && cmp.includes('213.3 m/s') && (await page.locator('#cmp-proposed').textContent()).includes('Still unknown for your aircraft'));
  // Clicking disabled external link stays on page
  const beforeUrl = page.url();
  await page.locator('#cmp-factory-link').click({force: true}).catch(() => {});
  ok('disabled factory link does not navigate', page.url() === beforeUrl);

  // Support form is mocked offline and sends nothing
  const supUrl = pathToFileURL(path.join(root, 'support-request.html')).href + '?topic=eprops&market=engineering';
  await page.goto(supUrl, {waitUntil: 'load'});
  ok('support form has no live action', await page.locator('#aircraft-intake-form').getAttribute('action') === null);
  await page.locator('#support-name').fill('Offline Review');
  await page.locator('#support-email').fill('review@example.invalid');
  await page.locator('#support-message').fill('Offline draft test — no message sent.');
  await page.locator('#aircraft-intake-form button[type=submit]').click();
  await page.waitForTimeout(300);
  const st = await page.locator('#form-status').textContent();
  ok('offline form submit shows no-message status', st.includes('Offline review draft') && st.includes('no message was sent'), st.slice(0, 160));

  // No network requests
  ok('no http/https requests during offline session', networkRequests.length === 0, networkRequests.slice(0, 5).join(' | '));
  ok('no console errors', consoleErrors.length === 0, consoleErrors.slice(0, 5).join(' | '));

  // Mobile offline
  const mc = await browser.newContext({viewport: {width: 390, height: 844}, reducedMotion: 'reduce'});
  const mp = await mc.newPage();
  await mp.goto(engUrl, {waitUntil: 'load'});
  const ov = await mp.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  ok('offline engineering mobile no overflow', ov <= 1, String(ov));
  await mc.close();
  evidence.network_requests = networkRequests;
  evidence.console_errors = consoleErrors;
} catch (e) {
  failures.push({name: 'run', detail: String(e)});
  console.error(e);
} finally {
  await Promise.race([browser.close(), new Promise(r => setTimeout(r, 3000))]);
}
evidence.failures = failures;
evidence.status = failures.length ? 'FAIL' : 'PASS';
fs.mkdirSync('.build-evidence', {recursive: true});
fs.writeFileSync('.build-evidence/offline-checks.json', JSON.stringify(evidence, null, 2) + '\n');
console.log(JSON.stringify({status: evidence.status, checks: checks.length, failed: failures.length, failures: failures.slice(0, 5)}, null, 2));
process.exit(failures.length ? 1 : 0);

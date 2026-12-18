// Focused verification for the E-PROPS engineering comparison tool.
// Runs against local dist only, blocks external network, writes machine evidence.
import {chromium} from 'playwright';
import fs from 'node:fs';
import {startServer} from './test-server.mjs';

const failures = [];
const checks = [];
const ok = (name, condition, detail = '') => {
  checks.push({name, pass: !!condition, detail});
  if (!condition) failures.push({name, detail});
};
const server = await startServer('dist', 8791);
const browser = await chromium.launch({headless: true, timeout: 20000});
let evidence = {url: server.url + '/e-props-engineering', checks, failures};
try {
  const context = await browser.newContext({viewport: {width: 1440, height: 900}, reducedMotion: 'reduce'});
  const external = [];
  await context.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.origin === server.url) return route.continue();
    external.push(u.href); return route.abort();
  });
  const page = await context.newPage();
  const consoleErrors = [];
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
  await page.goto(server.url + '/e-props-engineering', {waitUntil: 'load'});
  await page.waitForSelector('#eprops-compare-form');
  ok('page loads with compare form', await page.locator('#eprops-compare-form').count() === 1);
  ok('no console errors on load', consoleErrors.length === 0, consoleErrors.join(' | '));
  ok('compare section has heading', (await page.locator('#compare h2').textContent()).includes('Compare your current propeller'));
  ok('form labels have matching controls', await page.evaluate(() => [...document.querySelectorAll('#eprops-compare-form label[for]')].every(l => document.getElementById(l.htmlFor))));
  ok('fieldsets have legends', await page.evaluate(() => [...document.querySelectorAll('#eprops-compare-form fieldset')].every(f => f.querySelector('legend'))));
  ok('required aria-describedby targets exist', await page.evaluate(() => [...document.querySelectorAll('#eprops-compare-form [aria-describedby]')].every(n => document.getElementById(n.getAttribute('aria-describedby')))));
  ok('factory link is the official civil calculator URL only', await page.locator('#cmp-factory-link').getAttribute('href') === 'https://aircraft.e-props.fr/calculator.php');
  ok('source attribution names E-PROPS and does not claim factory approval', (await page.locator('#cmp-source-note').textContent()).includes('E-PROPS') && (await page.locator('.ep3-compare-out').textContent()).includes('not the E-PROPS factory calculator'));
  ok('factory caveats disclose model scope', (await page.locator('#compare').textContent()).includes('approximately ±5%') && (await page.locator('#compare').textContent()).includes('does not cover mechanical fitment'));

  // Metric calculation with complete inputs
  const fill = async (id, value) => page.locator('#' + id).fill(String(value));
  await fill('cmp-diameter', 180); await fill('cmp-blades', 3); await fill('cmp-rpm', 5500); await fill('cmp-ratio', 2.43);
  await fill('cmp-power', 73.5); await fill('cmp-speed', 180); await fill('cmp-mass', 2.4);
  await page.locator('#cmp-mass-scope').check();
  await fill('cmp-before-speed', 190); await fill('cmp-before-ips', 1.27); await fill('cmp-before-notes', 'Test flight, same engine, 75% power');
  await page.locator('#cmp-model').selectOption('durandal');
  await page.locator('#eprops-compare-form button[type=submit]').click();
  let current = await page.locator('#cmp-current').textContent();
  let proposed = await page.locator('#cmp-proposed').textContent();
  const measured = await page.locator('#cmp-user-measured').textContent();
  ok('metric: propeller RPM calculated', current.includes('2,263 rpm'), current.slice(0, 400));
  ok('metric: tip speed calculated from user input', current.includes('213.3 m/s'), current.slice(0, 500));
  ok('metric: swept area calculated', current.includes('2.545 m²'), current.slice(0, 500));
  ok('metric: power per swept area calculated', current.includes('28,884 W/m²'), current.slice(0, 600));
  ok('metric: measured mass scope shown and no unsupported delta computed', current.includes('hardware included') && proposed.includes('Not computed') && proposed.includes('does not subtract a published example'), proposed.slice(-700));
  ok('metric: optional measured before data shown as user-supplied', measured.includes('190 km/h') && measured.includes('1.27 IPS') && measured.includes('Test flight, same engine, 75% power') && measured.includes('not compared with an E-PROPS factory performance figure'));
  ok('metric: no error visible', await page.locator('#cmp-error').isHidden());
  ok('metric: source note explains local calculations', (await page.locator('#cmp-source-note').textContent()).includes('simple calculations from your entered inputs only'));
  ok('metric: no warning for geared DURANDAL with 2.43 ratio', await page.locator('#cmp-warning').isHidden());

  // Unit conversion toggle converts displayed values and preserves calculation
  await page.locator('#cmp-units').selectOption('imperial');
  ok('units: diameter label switches to inches', (await page.locator('[data-cmp-unit="diameter"]').textContent()).trim() === '(in)');
  ok('units: before-speed value converts 190 km/h -> 118.065 mph', Math.abs(Number(await page.locator('#cmp-before-speed').inputValue()) - 118.065) < 0.05, await page.locator('#cmp-before-speed').inputValue());
  ok('units: both speed labels update to mph', await page.evaluate(() => [...document.querySelectorAll('[data-cmp-unit="speed"]')].length === 2 && [...document.querySelectorAll('[data-cmp-unit="speed"]')].every(n => n.textContent.trim() === '(mph)')));
  ok('units: diameter value converted 180 cm -> 70.866 in', Math.abs(Number(await page.locator('#cmp-diameter').inputValue()) - 70.866) < 0.01, await page.locator('#cmp-diameter').inputValue());
  ok('units: power value converted 73.5 kW -> 98.56 hp', Math.abs(Number(await page.locator('#cmp-power').inputValue()) - 98.565) < 0.05, await page.locator('#cmp-power').inputValue());
  await page.locator('#eprops-compare-form button[type=submit]').click();
  current = await page.locator('#cmp-current').textContent();
  ok('units: imperial calculation shows inches and hp', current.includes('70.87 in') && current.includes('98.57 hp') && current.includes('213.3 m/s'), current.slice(0, 600));
  ok('units: measured-before speed preserved after conversion', (await page.locator('#cmp-user-measured').textContent()).includes('118.1 mph (190 km/h)'), (await page.locator('#cmp-user-measured').textContent()).slice(0, 220));
  await page.locator('#cmp-units').selectOption('metric');
  ok('units: round-trip back to cm', Math.abs(Number(await page.locator('#cmp-diameter').inputValue()) - 180) < 0.01, await page.locator('#cmp-diameter').inputValue());

  // Invalid: blank form
  await page.locator('#eprops-compare-form button[type=reset]').click();
  await page.waitForTimeout(30);
  ok('reset: restores metric density default', Math.abs(Number(await page.locator('#cmp-density').inputValue()) - 1.225) < 0.001);
  await page.locator('#eprops-compare-form button[type=submit]').click();
  ok('invalid blank: summary shown', await page.locator('#cmp-error').isVisible());
  ok('invalid blank: diameter marked invalid', await page.locator('#cmp-diameter').getAttribute('aria-invalid') === 'true');
  ok('invalid blank: focus moves to first invalid field', await page.evaluate(() => document.activeElement && document.activeElement.id === 'cmp-diameter'));
  ok('invalid blank: outputs cleared', (await page.locator('#cmp-current').textContent()).trim() === '' && (await page.locator('#cmp-proposed').textContent()).trim() === '');
  await fill('cmp-diameter', 0); await fill('cmp-blades', 2.5); await fill('cmp-rpm', -10); await fill('cmp-ratio', 0); await fill('cmp-power', 0); await fill('cmp-speed', -1); await fill('cmp-density', 0);
  await page.locator('#eprops-compare-form button[type=submit]').click();
  ok('invalid range: zero diameter error', (await page.locator('#cmp-diameter-error').textContent()).includes('at least 10'));
  ok('invalid range: fractional blade error', (await page.locator('#cmp-blades-error').textContent()).includes('whole number'));
  ok('invalid range: negative RPM error', (await page.locator('#cmp-rpm-error').textContent()).includes('at least 100'));
  ok('invalid range: zero ratio error', (await page.locator('#cmp-ratio-error').textContent()).includes('at least 0.4'));
  ok('invalid range: zero power error', (await page.locator('#cmp-power-error').textContent()).includes('at least 0.5'));
  ok('invalid range: negative speed error', (await page.locator('#cmp-speed-error').textContent()).includes('at least 0'));
  ok('invalid range: zero density error', (await page.locator('#cmp-density-error').textContent()).includes('at least 0.1'));
  ok('invalid range: no NaN in output', !(await page.locator('#cmp-results').textContent()).includes('NaN'));

  // Optional unknown fields + model scope warnings
  await page.locator('#cmp-model').selectOption('ascalon');
  await page.locator('#eprops-compare-form button[type=reset]').click(); await page.waitForTimeout(30);
  await fill('cmp-diameter', 190); await fill('cmp-blades', 2); await fill('cmp-rpm', 2700); await fill('cmp-ratio', 1); await fill('cmp-power', 150); await fill('cmp-speed', 250);
  await page.locator('#cmp-model').selectOption('ascalon');
  await page.locator('#eprops-compare-form button[type=submit]').click();
  proposed = await page.locator('#cmp-proposed').textContent();
  const measured2 = await page.locator('#cmp-user-measured').textContent();
  ok('unknowns: ASCALON provisional certification shown', proposed.includes('Certification in progress') && proposed.includes('not issued'));
  ok('unknowns: ASCALON still-unknown row shown', proposed.includes('Still unknown for your aircraft'));
  ok('unknowns: unprovided measurements shown as Not provided', measured2.includes('Not provided'));
  ok('unknowns: ASCALON mass not compared', proposed.includes('Mass comparison') && proposed.includes('Exact mass not stated here') && proposed.includes('Not computed'));
  ok('model warning: ASCALON in-progress caution shown', (await page.locator('#cmp-warning').textContent()).includes('certification is in progress, not issued'));

  // Direct-drive/geared mismatch warning
  await page.locator('#cmp-model').selectOption('durandal');
  await page.locator('#eprops-compare-form button[type=submit]').click();
  ok('model warning: geared family with direct-drive ratio warns', (await page.locator('#cmp-warning').textContent()).includes('selected family is listed for geared engines'));

  // Unconfirmed mass scope
  await fill('cmp-mass', 2.4); await page.locator('#cmp-mass-scope').uncheck();
  await page.locator('#eprops-compare-form button[type=submit]').click();
  proposed = await page.locator('#cmp-proposed').textContent();
  ok('mass scope: unconfirmed scope is not compared', proposed.includes('Not computed') && proposed.includes('hardware scope is also unconfirmed'));
  ok('mass scope: warning shown', (await page.locator('#cmp-warning').textContent()).includes('scope is not confirmed'));

  // Keyboard: validate Enter submits from a field and focus order works
  await page.locator('#cmp-rpm').focus();
  await page.keyboard.press('Enter');
  ok('keyboard: Enter submits form from a numeric field', (await page.locator('#cmp-current').textContent()).includes('Propeller RPM'));
  ok('keyboard: submit button is reachable and labelled', await page.locator('#eprops-compare-form button[type=submit]').isVisible() && (await page.locator('#eprops-compare-form button[type=submit]').textContent()).includes('Compare inputs'));

  // No external network occurred during compare interactions
  ok('privacy: no external requests during load or compare', external.length === 0, external.join(' | '));

  // Mobile layout
  const mobile = await browser.newContext({viewport: {width: 390, height: 844}, reducedMotion: 'reduce'});
  await mobile.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.origin === server.url) return route.continue();
    return route.abort();
  });
  const mp = await mobile.newPage();
  await mp.goto(server.url + '/e-props-engineering', {waitUntil: 'load'});
  await mp.waitForSelector('#eprops-compare-form');
  const overflow = await mp.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok('mobile: no horizontal overflow on engineering page', overflow <= 1, String(overflow));
  await mp.locator('#cmp-diameter').fill('180'); await mp.locator('#cmp-blades').fill('3'); await mp.locator('#cmp-rpm').fill('5500');
  await mp.locator('#cmp-ratio').fill('2.43'); await mp.locator('#cmp-power').fill('73.5'); await mp.locator('#cmp-speed').fill('160');
  await mp.locator('#eprops-compare-form button[type=submit]').click();
  ok('mobile: compare works at 390px', (await mp.locator('#cmp-current').textContent()).includes('2,263 rpm'));
  const overflowAfter = await mp.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  ok('mobile: no horizontal overflow after results', overflowAfter <= 1, String(overflowAfter));
  await mobile.close();
  await context.close();
  evidence.external_requests = external;
  evidence.console_errors = consoleErrors;
} catch (error) {
  failures.push({name: 'run', detail: String(error)});
  console.error(error);
} finally {
  await Promise.race([browser.close(), new Promise(r => setTimeout(r, 3000))]);
  server.stop();
}
evidence.failures = failures;
evidence.status = failures.length ? 'FAIL' : 'PASS';
fs.mkdirSync('.build-evidence', {recursive: true});
fs.writeFileSync('.build-evidence/compare-checks.json', JSON.stringify(evidence, null, 2) + '\n');
console.log(JSON.stringify({status: evidence.status, checks: checks.length, failed: failures.length, failures: failures.slice(0, 8)}, null, 2));
process.exit(failures.length ? 1 : 0);

/* P4 — E-PROPS engineering compare tool (local only; no network) */
(() => {
  const form = document.querySelector('#eprops-compare-form');
  if (!form) return;
  const MODELS = {
    durandal: {
      name: 'DURANDAL', drive: 'geared',
      driveLabel: 'Geared engines · ground-adjustable · clockwise',
      blades: '2–5 blades (family range)',
      diameter: '120–209 cm (family range)',
      mass: '≈2 kg / 4.4 lb published example for a 3-blade ground-adjustable propeller; spinner/spacer/hardware basis must be confirmed',
      massKg: 2, massBasis: '3-blade ground-adjustable example',
      cert: 'Certified EPGU3 three-blade: TBO 2,000 h or 84 months; life limit 4,000 h; geared engines only; FAA TCDS P00126IB. Other DURANDAL variants: published TBO up to 4,000 h by model.',
      source: 'E-PROPS DURANDAL product/data-sheet/TBO pages and FAA TCDS P00126IB (accessed 18 Dec 2026).',
      unknown: 'Exact model diameter, installed MOI, hardware mass, engine approval and current data-sheet values must be confirmed for your configuration.'
    },
    excalibur: {
      name: 'EXCALIBUR', drive: 'geared',
      driveLabel: 'Geared engines · ground-adjustable · counter-clockwise',
      blades: '2–5 blades (family range)',
      diameter: '120–194 cm (family range)',
      mass: 'Exact mass not stated here for the configuration — confirm on the data sheet',
      massKg: null, massBasis: '',
      cert: 'Published TBO up to 4,000 h by model. Published E-PROPS material shows tractor applications; pusher fitment needs separate review.',
      source: 'E-PROPS EXCALIBUR product and TBO pages (accessed 18 Dec 2026).',
      unknown: 'Exact model diameter, mass, installed MOI and fitment must be confirmed; pusher installations require separate review.'
    },
    glorieuse: {
      name: 'GLORIEUSE', drive: 'geared',
      driveLabel: 'ROTAX 9-series geared · in-flight variable pitch · three-blade constant-speed',
      blades: '3 blades (constant-speed family)',
      diameter: 'C8 160–190 cm; C9 175–210 cm; max RPM 2,600 at 170 cm (published)',
      mass: '≈4 kg / 8.8 lb (published three-blade constant-speed figure)',
      massKg: 4, massBasis: 'three-blade constant-speed published figure',
      cert: 'Published TBO 2,000 h; inertia 2,600 kg·cm²; EASA CS-P certification in progress; pusher variant under development. ROTAX 9-series geared engines up to 160 hp.',
      source: 'E-PROPS GLORIEUSE page and data sheet (accessed 18 Dec 2026).',
      unknown: 'Exact C8/C9 diameter, hub/spinner hardware mass, MOI and current approval status must be confirmed for the installation.'
    },
    ascalon: {
      name: 'ASCALON', drive: 'direct',
      driveLabel: 'Lycoming / Continental direct drive (listed engine models)',
      blades: '2 or 3 blades (published)',
      diameter: '183, 188 or 193 cm (published)',
      mass: 'Exact mass not stated here for the configuration — confirm on the data sheet',
      massKg: null, massBasis: '',
      cert: 'Certification in progress (EASA CS-P/FAA Part 35), not issued; outside FAA TCDS P00126IB scope; manual values remain provisional where noted.',
      source: 'E-PROPS ASCALON page and provisional documentation (accessed 18 Dec 2026).',
      unknown: 'Certification status, exact mass/MOI, final manual values and fitment must be confirmed; not an approved installation.'
    }
  };
  const CONV = {
    diameter: { metric: 1, imperial: 1 / 2.54 }, // canonical cm
    mass: { metric: 1, imperial: 2.2046226218 }, // canonical kg -> lb
    power: { metric: 1, imperial: 1.34102209 }, // kW -> hp
    speed: { metric: 1, imperial: 0.621371192 }, // km/h -> mph
    density: { metric: 1, imperial: 0.0624279606 } // kg/m3 -> lb/ft3
  };
  const LABELS = {
    metric: { diameter: '(cm)', mass: '(kg)', power: '(kW)', speed: '(km/h)', density: '(kg/m³)' },
    imperial: { diameter: '(in)', mass: '(lb)', power: '(hp)', speed: '(mph)', density: '(lb/ft³)' }
  };
  const FIELDS = ['diameter', 'mass', 'power', 'speed', 'density', 'beforeSpeed'];
  const INPUT_IDS = { diameter: 'cmp-diameter', mass: 'cmp-mass', power: 'cmp-power', speed: 'cmp-speed', density: 'cmp-density', beforeSpeed: 'cmp-before-speed', blades: 'cmp-blades', rpm: 'cmp-rpm', ratio: 'cmp-ratio', ips: 'cmp-before-ips', notes: 'cmp-before-notes' };
  const unitsSelect = document.querySelector('#cmp-units');
  let currentUnits = unitsSelect.value === 'imperial' ? 'imperial' : 'metric';

  const el = id => document.getElementById(id);
  const num = input => {
    if (!input) return NaN;
    const raw = String(input.value || '').trim();
    if (raw === '') return NaN;
    return Number(raw);
  };
  const fmt = (value, digits = 2) => Number.isFinite(value) ? value.toLocaleString('en-US', { maximumFractionDigits: digits, minimumFractionDigits: 0 }) : 'Unknown';
  const normKey = key => key === 'beforeSpeed' ? 'speed' : key;
  const toMetric = (key, value, units = currentUnits) => {
    if (!Number.isFinite(value)) return NaN;
    key = normKey(key);
    return key === 'density' && units === 'imperial' ? value / CONV.density.imperial
      : key === 'diameter' && units === 'imperial' ? value * 2.54
      : key === 'mass' && units === 'imperial' ? value / CONV.mass.imperial
      : key === 'power' && units === 'imperial' ? value / CONV.power.imperial
      : key === 'speed' && units === 'imperial' ? value / CONV.speed.imperial
      : value;
  };
  const fromMetric = (key, value, units) => {
    if (!Number.isFinite(value)) return NaN;
    key = normKey(key);
    return key === 'density' && units === 'imperial' ? value * CONV.density.imperial
      : key === 'diameter' && units === 'imperial' ? value / 2.54
      : key === 'mass' && units === 'imperial' ? value * CONV.mass.imperial
      : key === 'power' && units === 'imperial' ? value * CONV.power.imperial
      : key === 'speed' && units === 'imperial' ? value * CONV.speed.imperial
      : value;
  };

  function syncLabels(units) {
    for (const key of ['diameter', 'mass', 'power', 'speed', 'density']) {
      document.querySelectorAll(`[data-cmp-unit="${key}"]`).forEach(node => { node.textContent = LABELS[units][key]; });
    }
    const scope = el('cmp-mass-scope');
    if (scope) scope.closest('.ep3-field') && null;
    if (units === 'imperial') {
      form.dataset.units = 'imperial';
      if (el('cmp-density') && el('cmp-density').value === '1.225') el('cmp-density').value = '0.0765';
    } else {
      form.dataset.units = 'metric';
      if (el('cmp-density') && el('cmp-density').value === '0.0765') el('cmp-density').value = '1.225';
    }
  }

  if (unitsSelect) {
    unitsSelect.addEventListener('change', () => {
      const next = unitsSelect.value === 'imperial' ? 'imperial' : 'metric';
      if (next === currentUnits) return;
      const metric = {};
      for (const key of FIELDS) {
        const input = el(INPUT_IDS[key]);
        if (!input) continue;
        const v = num(input);
        if (Number.isFinite(v)) metric[key] = toMetric(key, v, currentUnits);
      }
      currentUnits = next;
      syncLabels(currentUnits);
      for (const key of FIELDS) {
        const input = el(INPUT_IDS[key]);
        if (!input) continue;
        if (Object.hasOwn(metric, key)) {
          const converted = fromMetric(key, metric[key], currentUnits);
          input.value = String(Math.round(converted * 1000) / 1000);
        }
      }
    });
  }

  function setDl(container, rows) {
    if (!container) return;
    container.textContent = '';
    for (const [label, value] of rows) {
      const row = document.createElement('div');
      const dt = document.createElement('dt'); dt.textContent = label;
      const dd = document.createElement('dd'); dd.textContent = value;
      row.append(dt, dd); container.append(row);
    }
  }
  function setFieldError(key, message) {
    const input = el(INPUT_IDS[key]);
    const err = el(INPUT_IDS[key] + '-error');
    if (err) err.textContent = message || '';
    if (input) {
      if (message) input.setAttribute('aria-invalid', 'true');
      else input.removeAttribute('aria-invalid');
    }
  }
  function clearErrors() {
    for (const key of ['diameter', 'blades', 'rpm', 'ratio', 'power', 'speed', 'density', 'mass', 'beforeSpeed', 'ips', 'notes']) setFieldError(key, '');
    const summary = el('cmp-error');
    if (summary) { summary.hidden = true; summary.textContent = ''; }
  }
  function checkRange(key, value, min, max, label, opts = {}) {
    if (!Number.isFinite(value)) return `${label} is required.`;
    if (opts.integer && !Number.isInteger(value)) return `${label} must be a whole number.`;
    if (value < min) return `${label} must be at least ${min}.`;
    if (value > max) return `${label} must be no more than ${max}.`;
    return '';
  }

  function calculate() {
    clearErrors();
    const firstInvalid = [];
    const raw = {};
    for (const key of ['diameter', 'blades', 'rpm', 'ratio', 'power', 'speed', 'density']) raw[key] = num(el(INPUT_IDS[key]));
    const dCm = toMetric('diameter', raw.diameter);
    const errors = {
      diameter: checkRange('diameter', dCm, 10, 1000, 'Current diameter'),
      blades: checkRange('blades', raw.blades, 1, 12, 'Blade count', { integer: true }),
      rpm: checkRange('rpm', raw.rpm, 100, 20000, 'Engine RPM'),
      ratio: checkRange('ratio', raw.ratio, 0.4, 20, 'Reduction ratio'),
      power: checkRange('power', toMetric('power', raw.power), 0.5, 2500, 'Shaft power'),
      speed: checkRange('speed', toMetric('speed', raw.speed), 0, 1200, 'Flight speed'),
      density: checkRange('density', toMetric('density', raw.density), 0.1, 5, 'Air density')
    };
    const optMass = num(el(INPUT_IDS.mass));
    const massKg = toMetric('mass', optMass);
    if (Number.isFinite(optMass) && (!Number.isFinite(massKg) || massKg < 0 || massKg > 100)) errors.mass = 'Enter a measured mass between 0 and 100 kg (220 lb), or leave blank.';
    else if (el(INPUT_IDS.mass).value.trim() !== '' && !Number.isFinite(optMass)) errors.mass = 'Measured mass must be a number, or leave blank.';
    const optBeforeSpeed = num(el(INPUT_IDS.beforeSpeed));
    if (el(INPUT_IDS.beforeSpeed).value.trim() !== '' && (!Number.isFinite(optBeforeSpeed) || optBeforeSpeed < 0)) errors.beforeSpeed = 'Enter a non-negative measured speed, or leave blank.';
    const optIps = num(el(INPUT_IDS.ips));
    if (el(INPUT_IDS.ips).value.trim() !== '' && (!Number.isFinite(optIps) || optIps < 0)) errors.ips = 'Enter a non-negative IPS reading, or leave blank.';
    for (const key of ['diameter', 'blades', 'rpm', 'ratio', 'power', 'speed', 'density', 'mass', 'beforeSpeed', 'ips']) {
      if (errors[key]) { setFieldError(key, errors[key]); firstInvalid.push(key); }
    }
    const summary = el('cmp-error');
    if (firstInvalid.length) {
      if (summary) {
        summary.textContent = 'Check the highlighted fields. Nothing was calculated; no data was sent.';
        summary.hidden = false;
      }
      el('cmp-placeholder').textContent = 'Correct the highlighted fields to calculate the comparison.';
      el('cmp-placeholder').hidden = false;
      setDl(el('cmp-current'), []); setDl(el('cmp-proposed'), []);
      el('cmp-user-measured').textContent = '';
      el('cmp-warning').hidden = true;
      const first = el(INPUT_IDS[firstInvalid[0]]);
      if (first) first.focus();
      return false;
    }

    const modelKey = el('cmp-model').value in MODELS ? el('cmp-model').value : 'durandal';
    const model = MODELS[modelKey];
    const diameterCm = dCm;
    const blades = raw.blades;
    const engineRpm = raw.rpm;
    const ratio = raw.ratio;
    const powerKw = toMetric('power', raw.power);
    const speedKmh = toMetric('speed', raw.speed);
    const density = toMetric('density', raw.density);
    const propRpm = engineRpm / ratio;
    const diameterM = diameterCm / 100;
    const tipSpeed = Math.PI * diameterM * propRpm / 60;
    const sweptArea = Math.PI * Math.pow(diameterM / 2, 2);
    const powerPerArea = sweptArea > 0 ? (powerKw * 1000) / sweptArea : NaN;
    const unit = currentUnits;
    const diaUnit = unit === 'imperial' ? 'in' : 'cm';
    const massUnit = unit === 'imperial' ? 'lb' : 'kg';
    const powerUnit = unit === 'imperial' ? 'hp' : 'kW';
    const speedUnit = unit === 'imperial' ? 'mph' : 'km/h';
    const typeSelect = el('cmp-type');
    const typeText = typeSelect && typeSelect.selectedOptions[0] ? typeSelect.selectedOptions[0].textContent : 'Unknown';
    const massScope = el('cmp-mass-scope') && el('cmp-mass-scope').checked;

    const currentRows = [
      ['Current diameter', `${fmt(raw.diameter, 2)} ${diaUnit}`],
      ['Current blade count', `${fmt(blades, 0)}`],
      ['Pitch control (your entry)', typeText],
      ['Engine RPM (your entry)', `${fmt(engineRpm, 0)} rpm`],
      ['Reduction ratio (your entry)', fmt(ratio, 3)],
      ['Propeller RPM (calculated)', `${fmt(propRpm, 0)} rpm`],
      ['Tip speed (calculated from your inputs)', `${fmt(tipSpeed, 1)} m/s (${fmt(tipSpeed * 3.28084, 1)} ft/s)`],
      ['Swept disc area (calculated)', `${fmt(sweptArea, 3)} m² (${fmt(sweptArea * 10.7639, 2)} ft²)`],
      ['Shaft power (your entry)', `${fmt(raw.power, 2)} ${powerUnit} (${fmt(powerKw, 2)} kW)`],
      ['Flight speed (your entry)', `${fmt(raw.speed, 2)} ${speedUnit} (${fmt(speedKmh, 1)} km/h)`],
      ['Air density (your entry)', `${fmt(raw.density, 4)} ${unit === 'imperial' ? 'lb/ft³' : 'kg/m³'} (${fmt(density, 4)} kg/m³)`],
      ['Power per swept area (calculated)', `${fmt(powerPerArea, 0)} W/m²`]
    ];
    const massKnown = Number.isFinite(massKg);
    currentRows.push(['Measured installed mass (optional)', massKnown ? `${fmt(optMass, 2)} ${massUnit}${massScope ? ' · spinner/spacer/hardware included' : ' · hardware scope NOT confirmed'}` : 'Not provided']);
    const proposedRows = [
      ['Proposed family', model.name],
      ['Drive / pitch (published)', model.driveLabel],
      ['Blades (published)', model.blades],
      ['Diameter (published)', model.diameter],
      ['Mass evidence (published)', model.mass],
      ['Certification / TBO scope', model.cert],
      ['Still unknown for your aircraft', model.unknown]
    ];
    let massCompare = 'Not computed: no measured current mass was provided.';
    if (massKnown) {
      massCompare = 'Not computed — the published E-PROPS figure is a scoped example whose exact model, diameter, spinner, spacer, bolts and included hardware are not established for your configuration. Confirm both complete weight bills on the same basis before any like-for-like mass comparison; this tool does not subtract a published example from your measured mass.';
      if (!massScope) massCompare += ' Your measured-mass hardware scope is also unconfirmed.';
    }
    proposedRows.push(['Mass comparison', massCompare]);

    const warnings = [];
    if (model.drive === 'geared' && Math.abs(ratio - 1) < 0.001) warnings.push('Your reduction ratio is 1 (direct drive), while the selected family is listed for geared engines. Confirm the engine/gearbox configuration; this tool does not decide fitment.');
    if (model.drive === 'direct' && Math.abs(ratio - 1) >= 0.001) warnings.push('ASCALON is listed for direct-drive engines, while your entered reduction ratio is not 1. Confirm the actual engine and propeller drive; this tool does not decide fitment.');
    if (modelKey === 'ascalon') warnings.push('ASCALON certification is in progress, not issued; published manual values may remain provisional.');
    if (modelKey === 'excalibur') warnings.push('E-PROPS published material shows EXCALIBUR in tractor applications; pusher fitment needs separate review.');
    if (modelKey === 'glorieuse') warnings.push('GLORIEUSE is an in-flight variable-pitch, three-blade constant-speed family; confirm exact C8/C9 diameter and ROTAX engine eligibility.');
    if (massKnown && !massScope) warnings.push('Measured mass is shown but not compared because the spinner/spacer/hardware scope is not confirmed.');
    const outsideGeared = model.drive === 'geared' && !Number.isFinite(ratio);
    if (outsideGeared) warnings.push('Confirm the drive configuration before comparing.');

    setDl(el('cmp-current'), currentRows);
    setDl(el('cmp-proposed'), proposedRows);
    const measuredBox = el('cmp-user-measured');
    measuredBox.textContent = '';
    const measuredTitle = document.createElement('h4'); measuredTitle.textContent = 'Your optional measured-before data';
    const measuredList = document.createElement('dl'); measuredList.className = 'ep3-cmp-dl';
    const speedReading = Number.isFinite(optBeforeSpeed) ? `${fmt(optBeforeSpeed, 1)} ${speedUnit} (${fmt(toMetric('beforeSpeed', optBeforeSpeed), 1)} km/h)` : 'Not provided';
    const ipsReading = Number.isFinite(optIps) ? `${fmt(optIps, 2)} IPS` : 'Not provided';
    const notes = (el(INPUT_IDS.notes).value || '').trim() || 'Not provided';
    setDl(measuredList, [['Measured before: level speed', speedReading], ['Measured before: vibration', ipsReading], ['Conditions / provenance', notes]]);
    const measuredNote = document.createElement('p'); measuredNote.className = 'ep3-src-note';
    measuredNote.textContent = 'These are user-supplied readings with the conditions/provenance you entered. They are not compared with an E-PROPS factory performance figure; a valid comparison needs the same engine, airframe, load and test conditions.';
    measuredBox.append(measuredTitle, measuredList, measuredNote);
    el('cmp-placeholder').hidden = true;
    el('cmp-source-note').textContent = `Proposed-family source: ${model.source} Tip speed, propeller RPM, swept area and power per swept area are simple calculations from your entered inputs only — not the E-PROPS factory calculator and not an efficiency, thrust, noise, fuel or approval prediction.`;
    const warnBox = el('cmp-warning');
    if (warnings.length) { warnBox.textContent = warnings.join(' '); warnBox.hidden = false; }
    else { warnBox.hidden = true; warnBox.textContent = ''; }
    el('cmp-results').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    return true;
  }

  form.addEventListener('submit', event => { event.preventDefault(); calculate(); });
  form.addEventListener('input', event => {
    const target = event.target;
    if (!target || !target.id) return;
    if (target.getAttribute('aria-invalid') === 'true') {
      target.removeAttribute('aria-invalid');
      const err = el(target.id + '-error'); if (err) err.textContent = '';
    }
  });
  form.addEventListener('change', event => {
    if (event.target && event.target.id === 'cmp-mass-scope') return;
  });
  form.addEventListener('reset', () => {
    window.setTimeout(() => {
      clearErrors();
      const units = unitsSelect.value === 'imperial' ? 'imperial' : 'metric';
      currentUnits = units;
      syncLabels(units);
      if (el('cmp-density')) el('cmp-density').value = units === 'imperial' ? '0.0765' : '1.225';
      setDl(el('cmp-current'), []); setDl(el('cmp-proposed'), []); el('cmp-user-measured').textContent = '';
      el('cmp-placeholder').textContent = 'Enter your current propeller and engine numbers, then choose “Compare inputs”. Unknowns will be shown explicitly.';
      el('cmp-placeholder').hidden = false;
      el('cmp-warning').hidden = true;
      el('cmp-source-note').textContent = 'Proposed-family facts come from E-PROPS published product pages and technical notes; exact model dimensions, hardware and applicability must be confirmed against the current data sheet and engine/airframe instructions. This is not the E-PROPS factory calculator.';
    }, 0);
  });
  // Offline copies (file://) keep the comparison functional but disable the external factory link.
  if (location.protocol === 'file:') {
    const linkWrap = el('cmp-ext-wrap'), offline = el('cmp-ext-offline'), link = el('cmp-factory-link');
    if (linkWrap) linkWrap.hidden = true;
    if (offline) offline.hidden = false;
    if (link) { link.setAttribute('aria-disabled', 'true'); link.tabIndex = -1; link.addEventListener('click', e => e.preventDefault()); }
  }
  syncLabels(currentUnits);
})();

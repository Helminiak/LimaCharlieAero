"""E-PROPS composition renderer (draft).

Renders the E-PROPS dealer hub and the five market pages from the
frozen LCA-EPR-01 schema (2026-12-18). Not yet wired into
render_site/showcase: composition helpers are imported lazily inside
functions to avoid a circular import (compositions may later import
this module). DRAFT ONLY — no build wiring in this card.
"""
import json

from build_common import ROOT, E, safe_link

# ---------------------------------------------------------------------------
# Fixed family table — LCA-EPR-01 frozen schema (2026-12-18).
# Values must match the schema exactly; no invented numbers.
# ---------------------------------------------------------------------------
FAMILIES = {
    'durandal': {
        'name': 'DURANDAL',
        'drive': 'Geared engines (e.g. ROTAX 9-series)',
        'pitch': 'Ground-adjustable',
        'stated': '50–115 kW; 2–5 blades; 120–209 cm; TBO 4,000 h',
        'source': 'E-PROPS data sheet, accessed 2026-12-18; TBO page',
        'status': 'Certified subset: EPGU3 (3-blade, geared only; FAA TCDS P00126IB Rev 0, 2026-11-24)',
    },
    'excalibur': {
        'name': 'EXCALIBUR',
        'drive': 'Geared engines (counter-clockwise)',
        'pitch': 'Ground-adjustable',
        'stated': '50–115 kW; 2–5 blades; 120–194 cm; TBO 4,000 h',
        'source': 'E-PROPS data sheet, accessed 2026-12-18; TBO page',
        'status': 'Certified subset: EPGU3 family scope per manufacturer; configuration review required',
    },
    'glorieuse': {
        'name': 'GLORIEUSE',
        'drive': 'Geared ROTAX 9-series up to 160 hp (185 hp conversion requires E-PROPS contact)',
        'pitch': 'In-flight variable pitch (constant-speed), 3-blade tractor',
        'stated': 'C8 160–190 cm / C9 175–210 cm; max RPM 2,600 (170 cm); weight 4 kg; inertia 2,600 kg·cm²; TBO 2,000 h',
        'source': 'E-PROPS product page, accessed 2026-12-18',
        'status': 'Manufacturer states EASA CS-P certification in progress; pusher variant under development',
    },
    'ascalon': {
        'name': 'ASCALON',
        'drive': 'Direct-drive Lycoming/Continental 100–270 hp (per manufacturer table)',
        'pitch': 'Ground-adjustable, 2 or 3 blades',
        'stated': '183/188/193 cm; max RPM 3,300; website: 6 kg 2-blade / 7 kg 3-blade and 2,500 h inspection interval; manual Rev 01.00: 6.5 kg (190 cm 2-blade), 157/201 kW max power, separate 200 FH / 12-month periodic inspection — provisional, source split',
        'source': 'E-PROPS product page + ASCALON Installation & Maintenance Manual Rev 01.00 (provisional), accessed 2026-12-18; source distinction recorded in SOURCE-REGISTER Q9',
        'status': 'Manufacturer states EASA certification in progress, FAA to follow; not issued — outside P00126IB scope',
    },
    'vorpaline': {
        'name': 'VORPALINE / BELISANDRE',
        'drive': 'Direct-drive Jabiru 80–120 hp / VW (per manufacturer)',
        'pitch': 'Ground-adjustable',
        'stated': 'VORPALINE 3-blade: TBO 2,000 h per manufacturer TBO page; BELISANDRE/CLARENT: no declared TBO; diameters/values not published in fetched sources — ask for current manufacturer data',
        'source': 'E-PROPS product page/TBO page, accessed 2026-12-18',
        'status': 'Under development per E-PROPS; availability and delivery not confirmed',
    },
}

# Ordered market navigation: overview (hub) + five market pages.
MARKETS = [
    {'key': 'e-props-dealer-support', 'market': 'overview', 'label': 'Overview'},
    {'key': 'e-props-light-sport', 'market': 'light-sport', 'label': 'Light Sport'},
    {'key': 'e-props-gyroplanes', 'market': 'gyroplanes', 'label': 'Gyroplanes'},
    {'key': 'e-props-ultralights', 'market': 'ultralights', 'label': 'Ultralights'},
    {'key': 'e-props-experimental', 'market': 'experimental', 'label': 'Experimental'},
    {'key': 'e-props-specialized', 'market': 'specialized', 'label': 'Specialized'},
]

HUB_KEY = 'e-props-dealer-support'
MARKET_KEYS = {m['key'] for m in MARKETS}

# Hub certified-aircraft inquiry path (required caveat, LCA-EPR-01).
HUB_AUTH_PATH = (
    'FAA Type Certificate P00126IB (TDS Rev. 0, 24 November 2026) covers the '
    'DURANDAL EPGU3 three-blade propeller. The TCDS limits it to geared engines; '
    'it must not be operated on direct-drive engines. Approval of the propeller '
    'design is not approval of its installation on a particular aircraft.'
)

# DynaVibe measurement band — owner-attested chronology wording is fixed.
MEASURE_HEADING = 'How we verify an installation'
MEASURE_LABEL = 'LCA measurement-process example'
MEASURE_BEFORE_ID = 'dynavibe-bad-1-27-ips-800'
MEASURE_AFTER_ID = 'dynavibe-good-0-04-ips-800'
MEASURE_BEFORE_CAPTION = 'DynaVibe reading before the work: 1.27 IPS.'
MEASURE_AFTER_CAPTION = (
    'After the same work: 0.04 IPS, an approximately 97% reduction in the measured '
    'IPS reading. The sequence is owner-attested. The aircraft, measurement conditions '
    'and the work between readings are not published here. This is one measured '
    'example, not a promised result, a safety approval or proof of a single cause. '
    'This example is not attributed to a propeller change.'
)
MEASURE_SOURCE_TAG = 'LCA measurement · owner-attested chronology'
MEASURE_SKIP_IDS = {MEASURE_BEFORE_ID, MEASURE_AFTER_ID}


def load_markets(path=None):
    """Load content/eprops-markets.json (frozen five keys) when present.

    Reserved for build wiring in a later card: build.py merges these into
    `pages` before rendering. Kept here so the renderer module owns all
    E-PROPS data loading. Returns {} when the file is absent.
    """
    path = path or (ROOT / 'content' / 'eprops-markets.json')
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding='utf-8'))
    return {k: v for k, v in data.items() if k in MARKET_KEYS}


def src_tag(text):
    """Short source label rendered under/next to a value."""
    return '<span class="eprops-source-tag">' + E(text) + '</span>'


def actions_for(market, site):
    """Market-aware CTA pair: fitment request + call link."""
    return (
        '<div class="actions">'
        f'<a class="button" href="/support-request?topic=eprops&market={E(market)}">'
        'Request a quote or fitment review</a>'
        f'<a class="button secondary" href="tel:{E(site["phone"])}">'
        f'Call {E(site["display_phone"])}</a>'
        '</div>'
    )


def market_nav(current):
    """E-PROPS market navigation; `current` is a market key from MARKETS."""
    items = ''
    for m in MARKETS:
        current_attr = ' aria-current="page" class="current"' if m['market'] == current else ''
        items += f'<a href="{safe_link("/" + m["key"])}"{current_attr}>{E(m["label"])}</a>'
    return '<nav class="eprops-nav" aria-label="E-PROPS markets"><div class="container">' + items + '</div></nav>'


def market_index(pages):
    """Hub index of the five market pages: nav_label + index_line."""
    items = ''
    for key, p in pages.items():
        if not key.startswith('e-props-') or key == HUB_KEY or 'eprops' not in p:
            continue
        e = p['eprops']
        line = f'<p>{E(e.get("index_line", ""))}</p>' if e.get('index_line') else ''
        items += f'<li><a href="{safe_link("/" + key)}"><strong>{E(e["nav_label"])}</strong></a>{line}</li>'
    return '<ul class="eprops-market-index">' + items + '</ul>'


def spec_table(family_ids):
    """Fixed family table; every row carries its source label."""
    rows = ''
    for fid in family_ids:
        f = FAMILIES[fid]
        rows += (
            f'<tr><th scope="row">{E(f["name"])}</th>'
            f'<td>{E(f["drive"])}{src_tag("E-PROPS")}</td>'
            f'<td>{E(f["pitch"])}{src_tag("E-PROPS")}</td>'
            f'<td>{E(f["stated"])}{src_tag("Manufacturer-stated")}</td>'
            f'<td>{src_tag(f["source"])}</td>'
            f'<td>{E(f["status"])}</td></tr>'
        )
    return (
        '<div class="eprops-table-wrap" tabindex="0" role="region" aria-label="E-PROPS family specifications">'
        '<table class="eprops-table">'
        '<caption>E-PROPS family specifications. Values as published by E-PROPS; '
        'verify against current manufacturer data before any fitment decision.</caption>'
        '<thead><tr><th scope="col">Family</th><th scope="col">Drive</th><th scope="col">Pitch</th>'
        '<th scope="col">Stated range &amp; limits</th><th scope="col">Source</th><th scope="col">Status</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div>'
    )


def measure_band(images, heading=MEASURE_HEADING, label=MEASURE_LABEL):
    """Navy DynaVibe BEFORE/AFTER band (hub only)."""
    figures = ''
    for pid, caption in ((MEASURE_BEFORE_ID, MEASURE_BEFORE_CAPTION),
                         (MEASURE_AFTER_ID, MEASURE_AFTER_CAPTION)):
        if pid in images.registry:
            figures += images.figure(pid, caption=caption)
    return (
        '<section class="eprops-measure"><div class="container">'
        f'<p class="eyebrow">{E(label)}</p><h2>{E(heading)}</h2>'
        f'<div class="eprops-pair">{figures}</div>'
        '<ul class="eprops-readouts">'
        '<li><span class="eprops-readout">1.27 IPS</span><span>Before</span></li>'
        '<li><span class="eprops-readout">0.04 IPS</span><span>After</span></li>'
        '<li><span class="eprops-readout">~97%</span><span>Reduction in measured IPS</span></li>'
        '</ul>'
        f'<p>{src_tag(MEASURE_SOURCE_TAG)}</p>'
        '</div></section>'
    )


def cert_path(p):
    """Hub authorization/certified-path section."""
    e = p['eprops']
    heading = e.get('authorization_heading') or 'Authorization'
    text = e.get('authorization') or HUB_AUTH_PATH
    return '<section class="section"><div class="container"><h2>' + E(heading) + '</h2><p>' + E(text) + '</p></div></section>'


def diagram(name, ident=''):
    """Inline SVG diagram template + text equivalent + fixed caption.

    `ident` is appended to the SVG title/desc ids so a page can render
    the same diagram twice (e.g. hero and why section) without duplicate ids.
    """
    text = (ROOT / 'templates' / f'eprops-diagram-{name}.html').read_text(encoding='utf-8')
    base = f'eprops-diagram-{name}'
    if ident:
        for part in ('title', 'desc', 'arrow'):
            text = text.replace(f'{base}-{part}', f'{base}-{part}{ident}')
    return ('<figure class="eprops-diagram">' + text +
            '<figcaption>Illustration · not to scale · not installation data</figcaption></figure>')


def eprops_hero(p, key, images, site):
    """Breadcrumb + hero copy + photo/diagram art."""
    e = p['eprops']
    hub = key == HUB_KEY
    hx = e.get('hub_extra', {})
    if hub:
        crumb = '<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / E-PROPS</nav>'
    else:
        crumb = ('<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/">Home</a> / '
                 '<a href="/e-props-dealer-support">E-PROPS</a> / ' + E(e['nav_label']) + '</nav>')
    heading = hx.get('hero_h1', p['heading']) if hub else p['heading']
    copy = (crumb + f'<p class="eyebrow">{E(e["eyebrow"])}</p><h1>{E(heading)}</h1>'
            f'<p class="lead">{E(p["intro"])}</p>')
    if hub and hx.get('scope_line'):
        copy += f'<p>{E(hx["scope_line"])}</p>'
    copy += '<ul class="eprops-points">' + ''.join(f'<li>{E(x)}</li>' for x in e['hero_points']) + '</ul>'
    copy += actions_for(e['market'], site)
    if e.get('hero_mode') == 'photo' and p.get('hero_id'):
        art = ('<div class="eprops-hero-art">' +
               images.figure(p['hero_id'], 'hero', caption=p.get('hero_caption'), alt=p.get('hero_alt')) +
               '</div>')
    else:
        art = '<div class="eprops-hero-art">' + diagram(e['diagram'], '-hero') + '</div>'
    return f'<section class="interior eprops-hero"><div class="container split"><div>{copy}</div>{art}</div></section>'


def eprops_page(key, p, pages, site, images, actions, cases, notices):
    """Full E-PROPS page composition (hub or market)."""
    from compositions import band, links, details, themed_sections, gallery

    e = p['eprops']
    hub = key == HUB_KEY
    result = eprops_hero(p, key, images, site)
    result += market_nav(e['market'])

    if hub:
        hx = e.get('hub_extra', {})
        result += band(f'<h2>{E(hx.get("market_index_heading", "Find your market"))}</h2>' + market_index(pages))
        result += band(f'<h2>{E(hx.get("why_heading", "Why E-PROPS"))}</h2><ol class="method">' +
                       ''.join(f'<li><h3>{E(w["heading"])}</h3><p>{E(w["text"])}</p></li>' for w in e['why']) +
                       '</ol>', 'sand')
        result += measure_band(images, hx.get('measure_heading', MEASURE_HEADING),
                               hx.get('measure_label', MEASURE_LABEL))
        result += band(f'<h2>{E(hx.get("families_heading", "Propeller families we support"))}</h2>' +
                       spec_table(e['families']))
        result += band('<h2>Assurance process</h2><ol class="rail vertical">' +
                       ''.join(f'<li>{E(s)}</li>' for s in hx.get('assurance_steps', [])) +
                       '</ol>' + (f'<p>{E(hx["dar_faa"])}</p>' if hx.get('dar_faa') else ''), 'sand')
        result += cert_path(p)
        skip = MEASURE_SKIP_IDS | {p.get('hero_id')}
        # Hub gallery shows the first four work/document figures only:
        # the three E-PROPS product-image proofs stay on the market pages.
        work = [i for i in p['proof'] if i['proof_id'] not in skip and i['proof_id'] in images.registry
                and not str(i.get('caption', '')).startswith('E-PROPS product image')]
        if work:
            result += band('<h2>From the work</h2>' + gallery(work[:4], images), 'sand')
        result += band('<h2>Technical details</h2>' + themed_sections(p, site), 'sand')
        result += band('<aside class="limits"><h2>Authorization &amp; limits</h2><p>' + E(e['limits']) + '</p></aside>' +
                       links(e.get('links', [])))
        result += band(actions_for(e['market'], site), 'final')
        return result

    # Market page composition.
    aud = e['audience']
    result += band(
        f'<h2>{E(aud["heading"])}</h2><div class="split text-split"><div>'
        '<p class="eyebrow">Good fit</p><ul class="eprops-points">' +
        ''.join(f'<li>{E(x)}</li>' for x in aud['includes']) + '</ul></div><div>'
        '<p class="eyebrow">Not covered here</p><ul class="eprops-points">' +
        ''.join(f'<li>{E(x)}</li>' for x in aud['excludes']) + '</ul></div></div>')
    result += band('<h2>Why E-PROPS</h2>' +
                   ''.join(details(w, site, f'why-{i + 1}') for i, w in enumerate(e['why'])) +
                   diagram(e['diagram'], '-why'), 'sand')
    result += band('<h2>Propeller families</h2>' + spec_table(e['families']))
    result += ('<section class="eprops-auth"><div class="container"><h2>' +
               E(e['authorization_heading']) + '</h2><p>' + E(e['authorization']) + '</p></div></section>')
    proof = [i for i in p['proof'] if i['proof_id'] != p.get('hero_id')]
    if proof or e.get('evidence_none'):
        block = (gallery(proof, images) if proof else '') + ('<p>' + E(e['evidence_none']) + '</p>' if e.get('evidence_none') else '')
        result += band(f'<h2>{E(e["evidence_heading"])}</h2>' + block, 'sand')
    result += band('<h2>Before you request a quote</h2><ol class="eprops-questions">' +
                   ''.join(f'<li>{E(q)}</li>' for q in e['questions']) + '</ol>')
    result += band('<h2>What to send us</h2><ul class="eprops-checklist">' +
                   ''.join(f'<li>{E(s)}</li>' for s in e['send']) + '</ul>' +
                   actions_for(e['market'], site), 'sand')
    result += band('<aside class="limits"><h2>Authorization &amp; limits</h2><p>' + E(e['limits']) + '</p></aside>' +
                   links(e.get('links', [])))
    result += band(actions_for(e['market'], site), 'final')
    return result
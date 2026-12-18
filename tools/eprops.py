"""E-PROPS campaign pages — P3 creative redesign (draft only).

Chosen direction: "Night Flight" / Concept A — cinematic full-bleed factory
photography in LCA's navy/sand/orange system, product desirability first,
technical evidence second. All factory photographs are E-PROPS manufacturer
images used with owner-stated permission; provenance lives in
content/proof-assets.json and docs/eprops-national-market/ASSET-REGISTER-P3.md.
"""
from build_common import E, safe_link
from image_layouts import RESPONSIVE_WIDTHS

FAMILIES = {
    'durandal': {
        'name': 'DURANDAL & EXCALIBUR',
        'kind': 'Geared engines · Ground-adjustable',
        'image': 'eprops-durandal',
        'blurb': 'Set the pitch on the ground, then go fly. Two to five blades for geared engines from 68 to 156 hp: DURANDAL turns clockwise, EXCALIBUR counterclockwise.',
        'facts': ['Published TBO up to 4,000 h by model', 'Three-blade ground-adjustable ≈2 kg (4.4 lb)', 'Carbon blades with titanium leading edge'],
        'credit': 'Product image · Manufacturer image — E-PROPS',
        'link': '/e-props-light-sport',
        'link_label': 'Light-sport fitment',
    },
    'excalibur': {
        'name': 'EXCALIBUR',
        'kind': 'Geared engines · Counter-clockwise',
        'image': 'eprops-factory-marco',
        'blurb': 'Counter-clockwise ground-adjustable carbon propeller for geared engines, 120–194 cm, two to five blades. Published TBO up to 4,000 h by model.',
        'facts': ['CCW rotation; tractor listings in published E-PROPS material; pusher fitment needs review', 'Published TBO up to 4,000 h by model', 'Configuration review required'],
        'credit': 'Application photo · Manufacturer image — E-PROPS; model not stated',
        'link': '/e-props-light-sport',
        'link_label': 'Market fitment',
    },
    'glorieuse': {
        'name': 'GLORIEUSE',
        'kind': 'ROTAX 9-series · In-flight variable pitch',
        'image': 'eprops-glorieuse-912',
        'blurb': 'Pitch that moves in flight, so climb and cruise stop fighting over one setting. Three-blade constant-speed propeller for geared ROTAX 9-series engines up to 160 hp.',
        'facts': ['Three-blade constant-speed ≈4 kg (8.8 lb)', 'Published TBO 2,000 h', 'EASA CS-P certification in progress; pusher variant under development'],
        'credit': 'Product image · Manufacturer image — E-PROPS',
        'link': '/e-props-light-sport',
        'link_label': 'Light-sport fitment',
    },
    'ascalon': {
        'name': 'ASCALON',
        'kind': 'Lycoming & Continental · Direct drive',
        'image': 'eprops-factory-pena-ascalon',
        'blurb': 'Swept carbon-titanium propeller for direct-drive Lycoming and Continental engines from 100 to 270 hp, on the engine models E-PROPS lists. E-PROPS states EASA certification is in progress, with FAA certification to follow; not issued.',
        'facts': ['Diameters 183, 188 and 193 cm', 'Two or three blades', 'Outside FAA TCDS P00126IB scope'],
        'credit': 'PENA Bilouis with ASCALON · Manufacturer image — E-PROPS',
        'link': '/e-props-experimental',
        'link_label': 'Experimental & direct-drive',
    },
    'vorpaline': {
        'name': 'VORPALINE / BELISANDRE',
        'kind': 'Jabiru / VW direct drive · In development',
        'image': '',
        'blurb': 'VORPALINE (tractor, clockwise) and BELISANDRE (pusher, VW) are listed by E-PROPS as under development. Availability and delivery are not confirmed; VORPALINE three-blade TBO is listed at 2,000 h, BELISANDRE/CLARENT have no declared TBO.',
        'facts': ['Under development per E-PROPS', 'VORPALINE 3-blade TBO 2,000 h listed', 'BELISANDRE/CLARENT: no declared TBO'],
        'credit': '',
        'link': '/e-props-experimental',
        'link_label': 'Experimental & direct-drive',
    },
}

MARKETS = [
    {'key': 'e-props-dealer-support', 'market': 'overview', 'label': 'Overview'},
    {'key': 'e-props-light-sport', 'market': 'light-sport', 'label': 'Light Sport'},
    {'key': 'e-props-gyroplanes', 'market': 'gyroplanes', 'label': 'Gyroplanes'},
    {'key': 'e-props-ultralights', 'market': 'ultralights', 'label': 'Ultralights'},
    {'key': 'e-props-experimental', 'market': 'experimental', 'label': 'Experimental'},
    {'key': 'e-props-specialized', 'market': 'specialized', 'label': 'Specialized'},
    {'key': 'e-props-warranty', 'market': 'warranty', 'label': 'Warranty work'},
]

HUB_KEY = 'e-props-dealer-support'
MARKET_KEYS = {m['key'] for m in MARKETS}

HUB_AUTH_PATH = (
    'FAA Type Certificate P00126IB (TDS Rev. 0, 24 November 2026) covers the '
    'DURANDAL EPGU3 three-blade propeller. The TCDS limits it to geared engines; '
    'it must not be operated on direct-drive engines. Approval of the propeller '
    'design is not approval of its installation on a particular aircraft.'
)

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
MEASURE_SKIP = {MEASURE_BEFORE_ID, MEASURE_AFTER_ID}

P3_HUB = {
    'hero': 'eprops-factory-dova',
    'hero_alt': 'Blue low-wing aircraft with a three-blade black carbon E-PROPS propeller, photographed head-on on grass',
    'hero_eyebrow': 'E-PROPS dealer · Lima Charlie Aero',
    'h1': 'Light is right.',
    'h1_accent': 'Carbon-titanium is why.',
    'hero_lead': 'French-built E-PROPS propellers, matched to your aircraft and engine by a working maintenance shop in North Carolina.',
    'hero_secondary': ('#range', 'See the propellers'),
    'macro': 'eprops-factory-glorieuse-blades',
    'macro_alt': 'E-PROPS GLORIEUSE carbon blades with titanium leading edges shown in three views on grass',
    'macro_caption': 'GLORIEUSE carbon-titanium blades · Manufacturer image — E-PROPS',
    'macro_eyebrow': 'Why carbon, why titanium',
    'macro_h2': 'The propeller is the part you feel.',
    'macro_p': [
        'Every bit of power your engine makes leaves through the blades. Less rotating mass and a profile shaped for your airframe can change how the same engine feels in climb, cruise and cockpit noise.',
        'E-PROPS builds carbon blades with a titanium leading edge in France. The range runs from ground-adjustable DURANDAL and EXCALIBUR for geared engines, to in-flight variable-pitch GLORIEUSE, to ASCALON for direct-drive Lycoming and Continental engines.',
    ],
    'range_eyebrow': 'The range',
    'range_h2': 'Three ways to take the air.',
    'range_intro': 'Start with your engine: geared or direct drive. Then decide how much control you want over pitch.',
    'range_cards': ['durandal', 'glorieuse', 'ascalon'],
    'test': 'eprops-factory-resonator',
    'test_alt': 'Carbon propeller mounted on the E-PROPS RESONATOR torsional vibration test bench',
    'test_eyebrow': 'Inside the E-PROPS factory',
    'test_h2': 'Built and tested like aerospace hardware.',
    'test_intro': 'E-PROPS designs with its LUKY software, then tests on its own benches and flight-test aircraft: RESONATOR, Terminator, a traction bench and ELIAS in-flight data acquisition. That is the engineering behind the propeller you bolt on.',
    'test_reel': [
        ('eprops-factory-pitts-elias', 'ELIAS', 'In-flight data acquisition that takes the test bench flying.', 'Pitts aerobatic aircraft instrumented with ELIAS'),
        ('eprops-factory-traction', 'Traction bench', 'Steel, bolts and a hard pull on the blade roots.', 'E-PROPS traction test bench'),
        ('eprops-factory-terminator', 'Terminator', 'Laser-scanning dimensional inspection on the factory floor.', 'E-PROPS Terminator laser-scanning inspection'),
        ('eprops-factory-elias', 'ELIAS hub', 'Sensors and recorders built into an instrumented propeller hub.', 'ELIAS system in an instrumented propeller hub'),
    ],
    'markets_eyebrow': 'Find your flying',
    'markets_h2': 'What are you pointing at the sky?',
    'markets': [
        ('e-props-light-sport', 'eprops-factory-alto', 'Light Sport', 'S-LSA and E-LSA, from training to touring', 'Red and white light-sport aircraft with E-PROPS propeller'),
        ('e-props-gyroplanes', 'eprops-factory-glorieuse-hangar', 'Gyroplanes', 'Pusher clearance and vibration, reviewed individually', 'White aircraft with E-PROPS carbon propeller in a hangar'),
        ('e-props-ultralights', 'eprops-factory-skyranger-flight', 'Ultralights', 'When every pound counts', 'E-PROPS SkyRanger flight-test aircraft'),
        ('e-props-experimental', 'eprops-factory-ascalon3', 'Experimental', 'Geared or direct drive, built your way', 'High-performance aircraft with E-PROPS ASCALON propeller'),
        ('e-props-specialized', 'eprops-factory-icon', 'Specialized', 'Tugs, motorgliders, trikes and special missions', 'ICON amphibious light aircraft with E-PROPS propeller'),
    ],
    'why_eyebrow': 'Why buy through LCA',
    'why_h2': 'A shop behind the propeller.',
    'why_lead': 'We are an independent E-PROPS dealer that also turns wrenches. Sales and remote fitment support nationwide; hands-on work at KAKH by appointment.',
    'work_eyebrow': 'From our job files',
    'work_h2': 'The part after the photo.',
    'work_social': 'eprops-aircraft-closeup-sky-ranger-1200',
    'work_social_caption': 'LCA work record: installed E-PROPS propeller on a SkyRanger cowling.',
    'final': 'eprops-factory-marco',
    'final_alt': 'Two E-PROPS propeller-equipped aircraft on a mountain airfield',
    'final_h2': 'Tell us what you fly.',
    'final_p': 'Send the aircraft, the engine and what you want to improve. We will come back with the fitment questions that matter.',
}

# Per-market narrative layer: distinct hero, headline, imagery and buying story.
P3_MARKETS = {
    'light-sport': {
        'kicker': 'E-PROPS for light sport · S-LSA and E-LSA',
        'h1': 'Climb, cruise and cockpit noise',
        'h1_accent': 'are propeller decisions.',
        'lead': 'Match a carbon-titanium E-PROPS propeller to your light-sport airframe, engine and mission — with the fitment, documentation and approval path reviewed before you order.',
        'hero': 'eprops-factory-bristell',
        'hero_credit': 'Manufacturer image — E-PROPS · factory application aircraft, model not stated',
        'hero_alt': 'White and red light-sport aircraft with an E-PROPS propeller, photographed over the nose',
        'section_image': 'eprops-factory-skyleader2',
        'section_alt': 'Orange light aircraft with a three-blade E-PROPS propeller parked on grass',
        'section_caption': 'E-PROPS application aircraft · Manufacturer image — E-PROPS; model not stated',
        'why_h2': 'Three things that change how a light sport flies.',
        'range_h2': 'Ground-adjustable, or constant-speed?',
        'range_lead': 'Start with your engine and gearbox. Then choose how much control you want over pitch — and let the paperwork follow the airframe, not the other way round.',
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco', 'glorieuse': 'eprops-factory-glorieuse-hangar'},
        'final_h2': 'Let us look at your light sport.',
        'final_p': 'Send the aircraft model, engine, current propeller and what you want to improve. We start with fitment and the approval path.',
        'proof_extra': [],
    },
    'gyroplanes': {
        'kicker': 'E-PROPS for gyroplanes · Pusher and direct-drive review',
        'h1': 'Behind the pilot,',
        'h1_accent': 'every inch matters.',
        'lead': 'On a gyroplane the propeller shares space with the rotor, mast, keel, tail and the ground at flare. Clearance, rotation direction and vibration get reviewed before diameter or pitch.',
        'hero': 'eprops-factory-ela10-eclipse',
        'hero_credit': 'Manufacturer gallery image — E-PROPS · ELA 10 Eclipse gyroplane; not an LCA installation or fitment claim',
        'hero_alt': 'ELA 10 Eclipse gyroplane with an E-PROPS propeller',
        'section_image': 'eprops-factory-terminator',
        'section_alt': 'E-PROPS Terminator laser-scanning inspection in the factory',
        'section_caption': 'E-PROPS factory inspection · Manufacturer image — E-PROPS',
        'why_h2': 'What a gyroplane asks of its propeller.',
        'range_h2': 'Start with clearance, rotation and loading.',
        'range_lead': 'Gyroplane configurations are reviewed individually. E-PROPS lists DURANDAL and EXCALIBUR for geared applications; both are tractor listings in published E-PROPS material, so pusher fitment needs separate review. Direct-drive pusher options such as CLARENT/BELISANDRE are under development, not released.',
        'family_images': {'durandal': 'eprops-factory-magni-m16', 'excalibur': 'eprops-factory-cavalon'},
        'family_credits': {
            'durandal': 'Application photo · Manufacturer gallery image — E-PROPS; Magni M16 gyroplane, not a fitment claim',
            'excalibur': 'Application photo · Manufacturer gallery image — E-PROPS; Cavalon autogyro, not a fitment claim',
        },
        'final_h2': 'Tell us about your gyroplane.',
        'final_p': 'Send the model, engine, gearbox, propeller diameter and clearance photos. We will tell you what needs checking before a quote.',
        'proof_extra': [],
    },
    'ultralights': {
        'kicker': 'E-PROPS for ultralights & lightweight aircraft',
        'h1': 'Every pound counts.',
        'h1_accent': 'So does every RPM.',
        'lead': 'Part 103 and lightweight aircraft reward low mass and careful diameter choices. The propeller, hub, spinner and bolts all count — and each aircraft’s limitations and rules are checked individually.',
        'hero': 'eprops-factory-spacek-sd1',
        'hero_credit': 'Manufacturer gallery image — E-PROPS · Spacek SD1 lightweight aircraft; not an LCA installation; European lightweight/ultralight category, US Part 103 eligibility not asserted',
        'hero_alt': 'Spacek SD1 lightweight aircraft with an E-PROPS propeller',
        'section_image': 'eprops-factory-bilouis',
        'section_alt': 'White and yellow PENA Bilouis factory flight-test aircraft with a carbon propeller',
        'section_caption': 'E-PROPS flight-test aircraft · Manufacturer image — E-PROPS; factory aircraft, not an LCA installation',
        'why_h2': 'Weight, inertia and diameter are different conversations.',
        'range_h2': 'Light blades for light airframes.',
        'range_lead': 'Published E-PROPS figures put a three-blade ground-adjustable propeller at about 2 kg (4.4 lb). Fit, diameter and drive ratio still decide what your aircraft can use.',
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco'},
        'final_h2': 'Building or flying something light?',
        'final_p': 'Send the aircraft, empty-weight budget, engine and current propeller. We will check the fit and the Part 103 or experimental path.',
        'proof_extra': [],
    },
    'experimental': {
        'kicker': 'E-PROPS for experimental aircraft · Geared & direct drive',
        'h1': 'Built your way.',
        'h1_accent': 'The propeller still has to match.',
        'lead': 'Geared or direct-drive, ground-adjustable or constant-speed: E-PROPS covers the range, and the configuration review makes sure the propeller suits the engine, airframe and operating limitations.',
        'hero': 'eprops-factory-pena-ascalon',
        'hero_credit': 'Manufacturer image — E-PROPS · PENA Bilouis with ASCALON, not an LCA installation',
        'hero_alt': 'PENA Bilouis aerobatic aircraft with an E-PROPS ASCALON direct-drive carbon propeller',
        'section_image': 'eprops-factory-luky',
        'section_alt': 'LUKY software stress-analysis visualisation of carbon plies in a propeller blade section',
        'section_caption': 'LUKY stress analysis · Manufacturer image — E-PROPS',
        'why_h2': 'Experimental means choices. These are the ones that matter.',
        'range_h2': 'From geared aerobatic to big direct drive.',
        'range_lead': 'E-PROPS lists ASCALON for direct-drive Lycoming and Continental engines 100–270 hp, plus DURANDAL, EXCALIBUR and GLORIEUSE for geared ROTAX applications.',
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco', 'glorieuse': 'eprops-glorieuse-916', 'ascalon': 'eprops-factory-ascalon3', 'vorpaline': ''},
        'final_h2': 'Tell us what you built.',
        'final_p': 'Send the airframe, engine, gearbox or direct-drive setup, operating limitations and what you want from the propeller.',
        'proof_extra': [],
        'evidence_feature': {
            'eyebrow': 'From the E-PROPS factory',
            'h2': 'Factory flight-test aircraft.',
            'image': 'eprops-factory-pitts-elias',
            'alt': 'Pitts aerobatic aircraft instrumented with the E-PROPS ELIAS flight-test system',
            'caption': 'Experimental — Pitts aircraft, manufacturer image — E-PROPS',
        },
    },
    'specialized': {
        'kicker': 'E-PROPS for motorgliders, tugs, trikes & special missions',
        'h1': 'Special missions need a propeller',
        'h1_accent': 'matched to the mission.',
        'lead': 'A tug, a motorglider and a weight-shift trike can share an engine and need very different propellers. We review the mission, clearance and approval path before quoting.',
        'hero': 'eprops-factory-icon',
        'hero_credit': 'Manufacturer image — E-PROPS · ICON application aircraft, not an LCA installation',
        'hero_alt': 'ICON amphibious light aircraft with an E-PROPS propeller on the water',
        'section_image': 'eprops-factory-j24c',
        'section_alt': 'Red STOL aircraft with an E-PROPS propeller on grass',
        'section_caption': 'E-PROPS application aircraft · Manufacturer image — E-PROPS; representative factory photo, not a claimed LCA installation',
        'why_h2': 'One engine, three different propeller problems.',
        'range_h2': 'Two families, reviewed configuration by configuration.',
        'range_lead': 'DURANDAL and EXCALIBUR cover geared applications across the specialized fleet; direct-drive options depend on the engine and E-PROPS’s current list.',
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco'},
        'final_h2': 'Describe the mission.',
        'final_p': 'Send the aircraft, engine, typical power setting, propeller clearance and the approvals you work under. We will map the fitment path.',
        'proof_extra': [],
    },
}


P3_WARRANTY = {
    'kicker': 'E-PROPS warranty work · Damage, claim and return',
    'h1': 'When a propeller needs a closer look,',
    'h1_accent': 'the path runs through the factory.',
    'lead': 'Lima Charlie Aero collects the details, organizes the claim with photographs and documentation, and routes it to E-PROPS. The manufacturer evaluates the case and decides. This page shows how that work is documented — not a warranty promise.',
    'hero': 'eprops-blades-box-documents',
    'hero_alt': 'Three sleeved E-PROPS blades beside a shipping carton and customs pouch',
    'hero_credit': 'LCA work record · Sleeved blades, shipping documents and the carton kept together for a return. Packing context only.',
    'journey_eyebrow': 'The warranty journey',
    'journey_h2': 'How a warranty case moves.',
    'journey_intro': 'Five steps, documented as they happen. The manufacturer decides the remedy; we do not promise an outcome.',
    'evidence_eyebrow': 'Redacted records',
    'evidence_h2': 'From a documented propeller return.',
    'limits_h2': 'What this page does not promise.',
}


def warranty_page(key, p, pages, site, images, cases, notices):
    e = p['eprops']
    cfg = P3_WARRANTY
    out = '<div class="ep3 ep3-market ep3-warranty">'
    out += (
        f'<section class="ep3-hero ep3-hero-market">'
        f'<figure class="ep3-hero-media">{fimg(images, cfg["hero"], alt=cfg["hero_alt"], cls="ep3-hero-img", eager=True, sizes="100vw", role="hero")}</figure>'
        f'<div class="ep3-wrap ep3-hero-copy">'
        f'<p class="ep3-crumb"><a href="/">Home</a> / <a href="/e-props-dealer-support">E-PROPS</a> / {E(e["nav_label"])}</p>'
        f'<p class="ep3-eyebrow">{E(cfg["kicker"])}</p>'
        f'<h1>{E(cfg["h1"])} <em>{E(cfg["h1_accent"])}</em></h1>'
        f'<p class="ep3-lead">{E(cfg["lead"])}</p>'
        f'{cta("warranty", site, secondary=("#journey", "See the journey"))}'
        f'<p class="ep3-credit">{E(cfg["hero_credit"])}</p>'
        f'</div></section>'
    )
    out += market_nav('warranty')
    # Journey — reuse the lens-card grid
    journey_cards = ''
    for i, step in enumerate(e.get('journey', [])):
        journey_cards += (f'<article class="ep3-lens-card"><span class="ep3-num">{i + 1:02d}</span><h3>{E(step["title"])}</h3>'
                          f'<p>{E(step["text"])}</p></article>')
    out += (
        f'<section class="ep3-why ep3-why-market ep3-pad" id="journey"><div class="ep3-wrap"><div class="ep3-why-head">'
        f'<p class="ep3-eyebrow">{E(cfg["journey_eyebrow"])}</p><h2>{E(cfg["journey_h2"])}</h2></div>'
        f'<div class="ep3-lenses">{journey_cards}</div>'
        f'<p class="ep3-credit">{E(cfg["journey_intro"])}</p></div></section>'
    )
    # Evidence gallery (warranty proof assets, excluding the hero)
    used = {cfg.get('hero')}
    ev = ''
    for item in p.get('proof', []):
        pid = item['proof_id']
        if pid in used or pid not in images.registry:
            continue
        used.add(pid)
        ev += proof_figure(images, pid, item.get('caption'), 'ep3-doc')
    if ev:
        out += (
            f'<section class="ep3-sand ep3-pad"><div class="ep3-wrap"><p class="ep3-eyebrow">{E(cfg["evidence_eyebrow"])}</p>'
            f'<h2>{E(cfg["evidence_h2"])}</h2><div class="ep3-docs">{ev}</div></div></section>'
        )
    # Limits / honesty — factory decision authority
    out += (
        f'<section class="ep3-auth" id="limits"><div class="ep3-wrap"><p class="ep3-eyebrow">Factory decision authority</p>'
        f'<h2>{E(cfg["limits_h2"])}</h2><p>{E(e.get("limits", ""))}</p>'
        f'{cta("warranty", site, secondary=("/e-props-dealer-support", "All E-PROPS markets"))}</div></section>'
    )
    # Questions & send
    out += (
        f'<section class="ep3-why ep3-pad"><div class="ep3-wrap ep3-split">'
        f'<div><p class="ep3-eyebrow">Before you send a propeller in</p><h2>Good questions to settle first.</h2>'
        f'<ol class="ep3-questions">' + ''.join(f'<li>{E(q)}</li>' for q in e.get('questions', [])) + '</ol></div>'
        f'<div><p class="ep3-eyebrow">What to send us</p><h2>Make the first reply useful.</h2>'
        f'<ul class="ep3-check">' + ''.join(f'<li>{E(s)}</li>' for s in e.get('send', [])) + '</ul>'
        f'{cta("warranty", site, secondary=("#journey", "See the journey"))}</div></div></section>'
    )
    return out + '</div>'


def _srcset(images, src, w):
    cands = [(width, images.assets[src[:-5] + f'-responsive-{width}.webp'])
             for width in RESPONSIVE_WIDTHS if width < w]
    cands.append((w, images.assets[src]))
    return ', '.join(f'{url} {width}w' for width, url in cands)


def fimg(images, subject, alt=None, cls='', eager=False, sizes='(max-width:760px) 100vw, 50vw', role='campaign'):
    """Factory image from the registry with responsive sources and data-subject."""
    rec = images.registry[subject]
    src = rec['asset']
    w, h = images.dimensions[src.removeprefix('assets/')]
    alt = alt if alt is not None else rec['alt']
    priority = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    cands = [(width, images.assets[src[:-5] + f'-responsive-{width}.webp'])
             for width in RESPONSIVE_WIDTHS if width < w]
    cands.append((w, images.assets[src]))
    mobile = [(width, url) for width, url in cands if width <= (352 if role == 'hero' else 640)]
    img = (f'<img class="{cls}" src="{images.assets[src]}" srcset="{_srcset(images, src, w)}" '
           f'sizes="{sizes}" width="{w}" height="{h}" style="object-position:{E(rec.get("focal", "50% 50%"))}" '
           f'alt="{E(alt)}" data-subject="{subject}" data-purpose="{role}" {priority}>')
    if mobile:
        ms = ', '.join(f'{url} {width}w' for width, url in mobile)
        return f'<picture><source media="(max-width:759px)" srcset="{ms}" sizes="100vw">{img}</picture>'
    return img


def proof_figure(images, pid, caption=None, cls='', role='evidence'):
    rec = images.registry[pid]
    cap = caption if caption is not None else rec.get('caption', '')
    if pid.startswith('eprops-factory') and cls == 'ep3-doc':
        cls += ' ep3-doc-factory'
    return (f'<figure class="{cls}">{images.image(pid, role, caption=cap)}'
            f'<figcaption>{E(cap)}</figcaption></figure>')


def cta(market, site, secondary=None, primary_label='Request a quote'):
    href = f'/support-request?topic=eprops&market={E(market)}'
    sec = secondary or ('/contact', 'Contact the shop')
    return (f'<div class="ep3-acts"><a class="ep3-btn ep3-btn-hot" href="{href}">{E(primary_label)}</a>'
            f'<a class="ep3-btn ep3-btn-ghost" href="{E(sec[0])}">{E(sec[1])}</a></div>')


def market_nav(current):
    items = ''
    for m in MARKETS:
        cur = ' aria-current="page" class="current"' if m['market'] == current else ''
        items += f'<li><a href="{safe_link("/" + m["key"])}"{cur}>{E(m["label"])}</a></li>'
    return '<nav class="eprops-nav ep3-nav" aria-label="E-PROPS markets"><ul>' + items + '</ul></nav>'


def spec_table(family_ids):
    rows = ''
    for fid in family_ids:
        f = FAMILIES[fid]
        rows += (
            f'<tr><th scope="row">{E(f["name"])}</th><td>{E(f["kind"])}</td>'
            f'<td>{E(f["facts"][0])}</td><td>{E(f["facts"][2] if len(f["facts"]) > 2 else "")}</td></tr>'
        )
    return (
        '<div class="ep3-table-wrap" tabindex="0" role="region" aria-label="E-PROPS family specifications">'
        '<table class="ep3-table"><caption>E-PROPS family summary. Values as published by E-PROPS; verify against current '
        'manufacturer data before any fitment decision. The certified EPGU3 has its own TCDS limits: TBO 2,000 flight hours '
        'or 84 months and a 4,000-flight-hour life limit.</caption>'
        '<thead><tr><th scope="col">Family</th><th scope="col">Drive / pitch</th><th scope="col">Key fact</th>'
        '<th scope="col">Certification / scope note</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
    )


def family_cards(ids, images, overrides=None, local_anchor=False, credits=None):
    overrides = overrides or {}
    credits = credits or {}
    out = ''
    for fid in ids:
        f = FAMILIES[fid]
        img_id = overrides.get(fid, f['image'])
        media = ''
        if img_id and img_id in images.registry:
            fi = fimg(images, img_id, cls='ep3-frame-img', sizes='(max-width:760px) 100vw, 50vw')
            media = '<div class="ep3-frame-media-wrap"><figure class="ep3-frame-media">' + fi + '</figure></div>'
        facts = ''.join(f'<li>{E(x)}</li>' for x in f['facts'])
        credit_text = credits.get(fid, f['credit'])
        credit = f'<p class="ep3-credit">{E(credit_text)}</p>' if credit_text else ''
        href = '#approval' if local_anchor else safe_link(f['link'])
        label = 'Fitment & approval on this page' if local_anchor else f['link_label']
        out += (
            f'<article class="ep3-frame{(' ep3-dev' if not media else '')}">{media}'
            f'<div class="ep3-frame-copy"><p class="ep3-kind">{E(f["kind"])}</p><h3>{E(f["name"])}</h3>'
            f'<p>{E(f["blurb"])}</p><ul class="ep3-facts">{facts}</ul>{credit}'
            f'<p class="ep3-more"><a href="{href}">{E(label)} →</a></p></div></article>'
        )
    return out


def hub_page(key, p, pages, site, images, cases, notices):
    e = p['eprops']
    hx = e.get('hub_extra', {})
    h = P3_HUB
    out = '<div class="ep3 ep3-hub">'
    # Hero
    out += (
        f'<section class="ep3-hero">'
        f'<figure class="ep3-hero-media">{fimg(images, h["hero"], alt=h["hero_alt"], cls="ep3-hero-img", eager=True, sizes="100vw", role="hero")}</figure>'
        f'<div class="ep3-wrap ep3-hero-copy">'
        f'<p class="ep3-crumb"><a href="/">Home</a> / E-PROPS</p>'
        f'<p class="ep3-eyebrow">{E(h["hero_eyebrow"])}</p>'
        f'<h1>{E(h["h1"])} <em>{E(h["h1_accent"])}</em></h1>'
        f'<p class="ep3-lead">{E(h["hero_lead"])}</p>'
        f'{cta("overview", site, secondary=(h["hero_secondary"][0], h["hero_secondary"][1]))}'
        f'<p class="ep3-credit">Manufacturer image — E-PROPS</p>'
        f'</div></section>'
    )
    out += market_nav('overview')
    # Macro — product benefit first, bright detail image beside text
    out += (
        f'<section class="ep3-macro"><figure class="ep3-macro-media">{fimg(images, h["macro"], alt=h["macro_alt"], cls="ep3-macro-img", sizes="(max-width:760px) 100vw, 50vw")}'
        f'<figcaption class="ep3-tagcap">{E(h["macro_caption"])}</figcaption></figure>'
        f'<div class="ep3-macro-copy"><p class="ep3-eyebrow">{E(h["macro_eyebrow"])}</p><h2>{E(h["macro_h2"])}</h2>'
        + ''.join(f'<p>{E(x)}</p>' for x in h['macro_p']) +
        f'<p class="ep3-credit">E-PROPS manufacturer information · aircraft.e-props.fr/design.php, accessed 18 December 2026</p></div></section>'
    )
    # Range
    cards = ''
    top = h['range_cards'][0]
    rest = h['range_cards'][1:]
    f = FAMILIES[top]
    cards += (
        f'<article class="ep3-leadframe">'
        f'{fimg(images, f["image"], cls="ep3-frame-img", eager=False, sizes="100vw")}'
        f'<div class="ep3-wrap ep3-leadframe-copy"><div><p class="ep3-kind">{E(f["kind"])}</p><h3>{E(f["name"])}</h3></div>'
        f'<div><p>{E(f["blurb"])}</p><ul class="ep3-facts">{ "".join(f"<li>{E(x)}</li>" for x in f["facts"]) }</ul>'
        f'<p class="ep3-credit">{E(f["credit"])}</p><p class="ep3-more"><a href="{safe_link(f["link"])}">{E(f["link_label"])} →</a></p></div></div></article>'
    )
    rest_cards = ''
    for fid in rest:
        ff = FAMILIES[fid]
        rest_cards += (
            f'<article class="ep3-frame ep3-splitframe">{fimg(images, ff["image"], cls="ep3-frame-img", sizes="(max-width:760px) 100vw, 50vw")}'
            f'<div class="ep3-frame-copy"><p class="ep3-kind">{E(ff["kind"])}</p><h3>{E(ff["name"])}</h3><p>{E(ff["blurb"])}</p>'
            f'<ul class="ep3-facts">{ "".join(f"<li>{E(x)}</li>" for x in ff["facts"]) }</ul>'
            f'<p class="ep3-credit">{E(ff["credit"])}</p><p class="ep3-more"><a href="{safe_link(ff["link"])}">{E(ff["link_label"])} →</a></p></div></article>'
        )
    out += (
        f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap ep3-range-head">'
        f'<div><p class="ep3-eyebrow">{E(h["range_eyebrow"])}</p><h2>{E(h["range_h2"])}</h2></div><p>{E(h["range_intro"])}</p></div>'
        f'<div class="ep3-range">{cards}<div class="ep3-duo">{rest_cards}</div></div>'
        f'<div class="ep3-wrap"><p class="ep3-credit">Manufacturer figures: E-PROPS product, data-sheet and TBO pages, accessed 18 December 2026. '
        f'Weight varies with diameter and TBO with model; the certified EPGU3 limits are <strong>TBO 2,000 h or 84 months, life limit 4,000 h</strong>. '
        f'FAA TCDS P00126IB covers the geared-only DURANDAL EPGU3 three-blade propeller; it is not approval of any particular installation. '
        f'<a href="#tech">Technical details</a></p></div></section>'
    )
    # Factory test band
    reel = ''
    for rid, title, text, alt in h['test_reel']:
        reel += (f'<figure class="ep3-reel-item">{fimg(images, rid, alt=alt, cls="ep3-reel-img", sizes="(max-width:760px) 100vw, 33vw")}'
                 f'<figcaption><b>{E(title)}</b>{E(text)}</figcaption></figure>')
    out += (
        f'<section class="ep3-test"><figure class="ep3-test-media">{fimg(images, h["test"], alt=h["test_alt"], cls="ep3-test-img", sizes="100vw")}</figure>'
        f'<div class="ep3-wrap"><div class="ep3-test-top"><div><p class="ep3-eyebrow">{E(h["test_eyebrow"])}</p><h2>{E(h["test_h2"])}</h2></div>'
        f'<p>{E(h["test_intro"])}</p></div><div class="ep3-reel">{reel}</div>'
        f'<p class="ep3-credit">Manufacturer images — E-PROPS. Factory testing is E-PROPS work, not LCA work.</p></div></section>'
    )
    # Market mosaic
    tiles = ''
    for mkey, img, title, line, alt in h['markets']:
        tiles += (f'<a href="{safe_link("/" + mkey)}">{fimg(images, img, alt=alt, cls="ep3-tile-img", sizes="(max-width:760px) 50vw, 33vw")}'
                  f'<span><b>{E(title)}</b>{E(line)} →</span></a>')
    out += (
        f'<section class="ep3-sand ep3-pad" id="markets"><div class="ep3-wrap">'
        f'<p class="ep3-eyebrow">{E(h["markets_eyebrow"])}</p><h2>{E(h["markets_h2"])}</h2>'
        f'<div class="ep3-mosaic">{tiles}</div>'
        f'<p class="ep3-warranty-cta"><a href="{safe_link("/e-props-warranty")}">Propeller damage, a return or a warranty question? Follow the Warranty work page &rarr;</a></p>'
        f'<p class="ep3-credit">Manufacturer images — E-PROPS. Market names help you navigate; they do not state any aircraft&rsquo;s category or eligibility.</p>'
        f'</div></section>'
    )
    # DynaVibe — prominent LCA measurement service, immediately after the market mosaic
    out += (
        f'<section class="ep3-dyna"><div class="ep3-wrap">'
        f'<div class="ep3-dyna-figs">{proof_figure(images, MEASURE_BEFORE_ID, MEASURE_BEFORE_CAPTION, "ep3-dyna-fig")}'
        f'{proof_figure(images, MEASURE_AFTER_ID, MEASURE_AFTER_CAPTION, "ep3-dyna-fig")}</div>'
        f'<div class="ep3-dyna-copy"><p class="ep3-eyebrow">LCA balancing &amp; measurement service · owner-attested chronology</p>'
        f'<h2>We measure, then we write it down.</h2>'
        f'<p><strong>1.27 IPS before the work. 0.04 IPS after the same work &mdash; an approximately 97% reduction in the measured IPS reading.</strong> '
        f'This is an LCA balancing and measurement service, separate from E-PROPS product performance; it is not presented as an E-PROPS propeller comparison. '
        f'The sequence is owner-attested. The aircraft, measurement conditions and the work between readings are not published here. '
        f'This is one measured example, not a promised result, a safety approval or proof of a single cause, and it is not attributed to a propeller change.</p></div></div></section>'
    )
    # Why LCA
    why_items = ''
    short = ['Fitment reviewed first', 'Installation on record', 'Help after the sale']
    for i, w in enumerate(e.get('why', [])):
        why_items += (f'<li><h3>{E(short[i] if i < len(short) else w["heading"])}</h3><p>{E(w["text"])}</p></li>')
    out += (
        f'<section class="ep3-why ep3-pad"><div class="ep3-wrap"><div>'
        f'<p class="ep3-eyebrow">{E(h["why_eyebrow"])}</p><h2>{E(h["why_h2"])}</h2><p class="ep3-lead">{E(h["why_lead"])}</p>'
        f'{cta("overview", site, secondary=("/contact", "Contact the shop"))}</div><ol>{why_items}</ol></div></section>'
    )
    # Work docs
    work = []
    for item in p.get('proof', []):
        pid = item['proof_id']
        if pid in MEASURE_SKIP or pid in {'eprops-durandal', 'eprops-glorieuse-912', 'eprops-glorieuse-916'}:
            continue
        if pid in images.registry:
            work.append(item)
    docs = ''
    for item in work[:4]:
        docs += proof_figure(images, item['proof_id'], item.get('caption'), 'ep3-doc')
    docs += proof_figure(images, h['work_social'], h['work_social_caption'], 'ep3-doc')
    out += (
        f'<section class="ep3-sand ep3-pad"><div class="ep3-wrap"><p class="ep3-eyebrow">{E(h["work_eyebrow"])}</p>'
        f'<h2>{E(h["work_h2"])}</h2><div class="ep3-docs">{docs}</div>'
        f'<div class="ep3-tech" id="tech"><h3>Technical details</h3>'
        f'<details><summary>Family specifications</summary>{spec_table(e.get("families", []))}</details>'
        f'<details><summary>FAA certification: what it covers</summary><p>{E(HUB_AUTH_PATH)} '
        f'Airworthiness limitations for EPGU3: TBO 2,000 flight hours or 84 months; propeller life limit 4,000 flight hours. '
        f'ASCALON is outside this certificate; E-PROPS states its EASA certification is in progress, with FAA certification to follow, not issued.</p></details>'
        f'<details><summary>Authorization, fitment and limits</summary><p>{E(e.get("limits", ""))}</p>'
        f'<p>{E(e.get("authorization", ""))}</p></details>'
        + themed_hub_details(p, site) +
        f'</div></div></section>'
    )
    # Final CTA
    out += (
        f'<section class="ep3-cta"><figure class="ep3-cta-media">{fimg(images, h["final"], alt=h["final_alt"], cls="ep3-cta-img", sizes="100vw")}</figure>'
        f'<div class="ep3-wrap"><h2>{E(h["final_h2"])}</h2><p>{E(h["final_p"])}</p>'
        f'{cta("overview", site, secondary=("/contact", "Contact the shop"))}'
        f'<p class="ep3-credit">Background: Manufacturer image — E-PROPS</p></div></section>'
    )
    return out + '</div>'


def themed_hub_details(p, site):
    """Retain the original hub technical disclosures as optional details."""
    try:
        from compositions import themed_sections
        return themed_sections(p, site)
    except Exception:
        return ''



def market_families(e, cfg, images):
    fams = e.get('families', [])
    released = [x for x in fams if x != 'vorpaline']
    four = ' ep3-four' if len(released) == 4 else ''
    return (
        f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap ep3-range-head">'
        f'<div><p class="ep3-eyebrow">The propellers</p><h2>{E(cfg["range_h2"])}</h2></div><p>{E(cfg["range_lead"])}</p></div>'
        f'<div class="ep3-family-grid{four}">{family_cards(fams, images, cfg.get("family_images", {}), local_anchor=True, credits=cfg.get("family_credits"))}</div>'
        f'<div class="ep3-wrap"><p class="ep3-credit">Manufacturer figures from E-PROPS product, data-sheet, TBO and design pages, accessed 18 December 2026. '
        f'Certified EPGU3 limits: TBO 2,000 h or 84 months, life limit 4,000 h; geared engines only. '
        f'<a href="#tech">Technical details</a></p></div></section>'
    )


def market_page(key, p, pages, site, images, cases, notices):
    e = p['eprops']
    market = e['market']
    cfg = P3_MARKETS[market]
    out = '<div class="ep3 ep3-market">'
    # Hero
    out += (
        f'<section class="ep3-hero ep3-hero-market">'
        f'<figure class="ep3-hero-media">{fimg(images, cfg["hero"], alt=cfg["hero_alt"], cls="ep3-hero-img", eager=True, sizes="100vw", role="hero")}</figure>'
        f'<div class="ep3-wrap ep3-hero-copy">'
        f'<p class="ep3-crumb"><a href="/">Home</a> / <a href="/e-props-dealer-support">E-PROPS</a> / {E(e["nav_label"])}</p>'
        f'<p class="ep3-eyebrow">{E(cfg["kicker"])}</p>'
        f'<h1>{E(cfg["h1"])} <em>{E(cfg["h1_accent"])}</em></h1>'
        f'<p class="ep3-lead">{E(cfg["lead"])}</p>'
        f'{cta(market, site, secondary=("#range", "See the propellers"))}'
        f'<p class="ep3-credit">{E(cfg.get("hero_credit", "Manufacturer image — E-PROPS"))}</p>'
        f'</div></section>'
    )
    out += market_nav(market)
    # Product choice first, then market-specific benefit lenses and fitment scope.
    out += market_families(e, cfg, images)
    # Audience scope
    aud = e['audience']
    out += (
        f'<section class="ep3-sand ep3-pad ep3-scope"><div class="ep3-wrap">'
        f'<p class="ep3-eyebrow">Fitment scope</p><h2>{E(aud["heading"])}</h2>'
        f'<div class="ep3-scope-grid"><div class="ep3-scope-card ep3-good"><h3>Good fit</h3><ul>'
        + ''.join(f'<li>{E(x)}</li>' for x in aud['includes']) +
        f'</ul></div><div class="ep3-scope-card ep3-not"><h3>Not covered here</h3><ul>'
        + ''.join(f'<li>{E(x)}</li>' for x in aud['excludes']) +
        f'</ul></div></div></div></section>'
    )
    # Why / mission lens with section image
    why_cards = ''
    for i, w in enumerate(e.get('why', [])):
        why_cards += (f'<article class="ep3-lens-card"><span class="ep3-num">{i + 1:02d}</span><h3>{E(w["heading"])}</h3>'
                      f'<p>{E(w["text"])}</p></article>')
    section_fig = ''
    if cfg.get('section_image'):
        section_fig = (f'<figure class="ep3-section-fig">{fimg(images, cfg["section_image"], alt=cfg["section_alt"], cls="ep3-section-img", sizes="(max-width:760px) 100vw, 40vw")}'
                       f'<figcaption>{E(cfg["section_caption"])}</figcaption></figure>')
    out += (
        f'<section class="ep3-why ep3-why-market ep3-pad"><div class="ep3-wrap"><div class="ep3-why-head">'
        f'<p class="ep3-eyebrow">What matters on this aircraft</p><h2>{E(cfg["why_h2"])}</h2>{section_fig}</div>'
        f'<div class="ep3-lenses">{why_cards}</div></div></section>'
    )
    # Authorization
    out += (
        f'<section class="ep3-auth" id="approval"><div class="ep3-wrap"><p class="ep3-eyebrow">Approval path</p>'
        f'<h2>{E(e["authorization_heading"])}</h2><p>{E(e["authorization"])}</p>'
        f'{cta(market, site, secondary=("/e-props-dealer-support", "All E-PROPS markets"))}</div></section>'
    )
    # Evidence / proof — or a clean factory feature when configured (Experimental)
    feat = cfg.get('evidence_feature')
    if feat and feat.get('image') in images.registry:
        feat_fig = (f'<figure class="ep3-section-fig">{fimg(images, feat["image"], alt=feat.get("alt", ""), cls="ep3-section-img", sizes="(max-width:760px) 100vw, 40vw")}'
                    f'<figcaption>{E(feat.get("caption", ""))}</figcaption></figure>')
        out += (
            f'<section class="ep3-sand ep3-pad"><div class="ep3-wrap ep3-why-head"><div>'
            f'<p class="ep3-eyebrow">{E(feat.get("eyebrow", "From the factory"))}</p><h2>{E(feat.get("h2", ""))}</h2></div>{feat_fig}</div></section>'
        )
    else:
        ev = ''
        # avoid repeating subjects already shown on this page
        used = {cfg.get('hero'), cfg.get('section_image')}
        used.update(cfg.get('family_images', {}).values())
        for item in p.get('proof', []):
            pid = item['proof_id']
            if pid in used or pid in images.registry and pid == p.get('hero_id'):
                continue
            if pid in images.registry:
                used.add(pid)
                ev += proof_figure(images, pid, item.get('caption'), 'ep3-doc')
        for pid, cap in cfg.get('proof_extra', []):
            if pid not in used and pid in images.registry:
                used.add(pid)
                ev += proof_figure(images, pid, cap, 'ep3-doc')
        ev_block = (f'<div class="ep3-docs">{ev}</div>' if ev else '')
        if e.get('evidence_none'):
            ev_block += f'<p class="ep3-evidence-none">{E(e["evidence_none"])}</p>'
        compact = '' if ev else ' ep3-evidence-compact'
        out += (
            f'<section class="ep3-sand ep3-pad{compact}"><div class="ep3-wrap"><p class="ep3-eyebrow">Records &amp; proof</p>'
            f'<h2>{E(e["evidence_heading"])}</h2>{ev_block}</div></section>'
        )
    # Questions & send
    out += (
        f'<section class="ep3-why ep3-pad"><div class="ep3-wrap ep3-split">'
        f'<div><p class="ep3-eyebrow">Before you ask for a quote</p><h2>Good questions to settle first.</h2>'
        f'<ol class="ep3-questions">' + ''.join(f'<li>{E(q)}</li>' for q in e.get('questions', [])) + '</ol></div>'
        f'<div><p class="ep3-eyebrow">What to send us</p><h2>Make the first reply useful.</h2>'
        f'<ul class="ep3-check">' + ''.join(f'<li>{E(s)}</li>' for s in e.get('send', [])) + '</ul>'
        f'{cta(market, site, secondary=("#range", "Compare families"))}</div></div></section>'
    )
    # Technical details
    links_html = ''
    try:
        from compositions import links
        links_html = links(e.get('links', []))
    except Exception:
        links_html = ''
    out += (
        f'<section class="ep3-sand ep3-pad ep3-tech-section" id="tech"><div class="ep3-wrap"><h2>Technical details</h2>'
        f'<div class="ep3-tech">'
        f'<details><summary>Family specifications</summary>{spec_table(e.get("families", []))}</details>'
        f'<details><summary>Authorization &amp; limits</summary><p>{E(e.get("limits", ""))}</p>{links_html}</details>'
        f'</div></div></section>'
    )
    # Final CTA
    out += (
        f'<section class="ep3-cta ep3-cta-plain"><div class="ep3-wrap"><h2>{E(cfg["final_h2"])}</h2>'
        f'<p>{E(cfg["final_p"])}</p>{cta(market, site, secondary=("/e-props-dealer-support", "Compare all markets"))}</div></section>'
    )
    return out + '</div>'


def eprops_page(key, p, pages, site, images, actions, cases, notices):
    if key == HUB_KEY:
        return hub_page(key, p, pages, site, images, cases, notices)
    if p.get('eprops', {}).get('market') == 'warranty':
        return warranty_page(key, p, pages, site, images, cases, notices)
    return market_page(key, p, pages, site, images, cases, notices)

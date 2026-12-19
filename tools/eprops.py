"""E-PROPS campaign pages — P3 creative redesign (draft only).

Chosen direction: "Night Flight" / Concept A — cinematic full-bleed factory
photography in LCA's navy/sand/orange system, product desirability first,
technical evidence second. All factory photographs are E-PROPS manufacturer
images used with owner-stated permission; provenance lives in
content/proof-assets.json and docs/eprops-national-market/ASSET-REGISTER-P3.md.
"""
from pathlib import Path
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
    {'key': 'e-props-paramotors', 'market': 'paramotors', 'label': 'Paramotors'},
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
    'h1_accent': 'Carbon-titanium is the why.',
    'hero_lead': 'French-built E-PROPS propellers, matched to your aircraft and engine by a working maintenance shop in North Carolina.',
    'hero_secondary': ('#range', 'See the propellers'),
    'range_eyebrow': 'Four families, two drive paths',
    'range_h2': 'Configured to your engine and aircraft.',
    'range_intro': 'DURANDAL and EXCALIBUR are geared ground-adjustable (clockwise / counter-clockwise). GLORIEUSE is geared in-flight variable pitch. ASCALON is direct drive for listed Lycoming and Continental engines, with certification in progress.',
    'range_cards': ['durandal', 'excalibur', 'glorieuse', 'ascalon'],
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
        ('e-props-gyroplanes', 'eprops-factory-ela10-eclipse', 'Gyroplanes', 'Pusher clearance and vibration, reviewed individually', 'Orange ELA 10 Eclipse gyroplane rotor and E-PROPS propeller in close detail'),
        ('e-props-ultralights', 'eprops-factory-savannah', 'Ultralights', 'When every pound counts', 'ICP Savannah S ultralight aircraft in flight with an E-PROPS DURANDAL carbon propeller'),
        ('e-props-paramotors', 'eprops-ppg-beach', 'Paramotors', 'Powered paragliding and wheel-launch PPG', 'Orange-caged paramotor with carbon propeller on a beach'),
        ('e-props-experimental', 'eprops-factory-ascalon3', 'Experimental', 'Geared or direct drive, built your way', 'High-performance aircraft with E-PROPS ASCALON propeller'),
        ('e-props-specialized', 'eprops-factory-icon', 'Specialized', 'Gliders, motorgliders, ICON and special missions', 'ICON amphibious light aircraft with E-PROPS propeller'),
    ],
    'why_eyebrow': 'Why buy through LCA',
    'why_h2': 'A shop behind the propeller.',
    'why_lead': 'We are an independent E-PROPS dealer that also turns wrenches. Sales and remote fitment support nationwide; hands-on work at KAKH by appointment.',
    'work_eyebrow': 'From our job files',
    'work_h2': 'The part after the photo.',
    'work_social': 'eprops-aircraft-closeup-sky-ranger-1200',
    'work_social_caption': 'LCA work record: installed E-PROPS propeller on a SkyRanger cowling.',
    'final': 'eprops-factory-glorieuse-hangar',
    'final_alt': 'E-PROPS aircraft with a carbon propeller in a hangar',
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
        'hero': 'eprops-factory-calidus',
        'hero_credit': 'Manufacturer catalog/gallery image — E-PROPS · AutoGyro Calidus gyroplane; not an LCA installation or fitment claim',
        'hero_alt': 'AutoGyro Calidus gyroplane in flight over a mountain valley with an E-PROPS propeller',
        'section_image': 'eprops-factory-terminator',
        'section_alt': 'E-PROPS Terminator laser-scanning inspection in the factory',
        'section_caption': 'E-PROPS factory inspection · Manufacturer image — E-PROPS',
        'why_h2': 'What a gyroplane asks of its propeller.',
        'range_h2': 'Start with clearance, rotation and loading.',
        'range_lead': 'Gyroplane configurations are reviewed individually. E-PROPS lists DURANDAL and EXCALIBUR for geared applications; both are tractor listings in published E-PROPS material, so pusher fitment needs separate review. Direct-drive pusher options such as CLARENT/BELISANDRE are under development, not released.',
        'family_images': {'durandal': 'eprops-factory-magni-m16', 'excalibur': 'eprops-factory-cavalon'},
        'family_credits': {
            'durandal': 'Gyroplane application context · Manufacturer gallery image — E-PROPS; Magni M16 shown, not a DURANDAL installation or fitment claim',
            'excalibur': 'Gyroplane application context · Manufacturer gallery image — E-PROPS; Cavalon shown, not an EXCALIBUR installation or fitment claim',
        },
        'final_h2': 'Tell us about your gyroplane.',
        'final_p': 'Send the model, engine, gearbox, propeller diameter and clearance photos. We will tell you what needs checking before a quote.',
        'proof_extra': [],
    },
    'ultralights': {
        'kicker': 'E-PROPS · U.S. Part 103 ultralights',
        'h1': 'Part 103 ultralights.',
        'h1_accent': 'Every ounce counts.',
        'lead': 'Lightweight carbon propellers for single-seat trikes and ultralight aircraft. Find a factory-listed option for your exact engine, reduction drive and airframe.',
        'hero': 'eprops-factory-revx-582',
        'hero_credit': 'Evolution REV-X · Rotax 582 and E-PROPS, as pictured in the factory gallery. Manufacturer image, not an LCA installation.',
        'hero_alt': 'Blue-wing Evolution REV-X single-seat weight-shift trike parked on grass',
        'section_image': 'eprops-factory-badland-f3',
        'section_alt': 'White high-wing Badland F3 single-seat aircraft in flight',
        'section_caption': 'Badland F3 · Polini Thor 250 and two-blade E-PROPS, as pictured in the factory gallery. Manufacturer image, not an LCA installation.',
        'why_h2': 'Made for light flying.',
        'range_h2': 'Small-engine propellers, matched to your aircraft.',
        'range_lead': 'The factory paramotor catalog includes lightweight PLUG’n’FLY options. The 68–156 hp Durandal/Excalibur aircraft range is listed separately. We check fitment by engine, drive and airframe before quoting.',
        'family_images': {},
        'family_credits': {},
        'final_h2': 'Building or flying something light?',
        'final_p': 'Send your exact aircraft, engine, reduction drive and current propeller. We will check the factory application before a quote.',
        'proof_extra': [],
    },
    'paramotors': {
        'kicker': 'E-PROPS · Powered paragliding (PPG)',
        'h1': 'Less to carry.',
        'h1_accent': 'More reason to fly.',
        'lead': 'PLUG’n’FLY carbon propellers for foot-launch paramotors and wheeled paratrikes. Start with your exact engine, frame and reduction drive.',
        'hero': 'eprops-ppg-beach',
        'hero_credit': 'Manufacturer photograph — E-PROPS · paramotor equipment',
        'hero_alt': 'Orange-caged backpack paramotor with carbon propeller on a beach',
        'section_image': 'eprops-ppg-wheel',
        'section_alt': 'Orange-caged wheeled paramotor on a grass field',
        'section_caption': 'Manufacturer photograph — E-PROPS · wheeled-launch equipment.',
        'why_h2': 'Made to go light.',
        'range_h2': 'PLUG’n’FLY carbon propellers.',
        'range_lead': 'Fixed-pitch, factory-configured propellers. The right model depends on your engine, drive and frame clearance.',
        'family_images': {},
        'family_credits': {},
        'final_h2': 'Tell us what you fly.',
        'final_p': 'Send the engine, frame, reduction ratio and current propeller. We will check the exact configuration and supply terms before quoting.',
        'evidence_feature': {'image':'eprops-ppg-carbon','h2':'Carbon, where weight matters.','eyebrow':'From the factory','alt':'Close-up of a black carbon propeller blade above sunflowers','caption':'Manufacturer photograph — E-PROPS · carbon propeller detail.'},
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
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco', 'glorieuse': 'eprops-glorieuse-912', 'ascalon': 'eprops-factory-ascalon3', 'vorpaline': ''},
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
        'kicker': 'E-PROPS for gliders, motorgliders & special missions',
        'h1': 'Special missions need a propeller',
        'h1_accent': 'matched to the mission.',
        'lead': 'A glider or motorglider, an ICON amphibious light aircraft and a weight-shift trike can share an engine and need very different propellers. Factory application images here show a glider/motorglider and an ICON A5 in context — not LCA installations, endorsements or fitment claims. We review the mission, clearance and approval path before quoting.',
        'hero': 'eprops-factory-icon-a5',
        'hero_credit': 'Manufacturer gallery image — E-PROPS · ICON A5 (912S) shown with an E-PROPS propeller on the water; aircraft application context, not an LCA installation, endorsement or fitment claim',
        'hero_alt': 'ICON A5 amphibious light aircraft on the water with an E-PROPS propeller',
        'section_image': 'eprops-factory-taurus',
        'section_alt': 'Pipistrel Taurus motorglider on grass with its E-PROPS propeller extended',
        'section_caption': 'Glider/motorglider application context · Manufacturer gallery image — E-PROPS · Pipistrel Taurus (Rotax 503) with E-PROPS propeller; not an LCA installation, endorsement or fitment claim',
        'why_h2': 'One engine, three different propeller problems.',
        'range_h2': 'Two families, reviewed configuration by configuration.',
        'range_lead': 'DURANDAL and EXCALIBUR cover geared applications across the specialized fleet; direct-drive options depend on the engine and E-PROPS’s current list.',
        'family_images': {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-icon'},
        'family_credits': {
            'durandal': 'Product image · Manufacturer image — E-PROPS; DURANDAL product view, not a specialized-aircraft installation or fitment claim',
            'excalibur': 'ICON application context · Manufacturer image — E-PROPS; ICON banner aircraft shown, not an EXCALIBUR installation, endorsement or fitment claim',
        },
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
        + proof_figure(images, 'eprops-blade-damage-closeup-800', p['proof'][0]['caption'], 'ep3-section-fig') +
        f'<div class="ep3-lenses">{journey_cards}</div>'
        f'<p class="ep3-credit">{E(cfg["journey_intro"])}</p></div></section>'
    )
    # Conditional individual-blade return benefit and separate DynaVibe service
    out += (
        '<section class="ep3-sand ep3-pad ep3-warranty-benefit" id="service-benefit"><div class="ep3-wrap">'
        '<p class="ep3-eyebrow">Conditional service benefit</p>'
        '<h2>An individual blade, where the factory authorizes it.</h2>'
        '<p>Depending on the actual serial-specific manufacturer authorization and approved instructions, Lima Charlie Aero can arrange return or replacement of an individual damaged blade rather than shipping the entire propeller assembly. That may reduce shipping cost and time compared with returning the whole assembly; it is not a guaranteed outcome and not an automatic entitlement.</p>'
        '<p>E-PROPS retains factory claim authority. Any return, repair or replacement requires the applicable airworthiness or OEM replacement documentation and approved instructions for your exact propeller. Not every blade is replaceable; this page does not provide a repair procedure or authorize flight with damage. Do not operate with known damage.</p>'
        '<div class="ep3-eng-callout"><p class="ep3-eyebrow">Separate DynaVibe measurement benefit</p>'
        '<p>After the appropriate approved repair or installation, LCA can separately offer DynaVibe dynamic balancing and measurement to document the installed result. This is an independent measurement service, separate from the factory warranty decision and not a guaranteed outcome.</p></div>'
        '</div></section>'
    )
    # Evidence gallery (warranty proof assets, excluding the hero)
    used = {cfg.get('hero'), 'eprops-blade-damage-closeup-800'}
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




def _eng_link(url, label):
    return f'<a class="ep3-ext" href="{safe_link(url)}" rel="noopener" data-external="eprops-factory">{E(label)}</a>'


def eng_fig(images, pid, alt, caption, cls=''):
    return (f'<figure class="ep3-eng-fig {cls}">'
            f'{fimg(images, pid, alt=alt, cls="ep3-eng-img", sizes="(max-width:760px) 100vw, 50vw")}'
            f'<figcaption>{E(caption)}</figcaption></figure>')


ENG_MOI_SVG = '''<figure class="ep3-moi-figure">
<svg viewBox="0 0 760 290" role="img" aria-labelledby="moi-svg-title moi-svg-desc" preserveAspectRatio="xMidYMid meet">
<title id="moi-svg-title">Two propellers of equal mass can have different moments of inertia</title>
<desc id="moi-svg-desc">Left diagram: mass concentrated near the hub and axis of rotation produces a smaller moment of inertia. Right diagram: the same mass placed near the blade tips, farther from the axis, produces a larger moment of inertia.</desc>
<rect width="760" height="290" fill="#0b1d31"/>
<g font-family="Archivo, Arial, sans-serif">
<text x="28" y="34" fill="#f2b134" font-size="14" font-weight="700" letter-spacing="1.5">SAME TOTAL MASS · DIFFERENT DISTRIBUTION</text>
<g transform="translate(195 160)">
<circle r="104" fill="none" stroke="#31506d" stroke-width="2"/>
<line x1="-118" y1="0" x2="118" y2="0" stroke="#52708c" stroke-width="1"/>
<line x1="0" y1="-118" x2="0" y2="118" stroke="#52708c" stroke-width="1"/>
<circle r="7" fill="#f2b134"/>
<circle cx="-42" cy="-20" r="17" fill="#d9531e"/><circle cx="34" cy="-34" r="17" fill="#d9531e"/><circle cx="40" cy="30" r="17" fill="#d9531e"/>
<text x="-10" y="136" fill="#e9eef3" font-size="16" font-weight="700">MASS CLOSE TO THE AXIS</text>
<text x="-10" y="158" fill="#b9c7d4" font-size="14">Shorter distance (r) → smaller MOI contribution</text>
</g>
<g transform="translate(565 160)">
<circle r="104" fill="none" stroke="#31506d" stroke-width="2"/>
<line x1="-118" y1="0" x2="118" y2="0" stroke="#52708c" stroke-width="1"/>
<line x1="0" y1="-118" x2="0" y2="118" stroke="#52708c" stroke-width="1"/>
<circle r="7" fill="#f2b134"/>
<circle cx="-88" cy="-8" r="15" fill="#d9531e"/><circle cx="78" cy="-38" r="15" fill="#d9531e"/><circle cx="66" cy="62" r="15" fill="#d9531e"/>
<line x1="0" y1="0" x2="78" y2="-38" stroke="#f2b134" stroke-width="2" stroke-dasharray="4 4"/>
<text x="-38" y="136" fill="#e9eef3" font-size="16" font-weight="700">MASS NEAR THE TIPS</text>
<text x="-38" y="158" fill="#b9c7d4" font-size="14">Larger distance (r) → larger MOI contribution</text>
</g>
<text x="28" y="274" fill="#9fb2c5" font-size="12">Qualitative illustration only. Exact MOI values come from each propeller's measured/published data and the engine manufacturer's limits.</text>
</g></svg></figure>'''

ENG_MODELS = [
    ('durandal', 'DURANDAL · geared · ground-adjustable'),
    ('excalibur', 'EXCALIBUR · geared · ground-adjustable, CCW'),
    ('glorieuse', 'GLORIEUSE · ROTAX 9-series · in-flight variable pitch'),
    ('ascalon', 'ASCALON · Lycoming / Continental · direct drive (certification in progress)'),
]


def engineering_page(key, p, pages, site, images, cases, notices):
    e = p['eprops']
    base = 'https://aircraft.e-props.fr'
    pdf = base + '/DOCS/PAGES/'
    out = '<div class="ep3 ep3-engineering">'
    # Hero
    out += (
        f'<section class="ep3-hero ep3-hero-market ep3-eng-hero">'
        f'<figure class="ep3-hero-media">{fimg(images, "eprops-factory-resonator", alt="Carbon propeller mounted on the E-PROPS RESONATOR torsional vibration test bench", cls="ep3-hero-img", eager=True, sizes="100vw", role="hero")}</figure>'
        f'<div class="ep3-wrap ep3-hero-copy">'
        f'<p class="ep3-crumb"><a href="/">Home</a> / <a href="/e-props-dealer-support">E-PROPS</a> / Engineering &amp; Technology</p>'
        f'<p class="ep3-eyebrow">E-PROPS engineering · secondary technical guide</p>'
        f'<h1>Engineering you can <em>follow from model to flight.</em></h1>'
        f'<p class="ep3-lead">A cleaner look at how E-PROPS designs, tests and compares propellers — what LUKY models, what the factory benches measure, and what a manufacturer claim can and cannot tell you about your aircraft.</p>'
        f'{cta("engineering", site, secondary=("#compare", "Compare your propeller"))}'
        f'<p class="ep3-credit">Factory image — E-PROPS · RESONATOR torsional test bench, E-PROPS work (not LCA work)</p>'
        f'</div></section>'
    )
    out += market_nav('')
    # Section nav
    out += (
        '<nav class="ep3-wrap ep3-eng-jump" aria-label="Engineering topics"><ul>'
        '<li><a href="#design">Design &amp; LUKY</a></li><li><a href="#testing">Factory testing</a></li>'
        '<li><a href="#method">Flight comparison</a></li><li><a href="#inertia">Weight &amp; inertia</a></li>'
        '<li><a href="#materials">Materials &amp; noise</a></li><li><a href="#compare">Compare propeller</a></li></ul></nav>'
    )
    # 1 Design & LUKY
    out += (
        '<section class="ep3-why ep3-pad" id="design"><div class="ep3-wrap ep3-eng-two">'
        f'<div>{eng_fig(images, "eprops-factory-luky", "LUKY stress analysis of carbon plies in a propeller blade section", "LUKY blade-section stress model · Image — E-PROPS", "ep3-eng-fig-tall")}</div>'
        '<div><p class="ep3-eyebrow">01 · Design philosophy and LUKY</p>'
        '<h2>A propeller is a system, so the design starts with the whole system.</h2>'
        '<p>E-PROPS describes its design problem as a compromise among aerodynamics, mechanics and manufacturing for one engine, airframe and mission. LUKY, the company’s proprietary C++ software developed since 2007 by Jérémie Buiatti and his engineering team, is the model E-PROPS uses to resolve that compromise rather than adapting a single catalogue blade.</p>'
        '<p>The engineering significance is the coupling: a change in blade count, loading, chord, pitch or airfoil changes drag, Reynolds effects, stiffness, resonance and fatigue life at the same time. LUKY links a lifting-line aerodynamic model with a free-wake check, a dynamic beam model for bending and torsion coupled to the engine, and Rainflow-style cycle counting against fatigue test data. The optimisation is evolutionary: candidate propellers are generated, evaluated and evolved across all five blade parameters together.</p>'
        '<ul class="ep3-eng-list"><li><strong>Mission matching:</strong> specifications start from power, torque, thrust, RPM, airframe configuration and required performance.</li>'
        '<li><strong>Manufacturing in the model:</strong> mold, lamination, carbon cutting, foam-core machining and dimensional scan programs are defined alongside the blade shape.</li>'
        '<li><strong>Why it matters to an owner:</strong> the claim is not that any propeller is universally best; it is that the blade can be matched to a specific engine/airframe combination while aiming to stay light, strong and quiet.</li></ul>'
        '<details class="ep3-eng-details"><summary>Deeper detail: how the optimiser and fatigue loop work</summary>'
        '<p>E-PROPS states that LUKY models the complete propeller and hub on a given engine, including vibratory behaviour and fatigue life for piston-engine data such as cylinder count, piston/connecting-rod mass, crankshaft inertia and torsional stiffness, compression ratio and damper response. Blades are designed simultaneously for aerodynamic and mechanical constraints; E-PROPS describes the result as an iterative global optimisation that CAD alone cannot perform.</p>'
        '<p>Source scope: the public technical note describes the method and shows example optimisation and stress images, not the source code, raw validation cases or a model any third party can run independently. We do not reproduce the proprietary software.</p>'
        f'<p>Factory detail: {_eng_link(pdf + "Eprops-LUKY-EN.pdf", "LUKY technical note (PDF)")} · {_eng_link(pdf + "Eprops-design-EN.pdf", "Design of E-PROPS propellers (PDF)")} · {_eng_link(base + "/design.php", "E-PROPS Design page")}</p></details>'
        '</div></div></section>'
    )
    # 2 Testing
    out += (
        '<section class="ep3-eng-test" id="testing"><div class="ep3-wrap">'
        '<p class="ep3-eyebrow">02 · Factory testing and flight data</p>'
        '<h2>Calculations are checked on test benches, then in the air.</h2>'
        '<p class="ep3-lead">E-PROPS publishes an unusual capability for a light-aircraft propeller manufacturer: in-house ground benches, a dimensional scanning system, its own instrumented flight-test aircraft and an onboard data-acquisition system that feeds measured loads back into the design loop. The point is a closed loop between prediction and physical evidence.</p>'
        '<div class="ep3-eng-grid">'
        f'{eng_fig(images, "eprops-factory-terminator", "E-PROPS Terminator laser-scanning system inspecting a carbon propeller component", "Terminator: point-by-point 3D inspection before and after mechanical testing · E-PROPS")}'
        f'{eng_fig(images, "eprops-factory-traction", "E-PROPS traction test bench applying a static load to a propeller", "Traction bench: static thrust validation around a 40-tonne hydraulic cylinder · E-PROPS")}'
        f'{eng_fig(images, "eprops-factory-elias", "ELIAS data-acquisition electronics installed in an instrumented propeller hub", "ELIAS: thrust, torque, pressures, RPM, angles and blade strain recorded in flight · E-PROPS")}'
        f'{eng_fig(images, "eprops-factory-bilouis", "PENA Bilouis aerobatic flight-test aircraft with an E-PROPS propeller", "PENA Bilouis: E-PROPS aerobatic test aircraft · Manufacturer image")}'
        '</div>'
        '<details class="ep3-eng-details ep3-eng-details-dark"><summary>Deeper detail: benches, fleet and the measured-data loop</summary>'
        '<h3>Ground capability</h3>'
        '<ul class="ep3-eng-list">'
        '<li><strong>Terminator:</strong> high-precision laser sensors compare each blade or component with its digital reference geometry, before and after fatigue, vibration or impact testing, to detect dimensional drift.</li>'
        '<li><strong>RESONATOR:</strong> a torsion bar, flywheel, servo-motor and encoder reproduce piston-engine torsional vibration for direct-drive propeller fatigue testing — up to three times measured service levels in the factory note. The stated objective for ASCALON is to demonstrate unlimited service life; that is a test objective, not a released operating limit.</li>'
        '<li><strong>Fatigue bench:</strong> alternating bending reproduces engine torque loads to establish an overhaul interval rather than relying only on calculation; the factory describes its use to support real MTBO/TBO values by model.</li>'
        '<li><strong>Traction bench:</strong> static thrust of a propeller/engine combination is measured to validate design calculations before flight.</li>'
        '<li><strong>SHEEVA:</strong> a high-pressure hydraulic bench validates GLORIEUSE governor, regulator and calculator assemblies against simulated flight conditions.</li>'
        '<li><strong>Bird-impact bench:</strong> E-PROPS built an in-house “chicken gun” to assess blade robustness under representative bird-sized impact during ASCALON development.</li>'
        '</ul>'
        '<h3>Flight-test fleet</h3>'
        '<p>E-PROPS publishes three company aircraft for propeller flight-test campaigns from Sisteron–Vaumeilh (LFNS): a two-seat SkyRanger ultralight for low-speed work (published range 30–190 km/h), a two-seat PENA Bilouis aerobatic aircraft (published VNE 370 km/h / 200 kt) and a four-seat JODEL DR1054 cruise aircraft (published VNE 270 km/h / 146 kt). These are E-PROPS flight-test platforms, not LCA installations or recommendations for your aircraft.</p>'
        f'<div class="ep3-eng-grid ep3-eng-grid-2">{eng_fig(images, "eprops-factory-skyranger-flight", "E-PROPS SkyRanger flight-test ultralight aircraft", "SkyRanger: E-PROPS low-speed flight-test aircraft · Manufacturer image")}'
        f'{eng_fig(images, "eprops-factory-pitts-elias", "Pitts aircraft with E-PROPS ELIAS instrumentation", "Pitts aircraft instrumented with ELIAS · E-PROPS flight-test image")}</div>'
        '<h3>What ELIAS measures</h3>'
        '<p>The onboard data-acquisition system records thrust and torque, temperatures, static and dynamic pressures, engine RPM, engine temperature and manifold pressure, angle of attack and sideslip, and vibratory loads and blade strain at the hub and blade roots. E-PROPS reports thousands of synchronized measurements streamed to an onboard computer and cockpit display, then processed in LUKY. That closes the loop from calculation to installed, flying hardware.</p>'
        '<h3>A configuration-specific case study, not a universal ranking</h3>'
        '<p>In the Lycoming O-360-A1D study linked by E-PROPS, ELIAS recorded 16 channels at 6.5 kHz per channel on an instrumented engine comparing four propellers. The published resonance observations (aluminium ~2350 RPM, wood ~2225 RPM, a five-blade DUC ground-only research propeller ~2625 RPM, and the E-PROPS A42 three-blade ~2250 RPM) belong to that engine/propeller test setup. They are not operating limits or a general claim that one blade count is safest for other installations; they illustrate why torsional behaviour is measured on the actual engine/airframe combination.</p>'
        f'<p>Factory detail: {_eng_link(pdf + "Eprops-tests-EN.pdf", "E-PROPS test facilities technical note (PDF)")} · {_eng_link(base + "/DOCS/RAPPORTS/Experimental%20Torsional%20Vibration%20Analysis%20of%20Different%20Propellers%20on%20a%20Lycoming%20O-360%20Engine.pdf", "Lycoming O-360 torsional study (PDF)")} · {_eng_link(base + "/EP_EASA.php?language=en", "Certifications and service bulletins")}</p>'
        '</details></div></section>'
    )
    # 3 Comparison methodology
    out += (
        '<section class="ep3-sand ep3-pad" id="method"><div class="ep3-wrap ep3-eng-method">'
        '<p class="ep3-eyebrow">03 · Propulsion and flight-comparison methodology</p>'
        '<h2>A valid comparison holds the engine, airframe and conditions constant.</h2>'
        '<p>A propeller has no isolated performance: it turns engine power into thrust together with a specific airframe. The ideal energy/airflow trade-off sets an upper efficiency limit from diameter and power; larger diameter helps low-speed thrust, blade count and chord trade induced drag against friction and Reynolds effects, and higher tip speed moves toward Mach loss and noise. Within that limit the designer shapes loading, chord, pitch and airfoil along the span.</p>'
        '<p>E-PROPS’s published comparison protocol therefore starts with the same engine, airframe, load and atmospheric conditions — and, for ground-adjustable propellers, the same aerodynamic operating point rather than merely the same pitch angle. One setting matches take-off/climb and compares cruise; another matches full-throttle level speed and compares take-off and climb. The relevant outputs are take-off roll, initial climb at the manufacturer’s recommended speed, and cruise speed at a stated fuel flow, alongside weight, vibration, noise, robustness and cost.</p>'
        '<div class="ep3-eng-cols"><div><h3>What a real flight test records</h3><ul class="ep3-eng-list"><li>RPM, IAS/CAS/TAS, manifold pressure, altitude, rate of climb and sideslip.</li><li>Ground pitch, complete propeller weight with spacer/spinner/hardware, and take-off distance measured outside the aircraft.</li><li>Synchronised time-stamped data such as ELIAS provides, not anecdote from different days.</li></ul></div>'
        '<div><h3>Why a model is not an installed result</h3><p>The factory calculator and propulsion notes describe a simplified efficiency model for E-PROPS carbon blades at one matching point, quoted by E-PROPS as approximately ±5%. They do not model mechanical fitment, detailed LUKY aircraft-specific analysis or your actual installation losses. A theoretical efficiency curve is therefore a first screen; measured installed performance needs the controlled protocol above.</p>'
        '<p class="ep3-acts"><a class="ep3-btn ep3-btn-hot" href="#compare">Compare your current propeller</a><a class="ep3-btn ep3-btn-ghost" href="/e-props-dealer-support">E-PROPS overview</a></p></div></div>'
        f'<details class="ep3-eng-details"><summary>Deeper detail: protocol, instrumentation and the official civil calculator</summary>'
        '<p>E-PROPS’s comparative-test note describes setting ground-adjustable pitch at the same engine speed for a given manifold pressure, documenting atmospheric stability and flight symmetry, and analysing measured points at matched conditions. It notes that flight speed, RPM and power define the operating point, and that diameter is constrained by geometry, clearance or tip Mach; the designer aims to approach the theoretical maximum efficiency set by diameter and power.</p>'
        f'<p>The official E-PROPS civil propeller-efficiency calculator can be used for a broad estimate for an E-PROPS carbon propeller. It is a third-party external tool: {_eng_link(base + "/calculator.php", "E-PROPS calculators (civil propeller efficiency tool only)")}. The same page also hosts a drone/eVTOL endurance calculator, which is outside this site’s civil crewed-aircraft scope and is not part of this comparison. Offline drafts from Lima Charlie Aero work without remote transmissions and do not send your inputs anywhere.</p>'
        f'<p>Sources: {_eng_link(pdf + "Eprops-propulsion-EN.pdf", "Propulsion theory (PDF)")} · {_eng_link(pdf + "Eprops-comparative-tests-EN.pdf", "Comparative flight-test protocol (PDF)")} · {_eng_link(pdf + "Eprops-efficiency-EN.pdf", "Efficiency note (PDF)")}</p></details>'
        '</div></section>'
    )
    # 4 Weight vs MOI
    out += (
        '<section class="ep3-why ep3-pad" id="inertia"><div class="ep3-wrap ep3-eng-two">'
        '<div><p class="ep3-eyebrow">04 · Weight and moment of inertia</p>'
        '<h2>Two propellers of the same mass can load an engine very differently.</h2>'
        '<p>Moment of inertia (MOI, published in kg·cm²) measures how mass is distributed about the rotation axis. For the same mass, moving material farther from the axis raises MOI sharply; a heavier hub close to the axis contributes much less than the same mass near a blade tip. Diameter, blade mass and spanwise distribution all change the result.</p>'
        '<p>That matters to the whole powerplant. A piston engine relies on rotating inertia to smooth its power strokes; when the propeller is geared, the gearbox absorbs the torque pulsations, and when it is direct-drive, the crankshaft does. Engine manufacturers therefore publish minimum and maximum acceptable propeller MOI for each engine model. Falling outside that range can affect component life and warranty, so “lighter” is not automatically “correct” — staying inside the engine and airframe manufacturers’ current limits is the controlling requirement.</p>'
        '<p>E-PROPS states that it calculates MOI during design and verifies it on finished propellers, publishing values by model so owners can check the engine manufacturer’s range. As a scoped factory example, its light-propellers note cites a three-blade DURANDAL-3, 170 cm, with titanium leading-edge protection and all screws, at 2.1 kg; that figure cannot be carried to another diameter, hub, spinner, spacer or hardware kit without checking the exact configuration.</p>'
        '<p><strong>LCA observation from its own work:</strong> the low-idle gearbox chatter wear pictured on our <a href="/rotax-gearbox-propeller-vibration">ROTAX vibration page</a> shows why mechanical vibration needs investigating as a system. It is an observed example from one case, not a universal idle limit, diagnosis or propeller approval.</p>'
        '<details class="ep3-eng-details"><summary>Deeper detail: how inertia couples to the gearbox and crankshaft</summary>'
        '<p>E-PROPS’s MOI note explains that the propeller is the largest rotating inertia in the powerplant. Through a reduction gearbox its torque peaks load gearbox internals; on a direct-drive engine they reach the crankshaft and mounting hardware. The same note states that exceeding the engine manufacturer’s range can shorten component life and typically fall outside warranty. Those statements reinforce why MOI must be checked against the current engine manufacturer’s data and the actual installation hardware, not inferred from propeller mass alone.</p>'
        f'<p>Sources: {_eng_link(pdf + "Eprops-MOI-EN.pdf", "E-PROPS moment-of-inertia note (PDF)")} · {_eng_link(pdf + "Eprops-light-EN.pdf", "E-PROPS light-propellers note (PDF)")}. Engine and airframe manufacturers’ current instructions and limitations remain controlling.</p></details>'
        '</div><div>'
        + ENG_MOI_SVG +
        '<div class="ep3-eng-callout"><p class="ep3-eyebrow">Why lower mass is not the whole story</p><p>A light propeller can still be outside an engine’s acceptable MOI range if its mass sits too far from the axis or the exact hardware basis differs. Compare the measured, same-scope MOI and mass against the engine manufacturer’s current range before assuming a weight saving is suitable.</p></div>'
        '</div></div></section>'
    )
    # 5 Materials, efficiency, noise
    out += (
        '<section class="ep3-sand ep3-pad" id="materials"><div class="ep3-wrap ep3-eng-two">'
        '<div><p class="ep3-eyebrow">05 · Materials, efficiency and noise</p>'
        '<h2>Carbon, titanium and process control — with the claim boundaries in view.</h2>'
        '<p>E-PROPS describes carbon braid with continuous fibres between the upper and lower blade surfaces, an epoxy-only matrix with a high carbon-fibre ratio (about 63% in its light-propellers note), and a titanium leading edge that it describes as twice as light as steel or Inconel. It also describes RTM (Resin Transfer Moulding) production for the parts. The engineering reason is stiffness and fatigue resistance per unit mass, with a hard leading edge and controlled repeatability — not a promise that every installation will see the same outcome.</p>'
        '<p>Noise and efficiency are similarly configuration-dependent. E-PROPS’s noise note describes blade-passage line noise and notes that on pusher aircraft a large part of the noise comes from propeller/airframe slipstream interaction, so the same propeller on a different airframe can sound different. Its notes describe blade-count, airfoil and pitch-distribution work and specific concepts and test comparisons in the factory documents. Those results belong to the tested configurations and methods; they do not support a blanket fuel-saving, noise-reduction or service-life guarantee on another aircraft.</p>'
        '<div class="ep3-eng-callout ep3-eng-callout-warn"><p class="ep3-eyebrow">Reading manufacturer claims carefully</p>'
        '<p>Factory marketing pages sometimes use absolute language (“lightest”, certification headlines, broad efficiency or noise figures) that is narrower in the underlying document. For example, E-PROPS states its LUKY/resonator objective for ASCALON is to demonstrate unlimited service life, while ASCALON certification is still in progress and exact manual values remain provisional; the certified EPGU3 three-blade has separate TCDS limits (TBO 2,000 h or 84 months; life limit 4,000 h; geared engines only provided the model meets the TCDS). Always read the exact model data sheet, current manual, certification record and engine/airframe instructions — not a headline.</p></div>'
        '<details class="ep3-eng-details"><summary>Deeper detail: scope of the factory efficiency, materials and noise notes</summary>'
        '<p>E-PROPS’s efficiency note treats propulsive efficiency as the ideal limit set by diameter and engine power, then explains friction and induced drag along a blade whose speed varies from root to tip; low Reynolds number near the root and high Mach number near the tip both degrade airfoil behaviour. Its light-propellers note argues for low mass and inertia but also states that exceeding the engine manufacturer’s MOI limit can shorten life. Its noise note reports concept-specific comparisons against standard propellers (for example, QD2, H2D and scimitar geometries) under stated test conditions; those are factory test claims for those configurations, not universal numbers for your aircraft.</p>'
        '<p>Where factory documents conflict with general marketing wording, use the more specific controlled document and current authority record, and ask before treating any figure as applicable to your installation. This page does not issue operating limits, a service-life determination, a fitment approval or a noise/fuel guarantee.</p>'
        f'<p>Sources: {_eng_link(pdf + "Eprops-light-EN.pdf", "Light propellers (PDF)")} · {_eng_link(pdf + "Eprops-noise-EN.pdf", "Noise note (PDF)")} · {_eng_link(pdf + "Eprops-efficiency-EN.pdf", "Efficiency note (PDF)")} · {_eng_link(pdf + "Eprops-why-EN.pdf", "Why change a propeller (PDF)")} · {_eng_link(base + "/EP_EASA.php?language=en", "Certifications and service bulletins")}</p></details>'
        '</div><div>' + eng_fig(images, 'eprops-factory-glorieuse-blades', 'E-PROPS GLORIEUSE carbon-titanium propeller blades shown in three views on grass', 'Carbon-titanium blades · Manufacturer image — E-PROPS', 'ep3-eng-fig-tall') + '</div></div></section>'
    )
    # 6 Compare section
    model_opts = ''.join(f'<option value="{k}">{E(label)}</option>' for k, label in ENG_MODELS)
    out += (
        '<section class="ep3-compare ep3-pad" id="compare"><div class="ep3-wrap">'
        '<p class="ep3-eyebrow">Civil aircraft propeller comparison · interactive</p>'
        '<h2>Compare your current propeller with a proposed E-PROPS family.</h2>'
        '<p class="ep3-lead">Enter the current propeller and engine data you have. The table separates your inputs from E-PROPS-published family data, calculates simple geometry from your numbers, and leaves unknowns visible. It does not estimate competitor efficiency, approve a fitment or replace the factory calculator or a controlled flight test.</p>'
        '<div class="ep3-compare-grid"><form id="eprops-compare-form" class="ep3-compare-form" novalidate>'
        '<fieldset><legend>1 · Your current propeller and engine</legend>'
        '<div class="ep3-cmp-fields"><div class="ep3-field"><label for="cmp-units">Units</label><select id="cmp-units"><option value="metric">Metric (SI units)</option><option value="imperial">US customary units</option></select></div>'
        '<div class="ep3-field"><label for="cmp-diameter">Current diameter <span data-cmp-unit="diameter">(cm)</span></label><input id="cmp-diameter" name="diameter" type="number" inputmode="decimal" step="any" min="0" required aria-describedby="cmp-diameter-error"><p class="error" id="cmp-diameter-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-blades">Current blade count</label><input id="cmp-blades" name="blades" type="number" inputmode="numeric" step="1" min="1" max="12" required aria-describedby="cmp-blades-error"><p class="error" id="cmp-blades-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-rpm">Engine RPM at the point of interest</label><input id="cmp-rpm" name="engine_rpm" type="number" inputmode="decimal" step="any" min="0" required aria-describedby="cmp-rpm-error"><p class="error" id="cmp-rpm-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-ratio">Reduction ratio (direct drive = 1)</label><input id="cmp-ratio" name="gear_ratio" type="number" inputmode="decimal" step="any" min="0" required aria-describedby="cmp-ratio-error"><p class="error" id="cmp-ratio-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-power">Actual shaft power <span data-cmp-unit="power">(kW)</span></label><input id="cmp-power" name="shaft_power" type="number" inputmode="decimal" step="any" min="0" required aria-describedby="cmp-power-error"><p class="error" id="cmp-power-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-speed">Flight speed at the point of interest <span data-cmp-unit="speed">(km/h)</span></label><input id="cmp-speed" name="flight_speed" type="number" inputmode="decimal" step="any" min="0" required aria-describedby="cmp-speed-error"><p class="error" id="cmp-speed-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-density">Air density <span data-cmp-unit="density">(kg/m³)</span></label><input id="cmp-density" name="air_density" type="number" inputmode="decimal" step="any" min="0" value="1.225" required aria-describedby="cmp-density-error"><p class="error" id="cmp-density-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-type">Current pitch control</label><select id="cmp-type"><option value="unknown">Unknown / not stated</option><option value="ground">Ground-adjustable</option><option value="constant">In-flight variable / constant-speed</option><option value="fixed">Fixed pitch</option><option value="other">Other</option></select></div></div></fieldset>'
        '<fieldset><legend>2 · Optional current measurements (user-supplied)</legend>'
        '<div class="ep3-cmp-fields"><div class="ep3-field"><label for="cmp-mass">Measured installed mass <span data-cmp-unit="mass">(kg)</span> — optional</label><input id="cmp-mass" name="measured_mass" type="number" inputmode="decimal" step="any" min="0" aria-describedby="cmp-mass-error"><p class="error" id="cmp-mass-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-mass-scope"><input id="cmp-mass-scope" name="mass_scope" type="checkbox"> Mass includes spinner, spacer and mounting hardware</label></div>'
        '<div class="ep3-field"><label for="cmp-before-speed">Measured before: level speed <span data-cmp-unit="speed">(km/h)</span> — optional</label><input id="cmp-before-speed" name="before_speed" type="number" inputmode="decimal" step="any" min="0" aria-describedby="cmp-before-speed-error"><p class="error" id="cmp-before-speed-error"></p></div>'
        '<div class="ep3-field"><label for="cmp-before-ips">Measured before: vibration reading (IPS) — optional</label><input id="cmp-before-ips" name="before_ips" type="number" inputmode="decimal" step="any" min="0" aria-describedby="cmp-before-ips-error"><p class="error" id="cmp-before-ips-error"></p></div>'
        '<div class="ep3-field ep3-field-wide"><label for="cmp-before-notes">Conditions / provenance for those measurements — optional</label><input id="cmp-before-notes" name="before_notes" type="text" maxlength="240" placeholder="Engine RPM, load, conditions, date, instrument or source"><p class="error" id="cmp-before-notes-error"></p></div></div></fieldset>'
        '<fieldset><legend>3 · Proposed E-PROPS family</legend>'
        f'<div class="ep3-field"><label for="cmp-model">Proposed family</label><select id="cmp-model" name="proposed_model">{model_opts}</select></div></fieldset>'
        '<p class="ep3-cmp-error" id="cmp-error" role="alert" hidden></p>'
        '<div class="ep3-acts"><button class="ep3-btn ep3-btn-hot" type="submit">Compare inputs</button><button class="ep3-btn ep3-btn-ghost" type="reset">Clear</button></div>'
        '<p class="ep3-credit">All calculations stay in this browser. Nothing is transmitted, saved or sent to E-PROPS or LCA until you choose to start an inquiry.</p>'
        '</form>'
        '<div class="ep3-compare-out" id="cmp-results" aria-live="polite"><h3>Comparison</h3><p class="ep3-cmp-placeholder" id="cmp-placeholder">Enter your current propeller and engine numbers, then choose “Compare inputs”. Unknowns will be shown explicitly.</p><div class="ep3-compare-cols"><section><h4>Your input</h4><dl id="cmp-current" class="ep3-cmp-dl"></dl></section><section><h4>Proposed E-PROPS family</h4><dl id="cmp-proposed" class="ep3-cmp-dl"></dl></section></div><div id="cmp-user-measured"></div><p class="ep3-src-note" id="cmp-source-note">Proposed-family facts come from E-PROPS published product pages and technical notes; exact model dimensions, hardware and applicability must be confirmed against the current data sheet and engine/airframe instructions. This is not the E-PROPS factory calculator.</p><p class="ep3-cmp-warning" id="cmp-warning" hidden></p>'
        '<div class="ep3-eng-callout ep3-eng-callout-mini"><p><strong>Factory calculator:</strong> E-PROPS publishes a separate civil propeller-efficiency tool with its own assumptions (E-PROPS carbon blades, one matching point, approximately ±5% as stated by E-PROPS; it does not cover mechanical fitment or LUKY-level analysis). We do not reproduce factory efficiency figures locally. <span id="cmp-ext-wrap"><a class="ep3-ext" id="cmp-factory-link" href="https://aircraft.e-props.fr/calculator.php" rel="noopener" target="_blank">Open the official E-PROPS civil propeller-efficiency calculator</a></span><span id="cmp-ext-offline" hidden>Factory calculator is online-only; this offline copy does not connect to the internet.</span></p></div>'
        '<div class="ep3-acts"><a class="ep3-btn ep3-btn-hot" href="/support-request?topic=eprops&market=engineering" id="cmp-cta">Request an LCA fitment review</a><a class="ep3-btn ep3-btn-ghost" href="#design">Back to engineering sections</a></div>'
        '<p class="ep3-credit">No automatic model fitment advice, flight approval, weight-and-balance calculation or operating limit is produced here. Take measured numbers and model/engine records to a qualified fitment review.</p></div></div>'
        '<noscript><p class="ep3-credit">The interactive comparison needs JavaScript. The sourced engineering sections above and the official E-PROPS calculator link remain available.</p></noscript>'
        '<details class="ep3-eng-details"><summary>Factory-published family facts used in this comparison</summary><div class="ep3-table-wrap" tabindex="0" role="region" aria-label="E-PROPS family comparison data"><table class="ep3-table"><caption>Scoped E-PROPS family data, 18 December 2026. Ranges vary by model; “confirm” means not published for every configuration here.</caption><thead><tr><th scope="col">Family</th><th scope="col">Drive / pitch</th><th scope="col">Published geometry</th><th scope="col">Mass evidence</th><th scope="col">Certification / TBO scope</th></tr></thead><tbody>'
        '<tr><th scope="row">DURANDAL</th><td>Geared; ground-adjustable; clockwise</td><td>2–5 blades; family range 120–209 cm; 68–156 hp</td><td>Three-blade ground-adjustable ≈2 kg / 4.4 lb example; hardware basis must be confirmed</td><td>Certified EPGU3 three-blade: TBO 2,000 h or 84 months, life 4,000 h; geared only; FAA TCDS P00126IB. Other variants: published TBO up to 4,000 h by model</td></tr>'
        '<tr><th scope="row">EXCALIBUR</th><td>Geared; ground-adjustable; counter-clockwise</td><td>2–5 blades; 120–194 cm; 68–156 hp</td><td>Published by model; exact mass not stated here — confirm</td><td>Published TBO up to 4,000 h by model; tractor listings; pusher needs separate review</td></tr>'
        '<tr><th scope="row">GLORIEUSE</th><td>ROTAX 9-series geared; in-flight variable pitch</td><td>3-blade constant-speed; C8 160–190 cm, C9 175–210 cm; max RPM 2,600 at 170 cm</td><td>≈4 kg / 8.8 lb</td><td>Published TBO 2,000 h; inertia 2,600 kg·cm²; EASA CS-P in progress; pusher variant under development</td></tr>'
        '<tr><th scope="row">ASCALON</th><td>Lycoming / Continental direct drive</td><td>Diameters 183, 188, 193 cm; two or three blades; 100–270 hp</td><td>Published by model; exact mass not stated here — confirm</td><td>Certification in progress, not issued; outside FAA TCDS P00126IB; manual values provisional</td></tr></tbody></table></div></details>'
        '</div></section>'
    )
    # Sources & final CTA
    out += (
        '<section class="ep3-cta"><figure class="ep3-cta-media">{fimg(images, "eprops-factory-glorieuse-hangar", alt="E-PROPS aircraft with a carbon propeller in a hangar", cls="ep3-cta-img", sizes="100vw")}</figure>'
        '<div class="ep3-wrap"><p class="ep3-eyebrow">Practical next step</p>'
        '<h2>Bring the model, engine and numbers to a fitment review.</h2>'
        '<p>Engineering context is a starting point, not an installation approval. Send the aircraft, engine, propeller and records so Lima Charlie Aero can check the fitment and approval path with you.</p>'
        f'{cta("engineering", site, secondary=("/e-props-dealer-support", "All E-PROPS markets"))}'
        '<details class="ep3-eng-details ep3-eng-details-dark"><summary>Primary factory sources behind this page</summary><ul class="ep3-eng-list">'
        f'<li>{_eng_link(base + "/design.php", "E-PROPS Design, LUKY software and testing page")}</li>'
        f'<li>{_eng_link(pdf + "Eprops-LUKY-EN.pdf", "LUKY technical note, August 2026 (PDF)")} · {_eng_link(pdf + "Eprops-design-EN.pdf", "Design of E-PROPS propellers (PDF)")}</li>'
        f'<li>{_eng_link(pdf + "Eprops-tests-EN.pdf", "Test facilities technical note, July 2026 (PDF)")} · {_eng_link(base + "/DOCS/RAPPORTS/Experimental%20Torsional%20Vibration%20Analysis%20of%20Different%20Propellers%20on%20a%20Lycoming%20O-360%20Engine.pdf", "Lycoming O-360 torsional study (PDF)")}</li>'
        f'<li>{_eng_link(pdf + "Eprops-propulsion-EN.pdf", "Propulsion theory (PDF)")} · {_eng_link(pdf + "Eprops-comparative-tests-EN.pdf", "Comparative tests in flight, August 2026 (PDF)")} · {_eng_link(pdf + "Eprops-efficiency-EN.pdf", "Efficiency note (PDF)")}</li>'
        f'<li>{_eng_link(pdf + "Eprops-MOI-EN.pdf", "Propellers and moment of inertia, August 2026 (PDF)")} · {_eng_link(pdf + "Eprops-light-EN.pdf", "Light propellers note (PDF)")}</li>'
        f'<li>{_eng_link(pdf + "Eprops-noise-EN.pdf", "Noise note (PDF)")} · {_eng_link(pdf + "Eprops-why-EN.pdf", "Why change a propeller (PDF)")} · {_eng_link(base + "/EP_EASA.php?language=en", "Certifications and service bulletins")}</li>'
        '</ul><p class="ep3-credit">Accessed 18 December 2026. This page is original LCA technical writing and does not copy factory layouts or run proprietary calculator code. E-PROPS technical documents are manufacturer publications; this summary does not replace them, a current data sheet, OEM instructions or a qualification review.</p></details>'
        f'<p class="ep3-credit">Background: Manufacturer image — E-PROPS</p></div></section>'
    )
    return out + '</div>'



def _srcset(images, src, w):
    cands = [(width, images.assets[src[:-5] + f'-responsive-{width}.webp'])
             for width in RESPONSIVE_WIDTHS if width < w]
    cands.append((w, images.assets[src]))
    return ', '.join(f'{url} {width}w' for width, url in cands)


def fimg(images, subject, alt=None, cls='', eager=False, sizes='(max-width:760px) 100vw, 50vw', role='campaign', mobile_sizes='100vw', mobile_max=640):
    """Factory image from the registry with responsive sources and data-subject."""
    rec = images.registry[subject]
    src = rec['asset']
    w, h = images.dimensions[src.removeprefix('assets/')]
    alt = alt if alt is not None else rec['alt']
    priority = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    cands = [(width, images.assets[src[:-5] + f'-responsive-{width}.webp'])
             for width in RESPONSIVE_WIDTHS if width < w]
    cands.append((w, images.assets[src]))
    mobile = [(width, url) for width, url in cands if width <= (min(352, mobile_max) if role == 'hero' else min(640, mobile_max))]
    img = (f'<img class="{cls}" src="{images.assets[src]}" srcset="{_srcset(images, src, w)}" '
           f'sizes="{sizes}" width="{w}" height="{h}" style="object-position:{E(rec.get("focal", "50% 50%"))}" '
           f'alt="{E(alt)}" data-subject="{subject}" data-purpose="{role}" {priority}>')
    if mobile:
        ms = ', '.join(f'{url} {width}w' for width, url in mobile)
        return f'<picture><source media="(max-width:759px)" srcset="{ms}" sizes="{mobile_sizes}">{img}</picture>'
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
    # Factory test band — directly after the hero (P6 owner flow)
    reel = ''
    for rid, title, text, alt in h['test_reel']:
        reel += (f'<figure class="ep3-reel-item">{fimg(images, rid, alt=alt, cls="ep3-reel-img", sizes="(max-width:760px) 100vw, 33vw")}'
                 f'<figcaption><b>{E(title)}</b>{E(text)}</figcaption></figure>')
    eng_topics = [
        ('#design', 'Design &amp; LUKY', 'How a blade is matched to one engine, airframe and mission.'),
        ('#testing', 'Factory testing &amp; flight comparison', 'Benches, ELIAS and the controlled flight-test method.'),
        ('#inertia', 'Weight &amp; moment of inertia', 'Why mass distribution matters to the powerplant.'),
        ('#materials', 'Materials &amp; noise', 'Carbon, titanium, process and claim limits.'),
    ]
    topic_cards = ''.join(
        f'<a class="ep3-topic-card" href="{safe_link("/e-props-engineering" + anchor)}">'
        f'<b>{title}</b><span>{E(text)}</span></a>'
        for anchor, title, text in eng_topics)
    topic_cards += ('<a class="ep3-topic-card ep3-topic-compare" href="/e-props-engineering#compare">'
                    '<b>Compare your propeller</b><span>Open the interactive comparison with your current propeller and engine data.</span></a>')
    out += (
        f'<section class="ep3-test" id="factory"><figure class="ep3-test-media">{fimg(images, h["test"], alt=h["test_alt"], cls="ep3-test-img", sizes="100vw")}</figure>'
        f'<div class="ep3-wrap"><div class="ep3-test-top"><div><p class="ep3-eyebrow">{E(h["test_eyebrow"])}</p><h2>{E(h["test_h2"])}</h2></div>'
        f'<p>{E(h["test_intro"])}</p></div><div class="ep3-reel">{reel}</div>'
        f'<p class="ep3-credit">Manufacturer images — E-PROPS. Factory testing is E-PROPS work, not LCA work.</p>'
        f'<div class="ep3-eng-topics" aria-label="Engineering &amp; Technology topics"><p class="ep3-eyebrow">Engineering &amp; Technology · five direct paths</p>'
        f'<div class="ep3-topic-grid">{topic_cards}</div>'
        f'<p class="ep3-acts"><a class="ep3-btn ep3-btn-ghost" href="/e-props-engineering">Open Engineering &amp; Technology</a></p></div>'
        f'</div></section>'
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
    # Compact range — concise grouping after the market mosaic (P6 owner flow)
    range_images = {'durandal': 'eprops-durandal', 'excalibur': 'eprops-factory-marco',
                    'glorieuse': 'eprops-glorieuse-912', 'ascalon': 'eprops-factory-pena-ascalon'}
    range_cards = ''
    for fid in h['range_cards']:
        ff = FAMILIES[fid]
        thumb = fimg(images, range_images[fid], cls='ep3-range-thumb', sizes='(max-width:760px) 50vw, 25vw')
        range_cards += (
            f'<a class="ep3-range-card" href="{safe_link(ff["link"])}">'
            f'{thumb}<p class="ep3-kind">{E(ff["kind"])}</p><h3>{E(ff["name"])}</h3>'
            f'<p>{E(ff["blurb"])}</p><span>{E(ff["link_label"])} →</span></a>'
        )
    out += (
        f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap ep3-range-head">'
        f'<div><p class="ep3-eyebrow">{E(h["range_eyebrow"])}</p><h2>{E(h["range_h2"])}</h2></div><p>{E(h["range_intro"])}</p></div>'
        f'<div class="ep3-wrap"><div class="ep3-range-compact">{range_cards}</div>'
        f'<p class="ep3-credit">Manufacturer figures: E-PROPS product, data-sheet and TBO pages, accessed 18 December 2026. '
        f'Weight varies with diameter and TBO with model; the certified EPGU3 limits are <strong>TBO 2,000 h or 84 months, life limit 4,000 h</strong>. '
        f'FAA TCDS P00126IB covers the geared-only DURANDAL EPGU3 three-blade propeller; it is not approval of any particular installation. '
        f'<a href="#tech">Technical details</a> · <a href="/e-props-engineering">Engineering &amp; Technology</a> · <a href="/e-props-engineering#compare">Compare your propeller</a></p></div></section>'
    )
    # DynaVibe — prominent LCA measurement service, after the compact range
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



def ultralight_families(e, cfg, images):
    entries = [
        ('Rotax 447', '40 hp', 'Factory paramotor catalog example', 'https://ppg.e-props.fr/index.php?cPath=1_1083&language=en'),
        ('Rotax 503', '46–50 hp', 'Factory paramotor catalog: single- or dual-carb options', 'https://ppg.e-props.fr/index.php?cPath=1_1190&language=en'),
        ('Polini Thor 250', 'Small two-stroke', 'Factory paramotor catalog: PLUG’n’FLY options', 'https://ppg.e-props.fr/index.php?cPath=1_564&language=en'),
        ('Rotax 582', 'About 65 hp', 'Fitment depends on the airframe and reduction drive', '/support-request?topic=eprops&market=ultralights'),
    ]
    cards = ''.join(f'<article class="ep3-lens-card"><p class="ep3-eyebrow">{E(power)}</p><h3>{E(name)}</h3><p>{E(note)}</p><p><a href="{E(url)}">{E("Ask about your 582 setup" if name == "Rotax 582" else "Paramotor catalog")} →</a></p></article>' for name,power,note,url in entries)
    return (f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap"><p class="ep3-eyebrow">Small-engine fitment</p><h2>{E(cfg["range_h2"])}</h2><p>{E(cfg["range_lead"])}</p>'
            f'<div class="ep3-scope-grid">{cards}</div><p class="ep3-credit">Rotax 503 <a href="https://ppg.e-props.fr/index.php?cPath=1_1137&amp;language=en">single-carb catalog</a> · Larger geared light aircraft: <a href="/e-props-light-sport">Light sport</a>. Catalog links are application examples, not universal compatibility or inventory claims.</p>'
            f'</div></section>')


def paramotor_families(e, cfg, images):
    options = [
        ('Vittorazi Moster 185', 'Check your engine variant, reducer ratio and diameter.', 'https://ppg.e-props.fr/index.php?cPath=1_418&language=en'),
        ('Polini Thor', 'Examples include Thor 250; match your precise model.', 'https://ppg.e-props.fr/index.php?cPath=1_564&language=en'),
        ('Miniplane Top 80', 'Different reduction ratios have dedicated factory listings.', 'https://ppg.e-props.fr/index.php?cPath=1_726&language=en'),
    ]
    cards = ''.join(f'<article class="ep3-lens-card"><p class="ep3-eyebrow">Factory application</p><h3>{E(name)}</h3><p>{E(note)}</p><a href="{E(url)}">Factory catalog →</a></article>' for name,note,url in options)
    return (f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap"><p class="ep3-eyebrow">Paramotor propellers</p><h2>{E(cfg["range_h2"])}</h2><p>{E(cfg["range_lead"])}</p>'
            f'<div class="ep3-lenses ep3-ppg-grid">{cards}</div><p class="ep3-credit">Factory examples, not universal fitment or U.S. stock claims. <a href="https://ppg.e-props.fr/index.php?cPath=1&amp;language=en">Other engines in the manufacturer catalog</a>.</p></div></section>')


def market_families(e, cfg, images):
    if e.get('market') == 'ultralights':
        return ultralight_families(e, cfg, images)
    if e.get('market') == 'paramotors':
        return paramotor_families(e, cfg, images)
    fams = e.get('families', [])
    released = [x for x in fams if x != 'vorpaline']
    four = ' ep3-four' if len(released) == 4 else ''
    return (
        f'<section class="ep3-sand ep3-pad" id="range"><div class="ep3-wrap ep3-range-head">'
        f'<div><p class="ep3-eyebrow">The propellers</p><h2>{E(cfg["range_h2"])}</h2></div><p>{E(cfg["range_lead"])}</p></div>'
        f'<div class="ep3-family-grid{four}">{family_cards(fams, images, cfg.get("family_images", {}), local_anchor=True, credits=cfg.get("family_credits"))}</div>'
        f'<div class="ep3-wrap"><p class="ep3-credit">Manufacturer figures from E-PROPS product, data-sheet, TBO and design pages, accessed 18 December 2026. '
        f'Certified EPGU3 limits: TBO 2,000 h or 84 months, life limit 4,000 h; geared engines only. '
        f'<a href="#tech">Technical details</a> · <a href="/e-props-engineering">Engineering &amp; Technology</a> · <a href="/e-props-engineering#compare">Compare your propeller</a></p></div></section>'
    )


def market_page(key, p, pages, site, images, cases, notices):
    e = p['eprops']
    market = e['market']
    cfg = P3_MARKETS[market]
    market_class = f' ep3-market-{market}' if market in ('ultralights', 'paramotors') else ''
    out = f'<div class="ep3 ep3-market{market_class}">'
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
    scope_section = (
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
    why_section = (
        f'<section class="ep3-why ep3-why-market ep3-pad"><div class="ep3-wrap"><div class="ep3-why-head">'
        f'<p class="ep3-eyebrow">What matters on this aircraft</p><h2>{E(cfg["why_h2"])}</h2>{section_fig}</div>'
        f'<div class="ep3-lenses">{why_cards}</div></div></section>'
    )
    out += why_section + scope_section if market in ('ultralights', 'paramotors') else scope_section + why_section
    # Authorization
    out += (
        f'<section class="ep3-auth" id="approval"><div class="ep3-wrap"><p class="ep3-eyebrow">Approval path</p>'
        f'<h2>{E(e["authorization_heading"])}</h2><p>{E(e["authorization"])}</p>'
        + ('<p class="ep3-credit"><a href="https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-103/subpart-A/section-103.1">FAA Part 103 requirements</a> · <a href="https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-103/subpart-A/section-103.7">Certification and registration exemptions</a></p>' if market == 'ultralights' else '') +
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
        + (f'<details><summary>Family specifications</summary>{spec_table(e.get("families", []))}</details>' if market not in ('ultralights', 'paramotors') else '') +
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
    if p.get('eprops', {}).get('market') == 'engineering':
        return engineering_page(key, p, pages, site, images, cases, notices)
    return market_page(key, p, pages, site, images, cases, notices)

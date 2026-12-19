# E-PROPS national market — P3 creative rework review packet (DRAFT ONLY)

> **DRAFT ONLY — not deployed, merged, advertised or published.** No production release, DNS change, public preview deployment, external contact, purchase, spend or live form submission has occurred or is authorized by this packet. A future release requires independent exact-SHA sign-off and separate explicit owner permission.

- **Branch:** `feat/eprops-national-market-draft`
- **Baseline:** `1a8576973d4ad5d1a7e15990461771025f6a9d58`
- **Rejected previous draft (preserved in history, not accepted visually/marketing):** `d63715d515c30833ec9abb640312cc2a809e0769` — owner feedback comment 2026-12-18 08:49 ET: visually flat, template-like, did not flow like LCA, insufficient product pull from E-PROPS France. All original files, review packet and test history remain available at that commit and in `../review/`.
- **P3 implementation candidate and capture HEAD:** `89fbf3ce862a0afe9cdd76bbfa09c1bf4de8ac7a` (code/content tested; includes all visual-QA corrective rounds and a final punctuation fix from marketing QA). Screenshots, folds, contact sheets and manifest were captured from a clean checkout at this commit; the review-artifact commit on top adds only review files and packet/test text.
- **Review verdicts:** independent marketing and engineering QA recorded on the owner coordination record; P3 visual sign-off remains the owner's call.

## 1. What changed and why it is meaningfully better

P3 replaces the P2 beige card-and-table layout with a **premium aerospace campaign** ("Night Flight") built as a bespoke extension of the existing Lima Charlie Aero site:

1. **Product desirability first.** Each route opens with a full-bleed E-PROPS factory photograph, oversized Archivo headline, short promise, one orange primary action and a high-contrast market navigation strip. The hub hero is a front-on E-PROPS-equipped aircraft in LCA navy with an amber benefit line; the Light Sport, Gyroplanes, Ultralights, Experimental and Specialized pages each have a distinct factory image and benefit-led narrative.
2. **Authentic manufacturer material.** Nineteen factory-owned photographs from `aircraft.e-props.fr` (aircraft applications, carbon-titanium blade detail, RESONATOR torsional rig, Terminator laser cell, traction bench, ELIAS instrumented flight test, LUKY stress analysis) replace the previous small stock/pool feel. Every photograph is labeled "Manufacturer image — E-PROPS"; factory testing is explicitly E-PROPS work, not LCA work. Third-party gallery photos (`images/aeronefs/a/...`) were excluded because their rights are not established. Provenance/rights: `ASSET-REGISTER-P3.md`.
3. **Flows like LCA.** Dark embossed header/hero, sand/white/navy alternation, orange pill CTAs, full-width photo bands, bold display type, white card pauses and dark final CTA mirror the existing LCA home/services/our-work rhythm instead of reading as a separate beige template.
4. **Benefit before compliance.** The top five-figure specification ribbon from the concept is gone; product facts (≈2 kg ground-adjustable, ≈4 kg constant-speed, TBO by model, carbon/titanium) sit beside the product families and factory story. Generic tables, FAA TCDS details, authorization wording and limits sit in accessible `<details>` at the bottom; DynaVibe is a compact dark evidence strip with qualifiers adjacent.
5. **Distinct market buying stories.** Each market page has its own hero image, headline, lead, scope ("Good fit / Not covered here"), three market-specific engineering lenses drawn from the claim register, family subset and photos, approval-path heading, evidence, buying questions and CTA context. No two routes share the same hero image or headline.
6. **CTA and mobile first fold.** Every primary CTA links directly to `/support-request?topic=eprops&market=<market>` (no scroll-to-quote), with the market context select editable/clearable. At 390 px the H1, lead, primary CTA and both market-navigation rows are visible before scroll on all six routes (hub H1 top 369px, CTA 564px, first market link 649px in an 844px viewport; last nav link bottom ≤839px). At 1440×900 the hub shows H1, CTA and all six market links in the first fold (H1 364px, CTA 644px, market link 765px).

## 2. Creative process — two rendered concepts, independent critique, chosen direction

Two actual rendered concept sites were built in isolated scratch (not prose), responsive at 1440 and 390, with real factory photography and approved claims:
- **Concept A — "Night Flight"**: dark cinematic full-bleed photographic campaign in LCA navy/sand/orange.
- **Concept B — "The Propeller Issue"**: bright editorial magazine, oversized typography and staggered photo spreads.
Rationale and renders remain in the campaign's private coordination record outside this repository; only owner-facing artifacts are committed here.

**Codex independent design critique (read-only, images + HTML/CSS):** chose **A**, scored A/B — product desirability 8/7, LCA brand & flow 9/6, authentic visual quality 8/7, distinct market relevance 7/6, benefit-first hierarchy 7/7, CTA discoverability 8/6, desktop/mobile execution 8/5, accessibility/portability 7/7 — and listed six required fixes before production. **Claude** authored both concepts as creative lead; the final implementation applied Codex's fixes:
1. *More light on product:* bright carbon/titanium blade detail beside copy early; hero gradient lightened at right.
2. *Move specification strip later:* removed top figure ribbon; model-specific facts beside products, detailed numbers in technical details; TBO/life-limit distinction stated adjacent.
3. *Distinct market narratives:* bespoke hero/headline/lead/lens/family/photo sets per route.
4. *Quote actions start a request:* every primary CTA goes directly to the market-aware support form; mobile labels stay on one line.
5. *Tighten rhythm:* bright/sand bands between dark photographic chapters; DynaVibe compact and adjacent to decision content.
6. *Integration/responsive QA:* renderer-managed responsive assets, LCA tokens, light/dark focus styles, 46-route axe/browser tests, intermediate widths, mocked form path.
**First visual-QA corrective round (after independent review of the first P3 renders):** Claude and Codex both returned CHANGES_REQUIRED on the initial P3 capture. Fixes applied before the final candidate: scoped image sizing so family/macro/hero media cannot spill over copy (with an automated contained-media assertion); white/amber foreground on the DURANDAL lead frame and readable mosaic labels; family grid aligned to the page gutter; products moved ahead of the long technical narrative on market pages; development family card made a full-width navy block; compact evidence bands where no LCA installation is published; evidence notes reconciled to factory-image provenance (Ultralights no longer claims the top photo is LCA work; Experimental/ASCALON and Gyroplanes captions corrected; EXCALIBUR pusher note clarified); mobile hero geometry tightened so all six market tabs sit inside the 390px fold on every route; adaptive mobile picture sources reduced hub mobile LCP from 2492 ms into the 1500–1740 ms range (Lighthouse performance 100, gate PASS).

**Second visual-QA corrective round:** independent round-2 review still found the hub DURANDAL overlay unreadable (copy squeezed by an unhandled `<picture>` wrapper; white product photo behind white text), the hub duo touching viewport edges with mismatched media heights, the Experimental grid orphaning a card, generic family links pointing away from each market page, residual tractor wording on the Gyroplanes page, and a factory evidence photo cropped to sky. Fixes: both hub frames rebuilt as deliberate split image/copy panels (copy always on navy, product on white; stacked on mobile); picture wrappers sized explicitly across hero/macro/reel/cards; duo given page gutters and equal media rows; released Experimental families balanced 2×2 with the VORPALINE development card full-width; market family links now target that page’s `#approval` section with matching labels; Gyroplanes range lead and EXCALIBUR fact state tractor-only listings and require separate pusher review; factory evidence photos centered; capture now also asserts readable copy width, hub gutters and mobile nav fold.

**Third visual-QA corrective round:** fresh round-3 review confirmed the split frames, gutters, 2×2 grid, local anchors and crop fixes, but found (a) the hub factory reel’s `<picture>` inherited the global 100% height, detaching/overlapping captions and the section credit, (b) mosaic labels pushed right by an in-flow picture wrapper, and (c) a remaining Gyroplanes lens/caption sentence still saying E-PROPS lists both families for tractor and pusher installations, plus an internal-sounding “fetched sources” phrase in page copy. Fixes: reel pictures are auto-height so images, captions and credit stay in normal flow (asserted); mosaic picture is absolutely positioned and labels are left-aligned (asserted); the Gyroplanes lens and DURANDAL caption now state tractor applications with separate pusher review, using page-facing “published E-PROPS material” wording. Added a hub hero preload in the document head for mobile/desktop responsive sources; final tree Lighthouse PASS 18 runs (min 99, accessibility 100 throughout; hub mobile 100, LCP 1215 ms; desktop 100, LCP 548 ms), unchanged 1.8 s gate.

Claim corrections from critique applied: qualified TBO-by-model and EPGU3 limits/life limit; attributed ASCALON "EASA in progress, FAA to follow; not issued"; removed takeoff-performance implication from Light Sport headline; removed oversimplified inertia claim; DynaVibe qualifiers adjacent and no propeller attribution; removed "fully documented"/"approval path sorted" language.

## 3. Routes

| Route | P3 hero / narrative |
|---|---|
| `/e-props-dealer-support` | Full-bleed factory aircraft hero "Light is right. Carbon-titanium is why."; carbon/titanium macro; three-family range; factory test band; market mosaic; LCA support; DynaVibe; job-file records; technical details |
| `/e-props-light-sport` | "Climb, cruise and cockpit noise are propeller decisions." — S-LSA/E-LSA paperwork path, DURANDAL/EXCALIBUR vs GLORIEUSE |
| `/e-props-gyroplanes` | "Behind the pilot, every inch matters." — clearance, rotation, vibration, pusher/direct-drive fitment; no fabricated gyroplane work photos |
| `/e-props-ultralights` | "Every pound counts. So does every RPM." — Part 103 weight budget, inertia vs mass, diameter/drive ratio |
| `/e-props-experimental` | "Built your way. The propeller still has to match." — operating limitations, ASCALON direct-drive, LUKY/ELIAS evidence |
| `/e-props-specialized` | "Special missions need a propeller matched to the mission." — tugs, motorgliders, trikes and one-off configurations |

All six routes render at 46 total pages; legacy `/e-props-usa-dealer-support` 301 remains intact; non-E-PROPS pages unchanged.

## 4. Preserved content, claims, rights and form safeguards

- Claim/source register preserved in `SOURCE-REGISTER.md` with new factory entries SRC-30..SRC-33 and campaign claim CP-P1; technical limitations retained (TCDS P00126IB Rev 0 EPGU3 geared only, no blanket installation approval; ASCALON certification in progress/not issued, provisional manual values; GLORIEUSE CS-P in progress, pusher variant under development; VORPALINE/BELISANDRE under development, TBO distinction).
- LCA dealer identity: independent E-PROPS dealer; banned E-PROPS USA / exclusive / sole / official-national-distributor phrases fail static verification. No fabricated LCA installations, outcomes or testimonials.
- Factory imagery and owner-stated manufacturer permission recorded per image in `ASSET-REGISTER-P3.md`; new images registered `CLEARED` in `content/proof-assets.json` with metadata-stripped WebP sources; 73 proof subjects rendered (54 original + 19 factory images), exact coverage enforced by `verify_static.py` (cap updated from 55 to 80, equality unchanged).
- DynaVibe remains owner-attested 1.27 IPS before → 0.04 IPS after the same work (~97% reduction in measured IPS), with aircraft/conditions/work not published, no guarantee/safety approval/causal proof and no propeller attribution; wording reconciled across hub, proof metadata and the ROTAX vibration page from P2 remains.
- Support form unchanged except P2's accessible visible market select (Overview/Light Sport/Gyroplanes/Ultralights/Experimental/Specialized/Not specified), synced with the E-PROPS topic and clearable; mocked Formspree only. Existing support/phone paths preserved.

## 5. Owner review artifacts (in branch)

- `docs/eprops-national-market/review-p3/index.html` — self-contained gallery; links all screenshots, folds, contact sheets, manifest, assertions.
- `docs/eprops-national-market/review-p3/screenshots/` — 27 full-page JPEGs (1440/390/768 all six routes; 1024/375/320 hub + light sport + specialized).
- `docs/eprops-national-market/review-p3/folds/` — 12 first-fold JPEGs (1440 and 390 for all six).
- `docs/eprops-national-market/review-p3/first-fold-comparison-1440.jpg` and `-390.jpg` — readable side-by-side first folds: existing LCA home, preserved rejected P2 hub, new P3 hub, new P3 Light Sport. (A private comparison including E-PROPS France is retained in the campaign coordination record, not committed here.)
- `docs/eprops-national-market/review-p3/overview-1440.jpg` and `overview-390.jpg` — six-page contact sheets.
- `docs/eprops-national-market/review-p3/capture-manifest.json` — capture HEAD, timestamps, per-file dimensions/SHA-256, assertions, fold metrics, mocked form test, zero failures.
- `docs/eprops-national-market/review-p3/TEST-EVIDENCE.md` — actual commands/exits/results for build, static, browser/axe, auxiliary, features, publication, performance and capture.

## 6. Open owner decisions / known limitations

1. Written E-PROPS dealer authorization terms and written confirmation of manufacturer image/site-material permission should be filed before any production release (owner stated permission to use France material; registered as owner-stated).
2. "Nationwide" wording remains subject to owner sign-off.
3. No factory-owned photograph of a gyroplane, weight-shift trike or motorglider was identified on the factory design/product pages; Gyroplanes uses a factory carbon-titanium blade detail hero and Specialized uses a factory amphibian application photo, both labeled manufacturer images and not claimed as LCA work or specific fitment. Third-party aircraft gallery photos remain excluded pending rights.
4. DynaVibe underlying source document still to be filed; draft wording is explicitly owner-attested with unknowns.
5. ASCALON manual placeholders/conflicting website vs manual weight/interval wording remain disclosed; re-verify before public release.
6. Firefox/WebKit remain unavailable locally (Chromium 153 PASS); publication gate requires local tesseract 5.5.0 environment; performance script runs its fixed nine-route list (hub included; five market routes are covered by browser/axe/screenshots, not Lighthouse).
7. No production release: merge to `main` deploys automatically and remains a separate owner-authorized event after independent exact-SHA sign-off.

## 7. Independent QA record (marketing)

- **Codex independent marketing QA on `de6c677` (implementation `e3f01a7`):** `MARKETING_VERDICT: PASS`, `MIN_SCORE: 8/10`, `OWNER_READY: yes`; all eight criteria ≥8/10; both round-3 blockers verified resolved in actual desktop/mobile renders; “marketing F is meaningfully resolved”; owner review of the draft recommended (not release authorization). One non-blocking copy typo (`counterclockwise, ;`) was reported and fixed in `516d205`, with fresh capture; the marketing PASS applies to the renders that differ only by that punctuation correction.
- **Claude design lead:** authored both concepts, the design rationale and the round-1 critique; round-2 and round-3 design responses identified real rendering/claim defects that were fixed; the round-4 Claude response did not run because the subscription hit its weekly limit (reset 9pm ET) and is not claimed. Earlier Claude verdicts were `CHANGES_REQUIRED` on superseded captures; no Claude final PASS is asserted.
- Independent engineering QA runs on the final capture head and is recorded on the owner coordination record; owner visual/marketing sign-off remains the final gate.

## 8. Authorship and review record

- Creative lead: Claude (two rendered concepts A/B; design rationale; final design response).
- Independent design critique and final independent marketing/engineering QA: Codex (read-only; exact SHAs recorded on owner coordination record).
- Implementation and integration: Hermes/DeepSeek supervisor with local Qwen4 worker history from P2 preserved; P3 integration on one worktree/branch by the single writer.
- Owner visual/marketing feedback is the final gate; a technical PASS is not a visual PASS.

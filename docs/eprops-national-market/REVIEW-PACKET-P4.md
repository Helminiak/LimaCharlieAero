# E-PROPS campaign — P4 owner amendments review packet

**DRAFT ONLY — private owner review. Not merged to main, not deployed, no preview or production release, no external contact, no live form submission, no advertising publication, no purchases or new spend.** Branch: `feat/eprops-national-market-draft`.

- **Exact implementation commit:** `6823f185ec42f0a3de149a9334365fe46efeef85`
- **Preserved handover candidate:** `f6e3b6c892739f325749c215dc9231f55aea1a2c` (branch history retained; earlier P2/P3 packets retained in `review/` and `review-p3/`).
- **Review capture metadata:** `review-p4/capture-manifest.json` (head `6823f18…`, 39 full-page captures, 16 first folds, 0 failures). Screenshot/contact-sheet metadata is committed after the implementation commit, as in prior rounds.
- **Offline review draft (exact build):** campaign workspace `p4/offline-draft/index.html` (outside the repository; delivered to the owner with this report)
- **Offline review archive:** campaign workspace `p4/offline-draft.zip`

## What was completed in this pass

### 1. Interactive civil-aircraft propeller comparison (missing scope)

Live at `/e-props-engineering#compare`, linked from the hub factory section and from market technical footers; Engineering is not added as an eighth market tab. The comparison:

- accepts current diameter, blade count, engine RPM, reduction ratio, shaft power, flight speed and air density, with metric / US-customary unit switching (both speed fields and both labels convert together);
- accepts optional user-supplied measured installed mass (with hardware-scope checkbox) and measured-before level speed / vibration IPS / conditions-provenance as explicitly user-supplied, not factory results;
- shows current-input derived geometry only — propeller RPM, tip speed, swept area, power per swept area — labelled as simple calculation from entered inputs, not the E-PROPS factory calculator;
- presents **sourced E-PROPS family facts** for DURANDAL, EXCALIBUR, GLORIEUSE and ASCALON (drive/pitch, published geometry/blades, scoped mass evidence, certification/TBO scope, source note) and an explicit **“Still unknown for your aircraft”** row;
- flags configuration mismatches (e.g. geared family with ratio 1, direct-drive ASCALON with ratio ≠ 1, ASCALON provisional status, EXCALIBUR pusher review, GLORIEUSE C8/C9 check) without giving fitment advice;
- **does not compute a mass delta** from the published example because exact model/diameter/spinner/spacer/hardware basis is not established (independent review P2 finding fixed); it states that no like-for-like comparison is possible until both complete weight bills are confirmed;
- links the official E-PROPS civil propeller-efficiency calculator with the factory caveats (approximately ±5%, one matching point, E-PROPS carbon blades, does not cover mechanical fitment or LUKY), does not reproduce a local factory result, and explicitly excludes the drone/eVTOL tool;
- keeps all calculation in-browser (zero external requests; verified), with a fitment-review CTA to the support form; no automatic fitment, flight approval, weight-and-balance or operating limit is produced.

### 2. Engineering & Technology secondary page

New route `/e-props-engineering` (title/heading and schema updated; secondary page, not a market tab), with original LCA writing and factory imagery:

1. **Design philosophy and LUKY** — multiobjective matching, coupled lifting-line/free-wake and dynamic beam/FEM, Rainflow fatigue and evolutionary optimisation; source PDF links; scope that the public note is a method description, not the proprietary software.
2. **Factory testing and flight data** — Terminator laser scan, RESONATOR torsion bench, fatigue bench, SHEEVA hydraulic bench, traction bench, chicken gun, flight-test fleet (SkyRanger, PENA Bilouis, JODEL DR1054), ELIAS instrumentation, and the configuration-specific Lycoming O-360-A1D torsional case study.
3. **Propulsion and flight-comparison methodology** — controlled same-engine/airframe/load/conditions protocol, matched operating points, pitch matching, measured parameters, theoretical model limits and official civil calculator link.
4. **Weight and moment of inertia** — original visual explainer (same mass near hub vs near tips), geared vs direct-drive load path, engine/airframe manufacturers’ current limits controlling, factory MOI verification and the scoped 2.1 kg DURANDAL-3 170 cm example; link to LCA’s ROTAX vibration page as an observed case, not a universal idle rule.
5. **Materials, efficiency and noise** — carbon braid/epoxy matrix (~63% carbon fibre as published), titanium leading edge, RTM, line/slipstream noise and concept-specific factory comparisons, with explicit claim-scope cautions and conflict notes (EPGU3 TCDS limits vs marketing TBO headline; ASCALON in progress; exact scope required for weights).
6. **Compare section** and **primary factory sources** list (all accessed 2026-12-18).

Visible links to Engineering & Technology and the comparison were added in the hub factory section and in market technical footers without adding another market tab.

### 3. Owner amendment items (worker integration verified and completed)

- **Gyroplanes:** hero is now an identifiable **AutoGyro Calidus** gyroplane (manufacturer catalogue/gallery card); DURANDAL/EXCALIBUR cards use **Magni M16** and **Cavalon** with explicit “not a … installation or fitment claim” credits; hub Gyroplanes tile uses an ELA 10 Eclipse rotor/propeller detail with corrected detail caption (no longer a hero).
- **Ultralights:** hero is a full in-flight **ICP Savannah S** with E-PROPS DURANDAL carbon propeller (E-PROPS gallery card); DURANDAL card is **Humbert Tétras**, EXCALIBUR card is **E-PROPS SkyRanger** (alt/caption corrected to “on the ground”, not “in flight”), section image is **DAR SOLO**; all captions give actual model/category scope, state that US Part 103 eligibility is not asserted, and mark images “Manufacturer gallery image — E-PROPS”, not LCA work.
- **Removed:** Spacek SD1 close-up was dropped from the built registry; source preserved in Git history and at the campaign workspace (`p4/replaced/eprops-factory-spacek-sd1.webp`).
- **Experimental:** old Records & proof negative block removed; **Pitts manufacturer image** appears as a normal feature panel with caption exactly “Experimental — Pitts aircraft, manufacturer image — E-PROPS” (plus hub factory reel).
- **Warranty work:** seventh page retained from the verified handover, with redacted specialized paperwork/process, packing evidence, clear statement that E-PROPS decides the claim and LCA prepares/organises it; CTA present; mobile nav includes Warranty work.
- **Hub flow preserved:** Light is right hero → propeller part you feel → three ways → factory testing (now with Engineering/compare CTA) → market mosaic (Warranty tile linked, DynaVibe proof block intact with 1.27 → 0.04 IPS and owner-attested labelling) → shop support.
- **Mobile seven-tab fix:** market tabs now occupy two rows (4 + 3) with all seven visible within 390×844 on every primary page, no blank grid cell and no horizontal overflow; mobile hero band compacted so tabs sit in the first fold. Browser checks all 49 pages still pass.

### 4. Safety-reference refresh (official sources; honest partials)

See `SAFETY-REFERENCE-REFRESH.md` for exact URLs, document/revision/issue/effective dates and limitations.

- **Existing notices:** gearbox, turbocharger-correction and 915 TBO-extension records had their directly linked ROTAX PDFs and FAA/EASA records retrieved/compared on 2026-12-18. FAA/EASA dates and ROTAX Revision 01/initial headers match the records. ROTAX’s dynamic library list was not fully machine-enumerated, so each notice carries a visible **partial** source-refresh receipt; original last-review/source-verified dates and history were retained (no review date advanced where full revision comparison did not succeed).
- **New separate advisory:** Swiss FOCA update of 9 December 2026 on reported carbureted ROTAX 912 S/ULS and 914 power losses is rendered as type `advisory` under a separate “External authority advisories” section on `/owner-notices`; it is explicitly not an FAA AD, ROTAX bulletin, airworthiness directive, root-cause finding or operating instruction. English SAND URL attempt returned 404 (disclosed); German SAND 2024-003 page linked and labelled as such. Active directives remain above and unchanged.
- Advisory issue record in `content/updates.json`; editorial validation enforces authority/document/source fields for advisories.

### 5. Offline draft and deterministic review tools

- `tools/build_offline_eprops.py` builds a self-contained folder/zip from `dist/`: localizes root-relative links/srcsets, disables external http/https/mailto/tel/**sms** anchors (563 disabled; 0 active external attributes), strips live form actions and intercepts submits with a no-message status, embeds local fonts as data URIs to avoid `file://` CORS/errors, and keeps the comparison functional offline with the factory calculator link disabled.
- Offline verification passes **17 checks** on `file://` with **zero http/https requests**, no console errors, no active messaging links, working compare, mocked support form status, and mobile no-overflow.

## Verification evidence at exact implementation SHA `6823f18…`

| Gate | Result |
|---|---|
| Build | PASS — 49 HTML pages, 483 files, 16,575,941 bytes, `review_warnings: []` |
| Static | PASS — 6,969 checks, 49 routes, 80 proof subjects, 0 errors |
| Browser (Chromium 153.0.8010.12) | PASS — 154 route checks, 294 layout checks, 49 axe pages, 24 form checks, failures `[]`; Firefox/WebKit **BLOCKED** (browsers absent) |
| Auxiliary local-mock checks | PASS |
| Release features / independent rebuild | PASS (output-directory rebuild hashes match; draft/internal excluded; unsafe source URL rejected) |
| Publication verifier | PASS — 82 injected faults rejected; clean controls passed (requires manual tesseract env trio) |
| Compare-tool focused suite | PASS — 53 checks: metric calculation, unit round-trip incl. measured-before speed 190 km/h → 118.065 mph and both labels, blanks/zeros/negatives/fractional validation, no NaN, no mass delta, unknowns, model warnings, mass-scope, keyboard Enter, privacy/no external requests, mobile 390 |
| Capture manifest (`review-p4/`) | PASS — 39 captures, 16 folds, 0 failures, 8 routes × 1440/768/390 + selected 1024/375/320; advisory capture 1440; local compare screenshots 1440/390; form prefill mocked (request_count 1, no live network) |
| Performance full gate | PASS on exact SHA — 26 runs over 13 routes; root mobile LCP 1447 ms / 100; hub mobile LCP 1667 ms / 100; warranty 1737 / 100; engineering 1743 / 100; gyro 1744 / 100; ultralights 1585 / 100; minimum performance 99 (`/services`), CLS 0, TBT 0 on gated mobile rows. Gate measured under a background fleet process; local lab LCP near threshold varies with host load — final recorded run passed. |
| Offline verification | PASS — 17 checks, 0 network requests, 0 console errors |
| Independent read-only review | **PASS** — see `INDEPENDENT-REVIEW-P4.md`: Marketing/Claims PASS, Engineering/Code PASS at `6823f18…`; 3 initial blocking findings fixed and rechecked. |

## Review captures (`docs/eprops-national-market/review-p4/`)

- `index.html` — self-contained gallery; `capture-manifest.json` — hashes/assertions/provenance.
- `overview-1440.jpg` / `overview-390.jpg` — all eight captured pages; `seven-primary-1440.jpg` / `seven-primary-390.jpg` — seven primary pages (hub, five markets, Warranty work).
- `first-fold-comparison-1440.jpg` / `-390.jpg` — existing LCA home, preserved rejected P2, preserved P3 hub, new P4 hub, Warranty work, Engineering.
- `screenshots/` — 39 full pages plus advisory, compare-input and compare-results screenshots at 1440/390.
- `folds/` — 16 first folds at 1440/390.

## Known limits, holds and remaining work

- **Rights hold (public release):** application photographs are E-PROPS gallery/catalogue cards used under the owner-stated manufacturer permission; exact written terms and third-party photographer licences are not independently documented. Private draft only — resolve before any public release. See `ASSET-REGISTER-P4.md` and `EVIDENCE-RIGHTS.md`.
- **Safety refresh partial:** ROTAX dynamic library completeness not verified; original review dates retained and visible partial receipts added. FOCA English SAND page unavailable (404); German page linked. This draft is not a compliance or operating determination.
- **Browser coverage:** Firefox and WebKit absent/blocked; Chromium PASS covers all 49 pages.
- **Publication gate environment:** requires the local tesseract `PATH` / `LD_LIBRARY_PATH` / `TESSDATA_PREFIX` trio; without it the existing environment crashes before checks.
- **Performance coverage:** Lighthouse gate now covers 13 routes including hub, Warranty, Engineering, Gyroplanes and Ultralights; Light Sport, Experimental and Specialized remain covered by browser layout/axe checks and captured renders, not the Lighthouse route list. LCP gate near threshold can vary with host load.
- **Non-blocking review note:** hub desktop preload labels the 1411 px macro original as `1200w`; desktop preload candidate list omits the 1200 px derivative. No blocking effect; left unchanged to avoid another review cycle.
- **Comparison scope:** geometry/kinematics only; no efficiency/thrust/noise/fuel prediction, no mass delta, no fitment determination. Factory calculator is an external online tool (disabled in offline draft).
- **No production actions taken:** no merge, deploy, preview, DNS, Formspree/live submission, advertising, purchases, new spend, credential changes or external contacts. Form tests are local mocks; offline builder makes no network calls.

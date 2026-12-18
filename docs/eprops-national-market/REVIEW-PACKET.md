# E-PROPS national market — review packet (DRAFT ONLY)

> **DRAFT ONLY — not deployed.** No production release, merge, DNS, deployment, external contact, or live form submission has occurred or is authorized by this packet. A future release requires independent exact-SHA sign-off and separate explicit owner permission.

- **Branch:** `feat/eprops-national-market-draft` · **Baseline SHA:** `1a8576973d4ad5d1a7e15990461771025f6a9d58` · **Draft candidate:** see `docs/eprops-national-market/review/capture-manifest.json` and the draft commit on this branch (2026-12-18 ET)
- **Campaign:** LCA-EPR-01 · Design brief: `docs/eprops-national-market/DESIGN-BRIEF.md` (owner-directed draft, not release authority)

## 1. Purpose and scope

An original E-PROPS sales and support section within Lima Charlie Aero: one dealer hub plus five market pages, built as a bespoke extension of the approved LCA v103 static-site design system. No full-site redesign. Lima Charlie Aero remains the dealer identity; manufacturer marks confer no affiliation or authority. Market categories are navigation labels, not statements of U.S. airworthiness status or installation eligibility.

## 2. Routes (six, all present in the draft build)

| Route | Purpose |
|---|---|
| `/e-props-dealer-support` | Hub: nationwide propeller sales and support; existing canonical URL (legacy `/e-props-usa-dealer-support` 301-redirected) |
| `/e-props-light-sport` | Light-sport aircraft incl. relevant S-LSA/E-LSA applications |
| `/e-props-gyroplanes` | Gyroplanes, applicable pusher applications |
| `/e-props-ultralights` | Part 103 ultralights and separately identified lightweight recreational/experimental aircraft |
| `/e-props-experimental` | Experimental aircraft incl. manufacturer-supported higher-power direct-drive configurations |
| `/e-props-specialized` | Motorgliders, glider tugs, trikes, other individually verified specialized configurations |

## 3. Design direction — "Flight Line: Propeller Bench"

Bespoke extension of the existing LCA v103 system: navy (`#0e2a47`) / sand (`#f3eee5`) / amber (`#f2b134`) tokens, Archivo display face, disciplined grid, restrained accents. First screen answers what LCA sells, who it serves, why buy from LCA, and how to request a quote, with one primary action and market navigation. Technical content is evidence-driven: original inline SVG application diagrams captioned "Illustration · not to scale · not installation data", sourced family specification tables (every value carries a manufacturer/source tag), and LCA work-record figures. No stock or AI-generated aviation imagery is passed off as LCA work; no invented trust indicators.

## 4. Claims, sources and governance

- **Source/claim register:** `docs/eprops-national-market/SOURCE-REGISTER.md` (dated primary references, fetch status, applicability, limitations — research input, not publication copy).
- **Rights/provenance inventory:** `docs/eprops-national-market/EVIDENCE-RIGHTS.md` (DRAFT; 11 E-PROPS/DynaVibe proof assets + candidate market images; rights gate: owner-supplied pool, PR #2 comments 6019001980 and 6019369438; privacy/redaction guidance binding — masks stay).
- **TCDS:** FAA Type Certificate **P00126IB (TDS Rev. 0, 24 November 2026)** covers the **DURANDAL EPGU3** three-blade propeller, **limited to geared engines; must not be operated on direct-drive engines**. Approval of the propeller design is not approval of its installation on a particular aircraft. Rendered verbatim on the hub.
- **ASCALON:** manufacturer states EASA certification **in progress**, FAA to follow; **not issued**; outside P00126IB scope. ASCALON manual Rev 01.00 contains unresolved placeholders ("xxx" TBO entries) — values treated as provisional.
- **GLORIEUSE:** manufacturer states EASA CS-P certification in progress (pusher variant under development).
- **No blanket fitment:** every market page carries "good fit / not covered here" scoping, an authorization section, and fitment-intake questions; configuration review is required before any fitment decision.
- **Banned-language enforcement:** `tools/verify_static.py` fails the build on "E-PROPS USA", exclusive/sole-distributor claims, founder-name patterns, registration numbers in public output, and fabricated ratings.

## 5. DynaVibe measurement band — owner-attested chronology (hub)

Fixed wording (renderer constants, `tools/eprops.py`):

- Before: "DynaVibe reading before the work: **1.27 IPS**."
- After: "After the same work: **0.04 IPS**, an approximately 97% reduction in the measured IPS reading. The sequence is **owner-attested**. The aircraft, measurement conditions and the work between readings are **not published here**. This is one measured example, not a promised result, a safety approval or proof of a single cause. This example is **not attributed to a propeller change**."
- Source tag: "LCA measurement · owner-attested chronology". Readout row: 1.27 IPS / 0.04 IPS / ~97%.

**Unknowns disclosed, not invented:** aircraft identity, measurement conditions, and the work performed between readings are not published.

## 6. Rights-cleared image mapping (no fake market photos)

| Placement | Image | Rights basis |
|---|---|---|
| Hub hero | `eprops-aircraft-closeup-sky-ranger-1200` (LCA photo) | Owner-supplied CLEARED pool; category-fit confirmation open (EVIDENCE-RIGHTS §1b/§3) |
| Light Sport hero | `eprops-glorieuse-912` (manufacturer product image) | Owner-supplied CLEARED pool; product view, not a market photo |
| Experimental hero | `eprops-glorieuse-916` (manufacturer product image) | Owner-supplied CLEARED pool; product view, not a market photo |
| Ultralights hero | `eprops-aircraft-closeup-sky-ranger-1200` | Owner-supplied CLEARED pool |
| Gyroplanes / Specialized heroes | Original inline SVG diagrams | LCA-authored illustrations |
| Hub "From the work" | First **4** work/document figures: engineering-packet fanout (redacted manufacturer document), install-checklist preview (redacted), blades-box-documents, blade-damage closeup | LCA work records; redaction masks retained |
| Market evidence sections | Per-market product/work figures (e.g. DURANDAL product view on gyroplanes/ultralights/experimental) | Owner-supplied CLEARED pool |
| Hub measurement band | DynaVibe BEFORE/AFTER pair | LCA measurement assets, owner-attested chronology |

The three E-PROPS product-image proofs were **trimmed from the hub gallery** and remain rendered on market pages; global rendered proof-subject coverage is unchanged at **54** (verify_static enforces exact subject-set equality). Genuine gyroplane / Part 103 / specialized application photos do not exist in the cleared pool — those pages use diagram treatment instead of invented imagery.

## 7. Form / CTA path

- Market CTAs: `Request a quote or fitment review` → `/support-request?topic=eprops&market=<market>` (hero + final band on every E-PROPS page; verify_static asserts the market CTA on each market page).
- `tools/intake.py`: visible accessible `<select name="eprops_market" id="support-eprops-market">` labelled "E-PROPS market context (optional)" inside the main form, with "Not specified" plus the six allowlisted values.
- `templates/site.js`: valid `market` query values (overview/light-sport/gyroplanes/ultralights/experimental/specialized) preselect that control and show "Market context: <Label>. You can change it below." in `#topic-prefill`; changing the selector updates the note and switching the topic away from E-PROPS clears the market value (choosing a market re-selects E-PROPS); empty values are dropped from the payload. Existing topic prefill and query-stripping behavior preserved.
- Tested **only against a mocked formspree endpoint** (local, never live): prefill assertions, selector change/clear and topic-change synchronization, one intercepted request, "Request submitted." status, payload contains `eprops_market=light-sport`, no live network. Existing verify_browser form suite (topic paths, reject/rate/server/offline/unconfirmed/timeout modes, native no-JS paths) preserved and passing.

## 8. Screenshot / contact-sheet packet

- Directory: `docs/eprops-national-market/review/` — `screenshots/` (27 full-page JPEG q82: 1440+390 ×6 routes, 768 ×6, 1024 ×3, 320+375 ×3), `capture-manifest.json` (git HEAD SHA, timestamp, routes, widths, per-file dimensions/sha256, per-capture assertion results, form-test record, hub fold metric), `overview-1440.jpg` + `overview-390.jpg` contact sheets (Pillow), `index.html` self-contained gallery ("DRAFT ONLY — not deployed"), `TEST-EVIDENCE.md`.
- Per-capture assertions (all OK): no console errors; all images loaded; no horizontal overflow; exactly one H1; 6 market-nav links; market CTA href; hub contains P00126IB / 1.27 IPS / 0.04 IPS.
- **Recorded metric (open item):** hub 390px fold — H1 top 220px (0.26 viewport heights), primary CTA top 914px (1.08 vh), first market-index link top **1711px (2.03 vh) vs the 1.5-viewport (1266px) target**. Cause: hero photo (328px) + market nav (163px) + index-band heading between CTA and market index. No minimal non-redesign fix exists within owned paths; reported for owner/supervisor layout decision rather than silently redesigning or weakening the check.

## 9. Test commands and actual results

Commands run from `/home/joe/repos/LimaCharlieAero` with PATH including `lca-venv/bin` and `/home/joe/.local/tessroot/usr/bin`. Full outputs: `docs/eprops-national-market/review/TEST-EVIDENCE.md` (actual exits only; nothing unrun is reported as PASS).

| Command | Exit | Result |
|---|---|---|
| `npm run build` | 0 | PASS — 46 pages, 333 files |
| `python3 tools/verify_static.py` | 0 | PASS — 5549 checks, 46 routes, proof_subjects 54 |
| `npm run verify:browser` | 0 | PASS — Chromium 153.0.8010.12 PASS; Firefox/WebKit BLOCKED (not installed); 145 route checks, 276 layout checks, 46 axe pages, 24 form checks, 0 failures |
| `npm run verify:auxiliary` | 0 | PASS — local-mock event/topic capture, phone validation, enhancement fallback, legacy anchor |
| `npm run verify:features` | 0 | PASS — independent rebuild SHA-256 match, draft/internal exclusion, unsafe URL rejection |
| `python3 tools/verify_publication.py` | 0 | PASS — 82 injected faults rejected; clean controls passed (requires local tesseract 5.5.0 env: PATH `/home/joe/.local/tessroot/usr/bin`, LD_LIBRARY_PATH `.../usr/lib/x86_64-linux-gnu`, TESSDATA_PREFIX `.../share/tesseract-ocr/5/tessdata`; first attempt failed exit 1 on missing OCR env, rerun exit 0) |
| `npm run verify:performance` | 0 | PASS — Lighthouse 13.5.0 desktop/mobile; selected routes incl. `/e-props-dealer-support` score 100 performance/accessibility/best-practices/SEO (hub mobile LCP 1439 ms, desktop 378 ms, TBT 0); five new market routes are covered by browser/axe/screenshot checks but are not in the performance script's fixed representative route list |
| `node tools/capture_eprops_review.mjs` | 0 | PASS — 27 captures, 0 hard failures, manifest status PASS |

Publication is a separate future gate: this draft does not merge or deploy. A future release requires independent exact-SHA sign-off and explicit owner permission.

Independent-review round 1 (Codex) returned CHANGES_REQUIRED on `5de5bef...`; fixes applied in the follow-up fixes commit and re-verified (VORPALINE/BELISANDRE TBO distinction, ASCALON website-vs-manual interval/weight distinction with provisional note, editable/clearable market selector, capture provenance preserved, internal task identifiers removed).

Pre-fix note (honest record): the first full-chain run failed `verify:browser` on an axe `color-contrast` violation (serious) at `/e-props-dealer-support` — DynaVibe band figcaption (`#44515e` on navy, 1.79:1) and fig-label (`#b6400f` on navy, 2.58:1). Fixed within owned `templates/site.css` using the existing dark-band convention (`.eprops-measure figcaption` → `--white` ≈14.6:1; `.eprops-measure .fig-label` → `--amber` ≈7.7:1); no check weakened; full chain re-run on the fixed tree (results above).

## 10. Known limitations and open owner decisions

1. **Written E-PROPS dealer confirmation** — LCA's current dealer status/authorization letter must be confirmed in writing before any public dealer claim beyond neutral "dealer support" phrasing; exclusive/sole-distributor language is permanently banned in build checks.
2. **"Nationwide" wording** — the hub's nationwide support scope wording awaits owner sign-off (support territory is service reach, not certified coverage).
3. **Market photos** — owner confirmation needed for SkyRanger close-up category fit (Light Sport / Experimental / Ultralights candidates per EVIDENCE-RIGHTS §3); genuine gyroplane / Part 103 / specialized application photos are missing — diagram treatment used until supplied.
4. **Future certified-aircraft route** — certified-aircraft inquiries currently route through the hub TCDS/authorization section and the support form; a dedicated certified route is out of scope for this draft.
5. **Hub mobile fold depth** — first market-index link sits at 2.03 viewport heights on 390px (target 1.5); layout-density decision for the owner (see §8).
6. **Provisional manufacturer values** — ASCALON manual placeholders and undated dynamic manufacturer pages; re-verify against current manufacturer data before public citation of any table value.
7. **No production release** — merge to `main` deploys automatically and is a production event; this draft requires independent exact-SHA review and explicit owner authorization before any merge.

## 11. Authorship and review record

- **Design/content lead:** Claude.
- **Design critique:** Codex.
- **Implementation:** local Qwen4 engineering workers (research, asset audit, content-claims audit, renderer/wiring, verification capture).
- **Orchestration:** Hermes/DeepSeek supervisor.
- **Independent exact-SHA implementation review:** exact-SHA review record lives on the owner coordination record for this branch; no implementation author self-approves and no production release is authorized by this packet.
- Draft campaign package (six held Barnstormers variants, channel registry, owner decisions) was prepared separately for owner review and is not committed to this public branch; no publication or spending occurred.
# E-PROPS P3 campaign — test evidence (DRAFT ONLY)

Recorded 2026-12-18 (ET) on branch `feat/eprops-national-market-draft`.

- **Capture baseline / rejected P2 candidate (preserved):** `d63715d515c30833ec9abb640312cc2a809e0769` (owner returned P3 visual/marketing rework; not accepted visually, no release).
- **P3 implementation candidate and capture HEAD:** `89fbf3ce862a0afe9cdd76bbfa09c1bf4de8ac7a` (implementation commit after QA punctuation correction; code/content tested below; previous capture commit e3f01a7; content-only reconciliation 89fbf3c followed). Screenshots, folds, contact sheets and manifest were captured from a clean checkout at this commit (`git_head` 516d205 recorded at capture time). A follow-up review-artifact/docs commit adds these files without changing application code or content.
- Baseline source: `1a8576973d4ad5d1a7e15990461771025f6a9d58`.
- Environment: Python venv with lxml/Pillow; local tesseract 5.5.0 with `LD_LIBRARY_PATH` and `TESSDATA_PREFIX` pointed at the local tessroot for OCR; Node v22.23.3; Playwright 1.63.0 cached Chromium; Lighthouse 13.5.0. No deploy, merge, external contact, ad publication, live form submit, purchase or paid/metered call.

Nothing unrun is reported as PASS.

## 1. Build and static verification (implementation commit `89fbf3c`)

- `python3 tools/build.py` → **exit 0**: 46 HTML pages, 452 files, 15,365,800 bytes, release preview label, no review warnings.
- `python3 tools/verify_static.py` → **exit 0**: **6374 checks PASS**, 46 routes, **73 proof subjects**, 0 errors. The proof-subject cap was widened from 55 to 80 because 19 new factory images were registered; exact rendered-subject coverage equality, clean-raster checks, explicit `CLEARED` permission, banned-language scans, CTA/nav checks and all prior assertions remain enforced.
- 73 subjects = 54 original LCA/E-PROPS proof subjects + 19 new E-PROPS factory-site photographs (owner-stated manufacturer permission; see `ASSET-REGISTER-P3.md`).

## 2. Browser / accessibility / feature / publication / performance (same code tree)

- `npm run verify:browser` → **exit 0 PASS**: Chromium 153.0.8010.12 PASS; Firefox and WebKit BLOCKED (browsers not installed); 145 route checks, 276 layout checks, **46 axe pages**, 24 form checks, 0 failures. Axe caught an intermediate link-color inheritance issue on `.ep3-btn` (contrast 3.05:1); fixed with explicit button link colors; full suite rerun PASS.
- `npm run verify:auxiliary` → **exit 0 PASS** (local-mock events/topics, phone validation, fallback, legacy anchor).
- `npm run verify:features` → **exit 0 PASS** (independent rebuild SHA match, draft/internal exclusion, unsafe URL rejection).
- `python3 tools/verify_publication.py` → **exit 0 PASS** with local tesseract environment: **82 injected faults rejected; clean controls passed**.
- `npm run verify:performance` → **exit 0 PASS**: Lighthouse 13.5.0, 9 representative routes desktop+mobile (18 runs): accessibility/best-practices/SEO **100 on every run**; performance 99–100 (after hub hero preload + adaptive mobile source); `/e-props-dealer-support` mobile **100** (LCP 1215 ms, TBT 0, under the unchanged 1800 ms gate), desktop **100** (LCP 548 ms); `/services` mobile 99. (An earlier pre-fix run returned exit 1 because hub mobile LCP was 2492 ms; adaptive mobile source selection fixed it without changing the gate.) Known limitation: the five new market routes are covered by browser/axe/screenshot checks but are not in the performance script's fixed route list.

## 3. P3 capture and mocked form path (`node tools/capture_eprops_p3_review.mjs`, clean `89fbf3c`)

→ **exit 0 PASS**: manifest status PASS, **27 full-page captures, 12 first-fold captures, 0 failures**; all captured images loaded, no console errors, no horizontal overflow, exactly one H1, six market-nav links, direct market-aware primary CTA, **product media contained within frames (no overlap)**, **readable copy column widths**, **hub duo page gutters**, **factory-reel captions/credit in normal flow without overlap**, **mosaic labels left-aligned**, and **all six mobile market-nav links inside the 390px first fold** on every route.

- Captured widths: 1440, 390, 768 for all six routes; 1024, 375, 320 for hub + Light Sport + Specialized. Full pages in `screenshots/`, first folds in `folds/`, reference LCA home folds in `reference/`, manifest `capture-manifest.json`.
- First-fold comparison sheets: `first-fold-comparison-1440.jpg` and `first-fold-comparison-390.jpg` (existing LCA home, preserved rejected P2 hub, new P3 hub, new P3 Light Sport).
- Hub fold metrics (PASS):
  - 390×844: H1 top 369 px, primary CTA top 564 px, first market-nav link top 649 px — all within 1266 px (1.5 viewport heights); last nav link bottom ≤ 839 px on every route.
  - 1440×900: H1 top 364 px, primary CTA top 644 px, first market-nav link top 765 px — all within 1350 px.
- Mocked support-form path (`/support-request?topic=eprops&market=light-sport`, Formspree intercepted locally, never live): topic prefilled `eprops`; visible select `#support-eprops-market` = `light-sport`; selecting/clearing/changing topic synchronizes the note (editable_and_clearable true); exactly one intercepted request; status starts “Request submitted.”; payload includes `eprops_market=light-sport`; zero live network requests.

## 4. Working-tree state

- Implementation changes: `tools/eprops.py` (P3 renderer + QA corrective rounds), `tools/render_site.py` (hub hero preload only), `templates/site.css` (scoped `.ep3` campaign styles + QA fixes), `tools/verify_static.py` (proof cap + rights-gate label only), `content/eprops-markets.json` (evidence/claim copy reconciliation with factory image provenance and gyroplanes tractor-only/pusher-review wording), `content/proof-assets.json` + `assets-src/dimensions.json` + `assets-src/images/eprops/factory/*.webp` (19 factory assets), docs (`ASSET-REGISTER-P3.md`, `REVIEW-PACKET-P3.md`, `SOURCE-REGISTER.md`, `EVIDENCE-RIGHTS.md`), `tools/capture_eprops_p3_review.mjs` (new), review artifacts in `review-p3/`.
- Preserved/reverted: P2 candidate `d63715d` remains in history; old `review/` packet and screenshots untouched; `content/pages.json` DynaVibe reconciliation from P2 unchanged; tracked `evidence/redesign/*` files rewritten by browser/performance runs were restored to HEAD after verification.
- `dist/` and `.build-evidence/` are gitignored. No merge to `main`, deployment, DNS, Formspree, ad publication, manufacturer contact or spending occurred.

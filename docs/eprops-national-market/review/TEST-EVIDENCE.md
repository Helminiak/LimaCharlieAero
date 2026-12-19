# E-PROPS national market — test evidence (DRAFT ONLY)

Draft QA recorded 2026-12-18 (ET) on branch `feat/eprops-national-market-draft`, baseline `1a8576973d4ad5d1a7e15990461771025f6a9d58`.

**Implementation fixes commit:** `5812eac568e96fe11359d8b3a78f18bfda2592b5` (code/content tree). The 27 screenshots and `capture-manifest.json` were captured from a clean checkout at this commit (`git_head` recorded at capture time). The later review-artifact commit changes only screenshots, manifest, gallery and review text; it does not change application code or content.

**Historical record (superseded):** initial implementation candidate `33c67be04a1f83a897ffcd05578366afc39d33a0` passed the full suite before independent review. Independent review round 1 returned CHANGES_REQUIRED on `5de5bef56b6353ea2a3246568c23369bdc34196f`; the fixes commit above resolves those findings. Results below are the reruns on the fixes-commit code/content tree unless explicitly marked pre-fix. Nothing unrun is reported as PASS.

Environment: repository root with Python venv (lxml/Pillow) and local tesseract 5.5.0 added to PATH; for OCR `LD_LIBRARY_PATH` and `TESSDATA_PREFIX` pointed at the local tessroot (documented in §3). Node v22.23.3; Playwright 1.63.0 (cached chromium-1243); Pillow 12.3.0 (venv).

No deploy, merge, external contact, advertising publication, live form submit, purchase or metered/paid call was performed by this work.

## 1. Build

`npm run build` → **exit 0 (PASS)** on fixes commit `5812eac`.

```
{"output": "dist", "release": "v103-owner-preview", "html_pages": 46, "files": 333, "bytes": 10548569, "review_warnings": []}
```

## 2. Static verification

`python3 tools/verify_static.py` → **exit 0 (PASS)** on fixes commit `5812eac`.

- status PASS; checks **5549**; routes **46**; proof_subjects **54**.
- The three trimmed hub product-image proofs remain rendered on market pages (`eprops-durandal` on gyroplanes/ultralights/experimental; `eprops-glorieuse-912` as light-sport hero; `eprops-glorieuse-916` as experimental hero), so global rendered subject coverage is unchanged at 54 (verifier enforces exact subject-set equality).
- Hub “From the work” gallery renders the 4 work/document figures only; hub contains no “E-PROPS product image” figures.
- Check count is 5549 vs 5570 in the preliminary renderer-only smoke because the hub renders 3 fewer figures; the verifier's existing checks are unchanged and new E-PROPS route/schema/phrase checks were added (41 → 46 expected routes).

## 3. Browser / auxiliary / features / publication / performance

All commands below ran on the fixes-commit `5812eac` code/content tree; tracked test-output files were restored afterwards.

- `npm run verify:browser` → **exit 0 (PASS)**: engines chromium 153.0.8010.12 PASS, firefox BLOCKED, webkit BLOCKED (browsers not installed); route_checks 145, layout_checks 276, axe_pages 46, form_checks 24, failures []. Intermediate failure during fixes: adding the market select above the fieldset triggered "Desktop first field below fold"; moving the select inside the field grid fixed it and the full suite passed.
- `npm run verify:auxiliary` → **exit 0 (PASS)**: local-mock event/topic capture, phone validation (4/16-digit rejected), enhancement failure fallback, legacy anchor position.
- `npm run verify:features` → **exit 0 (PASS)**: independent output rebuild matches every SHA-256, draft/internal update excluded, unsafe editorial source URL rejected.
- `python3 tools/verify_publication.py` → **exit 0 (PASS)** with local tesseract 5.5.0 environment (`PATH=<tessroot>/usr/bin`, `LD_LIBRARY_PATH=<tessroot>/usr/lib/x86_64-linux-gnu`, `TESSDATA_PREFIX=<tessroot>/usr/share/tesseract-ocr/5/tessdata`): **82 injected faults rejected; clean controls passed**. A first attempt in the earlier working tree returned exit 1 because tesseract was not on PATH / shared libs were unresolved; rerun with the OCR environment passed and no safeguard was altered.
- `npm run verify:performance` → **exit 0 (PASS)**: Lighthouse 13.5.0, 9 representative routes (home, services, `/e-props-dealer-support`, three rotax routes, light-sport-prebuy, support-request, our-work) at desktop and mobile; accessibility/best-practices/SEO 100 throughout; performance 100 on every run except `/our-work` mobile 99; hub mobile LCP 1359 ms / desktop 384 ms / TBT 0; support-request mobile LCP 1520 ms with the editable market selector. The five new market routes are covered by browser/axe/screenshot checks but are not in the performance script's fixed route list (disclosed limitation).

## 4. Review capture

`node tools/capture_eprops_review.mjs` → **exit 0 (PASS)** on clean checkout at `5812eac`; manifest status PASS, **27 captures, 0 hard failures**.

- 6 routes × widths: 1440+390 (all 6), 768 (all 6), 1024 (hub/light-sport/specialized), 320+375 (hub/light-sport/specialized) = 27 full-page JPEG q82 files in `review/screenshots/`. All 27 SHA-256 hashes in `capture-manifest.json` were independently recomputed with zero mismatches.
- Per-capture assertions all OK: no console errors; all images loaded (naturalWidth>0); no horizontal overflow (`scrollWidth <= innerWidth+1`); exactly one H1; 6 `.eprops-nav` links; market-page CTA href contains `/support-request?topic=eprops&market=<market>`; hub contains P00126IB, 1.27 IPS, 0.04 IPS.
- No live network during capture (loopback-only context routing; all non-server requests aborted).
- Form path test (`/support-request?topic=eprops&market=light-sport`, mocked formspree success — **LOCAL MOCK, never live**): topic prefilled `eprops`; visible select `#support-eprops-market` (SELECT) = `light-sport`; `#topic-prefill` visible with “Market context: Light Sport” line; **editable_and_clearable=true** — changing select to gyroplanes updates note to “Market context: Gyroplanes”, clearing to “” removes the market note, changing topic to service clears market, restoring eprops + light-sport restores note; submission intercepted exactly once (`request_count=1`); status text starts “Request submitted.”; intercepted multipart payload contains `eprops_market` = `light-sport`; no live network.
- Hub 390 fold metric (recorded, not a hard gate): viewport 844px; H1 top 220px; primary CTA top 914px (1.08 vh); first market-index link top 1711px (**2.03 vh — exceeds the 1.5-viewport target of 1266px**). Cause: hero photo + market nav + index-band heading sit between the CTA and market index. Recorded as an open item in `REVIEW-PACKET.md` for owner layout decision.
- Contact sheets written with Pillow: `overview-1440.jpg` (3×2 labeled grid) and `overview-390.jpg` (six mobile pages side-by-side). Gallery: `review/index.html` (self-contained; source SHA `5812eac...`; “DRAFT ONLY — not deployed”).

## 5. Working-tree state

- Implementation files in the fixes commit: `tools/eprops.py`, `tools/intake.py`, `templates/site.js`, `tools/capture_eprops_review.mjs`, `content/eprops-markets.json`, `docs/eprops-national-market/REVIEW-PACKET.md`, `SOURCE-REGISTER.md`, `EVIDENCE-RIGHTS.md`, `review/TEST-EVIDENCE.md`.
- Earlier implementation commits contain renderer/CSS/build/render/metadata/static-verifier wiring, content files, diagrams and review screenshots/metadata.
- `evidence/redesign/final-wrangler.log`, `evidence/redesign/final-checks.json`, and `evidence/redesign/artifact-performance.json` are tracked baseline files rewritten by browser/performance tests; all were restored to HEAD after verification so the draft commits contain only campaign changes.
- `dist/` and `.build-evidence/` are gitignored. No merge to `main`, deployment, preview enabling, DNS, Formspree or paid-service change occurred.

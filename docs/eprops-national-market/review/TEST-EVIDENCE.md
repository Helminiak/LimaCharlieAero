# E-PROPS national market — test evidence (DRAFT ONLY)

Run: 2026-12-18 (ET), draft QA pass.
Workspace: /home/joe/repos/LimaCharlieAero, branch `feat/eprops-national-market-draft`.
Source SHA (git HEAD, uncommitted draft tree): `1a8576973d4ad5d1a7e15990461771025f6a9d58`.

PATH for all commands: `/home/joe/.hermes/profiles/hermes-supervisor/cache/scratch/lca-venv/bin:/home/joe/.local/tessroot/usr/bin:$PATH`.
Node v22.23.3; playwright 1.63.0 (cached chromium-1243); Pillow 12.3.0 (venv) / 13.0.0 (system python3).

No deploy, no commit/push, no merge, no external contact, no live form submit, no metered/paid calls in this run.

## 1. Build

`npm run build` → **exit 0 (PASS)**

```
{"output": "/home/joe/repos/LimaCharlieAero/dist", "release": "v103-owner-preview", "html_pages": 46, "files": 333, "bytes": 10546724, "review_warnings": []}
```

## 2. Static verification

`python3 tools/verify_static.py` → **exit 0 (PASS)**

- status PASS; checks **5549**; routes **46**; proof_subjects **54** (unchanged after hub gallery trim — the three E-PROPS product-image proofs remain rendered on market pages: `eprops-durandal` on gyroplanes/ultralights/experimental, `eprops-glorieuse-912` as light-sport hero, `eprops-glorieuse-916` as experimental hero).
- Hub gallery trim verified in output: `dist/e-props-dealer-support.html` contains 0 "E-PROPS product image" figures; "From the work" renders the 4 work/document figures.
- Check count moved 5570 → 5549 vs the A1a/A1b baseline because the hub now renders 3 fewer figures (3 fewer per-image checks); this is a reduction in rendered content, not a weakened check.

## 3. Browser / auxiliary / features / publication / performance

- `npm run verify:browser` → **exit 0 (PASS)**: engines chromium 153.0.8010.12 PASS, firefox BLOCKED, webkit BLOCKED (browsers not installed); route_checks 145, layout_checks 276, axe_pages 46, form_checks 24, failures []. (An intermediate run after adding the market control failed "Desktop first field below fold" because the new control was initially inserted above the fieldset; moving it inside the field grid fixed it and the full suite passed.)
- `npm run verify:auxiliary` → **exit 0 (PASS)**: local-mock event/topic capture, phone validation (4/16-digit rejected), enhancement failure fallback, legacy anchor position.
- `npm run verify:features` → **exit 0 (PASS)**: independent output rebuild matches every SHA-256, draft/internal update excluded, unsafe editorial source URL rejected.
- `python3 tools/verify_publication.py` → **exit 0 (PASS)** with local tesseract 5.5.0 environment (`PATH=/home/joe/.local/tessroot/usr/bin`, `LD_LIBRARY_PATH=/home/joe/.local/tessroot/usr/lib/x86_64-linux-gnu`, `TESSDATA_PREFIX=/home/joe/.local/tessroot/usr/share/tesseract-ocr/5/tessdata`): 82 injected faults rejected; clean controls passed. First chain attempt returned exit 1 because tesseract was not on PATH/shared libs; rerun with OCR env passed; no safeguards altered.
- `npm run verify:performance` → **exit 0 (PASS)**: Lighthouse 13.5.0, 9 representative routes (home, services, /e-props-dealer-support, three rotax routes, light-sport-prebuy, support-request, our-work) at desktop/mobile; all accessibility/best-practices/SEO scores 100; performance 100 on every run except `/our-work` mobile 99; hub mobile LCP 1359 ms / desktop 384 ms / TBT 0; support-request mobile LCP 1520 ms after the editable market selector. The five new market routes are exercised by browser/axe/screenshot checks but are not in the performance script's fixed route list (noted limitation).

## 4. Review capture

`node tools/capture_eprops_review.mjs` → **exit 0 (PASS)**, manifest status PASS, 27 captures, 0 hard failures.

- 6 routes × widths: 1440+390 (all 6), 768 (all 6), 1024 (hub/light-sport/specialized), 320+375 (hub/light-sport/specialized) = 27 full-page JPEG q82 files in `review/screenshots/`.
- Per-capture assertions all OK: no console errors; all images loaded (naturalWidth>0); no horizontal overflow (`scrollWidth <= innerWidth+1`); exactly one H1; 6 `.eprops-nav` links; market-page CTA href contains `/support-request?topic=eprops&market=<market>`; hub contains P00126IB, 1.27 IPS, 0.04 IPS.
- No live network during capture (loopback-only context routing; all non-server requests aborted).
- Form path test (`/support-request?topic=eprops&market=light-sport`, mocked formspree success — LOCAL MOCK, never live): topic prefilled `eprops`; hidden `#support-eprops-market` = `light-sport`; `#topic-prefill` visible with "Market context: Light Sport" line; submission intercepted exactly once (request_count=1); status text starts "Request submitted."; intercepted multipart payload contains `eprops_market` = `light-sport`; no live network.
- Hub 390 fold metric (recorded, not a hard gate): viewport 844px; H1 top 220px (0.26 vh); primary CTA top 914px (1.08 vh); first market-index link top 1711px (**2.03 vh — exceeds the 1.5-viewport target of 1266px**). Cause: hero photo (328px) + market nav (163px) + index band heading sit between the CTA and the market index. No minimal non-redesign fix exists within owned paths (would require removing/hiding hero content or reordering sections). Recorded as an open item in REVIEW-PACKET.md for owner/supervisor decision.
- Contact sheets written with Pillow: `overview-1440.jpg` (3×2 labeled grid), `overview-390.jpg` (six mobile pages side-by-side).
- Gallery: `review/index.html` (self-contained, links screenshots + manifest + source SHA + "DRAFT ONLY — not deployed").

## 5. Working-tree state

- Owned files changed by this run: `templates/site.js`, `tools/intake.py`, `tools/eprops.py`, `tools/capture_eprops_review.mjs` (new), `docs/eprops-national-market/review/` (new), `docs/eprops-national-market/REVIEW-PACKET.md` (new).
- Pre-existing draft-branch modifications from tasks A1a/A1b (content/pages.json, content/proof-assets.json, templates/site.css, tools/build.py, tools/compositions.py, tools/metadata.py, tools/render_site.py, tools/verify_static.py) were NOT touched by this run; no CSS visual fixes were needed (all overflow/contrast assertions passed).
- `evidence/redesign/final-wrangler.log`, `evidence/redesign/final-checks.json`, and `evidence/redesign/artifact-performance.json` are tracked files rewritten by browser/performance tests; all restored to HEAD after verification so the draft commit contains only campaign changes.
- `dist/` and `.build-evidence/` are gitignored.
- No commit/push performed (DRAFT ONLY).
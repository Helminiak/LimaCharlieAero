# E-PROPS / DynaVibe — Evidence & Asset Rights Inventory (DRAFT)

**Document:** E-PROPS national market campaign evidence & asset-rights inventory (draft research input, 2026-12-18 ET)
**Source SHA:** `1a8576973d4ad5d1a7e15990461771025f6a9d58` (branch `feat/eprops-national-market-draft`)
**Owned path:** `docs/eprops-national-market/EVIDENCE-RIGHTS.md` (this file)
**Status:** DRAFT ONLY — not release authority. No merge, deploy, external contact, purchase, or image fetch performed. Read-only except this file.

---

## 0. Method, scope, and rights basis

**Measurement method.** Pixel dimensions were measured with **Python Pillow 13.0.0** (`PIL.Image.open(...).size`) directly on the checked-in WebP files under `assets-src/images/proof/` (and `assets-src/images/` for the one root image). File sizes are byte counts from the filesystem. Every measured dimension was cross-checked against the committed `assets-src/dimensions.json` and matched exactly. No image was fetched, uploaded, or altered.

**Path mapping.** `content/proof-assets.json` records two paths per asset:
- `source` — the owner's baseline/rollback pool path (e.g. `assets/images/lca-proof/webp_800/...`, `assets/images/eprops/products/...`). These pool paths are **not checked into this branch**; they are provenance metadata.
- `asset` — the logical output path (`assets/images/proof/<name>.webp`), which is what `content/pages.json` references.

The build (`tools/build_assets.py`) consumes the checked-in derivative `assets-src/images/proof/<name>.webp`, requires it to be registered, and emits a content-digested public asset `/assets/images/proof/<name>.<digest12>.webp` plus responsive variants. For every asset below, the checked-in file basename equals the registry `asset` basename, so the measured file is the published derivative source.

**Rights basis (current authority).** `docs/redesign/OWNER_DECISIONS_2026-11-21.md` states: *"All photographs and documents in the owner-supplied rollback/baseline pool are owned or covered by written publication permission. Mark the proof registry CLEARED."* `content/proof-assets.json` records `permission: CLEARED` for every asset with `permission_source: Owner rights attestation, PR #2 comments 6019001980 and 6019369438`. This is the **newest explicit owner decision** and governs publication rights.

**Superseded baseline (preserved as caveat).** The historical `evidence/ASSET_PERMISSIONS_REGISTER.md` (RC3) marks all 38 subjects `REVIEW REQUIRED / HOLD`, warning that *"Historical deployment and owner-supplied provenance do not establish every publication right"* and that *"Manufacturer marks and technical references do not confer affiliation or authority."* The 2026-11-21 owner decision supersedes that gate **for publication rights only**; its **privacy/redaction guidance remains binding** (keep masks; do not unmask).

**Honest caveats carried through this inventory:**
1. Rights are **owner-attested**, not independently license-verified in-repo.
2. For **manufacturer-origin product/document imagery**, the in-repo record does not document whether the item is manufacturer marketing material licensed to LCA or an LCA-taken product photo. Publication is cleared by owner attestation, but **attribution / E-PROPS written-permission scope should be confirmed** before public use, and no affiliation/endorsement may be implied.
3. No customer, registration, serial, or private identifiers are reproduced here; redaction states are described, not re-exposed.

---

## 1. Asset table — E-PROPS and DynaVibe proof assets

Origin classes: **LCA-work** = photograph of work/condition LCA performed or documented · **Owner-aircraft** = genuine aircraft photo from owner pool · **Product-ref (manufacturer-origin)** = E-PROPS product/family view · **Manufacturer-doc** = E-PROPS document (redacted).

Rights status legend: **CLEARED** = publication covered by owner attestation (PR #2 #6019001980/#6019369438 + 2026-11-21 decision). Caveats in the last column.

| proof_id | source path (registry) | output asset path (registry) | W×H | bytes | permission | origin | provenance & redaction | rights status |
|---|---|---|---|---|---|---|---|---|
| `dynavibe-bad-1-27-ips-800` | `assets/images/lca-proof/webp_800/dynavibe-bad-1-27-ips-800.webp` | `assets/images/proof/dynavibe-bad-1-27-ips-800.webp` | 600×800 | 72,950 | CLEARED | LCA-work | RC3 subject; owner attestation PR #2 #6019001980. No redaction identified in inspected image. | CLEARED (owner-attested) |
| `dynavibe-good-0-04-ips-800` | `assets/images/lca-proof/webp_800/dynavibe-good-0-04-ips-800.webp` | `assets/images/proof/dynavibe-good-0-04-ips-800.webp` | 600×800 | 103,246 | CLEARED | LCA-work | RC3 subject; owner attestation PR #2 #6019001980. No redaction identified. | CLEARED (owner-attested) |
| `dynavibe-kit-secured-seat-800` | `assets/images/lca-proof/webp_800/dynavibe-kit-secured-seat-800.webp` | `assets/images/proof/dynavibe-kit-secured-seat-800.webp` | 600×800 | 66,908 | CLEARED | LCA-work | RC3 subject; owner attestation PR #2 #6019001980. No redaction identified. | CLEARED (owner-attested) |
| `eprops-aircraft-closeup-sky-ranger-1200` | `assets/images/eprops/proof/eprops-aircraft-closeup-sky-ranger-1200.webp` | `assets/images/proof/eprops-aircraft-closeup-sky-ranger-1200.webp` | 1200×1200 | 62,552 | CLEARED | LCA-work | RC3 subject; owner attestation PR #2 #6019001980. No redaction identified; baseline flags "verify aircraft markings." | CLEARED (owner-attested) |
| `eprops-blade-damage-closeup-800` | `assets/images/lca-proof/v28/eprops-blade-damage-closeup-800.webp` | `assets/images/proof/eprops-blade-damage-closeup-800.webp` | 600×800 | 72,120 | CLEARED | LCA-work | RC3 subject; owner attestation PR #2 #6019001980. No redaction identified. | CLEARED (owner-attested) |
| `eprops-engineering-packet-fanout-1200-clean` | `assets/images/eprops/proof/eprops-engineering-packet-fanout-1200-clean.webp` | `assets/images/proof/eprops-engineering-packet-fanout-1200-clean.webp` | 1200×780 | 270,320 | CLEARED | Manufacturer-doc | RC3 subject; owner attestation. **Redacted:** issuer identity/email, signature, stamp, printed signatory masked. | CLEARED — confirm E-PROPS doc-permission scope; keep masks; no affiliation implied |
| `eprops-install-checklist-preview-1200` | `assets/images/eprops/proof/eprops-install-checklist-preview-1200.webp` | `assets/images/proof/eprops-install-checklist-preview-1200.webp` | 1200×760 | 68,030 | CLEARED | Manufacturer-doc | RC3 subject; owner attestation. **Redacted:** airframe registration/serial, blade/hub serial values masked. | CLEARED — confirm E-PROPS doc-permission scope; keep masks |
| `eprops-durandal` | `assets/images/eprops/products/eprops-durandal-3-640.webp` | `assets/images/proof/eprops-durandal.webp` | 640×637 | 9,028 | CLEARED | Product-ref (manufacturer-origin) | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. Derivation (manufacturer marketing vs LCA product photo) not documented in-repo. | CLEARED (owner-attested) — confirm manufacturer attribution/permission |
| `eprops-glorieuse-912` | `assets/images/eprops/products/eprops-glorieuse-912-640.webp` | `assets/images/proof/eprops-glorieuse-912.webp` | 640×693 | 11,244 | CLEARED | Product-ref (manufacturer-origin) | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. Derivation not documented. | CLEARED (owner-attested) — confirm manufacturer attribution/permission |
| `eprops-glorieuse-916` | `assets/images/eprops/products/eprops-glorieuse-916-640.webp` | `assets/images/proof/eprops-glorieuse-916.webp` | 640×687 | 10,502 | CLEARED | Product-ref (manufacturer-origin) | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. Derivation not documented. | CLEARED (owner-attested) — confirm manufacturer attribution/permission |
| `eprops-blades-box-documents` | `assets/images/lca-proof/v28/eprops-blades-box-documents-1200.webp` | `assets/images/proof/eprops-blades-box-documents.webp` | 800×600 | 44,144 | CLEARED | LCA-work | Restored from rollback photographic pool; owner attestation. No registration/address/person/signature visible in inspected source. | CLEARED (owner-attested) |

**Safe factual caption recommendations (core assets):**
- `dynavibe-bad-1-27-ips-800` — "DynaVibe instrument showing a measured vibration reading of 1.27 IPS." *(LCA-work measurement image. See §2 before any before/after use.)*
- `dynavibe-good-0-04-ips-800` — "DynaVibe instrument showing a separate measured vibration reading of 0.04 IPS."
- `dynavibe-kit-secured-seat-800` — "DynaVibe measurement equipment secured in an aircraft seat for measurement work."
- `eprops-aircraft-closeup-sky-ranger-1200` — "Installed propeller shown against the aircraft cowling." *(LCA-work installed-propeller photo; do not state airworthiness category without owner confirmation.)*
- `eprops-blade-damage-closeup-800` — "Close view of visible propeller blade surface damage at the blade edge."
- `eprops-engineering-packet-fanout-1200-clean` — "Redacted E-PROPS engineering packet and compatibility statement (issuer and signatory masked)." *(Manufacturer document; no affiliation implied.)*
- `eprops-install-checklist-preview-1200` — "Redacted installation/verification checklist (registration and serial values masked)."
- `eprops-durandal` — "DURANDAL three-blade product reference view (product imagery; not an LCA work photograph)."
- `eprops-glorieuse-912` — "GLORIEUSE 912 family product reference view (product imagery; not an LCA work photograph)."
- `eprops-glorieuse-916` — "GLORIEUSE 916 family product reference view (product imagery; not an LCA work photograph)."
- `eprops-blades-box-documents` — "Sleeved blades, shipping documents and carton kept together for a return (packing context only)."

---

## 1b. Candidate market / aircraft images (for §3 hero mapping)

These are genuine aircraft/people photos in the pool, relevant to the six-route hero mapping. All `permission: CLEARED` (owner attestation). Dimensions measured with Pillow.

| proof_id | source path (registry) | output asset path (registry) | W×H | bytes | origin | provenance & redaction | rights status |
|---|---|---|---|---|---|---|---|
| `skyreach-bushcat-tailwheel-prebuy` | `assets/images/prebuy/skyreach-bushcat-tailwheel-prebuy-800.webp` | `assets/images/proof/skyreach-bushcat-tailwheel-prebuy.webp` | 800×600 | 81,806 | Owner-aircraft | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. | CLEARED (owner-attested) |
| `proof-owner-joe-airfield` | `assets/images/proof-owner-joe-airfield-1200.webp` | `assets/images/proof/proof-owner-joe-airfield.webp` | 1200×900 | 30,082 | Owner-aircraft (person = founder) | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. | CLEARED (owner-attested; subject is the owner) |
| `aircraft-open-cowling-under-canopy-800` | `assets/images/lca-proof/webp_800/aircraft-open-cowling-under-canopy-800.webp` | `assets/images/proof/aircraft-open-cowling-under-canopy-800.webp` | 600×800 | 77,978 | LCA-work | RC3 subject; owner attestation. Baseline flags "verify aircraft markings." | CLEARED (owner-attested) |
| `aircraft-side-canopy-joe-working-800` | `assets/images/lca-proof/webp_800/aircraft-side-canopy-joe-working-800.webp` | `assets/images/proof/aircraft-side-canopy-joe-working-800.webp` | 368×800 | 35,042 | LCA-work (person = founder) | RC3 subject; owner attestation. Person visible; subject is the owner. | CLEARED (owner-attested) |
| `rotax-support-hero-original-photo` | `assets/images/lca-proof/hero_16x9_1600/rotax-support-hero-original-photo-16x9-1600.webp` | `assets/images/proof/rotax-support-hero-original-photo.webp` | 1600×900 | 63,892 | LCA-work (engine, not airframe) | Owner-supplied rollback pool, commit `3d48ea6`. Metadata stripped. | CLEARED (owner-attested) |
| `rotax-engine-installed-green-covers-800` | `assets/images/rotax-engine-installed-green-covers-800.webp` | `assets/images/rotax-engine-installed-green-covers-800.webp` | 600×800 | 42,546 | LCA-work (engine) | RC3 home image; owner attestation PR #2 #6019001980. | CLEARED (owner-attested) |

---

## 2. DynaVibe evidence record

**Exact image identifiers**
- `dynavibe-bad-1-27-ips-800` — 600×800, 72,950 B — `assets/images/proof/dynavibe-bad-1-27-ips-800.webp`
- `dynavibe-good-0-04-ips-800` — 600×800, 103,246 B — `assets/images/proof/dynavibe-good-0-04-ips-800.webp`
- (supporting) `dynavibe-kit-secured-seat-800` — 600×800, 66,908 B — equipment secured in the aircraft seat.

**Current captions in the repository (three variants — inconsistent wording):**
- `content/proof-assets.json`: bad = *"The DynaVibe display reads 1.27 IPS."*; good = *"The second DynaVibe display reads 0.04 IPS."*
- `content/pages.json` `/rotax-gearbox-propeller-vibration` (L1344, L1368): bad = *"A DynaVibe reading of 1.27 IPS."*; good = *"A DynaVibe reading of 0.04 IPS."*
- `content/pages.json` `/` (index, L2115): bad = *"The DynaVibe display records 1.27 IPS."*
- `evidence/PROOF_OF_WORK_REGISTER.md`: neutral, context-only captions ("This DynaVibe reading is 1.27 IPS. Record the RPM, sensor setup and propeller/aircraft configuration alongside it…").

**Current repository chronology posture (deliberately neutral):**
- `content/proof-assets.json` sets `chronology: "No causal or before/after relationship asserted"` for all three DynaVibe assets.
- `/rotax-gearbox-propeller-vibration` body text (L1293): *"The illustrated DynaVibe displays are measurement examples; the supplied evidence does not prove a paired repair result."* (L1306): *"The two display photographs shown here record separate readings; they are not presented as proof of a particular correction. Without a verified chronology, a smaller number in a second image cannot establish what changed or why."*
- `evidence/ASSET_PERMISSIONS_REGISTER.md` and `evidence/PROOF_OF_WORK_REGISTER.md`: "No chronological or causal assertion; owner records required before asserting a verified before/after sequence."

**Owner-attested chronology (as directed by the campaign task / DESIGN-BRIEF):**
> BEFORE: **1.27 IPS** measured on the same performed work → AFTER: **0.04 IPS** measured on the same performed work.

`docs/eprops-national-market/DESIGN-BRIEF.md` (L31) directs: *"Describe 1.27 IPS before and 0.04 IPS after as a specific measured result, not promised performance, safety approval, or proof of every cause; retain existing records, measurement context, and source provenance. Verify conditions/aircraft identity when available; disclose unknowns instead of inventing them."*

**Important status caveat:** the owner-attested chronology is **asserted in the campaign task context and DESIGN-BRIEF direction**, but it is **not yet captured as an independent source document in the repository**, and the in-repo `chronology` fields explicitly assert *no* before/after relationship. The sibling `SOURCE-REGISTER.md` (Q2) records the same gap: owner-attested chronology "must be captured as a source document before before/after publication." **Draft rendering is labeled owner-attested with unknowns disclosed; the source document remains outstanding and is required before production release.**

**Arithmetic (verified):**
- Absolute difference: `1.27 − 0.04 = 1.23 IPS`.
- Percent reduction in measured IPS: `(1.27 − 0.04) / 1.27 = 1.23 / 1.27 = 0.96850… = 96.85%` (≈ **97%** rounded).
- Remaining fraction: `0.04 / 1.27 = 3.15%` of the original reading.

**Unknowns (must be disclosed, not invented):**
- Aircraft identity / make / model / category / registration (not in repo metadata; sanitized).
- Engine and propeller model/identity.
- Measurement date, who performed the measurement, and who paid for it.
- Operating conditions: ground vs flight, RPM range, load, phase of operation.
- Measurement method / sensor setup / mounting.
- Instrument calibration state.
- Independent metadata linking the two displays to one chronology (no paired-repair proof in-repo).

**What MAY be claimed (only with owner-attested chronology labeled and source document captured):**
- A specific measured result on one performed work: 1.27 IPS before and 0.04 IPS after (owner-attested).
- The arithmetic: a 1.23 IPS reduction, ≈97% (96.85%) of the measured IPS.
- That DynaVibe equipment was used and secured in the aircraft for measurement.

**What MAY NOT be claimed:**
- Promised performance, safety approval, airworthiness, or return-to-service outcome.
- Proof of every cause, or that a specific repair caused the reduction (no verified conditions/paired-repair proof in-repo).
- Aircraft identity, registration, or owner details.
- Universal applicability to other aircraft/propellers.
- Independent verification of the chronology (it is owner-attested only).

**Recommended corrected caption text (hub + relevant market pages), conditional on owner-attested chronology being labeled:**
- Hub `/e-props-dealer-support` and `/rotax-gearbox-propeller-vibration`, paired display:
  - BEFORE — *"DynaVibe reading before the performed work: 1.27 IPS. Owner-attested chronology; measurement conditions and aircraft identity are not published here."*
  - AFTER — *"DynaVibe reading after the same performed work: 0.04 IPS — a 1.23 IPS reduction, about 97% of the measured IPS (96.85%). Owner-attested chronology; a measured result, not a promised performance or safety claim."*
- Where chronology is **not** yet captured, retain the current neutral captions (single-reading wording) and do **not** pair the two displays.

**Contradictory / uncertain captions to correct (only with owner-attested chronology labeled):**
- `/rotax-gearbox-propeller-vibration` — captions at L1344/L1368 and body text at L1293/L1306 currently refuse any pairing; if the owner-attested chronology is adopted and labeled, these must be reconciled so the caption and body text agree.
- `/e-props-dealer-support` — inherits the same DynaVibe evidence context via the vibration route; any before/after caption here must carry the owner-attested label.
- `/` (index) — L2115 uses a third wording ("records 1.27 IPS"); harmonize wording across pages when correcting.
- **Do not correct any DynaVibe caption into a before/after claim until the owner-attested chronology source document is captured** (SOURCE-REGISTER Q2; DESIGN-BRIEF L31).

---

## 3. Candidate hero / proof image mapping for the six routes

Constraint: use **only existing rights-cleared assets**; do **not** fake an aircraft photo where none exists for a market; where no genuine photo exists, propose a tasteful non-photo treatment (product detail / diagram) and pose the exact gap question. Market categories are navigation labels, not airworthiness statements (DESIGN-BRIEF L21); do not assert an aircraft's category without owner confirmation.

| Route | Genuine cleared asset available? | Recommended hero / proof treatment | Gap question for owner |
|---|---|---|---|
| **Hub** `/e-props-dealer-support` | **Yes** — `eprops-aircraft-closeup-sky-ranger-1200` (installed propeller, 1200×1200) | Hero: sky-ranger installed-propeller close-up. Support: product views (`eprops-durandal`, `eprops-glorieuse-912/916`) + redacted engineering packet / install checklist + DynaVibe kit. | Confirm the SkyRanger airframe's category/eligibility wording before it represents fitment (do not imply approval). |
| **Light Sport** `/e-props-light-sport` | Partial — no photo clearly labeled S-LSA/E-LSA | Candidate: `eprops-aircraft-closeup-sky-ranger-1200` **only if** owner confirms category fit; otherwise non-photo product/diagram treatment. | "Is there a genuine S-LSA/E-LSA application photo, and is the SkyRanger close-up representative of a light-sport application?" |
| **Gyroplanes** `/e-props-gyroplanes` | **No** — no gyroplane/rotorcraft photo in pool | Non-photo treatment: DURANDAL three-blade product detail (ground-adjustable pusher context) or a tasteful application diagram. | "Is there a genuine gyroplane/rotorcraft application photo (LCA or rights-cleared manufacturer image) for this market?" |
| **Ultralights** `/e-props-ultralights` | **No genuine Part 103 ultralight photo.** `skyreach-bushcat-tailwheel-prebuy` is a genuine aircraft photo but BushCat is **not** a Part 103 ultralight and must not be presented as one. | Non-photo treatment (product detail / diagram), or use BushCat **only if** owner confirms it is representative and category-accurate for the "lightweight recreational/experimental" sub-segment — not Part 103. | "Is there a genuine Part 103 ultralight application photo? BushCat is not a Part 103 ultralight — confirm how this route should be illustrated without misrepresenting category." |
| **Experimental** `/e-props-experimental` | Partial — no photo clearly labeled experimental | Candidate: `eprops-aircraft-closeup-sky-ranger-1200` **only if** owner confirms experimental-category fit; otherwise non-photo treatment. | "Is there a genuine experimental-aircraft application photo, and is the SkyRanger close-up representative of an experimental configuration?" |
| **Specialized** `/e-props-specialized` (motorgliders, glider tugs, trikes) | **No** — no specialized-configuration photo in pool | Non-photo treatment: product detail / configuration diagram. | "Is there a genuine motorglider / glider-tug / trike application photo for this market?" |

**Honest finding:** only the **hub** route has a strong genuine installed-propeller/aircraft photo (`eprops-aircraft-closeup-sky-ranger-1200`). The other five markets lack genuine category-specific aircraft photos; `skyreach-bushcat-tailwheel-prebuy` is the only other genuine aircraft photo and is category-mismatched for Part 103 ultralights. **Gyroplanes and Specialized have no genuine photo at all.** Do not fabricate category associations; use non-photo treatments and the gap questions above until the owner supplies genuine imagery or confirms representative use.

**Product-imagery coverage gap:** page copy (`/e-props-dealer-support` L2663, L2699) names the families Durandal / Excalibur, Glorieuse, ASCALON and PLUG'n'FLY, but product imagery exists only for Durandal and Glorieuse 912/916. No Excalibur / ASCALON / PLUG'n'FLY product images are present — a visual coverage gap if those families are to be illustrated.

---

## 4. Visual / design pitfalls on the current E-PROPS page

References are to `content/pages.json` (`"e-props-dealer-support"` block, L2602–L2846) and `content/proof-assets.json`.

1. **Generic card clutter / section overload.** The route carries **21 content sections** (L2607–L2744) across four themes, against DESIGN-BRIEF L25 ("Avoid excessive cards, crowded badges…"). Many sections restate the same intake/authorization idea.
2. **Duplicated / near-duplicate headings.** Three "start with the aircraft/fitment" sections repeat the same framing: "Start with the aircraft and your goal" (L2609), "Start with fitment, documentation, and order readiness" (L2644), "Build the fitment picture before choosing hardware" (L2715). Authorization is re-covered in five sections: "Confirm the authorization path first" (L2650), "Authorization sequence" (L2656), "01 — authorization first" (L2668), "Authorization review packet" (L2674), plus the repeated "Authorization path" theme. Sales/after-sale is re-covered in "Setup, inspection and after-sale help" (L2623), "Sales, setup, warranty and repair support" (L2662), "Plan sales and after-sale support together" (L2710).
3. **Orphaned step numbering.** "01 — authorization first" (L2668) implies a numbered series, but no 02/03 sequence appears in the section list — a dangling numbered heading.
4. **Repeated generic CTA block.** "Plan this service with the shop" / `@workflow` (L2637–L2642) is a boilerplate CTA repeated across pages (legacy id `eprops-inquiry-heading`), adding clutter without route-specific value.
5. **Contradictory / uncertain DynaVibe captions.** Cross-page caption wording differs (proof-assets.json vs pages.json L1344/L1368 vs index L2115), and the body text (L1293, L1306) refuses any before/after pairing while the campaign context asserts an owner-attested before/after chronology. These must be reconciled **only** with the owner-attested chronology labeled (see §2).
6. **Hero reuse across routes.** `eprops-aircraft-closeup-sky-ranger-1200` is the `hero_id` for both `/e-props-dealer-support` (L2809) and `/rotax-gearbox-propeller-vibration` (L1378), reducing route differentiation.
7. **Typographic defect.** Stray space before a comma: "For owners already focused on E-PROPS , Lima Charlie Aero…" (L2645).
8. **Inconsistent family naming.** "PLUG'n'FLY" (L2663) vs "Plug'n'fly" (L2699) — inconsistent capitalization of the same family name within one page.
9. **Title vs heading mismatch (minor).** `title` "E-PROPS selection, setup and support" (L2603) vs `heading` "E-PROPS Dealer & Service Support" (L2604) — confirm which is intended for SEO/title vs on-page H1.

---

## 5. Limitations and consolidated owner questions

**This draft is not release authority.** It inventories existing rights-cleared assets and flags gaps; it does not approve publication, merge, or deployment. Rights are owner-attested, not independently license-verified. Manufacturer-origin product/document imagery carries an attribution/permission-scope caveat. Redactions recorded in the registry must be preserved; nothing here re-exposes private identifiers.

**Consolidated owner questions:**
1. **DynaVibe chronology source document** — capture the owner-attested BEFORE 1.27 IPS → AFTER 0.04 IPS chronology (aircraft, engine, prop, date, conditions, measurer) as a source document before any before/after caption is published (DESIGN-BRIEF L31; SOURCE-REGISTER Q2).
2. **Manufacturer product/document permission** — confirm whether E-PROPS written permission/attribution is required for the Durandal/Glorieuse product views and the redacted engineering packet / install checklist, and that no affiliation/endorsement is implied.
3. **Market imagery gaps** — supply genuine photos (or confirm representative non-photo treatments) for Gyroplanes, Part 103 Ultralights, and Specialized; confirm category fit for any SkyRanger/BushCat use on Light Sport / Experimental / Ultralights.
4. **SkyRanger / BushCat category** — confirm airworthiness-category wording so market routes are not implied approvals.
5. **Caption harmonization** — approve a single DynaVibe caption wording across hub, vibration, and index pages once the chronology is labeled.

*End of draft inventory.*
## P3 factory imagery (2026-12-18)

P3 campaign imagery (19 E-PROPS factory photographs used under owner-stated manufacturer permission) is registered with exact source URLs, credits and page placement in `ASSET-REGISTER-P3.md`. Third-party aircraft-gallery photos in the France site `pictures.php` gallery are excluded pending rights.

## P4 owner-amendment application imagery (2026-12-18)

P3 excluded the aircraft gallery in `pictures.php` because individual photographer rights were not independently documented. The owner’s later amendments (issue #30, comment 7846992687 and follow-ups through 7847646358) directed replacement of the Gyroplanes and Ultralights application imagery with actual aircraft from the E-PROPS France site, under the existing owner-stated manufacturer permission and with exact source/provenance records. This draft therefore adds seven gallery-card photographs: AutoGyro Calidus, Magni M16, Cavalon, ELA 10 Eclipse (detail), Humbert Tétras, DAR SOLO and ICP Savannah S.

- **Basis:** owner-stated permission for E-PROPS France website material (same basis recorded in `ASSET-REGISTER-P3.md`), accessed 2026-12-18. Each proof entry in `content/proof-assets.json` records the exact image URL, gallery page, gallery card caption linking to the E-PROPS aircraft catalogue, and the owner-instruction reference.
- **Caveat preserved:** final written manufacturer terms and any third-party photographer licence for individual gallery submissions have not been independently verified in this repository. These assets are marked `CLEARED` for this **private draft only**; confirm written terms or replace before any public release. This is recorded on every P4 proof entry and in `ASSET-REGISTER-P4.md`.
- **Caption discipline:** each use identifies the actual aircraft and category scope, marks the photo “Manufacturer gallery image — E-PROPS” (not LCA work), and states that it is application context, not a specific installation or fitment claim. US Part 103 eligibility is not asserted for European ULM/light aircraft. Only ICP Savannah S carries an explicit DURANDAL carbon-propeller label from the E-PROPS gallery card; it is still not an LCA installation.
- **Excluded still:** all other gallery photos not listed in `ASSET-REGISTER-P4.md`, and the third-party vendor catalogue images with unclear provenance.

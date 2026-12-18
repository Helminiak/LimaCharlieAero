# Safety-reference refresh — 18 December 2026 (DRAFT)

Scope: existing ROTAX notices and a clearly separate Swiss FOCA advisory. No operational limits, compliance determinations or maintenance instructions are created here. Production safety pages remain controlled by their existing review cadence.

## What was freshly retrieved and compared

| Record | Authority records checked 2026-12-18 | Manufacturer documents checked | Outcome / review-date decision |
|---|---|---|---|
| ROTAX gearbox notice (`rotax-gearbox-notice`) | FAA AD 2026-16-11, Federal Register doc 2026-16512 via official API: published 2026-08-13, effective 2026-08-28. EASA AD 2026-0170 page: issue 2026-09-01, effective 2026-09-08, revision/correction not applicable, supersedure none. | ROTAX ASB-2026-001 R00 (22 Jun 2026) and ASB_A-2026-001 R01 (2 Jul 2026) direct PDFs retrieved; headers match recorded revisions. | Linked official documents match the record. ROTAX dynamic library list not fully enumerated, so **partial**; original last-review/source-verified dates (2026-11-21) and history retained; partial receipt displayed on notice detail. |
| ROTAX turbocharger notice (`rotax-turbocharger-notice`) | FAA AD 2026-22-03, Federal Register doc 2026-22307 via official API: published 2026-11-02, effective 2026-11-04; correction C1-2026-22307 published 2026-11-18. EASA AD 2026-0178-E page: issue 2026-09-14, effective 2026-09-16, revision/correction not applicable, supersedure none; later approved ASB-2026-002 revision permitted. | ROTAX ASB-2026-002 R01 and ASB_A-2026-002 R01 direct PDFs retrieved; headers state Revision 01 dated 2026-09-11 superseding the 2026-09-03 initial issue. | Linked official documents match the record. Dynamic ROTAX library index partial; original dates retained; partial receipt displayed. |
| ROTAX 915 TBO extension (`rotax-915-tbo-extension`) | No FAA/EASA directive claimed for this optional service bulletin. | ROTAX SB-2026-003 and SB_A-2026-003 direct PDFs retrieved; headers match Initial Issue; optional extension from 1,200 h to 2,000 h for 915 iSc/915 iS series. | Linked PDFs verified; dynamic ROTAX library index not enumerated and later revisions not ruled out; **partial**; original dates retained; partial receipt displayed. |
| Swiss FOCA advisory (`foca-rotax-carburetor-power-loss-advisory`) — NEW, separate | FOCA English update “Update on engine faults with ROTAX carburetor engines”, 9 December 2026; companion German SAND 2024-003 page retrieved. Attempted English SAND URL returned 404 (recorded). | N/A — FOCA advisory, not a ROTAX bulletin. | Published 2026-12-18 in this draft as type `advisory`; source checked 2026-12-18; next review 2026-12-25. Clearly separated on `/owner-notices` from active ROTAX bulletins and FAA ADs; no root-cause conclusion asserted. |

## What is not verified / preserved limits

- ROTAX’s dynamic publication library is not fully machine-enumerable with the available retrieval method; no claim is made that no later ROTAX revision exists beyond the directly checked documents. Users must check the official portal before relying on a revision.
- Existing substantive notice content, earlier review dates and history were preserved; no review date was advanced where the full revision comparison did not succeed.
- FOCA English SAND page was unavailable at the attempted URL (404); the accessible German SAND 2024-003 page is linked and labelled as such.
- The advisory page states Swiss jurisdiction, carbureted ROTAX 912 S/ULS and 914 focus, ongoing investigation, and that it is **not** an FAA AD, ROTAX bulletin, airworthiness directive, root-cause finding or operational instruction. Existing active directives are not hidden or demoted.

## Reproduction

- Notice records: `content/updates.json` (`source_check` field on each notice; new `advisory` record).
- Retrieval scripts/logs: campaign workspace `p4/safety/` (not published); official URLs in `SOURCE-REGISTER.md` SRC-47/SRC-48.
- Build check: `tools/editorial.py` validates advisory authority/document/sources; `tools/render_site.py` displays separate advisory section and source-refresh receipts.

# Independent review — P4 owner amendment pass

**Reviewer:** OpenAI Codex CLI (read-only, existing subscription entitlement; no file modifications, no network/contact, no deployment).
**Date:** 18 December 2026
**Reviewed commit:** `6823f185ec42f0a3de149a9334365fe46efeef85` (diff against preserved handover `f6e3b6c892739f325749c215dc9231f55aea1a2c`; prior review at `0733ab0…`).
**Review basis:** actual repository diff and files, generated-markup inspection, 45 in-memory calculator checks (after fixes), syntax/JSON/editorial checks, saved screenshots and source records inspected; existing browser/performance receipts inspected but not rerun by reviewer.

## Verdict

- **MARKETING / CLAIMS: PASS**
- **ENGINEERING / CODE: PASS**
- **Remaining blockers:** none.

## Initial findings (fixed before final verdict)

The first read-only pass at `0733ab0…` returned CHANGES REQUIRED with three P2 findings, all fixed in `6823f18…`:

1. **Optional measured-before speed unit conversion** — `beforeSpeed` now uses the speed conversion path; both speed labels update when units switch; test confirms 190 km/h converts to 118.065 mph and displays 118.1 mph (190 km/h) after switching.
2. **Unsupported mass delta** — the comparison tool no longer subtracts a generic published mass example from the user’s measured installed mass; every family reports mass comparison as not computed pending exact same-model/diameter/spinner/spacer/hardware weight bills. This matches the claim discipline in the owner brief.
3. **Offline SMS links** — offline builder now treats `sms:` as external, disables those anchors, and scans for leftovers; verification confirms zero active http/https/mailto/tel/sms links.

## Re-review confirmation

Recheck at `6823f18…` confirmed:

- measured-before speed and labels convert correctly;
- all four families leave mass comparison uncomputed;
- offline transformation disables 199 SMS links in addition to other external links and leaves zero active external anchors;
- mobile macro responsive sizing/preload matches its selected source; no blocking visual defect found;
- gallery provenance matches saved manufacturer records; owner instructions authorize private-draft use under the stated permission; unresolved photographer rights remain a public-release hold;
- existing safety notices preserve dates/history with partial refresh disclosed; FOCA advisory remains separate from active directives;
- Pitts presentation, Warranty work, DynaVibe context and factory-calculator boundaries do not require broader redesign.

## Non-blocking note

`tools/render_site.py` labels the 1411 px macro image original as `1200w` in the desktop preload candidate list, omitting the actual 1200 px derivative from preload candidates. This can cause an unnecessary download at some desktop pixel densities; it is not a blocking defect and was left unchanged to avoid another review cycle.

*This review does not authorize publication, merge or deployment. Owner permission remains required.*

# E-PROPS P4 asset register — owner amendments (18 December 2026)

**DRAFT ONLY — private owner review; not released or deployed.** This register supplements `ASSET-REGISTER-P3.md`; where placements differ, this P4 register supersedes the P3 “Used on” column. Rights basis and caveats are in `EVIDENCE-RIGHTS.md` (“P4 owner-amendment application imagery”) and on each entry in `content/proof-assets.json`.

## P4 application photographs added to the build

All files are local WebP copies in `assets-src/images/eprops/factory/`, metadata stripped, source URLs accessed 2026-12-18 with the site cookie gate (`hep_ok=1`). They are E-PROPS catalogue/gallery images, not LCA work; permission rests on owner-stated manufacturer permission; third-party photographer rights are not independently confirmed and must be resolved before release.

| Proof ID | Gallery source URL | Gallery card / catalogue link | Local asset | Subject / caption scope | Current placement |
|---|---|---|---|---|---|
| `eprops-factory-calidus` | https://aircraft.e-props.fr/images/aeronefs/a/CALIDUS-01.jpg | `AUTOGYRO CALIDUS`, pictures page 6, card links `cPath=1_20_318` | `eprops-factory-calidus.webp` (600×600) | AutoGyro Calidus gyroplane in flight; manufacturer catalog/gallery image — E-PROPS | Gyroplanes hero |
| `eprops-factory-tetras` | https://aircraft.e-props.fr/images/aeronefs/a/TETRAS-02.jpg | `HUMBERT Tétras / Rotax 912S / E-Props`, page 6, `cPath=1_33_294` | `eprops-factory-tetras.webp` (600×600) | Humbert Tétras high-wing light aircraft in snow; European ULM/light category; no US Part 103 claim | Ultralights DURANDAL card |
| `eprops-factory-dar-solo` | https://aircraft.e-props.fr/images/aeronefs/a/DAR-02.jpg | `DAR SOLO / Thor 250 / E-Props`, page 20 | `eprops-factory-dar-solo.webp` (300×300) | DAR SOLO single-seat light aircraft in a workshop; lightweight category; no US Part 103 claim | Ultralights “Weight, inertia…” section image |
| `eprops-factory-savannah` | https://aircraft.e-props.fr/images/aeronefs/a/SAVANNAH-s-09.jpg | `ICP Savannah S / Rotax 912S / E-Props`, page 27, `cPath=1_33_265`; card alt names a 3-blade DURANDAL carbon propeller | `eprops-factory-savannah.webp` (600×600) | ICP Savannah S in flight with E-PROPS DURANDAL carbon propeller; European ULM/light category; no US Part 103 claim | Hub Ultralights tile; Ultralights hero |

## Worker integration assets retained with corrected scope

| Proof ID | Source | Corrected caption / placement |
|---|---|---|
| `eprops-factory-ela10-eclipse` | `ELA10-07.jpg`, page 12, `ELA 10 Eclipse / Rotax 914 / E-Props` | Caption now says “rotor and propeller detail”; used only on Hub Gyroplanes mosaic tile, not Gyroplanes hero |
| `eprops-factory-magni-m16` | `M16-11.jpg`, page 8, `Magni M16 / Rotax 914 / E-Props` | Gyroplanes DURANDAL card; credit says not a DURANDAL installation or fitment claim |
| `eprops-factory-cavalon` | `CAVALON-02.jpg`, page 16, `CAVALON / Rotax 914 / E-Props` | Gyroplanes EXCALIBUR card; credit says not an EXCALIBUR installation or fitment claim |
| `eprops-factory-skyranger-flight` | https://aircraft.e-props.fr/images/tech/skyranger.jpg | Alt/caption corrected to “on the ground” (not “in flight”); Hub Ultralights tile is now Savannah; retained on Ultralights EXCALIBUR card as E-PROPS SkyRanger test ultralight on the ground with non-fitment caveat |
| `eprops-factory-pitts-elias` | https://aircraft.e-props.fr/images/tech/pitts-elias.jpg | Experimental feature caption exactly “Experimental — Pitts aircraft, manufacturer image — E-PROPS”; hub factory reel |
| `eprops-factory-bilouis` | https://aircraft.e-props.fr/images/tech/bilouis.jpg | Ultralights section removed; now Engineering & Technology flight-test fleet image |
| `eprops-factory-glorieuse-blades` | https://aircraft.e-props.fr/images/GLORIEUSE/GLORIEUSE-BLADE.jpg | Gyroplanes hero replaced; retained on Hub macro detail and Engineering materials section |

## Removed / superseded in P4

- `eprops-factory-spacek-sd1` (gallery `SD-1-02.jpg`, page 5) was removed from the built registry because its tight nose/propeller close-up did not meet the owner’s requirement for an identifiable actual ultralight hero/application image. The source file is preserved outside the built tree at the campaign workspace `p4/replaced/eprops-factory-spacek-sd1.webp` and in Git history at the prior handover commit; it is not referenced by the site or shipped.
- Reader-facing text: the Experimental “Records & proof” negative disclaimer block was removed; the Pitts manufacturer image now appears as a standard feature panel. Hub Ultralights tile and market heroes were reassigned as above. Gyroplanes and Ultralights evidence sections remain bounded and honest where no LCA installation exists.

## Verification

- All 80 built proof subjects render; static verifier passes registry, watermark/clean-raster, provenance caption and coverage checks.
- Captions were re-read against the source gallery card titles and every “not a fitment claim / US Part 103 not asserted” caveat is rendered in the page HTML and captured screenshots.
- No image is described as LCA work. Manufacturer images are credited “Manufacturer image — E-PROPS” or “Manufacturer gallery image — E-PROPS”.

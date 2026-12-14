# NOTES: GD&T course 1 hands-on examples, v0.10.3 (builder seat)

v0.3 adds the new S02 lesson cases (see CHANGES_v0.3.md); v0.3.1 fixes only how sizes are displayed (see CHANGES_v0.3.1.md); v0.4 adds the S03 rows (see CHANGES_v0.4.md); v0.4.1 changes one S03 label (see CHANGES_v0.4.1.md); v0.4.2 corrects the S03-E1 RFS sentence (see CHANGES_v0.4.2.md); v0.4.3 changes one zone-kind wording (see CHANGES_v0.4.3.md); v0.5 adds the S04 requests F1-F5 and F7 (see CHANGES_v0.5.md); v0.5.1 fixes the S08 mount-hole nominal (see CHANGES_v0.5.1.md); v0.5.2 renames the S08 column nominal_mm to specified_mm (see CHANGES_v0.5.2.md); v0.6 adds the S05 requests F3-F8 and the form values by code (see CHANGES_v0.6.md); v0.7 adds the S06 requests F6-0 to F6-6 (see CHANGES_v0.7.md); v0.7.1 applies F7-1 to F7-3 (see CHANGES_v0.7.1.md); v0.7.2 adds S06 name-map rows (see CHANGES_v0.7.2.md); v0.8 adds the S07 requests F8-0 to F8-6 (see CHANGES_v0.8.md); v0.8.1 adds F9-1 and F9-3 (see CHANGES_v0.8.1.md); v0.9 adds the S08 requests F10-1 to F10-5 (see CHANGES_v0.9.md); v0.9.1 adds F11-1 and the U scope (see CHANGES_v0.9.1.md); v0.10 adds the S09 requests F12-1 to F12-5 (see CHANGES_v0.10.md); v0.10.1 applies F12-6 (see CHANGES_v0.10.1.md); v0.10.2 applies F12-7 and F12-8 (see CHANGES_v0.10.2.md); v0.10.3 applies F12-9 (see CHANGES_v0.10.3.md). v0.2 is kept unchanged in ../gdt1/; the v0.1 data are retired and not copied here.

Status: built, NOT verified. All data are synthetic. An independent checker must recompute the numbers by hand; the selfcheck below only shows that the files are consistent and repeatable.

Last selfcheck line (printed by make_facts.py): `PASS selfcheck: 53 examples, 441 numbers, rerun hash match yes`
Rerun proof: gen_examples.py and make_facts.py were run twice; sha256 over all CSV files, the Facts file and EXAMPLES.md was identical both times.

## How to rebuild
1. `python3 gen_examples.py` writes the 66 CSV files in the data folder (seed = seed_base from the family file + the fixed offset in OFFSET).
2. `python3 make_facts.py` writes Facts_GDT1.md and EXAMPLES.md and prints the selfcheck line.
numpy and the standard library; from v0.6 also scipy (linear programs in form_fit.py).

## What the selfcheck tests (and what it does not)
- Tests: CSV files on disk equal a fresh seeded run; outputs identical on a second render; every section S01 to S09 has an example; every result is at least 0.002 mm from its limit; S02, S05, S06, S07 and S08 each contain a pass, a fail and a borderline case; every bound-based verdict (S02-E2, S02-E3, S05) is decided by its upper or lower value; no example has more than 12 readings; ten frames; ten checker items; forbidden words and paths absent; every fact id appears in EXAMPLES.md.
- Does not test: whether the engineering statements are right. That is the checker's job.

## Design choices
- Outcomes are designed (which part passes, fails, is borderline); the seed sets the filler readings, the order of the cases and the signs. Critical readings are set on purpose so that no result ties with a limit.
- "Borderline" = distance to the limit at most 0.002 mm or 6 % of the tolerance, whichever is larger. My own rule; change if the course wants another.
- Sections S01-E1, S03, S04, S06-E1 and S09 are reading or structure exercises: their CSV is a table of sheet content, not measured readings. BUILDER_RULES asks for measured readings in each example; I could not see sensible "readings" for these four. verify
- S08 has 12 report lines; the 4 position lines carry two values each (16 values in all). I counted lines as readings. verify
- Dowel hole 2 in S08 is 0.002 outside its limit, exactly the minimum distance allowed (the check uses a 1e-9 allowance for floating point).

## Assumptions not in family.json (all flagged "assumed" in the files)
| Value | Used in | Comment |
|---|---|---|
| General tolerance plus/minus 0.2 mm | S01, S09 | No general tolerance in the family file. verify |
| Mount hole pattern centred on the plate (basic 10 and 110 from C, 10 and 70 from B) | S01, S07, S08, S09 | The family file gives the 100 x 60 pattern but not where it sits. verify |
| Edges out of square by 0.08 over 80 (demo data, not a tolerance) | S01-E2 | Only drives the two-set-up demo. |
| Pin surface straightness 0.006 | S05-E2 | verify |
| Pin derived median line straightness diameter 0.005 | S03, S05-E3 | Chosen so that 11.994 + 0.005 = 11.999 stays below the 12.000 bore. verify |
| Flange pilot circularity 0.008 | S03, S05-E4 | verify |
| Housing bore cylindricity 0.010 | S03, S05-E5 | verify |
| Housing top face parallelism 0.08 to A | S03, S06-E1 | verify |
| Housing angled face, basic 30 degrees to A, angularity 0.1; sine plate 100 mm | S03, S06-E3 | The family has no angled face at all; angularity needs one. verify |
| Flange hole position diameter 0.2 at RFS to A, B, C; clocking datum C (a flat on the rim); hole 1 at 0 degrees | S07-E1 | Family gives 0.2 at MMC only. 0.2 at RFS is tight for M8 in 9.0 holes. verify |
| Housing flatness of A 0.03, side face C perpendicularity 0.1, bore axis perpendicularity diameter 0.02 to A, centre stations at depths 3 and 47 | S06-E1, S06-E2 | Design hands-on values. verify |
| Coordinate tolerance plus/minus 0.1 for the conversion demo | S07-E3 | Teaching value only. |
| Bracket short edge (C) perpendicularity 0.1 to A and B | S09 | verify |
| Dowel holes: position diameter 0.1 at RFS; basic X 30 and 90 from C, Y 40 from B | S09 | Family gives no dowel location or tolerance. verify |
| Housing datums B (bore, axis square to mounting face A) and C (one side face) | S04 | Family names only datum A. verify |
| Shaft datum axis A = axis of the other bearing journal, for both runout frames | S03 frames 9 and 10 | Family gives the runout values but no datum. verify |

## Changes I would like in family.json (proposals only; I did not edit it)
1. Add a general tolerance for the title block.
2. Add the location of the bracket mount hole pattern and of the dowel holes, and a dowel position tolerance.
3. Add an RFS position value for the flange holes for course 1 (or confirm reuse of 0.2), and the hole start angle; add a clocking (tertiary) datum for the flange.
4. Add housing datums B and C, the bore direction relative to the mounting face, and an angled face (or name another part for angularity).
5. Add the form tolerances used in S05 (pin straightness, pilot circularity, bore cylindricity) and the housing parallelism.
6. Add a datum axis for the shaft.

## Items I am least sure of (verify)
1. Bounds used for hand verdicts (v0.2): S02 envelope max(D_max, D_min + bow) <= envelope <= D_max + bow for a pin (mirrored for the bore); S05-E1 midpoint-difference lower value; S05-E2 three-station lower value; S05-E3 largest r <= zone <= 2 x largest r; S05-E4 and S05-E5 lower value from two-point diameter spread / 2. Each holds to first order (small deviations against the part size) and for the points measured only. verify the arguments, and whether learners should see "upper and lower value" in course 1.
2. S06-E2 assumes a straight bore axis between two stations and extrapolates to the full depth (factor 50/44). verify
3. S06-E1 design values (0.03, 0.1, 0.08, diameter 0.02) are my choices, not family values; the reasons are short. verify
4. S07-E1: clocking datum C on the flange is an assumption; the family has no such feature. verify
5. S05-E3: straightness on the derived median line removes perfect form at MMC, boundary 11.999. verify clause and wording.
6. S04: which housing face is the mounting face, and that the bore is square to it, are my assumptions. verify
7. S01-E2 two-set-up model is a simple linear model of an out-of-square edge. verify
8. S06 inspection part (E3 to E5): range of readings assumes full seating and alignment (now stated). G2 and B2 have no point positions for a best-fit check.
9. S09 smallest-wall number ignores plate size variation at the far edges; item 8 is good practice only (now stated).
10. Reading-only examples (S01-E1, S03, S04, S06-E1, S09) and the missing S09 drawing need the owner's decision.

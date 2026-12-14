# GD&T for Design and Inspection 1: hands-on examples

Version 0.10.3. All data are synthetic and seeded (fictional Engxtech part family). Units: mm. Status: built, NOT verified. An independent checker must recompute the numbers by hand before use. Written by make_facts.py from the CSV files in the data folder; do not edit by hand.

Numbers followed by a code in square brackets are listed under that code in the Facts file. Displayed values are rounded; pass or fail is decided on the unrounded values. No result is closer than 0.002 mm to its limit. A result is called borderline when its distance to the limit is at most 0.002 mm or 6 percent of the tolerance, whichever is larger.

## S01: Reading a drawing and why GD&T

Hands-on in the curriculum: Read the Engxtech bracket sheet.


### S01-E1: Read the bracket sheet

Data file: `s01_e1_bracket_sheet.csv` (synthetic).

The table is the content of the synthetic Engxtech bracket sheet. Answer the reading questions from it.

| item | value | unit |
|---|---|---|
| plate length | 120.0 | mm |
| plate width | 80.0 | mm |
| plate thickness | 10.0 | mm |
| material | aluminium 6061-T6 plate |  |
| general tolerance (plus/minus) | 0.2 | mm |
| mount holes: count | 4 |  |
| mount holes: smallest diameter | 9.0 | mm |
| mount holes: largest diameter | 9.2 | mm |
| mount hole pattern: spacing along length | 100.0 | mm |
| mount hole pattern: spacing along width | 60.0 | mm |
| dowel holes: count | 2 |  |
| dowel holes: smallest diameter | 8.000 | mm |
| dowel holes: largest diameter | 8.015 | mm |
| datum feature A | bottom mounting face |  |
| datum feature B | long edge |  |
| datum feature C | short edge |  |

| # | Question | Worked answer |
|---|---|---|
| 1 | How many holes does the bracket have in total? | count = mount + dowel = 4 + 2 = 6 [S01-E1-N01] |
| 2 | What is the size tolerance band of a mount hole? | band = largest - smallest = 9.2 - 9.0 = 0.200 [S01-E1-N02] |
| 3 | What is the size tolerance band of a dowel hole? | band = 8.015 - 8.000 = 0.015 [S01-E1-N03] |
| 4 | How far is the first mount hole from the short edge, if the pattern is centred on the plate? | distance = (length - spacing) / 2 = (120 - 100) / 2 = 10.000 [S01-E1-N04] |
| 5 | How far is it from the long edge? | distance = (width - spacing) / 2 = (80 - 60) / 2 = 10.000 [S01-E1-N05] |
| 6 | What are the limits of the plate length under the general tolerance? | limits = 120 - 0.2 and 120 + 0.2 = 119.800 [S01-E1-N06] to 120.200 [S01-E1-N07] |
| 7 | What are the limits of the plate thickness under the general tolerance? | limits = 10 - 0.2 and 10 + 0.2 = 9.800 [S01-E1-N08] to 10.200 [S01-E1-N09] |
| 8 | Which surfaces are the datum features A, B and C? | A = bottom mounting face, B = long edge, C = short edge. |


### S01-E2: One bracket, two set-ups: what plus/minus leaves unclear

Data file: `s01_e2_two_setups.csv` (synthetic, seeded).

One synthetic bracket is measured twice. The distance of each mount hole from the short edge is toleranced plus/minus 0.2 mm (the general tolerance). In set-up 1 the long edge sits against the fence. In set-up 2 the short edge sits against the fence. The two edges are out of square by 0.08 mm over the 80 mm width, so the two set-ups give different readings. The plus/minus dimension does not say which set-up is right.

| hole | nominal_x_mm | hole_height_y_mm | setup1_x_mm | setup2_x_mm |
|---|---|---|---|---|
| 1 | 10.0 | 10.0 | 10.050 | 10.060 |
| 2 | 110.0 | 10.0 | 109.915 | 109.925 |
| 3 | 10.0 | 70.0 | 10.155 | 10.225 |
| 4 | 110.0 | 70.0 | 109.878 | 109.948 |

Formula: deviation = reading - nominal. The hole is accepted when the deviation is between -0.2 and +0.2 mm. Shift between set-ups = set-up 2 reading - set-up 1 reading.

| Hole | Deviation, set-up 1 | Set-up 1 | Deviation, set-up 2 | Set-up 2 | Shift |
|---|---|---|---|---|---|
| 1 | 10.050 - 10.0 = 0.050 [S01-E2-N01] | PASS | 10.060 - 10.0 = 0.060 [S01-E2-N02] | PASS | 0.010 [S01-E2-N03] |
| 2 | 109.915 - 110.0 = -0.085 [S01-E2-N04] | PASS | 109.925 - 110.0 = -0.075 [S01-E2-N05] | PASS | 0.010 [S01-E2-N06] |
| 3 | 10.155 - 10.0 = 0.155 [S01-E2-N07] | PASS | 10.225 - 10.0 = 0.225 [S01-E2-N08] | FAIL | 0.070 [S01-E2-N09] |
| 4 | 109.878 - 110.0 = -0.122 [S01-E2-N10] | PASS | 109.948 - 110.0 = -0.052 [S01-E2-N11] | PASS | 0.070 [S01-E2-N12] |

Result: 1 [S01-E2-N13] hole changes from accepted to rejected only because the set-up changed. A datum reference frame removes this choice.


## S02: Size, Rule #1 (envelope), limits and fits

Hands-on in the curriculum: Size checks on a pin and bore.


### S02-E1: Pin: local size checks

Data file: `s02_e1_pin_local_size.csv` (synthetic, seeded).

Pin diameter 12 g6, limits 11.983 to 11.994 mm (family file). Each reading is a two-point local size (micrometer). Rule for size: every local size must be between the two limits.

| pin | place | local_dia_mm |
|---|---|---|
| P1 | 5 mm from end, 0 deg | 11.985 |
| P1 | 20 mm from end, 0 deg | 11.988 |
| P1 | 20 mm from end, 90 deg | 11.987 |
| P1 | 35 mm from end, 0 deg | 11.991 |
| P2 | 5 mm from end, 0 deg | 11.980 |
| P2 | 20 mm from end, 0 deg | 11.991 |
| P2 | 20 mm from end, 90 deg | 11.988 |
| P2 | 35 mm from end, 0 deg | 11.987 |
| P3 | 5 mm from end, 0 deg | 11.986 |
| P3 | 20 mm from end, 0 deg | 11.986 |
| P3 | 20 mm from end, 90 deg | 11.992 |
| P3 | 35 mm from end, 0 deg | 11.987 |

Formula: smallest reading >= 11.983 (least material size) and largest reading <= 11.994 (maximum material size).

| Pin | Smallest | >= 11.983? | Largest | <= 11.994? | Size verdict |
|---|---|---|---|---|---|
| P1 | 11.985 [S02-E1-N01] | PASS (borderline: 0.0020 mm inside the limit) | 11.991 [S02-E1-N02] | PASS | PASS |
| P2 | 11.980 [S02-E1-N03] | FAIL | 11.991 [S02-E1-N04] | PASS | FAIL |
| P3 | 11.986 [S02-E1-N05] | PASS | 11.992 [S02-E1-N06] | PASS (borderline: 0.0020 mm inside the limit) | PASS |

Note: local sizes alone do not prove the envelope requirement. That is the next example.


### S02-E2: Pin: Rule #1 envelope check

Data file: `s02_e2_pin_envelope.csv` (synthetic, seeded).

Rule #1 in our own words: the surface of a regular feature of size must not go outside a perfect-form boundary at maximum material size. For the pin this boundary is a perfect cylinder of diameter 11.994 mm over the full 40 mm length. A bent pin needs a larger cylinder than its local size. The data give the smallest and largest local size and the bow of the axis (the diameter of the zone that holds the axis). From these the learner can bound the envelope size (the smallest perfect cylinder that holds the pin) without knowing where along the pin the large and small sections are:

- upper value (worst case) = D_max + bow;
- lower value (best case) = the larger of D_max and D_min + bow.

Decision: PASS is proven when the upper value <= 11.994; FAIL is proven when the lower value > 11.994; between the two, the readings cannot decide and a full-form GO ring gauge (or a CMM fit) is needed. Size: D_min must be >= 11.983. Bow that Rule #1 still allows at the largest size = 11.994 - D_max.

| pin | min_local_dia_mm | max_local_dia_mm | axis_bow_dia_mm |
|---|---|---|---|
| Q1 | 11.985 | 11.987 | 0.004 |
| Q2 | 11.986 | 11.988 | 0.003 |
| Q3 | 11.990 | 11.991 | 0.007 |
| Q4 | 11.987 | 11.990 | 0.002 |

| Pin | Local sizes in limits? | Bow allowed | Envelope, upper value | Envelope, lower value | Envelope <= 11.994? |
|---|---|---|---|---|---|
| Q1 | PASS | 11.994 - 11.987 = 0.007 [S02-E2-N01] | 11.987 + 0.004 = 11.991 [S02-E2-N02] | max(11.987, 11.985 + 0.004) = 11.989 [S02-E2-N03] | PASS, proven by the upper value |
| Q2 | PASS | 11.994 - 11.988 = 0.006 [S02-E2-N04] | 11.988 + 0.003 = 11.991 [S02-E2-N05] | max(11.988, 11.986 + 0.003) = 11.989 [S02-E2-N06] | PASS, proven by the upper value |
| Q3 | PASS | 11.994 - 11.991 = 0.003 [S02-E2-N07] | 11.991 + 0.007 = 11.998 [S02-E2-N08] | max(11.991, 11.990 + 0.007) = 11.997 [S02-E2-N09] | FAIL, proven by the lower value |
| Q4 | PASS | 11.994 - 11.990 = 0.004 [S02-E2-N10] | 11.990 + 0.002 = 11.992 [S02-E2-N11] | max(11.990, 11.987 + 0.002) = 11.990 [S02-E2-N12] | PASS, proven by the upper value (borderline: 0.0020 mm inside the limit) |

Reading the table: a pin can have every local size in limits and still fail Rule #1. The closer the pin is to maximum material size, the less bow it may have; at maximum material size it must be perfectly straight.


### S02-E3: Mating bore: Rule #1 envelope check and the fit

Data file: `s02_e3_bore_envelope.csv` (synthetic, seeded).

Mating bore diameter 12 H7, limits 12.000 to 12.018 mm (family file). For a hole, maximum material size is the smallest size, 12.000 mm. The perfect-form boundary is a perfect pin of diameter 12.000 mm that must enter the full depth. The envelope size of the bore is the largest perfect pin that enters. Bounds, as for the pin:

- lower value (worst case) = D_min - bow;
- upper value (best case) = the smaller of D_min and D_max - bow.

Decision: PASS is proven when the lower value >= 12.000; FAIL is proven when the upper value < 12.000. Size: D_max must be <= 12.018 (least material size).

| bore | min_local_dia_mm | max_local_dia_mm | axis_bow_dia_mm |
|---|---|---|---|
| R1 | 12.012 | 12.021 | 0.001 |
| R2 | 12.006 | 12.010 | 0.002 |
| R3 | 12.004 | 12.009 | 0.002 |
| R4 | 12.003 | 12.004 | 0.007 |

| Bore | Largest local size | <= 12.018? | Envelope, lower value | Envelope, upper value | Envelope >= 12.000? | Verdict |
|---|---|---|---|---|---|---|
| R1 | 12.021 | FAIL | 12.012 - 0.001 = 12.011 [S02-E3-N01] | min(12.012, 12.021 - 0.001) = 12.012 [S02-E3-N02] | PASS, proven by the lower value | FAIL |
| R2 | 12.010 | PASS | 12.006 - 0.002 = 12.004 [S02-E3-N03] | min(12.006, 12.010 - 0.002) = 12.006 [S02-E3-N04] | PASS, proven by the lower value | PASS |
| R3 | 12.009 | PASS | 12.004 - 0.002 = 12.002 [S02-E3-N05] | min(12.004, 12.009 - 0.002) = 12.004 [S02-E3-N06] | PASS, proven by the lower value (borderline: 0.0020 mm inside the limit) | PASS |
| R4 | 12.004 | PASS | 12.003 - 0.007 = 11.996 [S02-E3-N07] | min(12.003, 12.004 - 0.007) = 11.997 [S02-E3-N08] | FAIL, proven by the upper value | FAIL |

The fit that Rule #1 protects: smallest clearance = bore at maximum material - pin at maximum material = 12.000 - 11.994 = 0.006 [S02-E3-N09] mm. Largest clearance = 12.018 - 11.983 = 0.035 [S02-E3-N10] mm. Because both envelopes are perfect at maximum material size, a pin and a bore that both pass always assemble.


### S02-E4: New S02 lesson cases: grey zone, safe bend, a bore and a flange pilot

Data file: `s02_e4_new_envelope_cases.csv` (synthetic, designed values, no random draw).

New in v0.3. Bend is the diameter of the thinnest straight tube that holds the whole centre line (a zone width, not a deflection). For a pin or the flange pilot (external): lower value = the larger of D_max and D_min + bend; upper value = D_max + bend. For a bore (internal, the mirror): lower value = D_min - bend; upper value = the smaller of D_min and D_max - bend. Pass is proven when the bound on the safe side clears the size at MMC; fail is proven when the other bound is beyond it; otherwise the readings cannot decide (grey zone). A grey-zone case is not a fail: it needs a better check (a full-form gauge or a CMM fit). Safe bend = how much bend the size at MMC still allows at the largest local size of a pin (smallest of a bore). Displayed values follow the course number rule: no trailing zeros, except that a limit pair keeps matching decimals.

| case | kind | use | min_local_dia_mm | max_local_dia_mm | bend_dia_mm |
|---|---|---|---|---|---|
| Q5 | pin | S02.4 worked C (grey zone) | 11.986 | 11.990 | 0.006 |
| Q6 | pin | S02.2A faded practice (safe bend) | 11.986 | 11.989 | 0.002 |
| R5 | bore | S02.2B quiz 3 | 12.007 | 12.011 | 0.003 |
| F1 | pilot | S02.4 quiz 3 (transfer, grey zone) | 39.984 | 39.989 | 0.004 |

| Case | Spoken | Limits | Local sizes | Safe bend | Envelope, lower value | Envelope, upper value | Envelope verdict |
|---|---|---|---|---|---|---|---|
| Q5 | pin eight | 11.983 / 11.994 | PASS; PASS | 11.994 - 11.990 = 0.004 [S02-E4-N01] | max(11.990, 11.986 + 0.006) = 11.992 [S02-E4-N02] | 11.990 + 0.006 = 11.996 [S02-E4-N03] | CANNOT DECIDE (grey zone: lower value 11.992 <= 11.994 < upper value 11.996) |
| Q6 | a new pin | 11.983 / 11.994 | PASS; PASS | 11.994 - 11.989 = 0.005 [S02-E4-N04] | max(11.989, 11.986 + 0.002) = 11.989 [S02-E4-N05] | 11.989 + 0.002 = 11.991 [S02-E4-N06] | PASS, proven by the upper value |
| R5 | a new bore | 12.000 / 12.018 | PASS; PASS | 12.007 - 12.000 = 0.007 [S02-E4-N07] | 12.007 - 0.003 = 12.004 [S02-E4-N08] | min(12.007, 12.011 - 0.003) = 12.007 [S02-E4-N09] | PASS, proven by the lower value |
| F1 | a flange pilot | 39.975 / 39.991 | PASS; PASS (borderline: 0.0020 mm inside the limit) | 39.991 - 39.989 = 0.002 [S02-E4-N10] | max(39.989, 39.984 + 0.004) = 39.989 [S02-E4-N11] | 39.989 + 0.004 = 39.993 [S02-E4-N12] | CANNOT DECIDE (grey zone: lower value 39.989 <= 39.991 < upper value 39.993) |

Grey zone in words: for the grey-zone cases the size at MMC lies between the lower and the upper value, so the readings can neither prove a pass nor a fail.


### S02-E5: S02 quiz values and case counts

Data file: `s02_e5_quiz_values.csv` (synthetic, designed values, no random draw).

New in v0.3. Quiz values that the S02 lessons speak, and the counts for the S02.4 answer table (twelve cases: pins P1 to P3 from S02-E1, pins Q1 to Q4 from S02-E2, Q5 from S02-E4, bores R1 to R4 from S02-E3).

| case | use | item | value_mm | tol_plus_minus_mm |
|---|---|---|---|---|
| P4 | S02.1A quiz 1 | single local size reading | 11.990 |  |
| H1 | S02.3 quiz 3 | mount hole 1 distance from short edge | 10 | 0.2 |
| H2 | S02.3 quiz 3 | mount hole 2 distance from short edge | 110 | 0.2 |

P4 (one reading): 11.990 [S02-E5-N01] against 11.983 / 11.994: >= 11.983? PASS; <= 11.994? PASS.

Pin size room = size at MMC - other limit = 11.994 - 11.983 = 0.011 [S02-E5-N02]. Safe bend of a pin at the size at MMC = 11.994 - 11.994 = 0 [S02-E5-N03].

Hole spacing (each hole positioned plus/minus 0.2 from the same edge; Rule #1 does not control spacing): holes at 10 [S02-E5-N04] and 110 [S02-E5-N05], each ±0.2. Smallest spacing = (110 - 0.2) - (10 + 0.2) = 99.6 [S02-E5-N06]; largest spacing = (110 + 0.2) - (10 - 0.2) = 100.4 [S02-E5-N07].

Counts for the S02.4 answer table: cases = 12 [S02-E5-N08]; size verdict PASS = 10 [S02-E5-N09]; pin envelope (Q1 to Q5) PASS = 3 [S02-E5-N10], FAIL = 1 [S02-E5-N11], cannot decide = 1 [S02-E5-N12]; bore envelope (R1 to R4) PASS = 3 [S02-E5-N13], FAIL = 1 [S02-E5-N14], cannot decide = 0 [S02-E5-N15]. Borderline checks among the twelve cases = 5 [S02-E5-N16].


## S03: The feature control frame, symbols and basic dimensions

Hands-on in the curriculum: Read ten frames.


### S03-E1: Read ten feature control frames

Data file: `s03_e1_ten_frames.csv` (synthetic).

Each frame is given as structured text: characteristic, diameter symbol (yes or no), tolerance, modifier, datum references in order. Read each one aloud from left to right, then say what it means in plain words. Tolerances are in mm. Values marked assumed are not in the family file (see the notes).

| Frame | Part and feature | Characteristic | Dia. symbol | Tolerance | Modifier | Datums | Value source |
|---|---|---|---|---|---|---|---|
| 1 | bracket: bottom mounting face (datum feature A) | flatness | no | 0.05 | none | none | family |
| 2 | bracket: long edge (datum feature B) | perpendicularity | no | 0.1 | none | A | family |
| 3 | bracket: 4 mount holes, diameter 9.0 to 9.2 | position | yes | 0.25 | none (RFS by default) | A, B, C | family |
| 4 | pin: diameter 12 g6, frame attached to the size dimension | straightness | yes | 0.005 | none (RFS by default) | none | assumed |
| 5 | flange: pilot diameter 40 g6 | circularity | no | 0.008 | none | none | assumed |
| 6 | housing: bore diameter 40 H7 | cylindricity | no | 0.01 | none | none | assumed |
| 7 | housing: top face | parallelism | no | 0.08 | none | A | assumed |
| 8 | housing: angled face (assumed feature) | angularity | no | 0.1 | none | A | assumed |
| 9 | shaft: journal diameter 20 | circular runout | no | 0.03 | none | A | family value, datum assumed |
| 10 | shaft: journal diameter 20 | total runout | no | 0.05 | none | A | family value, datum assumed |

Worked answers:

| Frame | Read aloud | Plain-words meaning |
|---|---|---|
| 1 | Flatness, 0.05 [S03-E1-N01] mm, no datum reference. | Every point of the surface must stay inside two parallel planes 0.05 mm apart; the zone is not tied to any datum. Family of the characteristic: form. |
| 2 | Perpendicularity, 0.1 [S03-E1-N02] mm, to primary datum A. | Every point of the edge surface must stay inside two parallel planes 0.1 mm apart; the planes are exactly 90 degrees to datum plane A. Family of the characteristic: orientation. |
| 3 | Position, diameter 0.25 [S03-E1-N03] mm, to primary datum A, secondary datum B, tertiary datum C. | The axis of each hole must stay inside a cylinder of diameter 0.25 mm; each cylinder is square to datum A and sits at the basic dimensions from datums B and C. Family of the characteristic: location. |
| 4 | Straightness, diameter 0.005 [S03-E1-N04] mm, no datum reference. | The derived median line of the pin must stay inside a cylinder of diameter 0.005 mm; the zone is not tied to any datum. Family of the characteristic: form. |
| 5 | Circularity, 0.008 [S03-E1-N05] mm, no datum reference. | Each circular cross-section of the surface must stay inside two concentric circles 0.008 mm apart in radius; each cross-section is judged on its own. Family of the characteristic: form. |
| 6 | Cylindricity, 0.01 [S03-E1-N06] mm, no datum reference. | The whole bore surface must stay inside two coaxial cylinders 0.01 mm apart in radius; the zone is not tied to any datum. Family of the characteristic: form. |
| 7 | Parallelism, 0.08 [S03-E1-N07] mm, to primary datum A. | Every point of the top face must stay inside two parallel planes 0.08 mm apart; the planes are exactly parallel to datum plane A. Family of the characteristic: orientation. |
| 8 | Angularity, 0.1 [S03-E1-N08] mm, to primary datum A. | Every point of the angled face must stay inside two parallel planes 0.1 mm apart; the planes are at the basic angle of 30 degrees to datum plane A. Family of the characteristic: orientation. |
| 9 | Circular runout, 0.03 [S03-E1-N09] mm, to primary datum A. | The indicator reading on each circular element of the journal must stay inside a full indicator movement of 0.03 mm; one element at a time, while the shaft is turned one full turn about datum axis A (the axis of the other bearing journal). Family of the characteristic: runout. |
| 10 | Total runout, 0.05 [S03-E1-N10] mm, to primary datum A. | Every point of the whole journal surface must stay inside a full indicator movement of 0.05 mm; the indicator travels along the journal while the shaft turns about datum axis A (the axis of the other bearing journal). Family of the characteristic: runout. |

Count by family: form 4 [S03-E1-N11]; orientation 3 [S03-E1-N12]; location 1 [S03-E1-N13]; runout 2 [S03-E1-N14]. The profile family has no frame in this set. Frames 3 and 4 control features of size and apply regardless of feature size (RFS); the other eight control surfaces and carry no modifier.


### S03-E2: Basic coordinates of the bracket mount holes

Data file: `s07_e2_bracket_position.csv` (synthetic).

New in v0.4. The true position of each mount hole is set by basic dimensions: exact values in a box, with no tolerance of their own; the allowed variation is in the position frame. x is from datum C, y is from datum B. Values are copied from the S07-E2 data file (one source), shown as on the drawing.

| Hole | Basic x | Basic y |
|---|---|---|
| 1 | 10 [S03-E2-N01] | 10 [S03-E2-N02] |
| 2 | 110 [S03-E2-N03] | 10 [S03-E2-N04] |
| 3 | 10 [S03-E2-N05] | 70 [S03-E2-N06] |
| 4 | 110 [S03-E2-N07] | 70 [S03-E2-N08] |


### S03-E3: Two reading-only modifier frames (course 2 badge)

Data file: `s03_e3_reading_frames.csv` (synthetic).

New in v0.4. Reading only: name the modifier, do not use it (course 2 teaches its use). The modifier sits only in the tolerance box, after the value; no frame here puts a modifier after a datum letter. Values marked assumed are not in the family file.

| Frame | Part and feature | Characteristic | Dia. symbol | Tolerance | Modifier | Datums | Value source |
|---|---|---|---|---|---|---|---|
| 11 | flange: 4 bolt holes, diameter 9.0 to 9.2 | position | yes | 0.2 | MMC | A, B, C | family value; datums assumed (A flange face, B pilot axis, C clocking flat, as S07-E1) |
| 12 | housing: bore diameter 40 H7, 40.000 to 40.025 | position | yes | 0.1 | LMC | A, B, C | assumed (value and frame; datums A, B, C of the S04 three-planes scheme) |

Frame 11 tolerance: 0.2 [S03-E3-N01] mm.

Frame 12 tolerance: 0.1 [S03-E3-N02] mm.

Display columns for all twelve frames (zone kind from the zone shape; read aloud in the spoken form; text notation for the portal):

| Frame | Characteristic | Group | Zone kind | Read aloud | Text notation | Material condition |
|---|---|---|---|---|---|---|
| 1 | flatness | form | two parallel planes | Flatness, 0.05, no datum | [Flatness \| 0.05] | no modifier |
| 2 | perpendicularity | orientation | two parallel planes | Perpendicularity, 0.1, to datum A | [Perpendicularity \| 0.1 \| A] | no modifier |
| 3 | position | location | cylinder | Position, diameter 0.25, to datum A, B and C | [Position \| Ø0.25 \| A \| B \| C] | RFS |
| 4 | straightness | form | cylinder | Straightness, diameter 0.005, no datum | [Straightness \| Ø0.005] | RFS |
| 5 | circularity | form | two circles | Circularity, 0.008, no datum | [Circularity \| 0.008] | no modifier |
| 6 | cylindricity | form | two cylinders | Cylindricity, 0.01, no datum | [Cylindricity \| 0.01] | no modifier |
| 7 | parallelism | orientation | two parallel planes | Parallelism, 0.08, to datum A | [Parallelism \| 0.08 \| A] | no modifier |
| 8 | angularity | orientation | two parallel planes | Angularity, 0.1, to datum A | [Angularity \| 0.1 \| A] | no modifier |
| 9 | circular runout | runout (course 2) | name only | Circular runout, 0.03, to datum A | [Circular runout \| 0.03 \| A] | no modifier |
| 10 | total runout | runout (course 2) | name only | Total runout, 0.05, to datum A | [Total runout \| 0.05 \| A] | no modifier |
| 11 | position | location | cylinder | Position, diameter 0.2, maximum material condition, to datum A, B and C | [Position \| Ø0.2 Ⓜ \| A \| B \| C] | reading only (course 2) |
| 12 | position | location | cylinder | Position, diameter 0.1, least material condition, to datum A, B and C | [Position \| Ø0.1 Ⓛ \| A \| B \| C] | reading only (course 2) |

In the table the bar inside the text notation is escaped; the plain notation is listed in the Facts file.


## S04: Datums and the datum reference frame

Hands-on in the curriculum: Build a datum reference frame on the housing.


### S04-E1: A datum reference frame on the housing

Data file: `s04_e1_housing_drf.csv` (synthetic).

Housing block 100 x 80 x 50 mm (synthetic). A free part has 6 degrees of freedom: 3 translations (x, y, z) and 3 rotations (u about x, v about y, w about z). Here z is normal to the mounting face, x runs along the length and y along the width. The table gives two possible schemes. Count what each datum stops, in order of precedence.

| scheme | datum | datum_feature | feature_type | precedence | translations_stopped | rotations_stopped | min_contact_points |
|---|---|---|---|---|---|---|---|
| functional | A | mounting face | plane | primary | z | u v | 3 |
| functional | B | bore diameter 40 H7 (axis square to A) | cylinder | secondary | x y |  |  |
| functional | C | one side face | plane | tertiary |  | w | 1 |
| three planes | A | mounting face | plane | primary | z | u v | 3 |
| three planes | B | long side face | plane | secondary | y | w | 2 |
| three planes | C | short side face | plane | tertiary | x |  | 1 |

Formula: degrees stopped by a datum = translations stopped + rotations stopped. Degrees left = degrees left before - degrees stopped. A complete frame leaves 0.

Scheme: functional.

| Datum | Datum feature | Precedence | Translations stopped | Rotations stopped | Stopped | Left |
|---|---|---|---|---|---|---|
| A | mounting face | primary | z | u v | 1 + 2 = 3 [S04-E1-N01] | 6 - 3 = 3 [S04-E1-N02] |
| B | bore diameter 40 H7 (axis square to A) | secondary | x y | none | 2 + 0 = 2 [S04-E1-N03] | 3 - 2 = 1 [S04-E1-N04] |
| C | one side face | tertiary | none | w | 0 + 1 = 1 [S04-E1-N05] | 1 - 1 = 0 [S04-E1-N06] |

Scheme: three planes.

| Datum | Datum feature | Precedence | Translations stopped | Rotations stopped | Stopped | Left |
|---|---|---|---|---|---|---|
| A | mounting face | primary | z | u v | 1 + 2 = 3 [S04-E1-N07] | 6 - 3 = 3 [S04-E1-N08] |
| B | long side face | secondary | y | w | 1 + 1 = 2 [S04-E1-N09] | 3 - 2 = 1 [S04-E1-N10] |
| C | short side face | tertiary | x | none | 1 + 0 = 1 [S04-E1-N11] | 1 - 1 = 0 [S04-E1-N12] |

Why the functional scheme: the housing sits on its mounting face (A, the largest stable contact, 3 points at least), the flange pilot centres in the bore (B, an axis square to A stops the two sliding directions), and a side face (C) only has to stop the turn about the bore axis. The three-plane scheme is the one already known from the bracket; there the secondary plane needs 2 contact points and the tertiary plane 1.


### S04-E2: Contacts and freedoms: both housing schemes, frame order A, C, B, and a counter-example

Data file: `s04_e2_contact_model.csv` (synthetic, designed values, no random draw).

New in v0.5. Freedoms are counted by a contact model: each contact point stops motion along its normal; a datum stops what it adds to the earlier datums, in precedence order. Minimum contact points = the least number of separate contacts between the datum feature and its simulator that stops the freedoms in that row, given the earlier datums (checked: with one contact fewer the row stops less, or, for the self-sizing simulator in the bore, the part can slide out). Names: x, y, z slides; u, v, w turns about x, y, z. The contact points are model positions, not drawing values.

Scheme: functional; frame order A B C.

| Datum | Precedence | Datum feature | Simulator | Min. contact points | Contact condition | Stops | Stopped | Left |
|---|---|---|---|---|---|---|---|---|
| A | primary | mounting face | plane | 3 [S04-E2-N01] | 3 points not in one line, spread over the face | z u v | 3 [S04-E2-N02] | 3 [S04-E2-N03] |
| B | secondary | bore diameter 40 H7 (axis square to A) | self-sizing pin or expanding mandrel, set square to datum A (RMB) | 3 [S04-E2-N04] | 3 contacts: the self-sizing simulator touches the bore at 3 points, not all within half the circle | x y | 2 [S04-E2-N05] | 1 [S04-E2-N06] |
| C | tertiary | one side face (short face) | plane | 1 [S04-E2-N07] | 1 point off the line through the bore axis square to the face | w | 1 [S04-E2-N08] | 0 [S04-E2-N09] |

Scheme: functional, C on the bore-axis line (counter-example); frame order A B C.

| Datum | Precedence | Datum feature | Simulator | Min. contact points | Contact condition | Stops | Stopped | Left |
|---|---|---|---|---|---|---|---|---|
| A | primary | mounting face | plane | 3 [S04-E2-N10] | 3 points not in one line, spread over the face | z u v | 3 [S04-E2-N11] | 3 [S04-E2-N12] |
| B | secondary | bore diameter 40 H7 (axis square to A) | self-sizing pin or expanding mandrel, set square to datum A (RMB) | 3 [S04-E2-N13] | 3 contacts: the self-sizing simulator touches the bore at 3 points, not all within half the circle | x y | 2 [S04-E2-N14] | 1 [S04-E2-N15] |
| C | tertiary | one side face (short face) | plane | 1 [S04-E2-N16] | counter-example: the point lies on the line through the bore axis | none | 0 [S04-E2-N17] | 1 [S04-E2-N18] |

Scheme: three planes; frame order A B C.

| Datum | Precedence | Datum feature | Simulator | Min. contact points | Contact condition | Stops | Stopped | Left |
|---|---|---|---|---|---|---|---|---|
| A | primary | mounting face | plane | 3 [S04-E2-N19] | 3 points not in one line, spread over the face | z u v | 3 [S04-E2-N20] | 3 [S04-E2-N21] |
| B | secondary | long side face | plane | 2 [S04-E2-N22] | 2 points spread along the face, not stacked | y w | 2 [S04-E2-N23] | 1 [S04-E2-N24] |
| C | tertiary | short side face | plane | 1 [S04-E2-N25] | 1 point | x | 1 [S04-E2-N26] | 0 [S04-E2-N27] |

Scheme: three planes; frame order A C B.

| Datum | Precedence | Datum feature | Simulator | Min. contact points | Contact condition | Stops | Stopped | Left |
|---|---|---|---|---|---|---|---|---|
| A | primary | mounting face | plane | 3 [S04-E2-N28] | 3 points not in one line, spread over the face | z u v | 3 [S04-E2-N29] | 3 [S04-E2-N30] |
| C | secondary | short side face | plane | 2 [S04-E2-N31] | 2 points spread along the face, not stacked | x w | 2 [S04-E2-N32] | 1 [S04-E2-N33] |
| B | tertiary | long side face | plane | 1 [S04-E2-N34] | 1 point | y | 1 [S04-E2-N35] | 0 [S04-E2-N36] |


### S04-E3: The S01 two-set-up story under the datum reference frame A, B, C

Data file: `s04_e3_setup_edges.csv` (synthetic, designed values, no random draw).

New in v0.5. The bracket frames read datum A, then B, then C (B the long edge, C the short edge, from the S01 sheet). The set-up that follows the frame order puts the secondary datum feature, B, against the fence and lets the tertiary, C, touch the stop. No verdict here: position is taught in S07.

| Set-up | Edge against the fence | Order used | Follows A, B, C? | Hole 3 reading |
|---|---|---|---|---|
| 1 | long edge | A, B, C | yes | 10.155 [S04-E3-N01] |
| 2 | short edge | A, C, B | no | 10.225 [S04-E3-N02] |

The set-up that follows the frame: set-up 1 [S04-E3-N03].


### S04-E4: A width feature of size: the bracket slot and its centre plane

Data file: `s04_e4_width_feature.csv` (synthetic, designed values, no random draw).

New in v0.5 (assumed feature). A width gives a centre plane: the plane halfway between its two faces. Symmetric tolerance.

| part | feature | nominal_width_mm | plus_minus_mm | centre_plane_basic_x_mm | open_at | depth_mm | value_source |
|---|---|---|---|---|---|---|---|
| bracket | locating slot, open at the long edge opposite datum B | 12 | 0.05 | 60 | long edge opposite datum B | 15 | assumed (not in the family file) |

Width 12 ± 0.05: limits 11.950 [S04-E4-N01] to 12.050 [S04-E4-N02]; centre plane at basic x = 60 [S04-E4-N03], open at the long edge opposite datum B, depth 15 [S04-E4-N04].


### S04-E5: Datum targets on the housing as cast

Data file: `s04_e5_datum_targets.csv` (synthetic, designed values, no random draw).

New in v0.5 (assumed layout). Point targets, located by basic dimensions from the housing corner: A1 to A3 on the bottom face, B1 and B2 on the long side, C1 on the short side. The layout is checked with the contact model.

| Target | Datum | Face | Kind | Basic 1 | Basic 2 |
|---|---|---|---|---|---|
| A1 | A | bottom face (z = 0) | point | x = 15 [S04-E5-N01] | y = 15 [S04-E5-N02] |
| A2 | A | bottom face (z = 0) | point | x = 85 [S04-E5-N03] | y = 15 [S04-E5-N04] |
| A3 | A | bottom face (z = 0) | point | x = 50 [S04-E5-N05] | y = 65 [S04-E5-N06] |
| B1 | B | long side (y = 0) | point | x = 20 [S04-E5-N07] | z = 25 [S04-E5-N08] |
| B2 | B | long side (y = 0) | point | x = 80 [S04-E5-N09] | z = 25 [S04-E5-N10] |
| C1 | C | short side (x = 0) | point | y = 20 [S04-E5-N11] | z = 25 [S04-E5-N12] |

Targets per datum and freedoms stopped (contact model): A: 3 [S04-E5-N13] targets stop 3 [S04-E5-N14] (z u v); B: 2 [S04-E5-N15] targets stop 2 [S04-E5-N16] (y w); C: 1 [S04-E5-N17] target stops 1 [S04-E5-N18] (x).


### S04-E6: The face of the housing tapped holes

Data file: `s04_e6_tapped_hole_face.csv` (synthetic, designed values, no random draw).

New in v0.5. 4 [S04-E6-N01] tapped holes M8x1.25 on PCD 70 [S04-E6-N02], on the top face (opposite mounting face A), PCD centred on the bore axis. Source: family count, thread and PCD; face and centre assumed (the flange bolts on here).


## S05: Form: flatness, straightness, circularity, cylindricity

Hands-on in the curriculum: Seeded readings: pass or fail.


### S05-E1: Flatness of the bracket mounting face

Data file: `s05_e1_flatness.csv` (synthetic, seeded).

Flatness tolerance 0.05 mm on datum feature A of the bracket (family file). Zone: two parallel planes 0.05 mm apart, free to tilt; the whole surface must lie between them. Set-up: the bracket rests on three adjustable supports and is roughly levelled, then a dial indicator, zeroed on point 1, is read at 6 points (x, y in mm). Point 5 is the centre of the four corners; point 6 is the middle of the edge from point 1 to point 2. Two synthetic parts.

Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). A few points can also miss the highest or lowest spot of the real surface.

| part | point | x_mm | y_mm | reading_mm |
|---|---|---|---|---|
| F1 | 1 | 10 | 10 | +0.000 |
| F1 | 2 | 110 | 10 | -0.035 |
| F1 | 3 | 110 | 70 | -0.003 |
| F1 | 4 | 10 | 70 | -0.038 |
| F1 | 5 | 60 | 40 | +0.009 |
| F1 | 6 | 60 | 10 | -0.003 |
| F2 | 1 | 10 | 10 | +0.000 |
| F2 | 2 | 110 | 10 | +0.010 |
| F2 | 3 | 110 | 70 | +0.017 |
| F2 | 4 | 10 | 70 | +0.007 |
| F2 | 5 | 60 | 40 | -0.050 |
| F2 | 6 | 60 | 10 | +0.004 |

Upper value = highest reading - lowest reading (the levelled plane is one allowed orientation of the zone). Lower value = the largest of: |r5 - (r1 + r3)/2|, |r5 - (r2 + r4)/2|, |(r1 + r3)/2 - (r2 + r4)/2|, |r6 - (r1 + r2)/2|. Why: a tilt of the plane changes a midpoint reading by exactly the mean of the two end readings, so these differences do not depend on the levelling and cannot exceed the true flatness. Tolerance 0.05.

| Part | Upper value | Four midpoint differences -> lower value | Verdict |
|---|---|---|---|
| F1 | +0.009 - (-0.038) = 0.047 [S05-E1-N01] | 0.0105, 0.0455, 0.0350, 0.0145 -> 0.0455 [S05-E1-N02] | PASS, proven by the upper value (borderline: 0.0030 mm inside the limit) |
| F2 | +0.017 - (-0.050) = 0.067 [S05-E1-N03] | 0.0585, 0.0585, 0.0000, 0.0010 -> 0.0585 [S05-E1-N04] | FAIL, proven by the lower value |


### S05-E2: Straightness of a surface line element on the pin

Data file: `s05_e2_straightness_surface.csv` (synthetic, seeded).

Straightness tolerance 0.006 mm on the pin surface (assumed value; S05-E2 and S05-E3 are two alternative drawings of the pin, not one drawing). Zone: for each line element along the pin, two parallel straight lines 0.006 mm apart. Set-up: the pin is held still and an indicator travels along one line element, parallel to the pin. Two line elements (0 and 90 degrees), 6 stations each. The readings include a tilt of the set-up, which is removed with a line through the first and last reading.

Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). A few points can also miss the highest or lowest spot of the real surface.

| line_element | station_x_mm | reading_mm |
|---|---|---|
| 0 deg | 5 | -0.002 |
| 0 deg | 11 | +0.004 |
| 0 deg | 17 | +0.003 |
| 0 deg | 23 | +0.008 |
| 0 deg | 29 | +0.009 |
| 0 deg | 35 | +0.013 |
| 90 deg | 5 | -0.001 |
| 90 deg | 11 | -0.002 |
| 90 deg | 17 | +0.009 |
| 90 deg | 23 | +0.011 |
| 90 deg | 29 | +0.004 |
| 90 deg | 35 | +0.009 |

Formulas: line value at a station = r_first + (r_last - r_first) x (x - x_first) / (x_last - x_first). Corrected value = reading - line value. Upper value = highest corrected - lowest corrected. Lower value: take any three stations a < m < b; the height of station m above (or below) the straight line through stations a and b cannot exceed the true straightness; use the three stations that give the largest height. Tolerance 0.006. The feature passes only if every line element passes.

Line element 0 deg: slope of the end-point line = (+0.013 - (-0.002)) / (35 - 5) = 0.00050 [S05-E2-N01]

| Station x | Reading | Line value | Corrected |
|---|---|---|---|
| 5 | -0.002 | -0.0020 | +0.0000 |
| 11 | +0.004 | +0.0010 | +0.0030 |
| 17 | +0.003 | +0.0040 | -0.0010 |
| 23 | +0.008 | +0.0070 | +0.0010 |
| 29 | +0.009 | +0.0100 | -0.0010 |
| 35 | +0.013 | +0.0130 | +0.0000 |

Upper value = +0.0030 - (-0.0010) = 0.0040 [S05-E2-N02]. Lower value: station 11 against the line through stations 5 and 17: +0.004 - (-0.002 + (+0.003 - (-0.002)) x (11 - 5) / (17 - 5)) = 0.0035 [S05-E2-N03]. Verdict: PASS, proven by the upper value (borderline: 0.0020 mm inside the limit).

Line element 90 deg: slope of the end-point line = (+0.009 - (-0.001)) / (35 - 5) = 0.00033 [S05-E2-N04]

| Station x | Reading | Line value | Corrected |
|---|---|---|---|
| 5 | -0.001 | -0.0010 | +0.0000 |
| 11 | -0.002 | +0.0010 | -0.0030 |
| 17 | +0.009 | +0.0030 | +0.0060 |
| 23 | +0.011 | +0.0050 | +0.0060 |
| 29 | +0.004 | +0.0070 | -0.0030 |
| 35 | +0.009 | +0.0090 | +0.0000 |

Upper value = +0.0060 - (-0.0030) = 0.0090 [S05-E2-N05]. Lower value: station 17 against the line through stations 11 and 29: +0.009 - (-0.002 + (+0.004 - (-0.002)) x (17 - 11) / (29 - 11)) = 0.0090 [S05-E2-N06]. Verdict: FAIL, proven by the lower value.

Feature verdict (both line elements): FAIL.


### S05-E3: Straightness of the derived median line of the pin

Data file: `s05_e3_straightness_median_line.csv` (synthetic, seeded).

Straightness tolerance diameter 0.005 mm, attached to the size dimension of the pin (assumed value). Zone: a cylinder of diameter 0.005 mm, free in location and direction, that must contain the derived median line (the line through the centres of the cross-sections). Data: centre of the cross-section at 3 stations, in y and z, measured from the straight line that joins the centres of the two end sections (stations 0 and 40 mm, both zero by definition). Two synthetic pins.

Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). A few points can also miss the highest or lowest spot of the real surface.

| pin | station_x_mm | centre_y_mm | centre_z_mm |
|---|---|---|---|
| M1 | 10 | +0.0011 | -0.0009 |
| M1 | 20 | +0.0001 | -0.0005 |
| M1 | 30 | +0.0005 | +0.0006 |
| M2 | 10 | -0.0008 | -0.0002 |
| M2 | 20 | +0.0014 | -0.0005 |
| M2 | 30 | +0.0060 | -0.0045 |

Formulas: radial offset r = sqrt(y^2 + z^2) at each station. Upper value = 2 x largest r (a cylinder centred on the end-to-end line, of that diameter, holds every centre). Lower value = largest r (the two end centres and that station lie in one plane; no cylinder narrower than the height of that triangle can hold all three). Tolerance 0.005.

Pin M1:

| Station x | y | z | Radial offset r |
|---|---|---|---|
| 10 | +0.0011 | -0.0009 | sqrt(0.00000121 + 0.00000081) = 0.00142 [S05-E3-N01] |
| 20 | +0.0001 | -0.0005 | sqrt(0.00000001 + 0.00000025) = 0.00051 [S05-E3-N02] |
| 30 | +0.0005 | +0.0006 | sqrt(0.00000025 + 0.00000036) = 0.00078 [S05-E3-N03] |

Upper value = 2 x 0.00142 = 0.00284 [S05-E3-N04]; lower value = 0.00142 [S05-E3-N05]. Verdict: PASS, proven by the upper value.

Pin M2:

| Station x | y | z | Radial offset r |
|---|---|---|---|
| 10 | -0.0008 | -0.0002 | sqrt(0.00000064 + 0.00000004) = 0.00082 [S05-E3-N06] |
| 20 | +0.0014 | -0.0005 | sqrt(0.00000196 + 0.00000025) = 0.00149 [S05-E3-N07] |
| 30 | +0.0060 | -0.0045 | sqrt(0.00003600 + 0.00002025) = 0.00750 [S05-E3-N08] |

Upper value = 2 x 0.00750 = 0.01500 [S05-E3-N09]; lower value = 0.00750 [S05-E3-N10]. Verdict: FAIL, proven by the lower value.

What this control changes: with straightness on the derived median line, perfect form at maximum material size is no longer required. The pin may then need a boundary of 11.994 + 0.005 = 11.999 [S05-E3-N11] mm, which is still smaller than the smallest bore, 12.000 mm. [Not used in the course: D-C1-05 / S5-4b HELD.]


### S05-E4: Circularity of the flange pilot

Data file: `s05_e4_circularity.csv` (synthetic, seeded).

Circularity tolerance 0.008 mm on the flange pilot, diameter 40 g6 (assumed value). Zone: in each cross-section, two concentric circles 0.008 mm apart in radius, centre free. Data: radial deviation from a reference circle at 6 angles, one cross-section per part, on a rotary table. Two synthetic parts.

Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). A few points can also miss the highest or lowest spot of the real surface.

| part | angle_deg | radial_dev_mm |
|---|---|---|
| K1 | 0 | +0.000 |
| K1 | 60 | +0.002 |
| K1 | 120 | +0.001 |
| K1 | 180 | +0.000 |
| K1 | 240 | -0.002 |
| K1 | 300 | +0.003 |
| K2 | 0 | -0.004 |
| K2 | 60 | -0.003 |
| K2 | 120 | +0.006 |
| K2 | 180 | -0.004 |
| K2 | 240 | -0.003 |
| K2 | 300 | +0.007 |

Formulas: upper value = largest - smallest radial deviation (the table centre is one allowed centre). Two-point diameter change at angle a = r(a) + r(a + 180); a shift of the centre does not change it. Lower value = (largest - smallest of the three two-point diameter changes) / 2. Tolerance 0.008.

| Part | Upper value | Diameter changes at 0, 60, 120 deg | Lower value | Verdict |
|---|---|---|---|---|
| K1 | +0.003 - (-0.002) = 0.005 [S05-E4-N01] | +0.000, +0.000, +0.004 | (+0.004 - (+0.000)) / 2 = 0.0020 [S05-E4-N02] | PASS, proven by the upper value |
| K2 | +0.007 - (-0.004) = 0.011 [S05-E4-N03] | -0.008, -0.006, +0.013 | (+0.013 - (-0.008)) / 2 = 0.0105 [S05-E4-N04] | FAIL, proven by the lower value |


### S05-E5: Cylindricity of the housing bore

Data file: `s05_e5_cylindricity.csv` (synthetic, seeded).

Cylindricity tolerance 0.01 mm on the housing bore, diameter 40 H7 (assumed value). Zone: two coaxial cylinders 0.01 mm apart in radius, axis free; the whole bore surface must lie between them. Data: radial deviation from one common reference axis at 3 depths and 4 angles. One synthetic bore.

Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). A few points can also miss the highest or lowest spot of the real surface.

| section_depth_mm | angle_deg | radial_dev_mm |
|---|---|---|
| 8 | 0 | -0.004 |
| 8 | 90 | -0.006 |
| 8 | 180 | -0.003 |
| 8 | 270 | -0.005 |
| 25 | 0 | +0.000 |
| 25 | 90 | +0.001 |
| 25 | 180 | +0.002 |
| 25 | 270 | +0.003 |
| 42 | 0 | +0.010 |
| 42 | 90 | +0.011 |
| 42 | 180 | +0.008 |
| 42 | 270 | +0.009 |

Formulas: range in one section = largest - smallest radial deviation in that section. Upper value = largest - smallest of all readings together. Two-point diameter change = r(a) + r(a + 180) in one section; it does not depend on where the axis is. Lower value = (largest - smallest of all six diameter changes) / 2, because both zone cylinders have the same diameter at every depth. Tolerance 0.01.

| Depth | Range in the section | Diameter changes at 0 and 90 deg |
|---|---|---|
| 8 | -0.003 - (-0.006) = 0.003 [S05-E5-N01] | -0.007, -0.011 |
| 25 | +0.003 - (+0.000) = 0.003 [S05-E5-N02] | +0.002, +0.004 |
| 42 | +0.011 - (+0.008) = 0.003 [S05-E5-N03] | +0.018, +0.020 |

Upper value = +0.011 - (-0.006) = 0.017 [S05-E5-N04]; lower value = (+0.020 - (-0.011)) / 2 = 0.0155 [S05-E5-N05]. Verdict: FAIL, proven by the lower value. Each section on its own is round enough, but the bore gets wider with depth (taper), and cylindricity sees that.


### S05-E6: Flatness practice part F3 (bracket face)

Data file: `s05_e6_flatness_practice.csv` (synthetic, seeded).

New in v0.6. Same six-point layout and formulas as S05-E1. Request F3: PASS proven by the upper value.

| part | point | x_mm | y_mm | reading_mm | instrument |
|---|---|---|---|---|---|
| F3 | 1 | 10 | 10 | +0.000 | dial indicator, resolution 0.001 |
| F3 | 2 | 110 | 10 | -0.026 | dial indicator, resolution 0.001 |
| F3 | 3 | 110 | 70 | -0.038 | dial indicator, resolution 0.001 |
| F3 | 4 | 10 | 70 | -0.032 | dial indicator, resolution 0.001 |
| F3 | 5 | 60 | 40 | -0.020 | dial indicator, resolution 0.001 |
| F3 | 6 | 60 | 10 | -0.036 | dial indicator, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| F3 | dial indicator, resolution 0.001 | 0.05 | 0.038 [S05-E6-N01] | 0.023 [S05-E6-N02] | PASS, proven by the upper value | 0.023 [S05-E6-N03] | 0.028 [S05-E6-N04] |


### S05-E7: One more surface line element (180 deg)

Data file: `s05_e7_line_element_practice.csv` (synthetic, seeded).

New in v0.6. S05-E2 layout and method: the tilt is removed with the line through the first and last reading. Corrected readings: +0.000, +0.001, +0.000, -0.001, +0.002, +0.000. Request F4: PASS proven by the upper value.

| line_element | station_x_mm | reading_mm | instrument |
|---|---|---|---|
| 180 deg | 5 | +0.005 | dial indicator, resolution 0.001 |
| 180 deg | 11 | +0.004 | dial indicator, resolution 0.001 |
| 180 deg | 17 | +0.001 | dial indicator, resolution 0.001 |
| 180 deg | 23 | -0.002 | dial indicator, resolution 0.001 |
| 180 deg | 29 | -0.001 | dial indicator, resolution 0.001 |
| 180 deg | 35 | -0.005 | dial indicator, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| line 180 deg | dial indicator, resolution 0.001 | 0.006 | 0.003 [S05-E7-N01] | 0.0027 [S05-E7-N02] | PASS, proven by the upper value | 0.0027 [S05-E7-N03] | 0.0029 [S05-E7-N04] |


### S05-E8: Circularity part K3: two software methods, two verdicts

Data file: `s05_e8_circularity_two_methods.csv` (synthetic, seeded).

New in v0.6. Request F5. Minimum zone and least squares are two methods of evaluating the same readings; least squares never gives a smaller value (S5-3a). Here the minimum zone is inside 0.008 and least squares is over it, so a report must name its method. No method is stated as the standard's default (S5-3b HELD). The hand bounds cannot decide.

| part | angle_deg | radial_dev_mm | instrument |
|---|---|---|---|
| K3 | 0 | -0.005 | dial indicator on a rotary table, resolution 0.001 |
| K3 | 60 | +0.006 | dial indicator on a rotary table, resolution 0.001 |
| K3 | 120 | +0.001 | dial indicator on a rotary table, resolution 0.001 |
| K3 | 180 | +0.000 | dial indicator on a rotary table, resolution 0.001 |
| K3 | 240 | +0.003 | dial indicator on a rotary table, resolution 0.001 |
| K3 | 300 | +0.001 | dial indicator on a rotary table, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| K3 | dial indicator on a rotary table, resolution 0.001 | 0.008 | 0.011 [S05-E8-N01] | 0.007 [S05-E8-N02] | CANNOT DECIDE (grey zone: lower value 0.007 <= 0.008 < upper value 0.011) | 0.0073 [S05-E8-N03] | 0.0097 [S05-E8-N04] |


### S05-E9: Median-line straightness from raw centres (tilt removed)

Data file: `s05_e9_median_line_raw.csv` (synthetic, seeded).

New in v0.6. Seat 18 Must and seat 16 P5-3. The measuring machine gives the centre of each cross-section, including the two end sections (stations 0 and 40). First remove the tilt and displacement with the line through the first and last centre (the end-centre reference); then upper value = 2 x largest offset from that line, lower value = the largest offset. These are the S05-E3 pins with a set-up tilt and displacement added: the tilt-free values equal the S05-E3 values, and M2 fails by the minimum zone as well. The raw largest offset is shown only as a teaching contrast: it is not a form value.

| pin | station_x_mm | centre_y_mm | centre_z_mm | instrument |
|---|---|---|---|---|
| M1 | 0 | +0.0018 | +0.0030 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M1 | 10 | +0.0027 | +0.0022 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M1 | 20 | +0.0015 | +0.0027 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M1 | 30 | +0.0017 | +0.0039 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M1 | 40 | +0.0010 | +0.0034 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M2 | 0 | +0.0032 | -0.0001 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M2 | 10 | +0.0027 | -0.0004 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M2 | 20 | +0.0052 | -0.0008 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M2 | 30 | +0.0101 | -0.0049 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M2 | 40 | +0.0044 | -0.0005 | measuring machine (centre of each cross-section), resolution 0.0001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares | Raw largest offset (contrast only) |
|---|---|---|---|---|---|---|---|---|
| M1 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.005 | 0.0028 [S05-E9-N01] | 0.0014 [S05-E9-N02] | PASS, proven by the upper value | 0.0015 [S05-E9-N03] | 0.0018 [S05-E9-N04] | 0.0043 [S05-E9-N05] |
| M2 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.005 | 0.015 [S05-E9-N06] | 0.0075 [S05-E9-N07] | FAIL, proven by the lower value | 0.0077 [S05-E9-N08] | 0.01 [S05-E9-N09] | 0.0112 [S05-E9-N10] |


### S05-E10: A straight pin set tilted: the raw offset trap

Data file: `s05_e10_median_line_tilted.csv` (synthetic, seeded).

New in v0.6. Teaching contrast. Pin M3 is straight but sits tilted and displaced on the machine. Its raw largest offset is over 0.005, yet every tilt-free value is 0: the pin passes. Never judge from raw offsets.

| pin | station_x_mm | centre_y_mm | centre_z_mm | instrument |
|---|---|---|---|---|
| M3 | 0 | +0.0000 | -0.0033 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M3 | 10 | +0.0015 | -0.0031 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M3 | 20 | +0.0030 | -0.0029 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M3 | 30 | +0.0045 | -0.0027 | measuring machine (centre of each cross-section), resolution 0.0001 |
| M3 | 40 | +0.0060 | -0.0025 | measuring machine (centre of each cross-section), resolution 0.0001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares | Raw largest offset (contrast only) |
|---|---|---|---|---|---|---|---|---|
| M3 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.005 | 0 [S05-E10-N01] | 0 [S05-E10-N02] | PASS, proven by the upper value | 0 [S05-E10-N03] | 0 [S05-E10-N04] | 0.0065 [S05-E10-N05] |


### S05-E11: Hands-on H1: flatness

Data file: `s05_e11_h1_flatness.csv` (synthetic, seeded).

New in v0.6. Request F6: PASS proven by the upper value.

| case | point | x_mm | y_mm | reading_mm | instrument |
|---|---|---|---|---|---|
| H1 | 1 | 10 | 10 | +0.000 | dial indicator, resolution 0.001 |
| H1 | 2 | 110 | 10 | -0.012 | dial indicator, resolution 0.001 |
| H1 | 3 | 110 | 70 | -0.014 | dial indicator, resolution 0.001 |
| H1 | 4 | 10 | 70 | -0.031 | dial indicator, resolution 0.001 |
| H1 | 5 | 60 | 40 | -0.008 | dial indicator, resolution 0.001 |
| H1 | 6 | 60 | 10 | -0.034 | dial indicator, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| H1 | dial indicator, resolution 0.001 | 0.05 | 0.034 [S05-E11-N01] | 0.028 [S05-E11-N02] | PASS, proven by the upper value | 0.0283 [S05-E11-N03] | 0.0353 [S05-E11-N04] |


### S05-E12: Hands-on H2: circularity

Data file: `s05_e12_h2_circularity.csv` (synthetic, seeded).

New in v0.6. Request F6: FAIL proven by the lower value.

| case | angle_deg | radial_dev_mm | instrument |
|---|---|---|---|
| H2 | 0 | -0.004 | dial indicator on a rotary table, resolution 0.001 |
| H2 | 60 | -0.007 | dial indicator on a rotary table, resolution 0.001 |
| H2 | 120 | +0.006 | dial indicator on a rotary table, resolution 0.001 |
| H2 | 180 | -0.006 | dial indicator on a rotary table, resolution 0.001 |
| H2 | 240 | +0.000 | dial indicator on a rotary table, resolution 0.001 |
| H2 | 300 | +0.006 | dial indicator on a rotary table, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| H2 | dial indicator on a rotary table, resolution 0.001 | 0.008 | 0.013 [S05-E12-N01] | 0.011 [S05-E12-N02] | FAIL, proven by the lower value | 0.0125 [S05-E12-N03] | 0.014 [S05-E12-N04] |


### S05-E13: Hands-on H3: surface straightness

Data file: `s05_e13_h3_line_element.csv` (synthetic, seeded).

New in v0.6. Request F6: cannot decide by hand (upper value over, lower value inside). The minimum zone is given for the full evaluation (for example by software).

| case | station_x_mm | reading_mm | instrument |
|---|---|---|---|
| H3 | 5 | +0.005 | dial indicator, resolution 0.001 |
| H3 | 11 | +0.003 | dial indicator, resolution 0.001 |
| H3 | 17 | +0.002 | dial indicator, resolution 0.001 |
| H3 | 23 | -0.007 | dial indicator, resolution 0.001 |
| H3 | 29 | -0.011 | dial indicator, resolution 0.001 |
| H3 | 35 | -0.010 | dial indicator, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| H3 | dial indicator, resolution 0.001 | 0.006 | 0.007 [S05-E13-N01] | 0.005 [S05-E13-N02] | CANNOT DECIDE (grey zone: lower value 0.005 <= 0.006 < upper value 0.007) | 0.005 [S05-E13-N03] | 0.0058 [S05-E13-N04] |


### S05-E14: Hands-on H4: cylindricity of a bore

Data file: `s05_e14_h4_cylindricity.csv` (synthetic, seeded).

New in v0.6. Request F6: PASS proven by the upper value.

| case | section_depth_mm | angle_deg | radial_dev_mm | instrument |
|---|---|---|---|---|
| H4 | 8 | 0 | -0.002 | dial indicator, resolution 0.001 |
| H4 | 8 | 90 | +0.000 | dial indicator, resolution 0.001 |
| H4 | 8 | 180 | -0.003 | dial indicator, resolution 0.001 |
| H4 | 8 | 270 | +0.001 | dial indicator, resolution 0.001 |
| H4 | 25 | 0 | -0.001 | dial indicator, resolution 0.001 |
| H4 | 25 | 90 | -0.001 | dial indicator, resolution 0.001 |
| H4 | 25 | 180 | +0.002 | dial indicator, resolution 0.001 |
| H4 | 25 | 270 | +0.002 | dial indicator, resolution 0.001 |
| H4 | 42 | 0 | +0.003 | dial indicator, resolution 0.001 |
| H4 | 42 | 90 | -0.001 | dial indicator, resolution 0.001 |
| H4 | 42 | 180 | +0.002 | dial indicator, resolution 0.001 |
| H4 | 42 | 270 | +0.002 | dial indicator, resolution 0.001 |

| Case | Instrument | Tolerance | Upper value | Lower value | Hand verdict | Minimum zone | Least squares |
|---|---|---|---|---|---|---|---|
| H4 | dial indicator, resolution 0.001 | 0.01 | 0.006 [S05-E14-N01] | 0.005 [S05-E14-N02] | PASS, proven by the upper value | 0.005 [S05-E14-N03] | 0.0063 [S05-E14-N04] |


## S06: Orientation: perpendicularity, parallelism, angularity

Hands-on in the curriculum: Tolerance a mounting face.


### S06-E1: Hands-on: tolerance the housing mounting face

Data file: `s06_e1_design_mounting_face.csv` (synthetic).

The task: the housing (100 x 80 x 50 mm, synthetic) is bolted to a machine by its mounting face. A flange sits on the top face, with its pilot in the 40 H7 bore, which runs through the housing square to the mounting face. Choose the orientation and form controls that make it work, and describe each zone. Model answer (values are assumptions of this example):

| item | feature | datum_feature | control | tolerance_mm | diameter_symbol | datum_refs | controlled_element | reason |
|---|---|---|---|---|---|---|---|---|
| 1 | mounting face | A | flatness | 0.03 | no |  | surface | the housing sits on this face; it must seat without rocking, so it is made the primary datum feature and kept flat |
| 2 | side face | C | perpendicularity | 0.1 | no | A | surface | clocks the housing; it only has to stop the turn, so a loose value is enough |
| 3 | top face |  | parallelism | 0.08 | no | A | surface | the flange face seats here; it must not tilt the flange, and the height size alone allows more tilt |
| 4 | bore diameter 40 H7 | B | perpendicularity | 0.02 | yes | A | axis | the flange pilot runs in the bore; its axis must be square to the machine face |

| Item | Callout | Zone |
|---|---|---|
| 1 | mounting face: flatness 0.03 | two parallel planes 0.03 mm apart, free to tilt; no datum |
| 2 | side face: perpendicularity 0.1 to A | two parallel planes 0.1 mm apart, exactly 90 degrees to datum plane A, free to move sideways |
| 3 | top face: parallelism 0.08 to A | two parallel planes 0.08 mm apart, exactly parallel to datum plane A, free to move up and down |
| 4 | bore diameter 40 H7: perpendicularity diameter 0.02 to A | a cylinder of diameter 0.02 mm, exactly 90 degrees to datum plane A, free to move sideways; the bore axis must lie inside it over the full depth |

Checks a learner can do by hand:

| Check | Working |
|---|---|
| Height size band under the general tolerance | 2 x 0.2 = 0.400 [S06-E1-N01] |
| Parallelism refines the height (it must be smaller to add anything) | 0.08 < 0.4: true; margin 0.320 [S06-E1-N02] |
| Largest tilt of the bore axis the perpendicularity zone allows | 0.02 / 50 = 0.00040 [S06-E1-N03] rad = 0.0229 [S06-E1-N04] deg |

Orientation refines; it does not locate: none of these controls says where the bore is from the side faces. That needs position (S07). Flatness of A is needed because A is the face the housing really sits on.


### S06-E2: Check the bore axis perpendicularity from two centre points

Data file: `s06_e2_bore_axis_perp.csv` (synthetic, seeded).

Perpendicularity of the bore axis, diameter 0.02 mm to A (from S06-E1). Set-up: CMM aligned to datum A (z normal to A). The bore centre is measured at depths 3 and 47 mm. Assumption: the bore axis is straight between the two sections, so the line through the two centres is the axis, extended to the full 50 mm depth. Three synthetic housings.

| part | depth_mm | centre_x_mm | centre_y_mm |
|---|---|---|---|
| V1 | 3 | 0.012 | 0.011 |
| V1 | 47 | 0.003 | 0.023 |
| V2 | 3 | -0.001 | -0.001 |
| V2 | 47 | 0.011 | -0.017 |
| V3 | 3 | 0.013 | 0.008 |
| V3 | 47 | 0.019 | 0.000 |

Formulas: offset between the centres s = sqrt((x2 - x1)^2 + (y2 - y1)^2). Over the full depth the axis moves sideways by s x 50 / (47 - 3); that is the diameter of the smallest zone square to A that holds it. Pass when <= 0.02.

| Housing | Centre offset s | Zone diameter needed | Verdict |
|---|---|---|---|
| V1 | sqrt((0.003 - (0.012))^2 + (0.023 - (0.011))^2) = 0.0150 [S06-E2-N01] | 0.0150 x 50 / 44 = 0.0170 [S06-E2-N02] | PASS |
| V2 | sqrt((0.011 - (-0.001))^2 + (-0.017 - (-0.001))^2) = 0.0200 [S06-E2-N03] | 0.0200 x 50 / 44 = 0.0227 [S06-E2-N04] | FAIL |
| V3 | sqrt((0.019 - (0.013))^2 + (0.000 - (0.008))^2) = 0.0100 [S06-E2-N05] | 0.0100 x 50 / 44 = 0.0114 [S06-E2-N06] | PASS |


#### Inspection practice (second part)

The three short exercises below read surface orientation with simple set-ups. Each assumes the datum feature seats fully on the plate (angle plate, sine plate) and, where only datum A is named, that the part is aligned along the measured face; the range of readings can then only overstate.


### S06-E3: Parallelism of the housing top face to the mounting face

Data file: `s06_e3_parallelism.csv` (synthetic, seeded).

Parallelism tolerance 0.08 mm to datum A (from S06-E1). Zone: two parallel planes 0.08 mm apart, exactly parallel to datum plane A; the top face must lie between them. Set-up: the housing stands with its mounting face (datum feature A) on the surface plate; a height gauge reads the top face at 6 points. Two synthetic parts.

| part | point | height_mm |
|---|---|---|
| H1 | 1 | 50.022 |
| H1 | 2 | 50.027 |
| H1 | 3 | 50.024 |
| H1 | 4 | 50.005 |
| H1 | 5 | 50.026 |
| H1 | 6 | 49.996 |
| H2 | 1 | 49.963 |
| H2 | 2 | 49.970 |
| H2 | 3 | 50.047 |
| H2 | 4 | 50.038 |
| H2 | 5 | 49.996 |
| H2 | 6 | 49.975 |

Formula: parallelism = highest reading - lowest reading. Pass when <= 0.08. This says nothing about the height itself; the height is a size and is checked against its own limits.

| Part | Highest | Lowest | Parallelism | Verdict |
|---|---|---|---|---|
| H1 | 50.027 | 49.996 | 50.027 - (49.996) = 0.031 [S06-E3-N01] | PASS |
| H2 | 50.047 | 49.963 | 50.047 - (49.963) = 0.084 [S06-E3-N02] | FAIL (borderline: 0.0040 mm outside the limit) |


### S06-E4: Perpendicularity of the bracket long edge to the mounting face

Data file: `s06_e4_perpendicularity.csv` (synthetic, seeded).

Perpendicularity tolerance 0.1 mm to datum A (family file). Zone: two parallel planes 0.1 mm apart, exactly 90 degrees to datum plane A; the edge surface must lie between them. Set-up: the mounting face is clamped against an angle plate, so the long edge faces up and should be parallel to the surface plate; an indicator, zeroed on point 1, is read at 6 points. Two synthetic parts.

| part | point | reading_mm |
|---|---|---|
| B1 | 1 | +0.000 |
| B1 | 2 | +0.061 |
| B1 | 3 | +0.014 |
| B1 | 4 | -0.001 |
| B1 | 5 | +0.013 |
| B1 | 6 | +0.017 |
| B2 | 1 | +0.000 |
| B2 | 2 | +0.007 |
| B2 | 3 | +0.037 |
| B2 | 4 | -0.060 |
| B2 | 5 | -0.005 |
| B2 | 6 | +0.023 |

Formula: perpendicularity = highest reading - lowest reading. Pass when <= 0.1.

| Part | Highest | Lowest | Perpendicularity | Verdict |
|---|---|---|---|---|
| B1 | +0.061 | -0.001 | +0.061 - (-0.001) = 0.062 [S06-E4-N01] | PASS |
| B2 | +0.037 | -0.060 | +0.037 - (-0.060) = 0.097 [S06-E4-N02] | PASS (borderline: 0.0030 mm inside the limit) |


### S06-E5: Angularity of an angled face to the mounting face

Data file: `s06_e5_angularity.csv` (synthetic, seeded).

Angularity tolerance 0.1 mm to datum A on a face at a basic angle of 30 degrees (assumed feature and values). Zone: two parallel planes 0.1 mm apart at exactly 30 degrees to datum plane A. The tolerance is a distance in mm, not an angle in degrees. Set-up: the mounting face sits on a sine plate of 100 mm set to the basic angle, so the angled face should be parallel to the surface plate; an indicator, zeroed on point 1, is read at 6 points. Two synthetic parts.

Gauge block height for the sine plate: h = L x sin(angle) = 100 x sin(30 deg) = 100 x 0.5000 = 50.000 [S06-E5-N01] mm.

| part | point | reading_mm |
|---|---|---|
| G1 | 1 | +0.000 |
| G1 | 2 | -0.004 |
| G1 | 3 | +0.025 |
| G1 | 4 | +0.034 |
| G1 | 5 | +0.035 |
| G1 | 6 | +0.041 |
| G2 | 1 | +0.000 |
| G2 | 2 | -0.010 |
| G2 | 3 | +0.061 |
| G2 | 4 | -0.027 |
| G2 | 5 | +0.062 |
| G2 | 6 | +0.103 |

Formula: angularity = highest reading - lowest reading. Pass when <= 0.1.

| Part | Highest | Lowest | Angularity | Verdict |
|---|---|---|---|---|
| G1 | +0.041 | -0.004 | +0.041 - (-0.004) = 0.045 [S06-E5-N02] | PASS |
| G2 | +0.103 | -0.027 | +0.103 - (-0.027) = 0.130 [S06-E5-N03] | FAIL |


### S06-E6: Perpendicularity of the bracket slot centre plane to A

Data file: `s06_e6_slot_walls.csv` (synthetic, seeded).

New in v0.7 (request F6-3; tolerance 0.05 assumed). The slot of S04-E4 (width 12 ± 0.05) has a centre plane, the plane halfway between its walls. Frame: perpendicularity 0.05 of the centre plane to A. Zone: two parallel planes 0.05 apart, exactly 90 degrees to A, free to move sideways and to turn about the A normal. Set-up: the bracket lies on A; both walls are read at heights z = 2 and 8 above A, at one place along the slot. The centre points are the midpoints; the lean between them is carried over the full thickness 10 (the walls are taken as flat). Two synthetic parts.

| part | wall | y_mm | z_mm | x_mm |
|---|---|---|---|---|
| S1 | left | 7.5 | 2 | 53.995 |
| S1 | right | 7.5 | 2 | 66.011 |
| S1 | left | 7.5 | 8 | 54.010 |
| S1 | right | 7.5 | 8 | 66.019 |
| S2 | left | 7.5 | 2 | 53.999 |
| S2 | right | 7.5 | 2 | 66.009 |
| S2 | left | 7.5 | 8 | 54.041 |
| S2 | right | 7.5 | 8 | 66.064 |

| Part | Centre z = 2 | Centre z = 8 | Widths (12 ± 0.05) | Zone needed | Verdict |
|---|---|---|---|---|---|
| S1 | (53.995 + 66.011) / 2 = 60.003 [S06-E6-N01] | (54.010 + 66.019) / 2 = 60.0145 [S06-E6-N02] | 12.016 [S06-E6-N03], 12.009 [S06-E6-N04] | \|+0.0115\| x 10 / 6 = 0.0192 [S06-E6-N05] | PASS |
| S2 | (53.999 + 66.009) / 2 = 60.004 [S06-E6-N06] | (54.041 + 66.064) / 2 = 60.0525 [S06-E6-N07] | 12.010 [S06-E6-N08], 12.023 [S06-E6-N09] | \|+0.0485\| x 10 / 6 = 0.0808 [S06-E6-N10] | FAIL |


### S06-E7: Bore V2 with a third centre (option (a) for the F6-5 ruling)

Data file: `s06_e7_bore_axis_three_centres.csv` (synthetic, seeded).

New in v0.7. Housing V2 of S06-E2 with a third centre measured at depth 25, so the straightness of the axis is judged instead of assumed. Without the straight-axis assumption, the measured centres prove only this: the zone square to A must hold every measured centre, so its diameter is at least the smallest circle (seen along the A normal) that holds them. Between and beyond the sections nothing is measured.

| part | depth_mm | centre_x_mm | centre_y_mm | source |
|---|---|---|---|---|
| V2 | 3 | -0.001 | -0.001 | S06-E2 |
| V2 | 25 | 0.004 | -0.010 | v0.7 option (a), seeded |
| V2 | 47 | 0.011 | -0.017 | S06-E2 |

Straightness of the measured centres: distance of the middle centre from the line through the end centres = 0.0014 [S06-E7-N01]. Smallest zone that holds the three measured centres (no assumption) = 0.02 [S06-E7-N02]. With the straight-axis assumption, extended over the full depth (S06-E2) = 0.0227 [S06-E7-N03]. Verdict without the assumption: CANNOT DECIDE (grey zone: lower value 0.020 <= 0.020 < upper value 0.023). The third centre shows how far the axis bends between depths 3 and 47 (the middle centre is 0.0014 off the end-centre line); the 3 mm at each end is not measured, so a FAIL needs either the straight extension (a ruling) or centres nearer the ends.


### S06-E8: Orientation zones by linear programming (S06-E3, E4, E5 with reading points)

Data file: `s06_reading_points.csv` (synthetic, designed values, no random draw).

New in v0.7 (request F6-2). The six reading points of S06-E3, E4 and E5 now have coordinates on the face (S05-E1 point roles). The zone is computed with only the freedom the control allows: parallelism to A, move only (the value is the range); perpendicularity or angularity to A only, move plus turn about the A normal (a reading changes linearly along the face direction parallel to A). Hand lower value: the largest difference between two points at the same place along that direction (a turn about the A normal moves both equally), or the S05 midpoint differences, whichever is larger. Flatness (free tilt) of the same points is never larger than the orientation value.

| example | face | point | u_mm | v_mm |
|---|---|---|---|---|
| S06-E3 | housing top face (x, y) | 1 | 10 | 10 |
| S06-E3 | housing top face (x, y) | 2 | 90 | 10 |
| S06-E3 | housing top face (x, y) | 3 | 90 | 70 |
| S06-E3 | housing top face (x, y) | 4 | 10 | 70 |
| S06-E3 | housing top face (x, y) | 5 | 50 | 40 |
| S06-E3 | housing top face (x, y) | 6 | 50 | 10 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 1 | 10 | 3 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 2 | 110 | 3 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 3 | 110 | 7 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 4 | 10 | 7 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 5 | 60 | 5 |
| S06-E4 | bracket long edge (x along the edge, z up from A) | 6 | 60 | 3 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 1 | 10 | 2 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 2 | 70 | 2 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 3 | 70 | 8 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 4 | 10 | 8 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 5 | 40 | 5 |
| S06-E5 | housing angled face (u along the face parallel to A, v up the slope) | 6 | 40 | 2 |

| Example | Part | Control | Freedom | Range | Zone (LP) | Hand lower | Flatness | Verdict (LP) |
|---|---|---|---|---|---|---|---|---|
| S06-E3 | H1 | parallelism | move | 0.031 [S06-E8-N01] | 0.031 [S06-E8-N02] | 0.031 [S06-E8-N03] | 0.0285 [S06-E8-N04] | PASS |
| S06-E3 | H2 | parallelism | move | 0.084 [S06-E8-N05] | 0.084 [S06-E8-N06] | 0.084 [S06-E8-N07] | 0.0128 [S06-E8-N08] | FAIL (borderline: 0.0040 mm outside the limit) |
| S06-E4 | B1 | perpendicularity | move+turn | 0.062 [S06-E8-N09] | 0.047 [S06-E8-N10] | 0.047 [S06-E8-N11] | 0.0243 [S06-E8-N12] | PASS |
| S06-E4 | B2 | perpendicularity | move+turn | 0.097 [S06-E8-N13] | 0.06 [S06-E8-N14] | 0.06 [S06-E8-N15] | 0.045 [S06-E8-N16] | PASS |
| S06-E5 | G1 | angularity | move+turn | 0.045 [S06-E8-N17] | 0.043 [S06-E8-N18] | 0.043 [S06-E8-N19] | 0.043 [S06-E8-N20] | PASS |
| S06-E5 | G2 | angularity | move+turn | 0.13 [S06-E8-N21] | 0.1215 [S06-E8-N22] | 0.108 [S06-E8-N23] | 0.108 [S06-E8-N24] | FAIL |


### S06-E9: The angled face of the housing

Data file: `s06_angled_face.csv` (synthetic, designed values, no random draw).

New in v0.7 (request F6-6; assumed geometry). Used by S03 frame 8 and S06-E5.

| item | value | unit | tolerance | value_source |
|---|---|---|---|---|
| face position | top edge of the short end face at x = 100 (opposite datum C), full width |  |  | assumed |
| basic angle to datum A | 30 | deg | basic (angularity frame) | assumed (S03 frame 8) |
| face length along y (parallel to A) | 80 | mm | ±0.2 (general) | housing width |
| height of the lower edge from A, on the end face | 45 | mm | ±0.2 | assumed |
| drop from the top face | 5 | mm | derived | height - lower edge |
| slope length of the face | 10 | mm | derived | drop / sin(angle) |
| run on the top face | 8.66 | mm | derived | drop / tan(angle) |

Checks: slope length = drop / sin(angle) = 10 [S06-E9-N01]; run on the top face = drop / tan(angle) = 8.66 [S06-E9-N02]; lower edge height = 45 [S06-E9-N03] ± 0.2.


## S07: Position at RFS: zones, hole patterns, coordinate-to-position conversion

Hands-on in the curriculum: Position on a 4-hole flange.


### S07-E1: Position of the 4 holes on the flange (RFS)

Data file: `s07_e1_flange_position.csv` (synthetic, seeded).

Flange bolt holes: 4 holes on a basic circle of diameter 70 mm. Position tolerance diameter 0.2 mm at RFS to A, B, C (value taken from the family file, used here without a modifier; see the notes). A is the flange face, B the pilot axis, and C an assumed clocking feature (a flat on the rim) that stops the turn about B, so the pattern cannot be rotated for best fit. Zone: for each hole a cylinder of diameter 0.2 mm centred on the true position; the hole axis must lie inside it. Hole 1 is at 0 degrees from C, so the basic coordinates are exactly plus or minus the circle radius, 70 / 2 = 35.000 [S07-E1-N01] mm, or 0. The measured x and y are in the A, B, C frame. One synthetic flange.

| hole | basic_x_mm | basic_y_mm | measured_x_mm | measured_y_mm |
|---|---|---|---|---|
| 1 | 35.000 | 0.000 | 34.910 | 0.060 |
| 2 | 0.000 | 35.000 | 0.070 | 35.069 |
| 3 | -35.000 | 0.000 | -35.030 | 0.040 |
| 4 | 0.000 | -35.000 | 0.020 | -35.010 |

Formulas: dx = measured x - basic x; dy = measured y - basic y; actual position (diameter) = 2 x sqrt(dx^2 + dy^2). Pass when <= 0.2.

| Hole | dx | dy | Actual position (diameter) | Verdict |
|---|---|---|---|---|
| 1 | 34.910 - (35.000) = -0.090 [S07-E1-N02] | 0.060 - (0.000) = 0.060 [S07-E1-N03] | 2 x sqrt(0.008100 + 0.003600) = 0.2163 [S07-E1-N04] | FAIL |
| 2 | 0.070 - (0.000) = 0.070 [S07-E1-N05] | 35.069 - (35.000) = 0.069 [S07-E1-N06] | 2 x sqrt(0.004900 + 0.004761) = 0.1966 [S07-E1-N07] | PASS (borderline: 0.0034 mm inside the limit) |
| 3 | -35.030 - (-35.000) = -0.030 [S07-E1-N08] | 0.040 - (0.000) = 0.040 [S07-E1-N09] | 2 x sqrt(0.000900 + 0.001600) = 0.1000 [S07-E1-N10] | PASS |
| 4 | 0.020 - (0.000) = 0.020 [S07-E1-N11] | -35.010 - (-35.000) = -0.010 [S07-E1-N12] | 2 x sqrt(0.000400 + 0.000100) = 0.0447 [S07-E1-N13] | PASS |


### S07-E2: Position of the 4 mount holes on the bracket (RFS)

Data file: `s07_e2_bracket_position.csv` (synthetic, seeded).

Bracket mount holes: position tolerance diameter 0.25 mm at RFS to datums A, B, C (family file). x is measured from datum C (short edge), y from datum B (long edge). One synthetic bracket.

| hole | basic_x_mm | basic_y_mm | measured_x_mm | measured_y_mm |
|---|---|---|---|---|
| 1 | 10.000 | 10.000 | 9.990 | 9.880 |
| 2 | 110.000 | 10.000 | 109.950 | 10.030 |
| 3 | 10.000 | 70.000 | 10.110 | 69.960 |
| 4 | 110.000 | 70.000 | 109.910 | 70.090 |

Formulas: as in the flange example. Pass when the actual position is <= 0.25.

| Hole | dx | dy | Actual position (diameter) | Verdict |
|---|---|---|---|---|
| 1 | 9.990 - (10.000) = -0.010 [S07-E2-N01] | 9.880 - (10.000) = -0.120 [S07-E2-N02] | 2 x sqrt(0.000100 + 0.014400) = 0.2408 [S07-E2-N03] | PASS (borderline: 0.0092 mm inside the limit) |
| 2 | 109.950 - (110.000) = -0.050 [S07-E2-N04] | 10.030 - (10.000) = 0.030 [S07-E2-N05] | 2 x sqrt(0.002500 + 0.000900) = 0.1166 [S07-E2-N06] | PASS |
| 3 | 10.110 - (10.000) = 0.110 [S07-E2-N07] | 69.960 - (70.000) = -0.040 [S07-E2-N08] | 2 x sqrt(0.012100 + 0.001600) = 0.2341 [S07-E2-N09] | PASS |
| 4 | 109.910 - (110.000) = -0.090 [S07-E2-N10] | 70.090 - (70.000) = 0.090 [S07-E2-N11] | 2 x sqrt(0.008100 + 0.008100) = 0.2546 [S07-E2-N12] | FAIL (borderline: 0.0046 mm outside the limit) |


### S07-E3: From a plus/minus coordinate tolerance to a position tolerance

Data file: `s07_e3_coordinate_vs_position.csv` (synthetic, seeded).

A hole located with plus/minus 0.1 mm in x and in y has a square zone 0.2 x 0.2 mm. The round zone that passes through the corners of this square has the diameter:

position tolerance = 2 x sqrt(t^2 + t^2) = 2 x sqrt(2) x t = 2 x 1.4142 x 0.1 = 0.2828 [S07-E3-N01] mm.

Area of the round zone over area of the square zone = pi / 2 = 1.5708 [S07-E3-N02], so the round zone is 57.1 [S07-E3-N03] percent larger while the worst-case distance from true position is the same.

The other way round, for the bracket: diameter 0.25 mm corresponds to plus/minus 0.25 / (2 x sqrt(2)) = 0.0884 [S07-E3-N04] mm.

Six synthetic holes, judged both ways:

| hole | dx_mm | dy_mm |
|---|---|---|
| 1 | -0.098 | -0.098 |
| 2 | +0.130 | +0.080 |
| 3 | -0.030 | +0.050 |
| 4 | +0.120 | +0.020 |
| 5 | +0.090 | -0.090 |
| 6 | +0.060 | -0.135 |

Formulas: coordinate check passes when |dx| <= 0.1 and |dy| <= 0.1. Position check passes when 2 x sqrt(dx^2 + dy^2) <= 0.2828.

| Hole | dx | dy | Coordinate check | Actual position (diameter) | Position check |
|---|---|---|---|---|---|
| 1 | -0.098 | -0.098 | PASS (borderline: 0.0020 mm inside the limit) | 2 x sqrt(0.009604 + 0.009604) = 0.2772 [S07-E3-N05] | PASS (borderline: 0.0057 mm inside the limit) |
| 2 | +0.130 | +0.080 | FAIL | 2 x sqrt(0.016900 + 0.006400) = 0.3053 [S07-E3-N06] | FAIL |
| 3 | -0.030 | +0.050 | PASS | 2 x sqrt(0.000900 + 0.002500) = 0.1166 [S07-E3-N07] | PASS |
| 4 | +0.120 | +0.020 | FAIL | 2 x sqrt(0.014400 + 0.000400) = 0.2433 [S07-E3-N08] | PASS |
| 5 | +0.090 | -0.090 | PASS | 2 x sqrt(0.008100 + 0.008100) = 0.2546 [S07-E3-N09] | PASS |
| 6 | +0.060 | -0.135 | FAIL | 2 x sqrt(0.003600 + 0.018225) = 0.2955 [S07-E3-N10] | FAIL (borderline: 0.0126 mm outside the limit) |

Result: 1 [S07-E3-N11] hole is rejected by the square zone and accepted by the round zone, although it is no further from true position than a corner of the square.


### S07-E4: Acceptance simulation: the plus/minus square against the corner circle

Data file: `s07_e4_acceptance_sim.csv` (synthetic).

New in v0.8 (request F8-1; D-C1-01). Our simulated example; real processes differ. Hole centres are drawn normal in x and y. A centre is accepted by the square when |dx| <= 0.1 and |dy| <= 0.1, and by the round zone when it lies inside the circle through the square's corners (diameter 2 x sqrt(2) x 0.1). Two sources: the C1 audit file (spoken counts; seat 20) and our own seeded re-run (seed recorded in the file), which also gives the offset case. Lost = accepted by the square but rejected by the circle; it must be 0.

C1 audit file, as brought in:

| sigma | square_accept | round_accept | rescued | lost | gain_pct_points | rel_gain_pct |
|---|---|---|---|---|---|---|
| 0.03 | 0.9983 | 1.0 | 0.0017 | 0.0 | 0.1702 | 0.1705 |
| 0.04 | 0.9753 | 0.9981 | 0.0228 | 0.0 | 2.2776 | 2.3353 |
| 0.05 | 0.9114 | 0.9816 | 0.0701 | 0.0 | 7.0146 | 7.6965 |
| 0.06 | 0.8181 | 0.9375 | 0.1194 | 0.0 | 11.9403 | 14.5952 |
| 0.08 | 0.6219 | 0.7902 | 0.1683 | 0.0 | 16.8295 | 27.0618 |

Our seeded re-run:

| case | sigma_mm | offset_x_mm | n | square_accept_n | round_accept_n | rescued_n | lost_n | seed |
|---|---|---|---|---|---|---|---|---|
| centred | 0.03 | 0 | 1000000 | 998277 | 999988 | 1711 | 0 | 20261282 |
| centred | 0.04 | 0 | 1000000 | 975327 | 998050 | 22723 | 0 | 20261282 |
| centred | 0.05 | 0 | 1000000 | 911111 | 981733 | 70622 | 0 | 20261282 |
| centred | 0.06 | 0 | 1000000 | 818762 | 938287 | 119525 | 0 | 20261282 |
| centred | 0.08 | 0 | 1000000 | 622335 | 790466 | 168131 | 0 | 20261282 |
| offset | 0.04 | 0.05 | 1000000 | 882566 | 979729 | 97163 | 0 | 20261282 |

| Case | Square accept | Round accept | Rescued | Lost (must be 0) | C1 file: square / round / rescued |
|---|---|---|---|---|---|
| centred sigma 0.03 | 0.9983 [S07-E4-N01] | 1.0000 [S07-E4-N02] | 0.0017 [S07-E4-N03] | 0 | 0.9983 / 1.0 / 0.0017 |
| centred sigma 0.04 | 0.9753 [S07-E4-N04] | 0.9980 [S07-E4-N05] | 0.0227 [S07-E4-N06] | 0 | 0.9753 / 0.9981 / 0.0228 |
| centred sigma 0.05 | 0.9111 [S07-E4-N07] | 0.9817 [S07-E4-N08] | 0.0706 [S07-E4-N09] | 0 | 0.9114 / 0.9816 / 0.0701 |
| centred sigma 0.06 | 0.8188 [S07-E4-N10] | 0.9383 [S07-E4-N11] | 0.1195 [S07-E4-N12] | 0 | 0.8181 / 0.9375 / 0.1194 |
| centred sigma 0.08 | 0.6223 [S07-E4-N13] | 0.7905 [S07-E4-N14] | 0.1681 [S07-E4-N15] | 0 | 0.6219 / 0.7902 / 0.1683 |
| offset sigma 0.04 offset 0.05 | 0.8826 [S07-E4-N16] | 0.9797 [S07-E4-N17] | 0.0972 [S07-E4-N18] | 0 | - |

Spoken counts (from the C1 file for the centred cases, seat 20; from the re-run for the offset case): sigma 0.06, per 1000: square 818 [S07-E4-N19], round 938 [S07-E4-N20], rescued 119 [S07-E4-N21]; per 100: about 82 [S07-E4-N22], 94 [S07-E4-N23] and 12 [S07-E4-N24]. Sigma 0.04 centred, percent: 97.5 [S07-E4-N25] -> 99.8 [S07-E4-N26]; offset 0.05 in x: 88.3 [S07-E4-N27] -> 98.0 [S07-E4-N28]; per 1000: 883 [S07-E4-N29], 980 [S07-E4-N30], rescued 97 [S07-E4-N31].

Dot-picture sample (s07_e4_sim_sample.csv, 1000 centres, sigma 0.06; counts recomputed from the file): square 804 [S07-E4-N32], round 931 [S07-E4-N33]. These are a picture, not the spoken counts.


### S07-E5: Position of the bracket slot centre plane (RFS)

Data file: `s06_e6_slot_walls.csv` (synthetic, seeded).

New in v0.8 (request F8-3; tolerance 0.08 assumed). Position of the slot centre plane, 0.08 to A, B, C, basic 60 from C (the slot centre plane of S04-E4). Zone: two parallel planes 0.08 apart, centred on the true position. The walls are the S06-E6 readings (bracket R1 and R2). Actual position = 2 x the largest distance of the centre plane from 60. Lower value: the measured centre points only (no assumption). Upper value: the centre plane carried over the full thickness 10, the walls taken as flat (as S06-E6).

| Part | Centre points | Largest offset | Lower value | Upper value | Verdict |
|---|---|---|---|---|---|
| S1 (bracket R1) | 60.003, 60.0145 | 0.0145 [S07-E5-N01] | 0.029 [S07-E5-N02] | 0.0367 [S07-E5-N03] | PASS, proven by the upper value |
| S2 (bracket R2) | 60.004, 60.0525 | 0.0525 [S07-E5-N04] | 0.105 [S07-E5-N05] | 0.1373 [S07-E5-N06] | FAIL, proven by the lower value |


### S07-E6: Bracket hole 2 measured at two depths (the one-centre assumption)

Data file: `s07_e6_hole_two_depths.csv` (synthetic, seeded).

New in v0.8 (request F8-2). The machine usually reports one centre per hole, at the top face; a pass from one centre holds only if the hole axis stands square to A. Here hole 2 of S07-E2 is measured at two depths, so the assumption is tested: the zone (a cylinder square to A) must hold the axis over the full thickness. Lower value: the measured centres only. Upper value: the axis carried to z = 0 and the full thickness (straight between and beyond the two depths).

| hole | z_mm | basic_x_mm | basic_y_mm | measured_x_mm | measured_y_mm |
|---|---|---|---|---|---|
| 2 | 2 | 110.000 | 10.000 | 109.953 | 10.031 |
| 2 | 8 | 110.000 | 10.000 | 109.947 | 10.029 |

Lower value = 0.1208 [S07-E6-N01]; upper value = 0.1237 [S07-E6-N02]. Verdict: PASS, proven by the upper value. Assumption row for the other holes: one centre per hole, at the top face; a pass holds if the hole axis is square to A.


### S07-E7: Card values: hole size, flange datum C, names and distances

Data file: `s07_hole_size.csv` (synthetic, designed values, no random draw).

New in v0.8. Hole size (request F8-6): 9.1 [S07-E7-N01] ± 0.1 [S07-E7-N02] (limits 9.000 to 9.200).

Flange datum C and the RFS key (request F8-4): the frame value is the key flange_pos_rfs (an assumption of this builder: the family gives 0.2 at MMC; course 1 uses it at RFS). Scripts cite flange_pos_rfs only.

| item | value | unit | tolerance | value_source |
|---|---|---|---|---|
| datum feature C | flat on the rim, square to the face (A), normal pointing to -y |  |  | assumed |
| distance from the flange axis (B) to the flat | 47 | mm | ±0.2 | assumed |
| flat width (chord) | 34.12 | mm | derived | 2 x sqrt(r^2 - d^2) |
| flange outside diameter | 100 | mm | ±0.2 | family |
| hole 1 angle from the x axis (C clocks it) | 0 | deg | basic | assumed (S07-E1) |
| position tolerance at RFS (key flange_pos_rfs) | 0.2 | mm | frame value | assumed, used at RFS |

Spoken names (request F8-5):

| facts_id | spoken_name |
|---|---|
| S07-E2 hole 1 | hole one |
| S07-E2 hole 2 | hole two |
| S07-E2 hole 3 | hole three |
| S07-E2 hole 4 | hole four |
| S07-E1 hole 1 | flange hole one |
| S07-E1 hole 2 | flange hole two |
| S07-E1 hole 3 | flange hole three |
| S07-E1 hole 4 | flange hole four |
| S07-E3 hole 1 | test hole one |
| S07-E3 hole 2 | test hole two |
| S07-E3 hole 3 | test hole three |
| S07-E3 hole 4 | test hole four |
| S07-E3 hole 5 | test hole five |
| S07-E3 hole 6 | test hole six |
| S07-E5 S1 | bracket R1 |
| S07-E5 S2 | bracket R2 |

Distances from true position (S07.1; half the zone is 0.125):

| Hole | Distance | Half the zone | Inside? |
|---|---|---|---|
| 1 | 0.1204 [S07-E7-N03] | 0.125 | inside |
| 2 | 0.0583 [S07-E7-N04] | 0.125 | inside |
| 3 | 0.117 [S07-E7-N05] | 0.125 | inside |
| 4 | 0.1273 [S07-E7-N06] | 0.125 | outside |


### S07-E8: S07.1 practice: one centre against the 0.25 zone

Data file: `s07_e8_practice_centre.csv` (synthetic, designed values, no random draw).

New in v0.8.1 (request F9-1). A centre 0.09 left and 0.12 high of true position (bracket zone diameter 0.25, half 0.125). Distance = sqrt(0.09^2 + 0.12^2) = 0.15 [S07-E8-N01]; actual position = 2 x distance = 0.3 [S07-E8-N02]. Verdict: FAIL.


## S08: Checking what you specified: simple inspection and a CMM report (RFS)

Hands-on in the curriculum: Seeded CMM report.


### S08-E1: A CMM report on one bracket (RFS)

Data file: `s08_e1_cmm_report.csv` (synthetic, seeded).

A synthetic CMM report with 12 lines for one bracket. Size lines give the measured diameter and its limits. Form and orientation lines give the measured zone width. Position lines give the deviations of the hole axis in x and y from true position; the reader works out the actual position. All position tolerances are RFS: the hole size does not change the position tolerance.

| line | feature | characteristic | datum_refs | specified_mm | lower_limit_mm | upper_limit_mm | geo_tol_mm | measured_mm | dev_x_mm | dev_y_mm |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | datum feature A, bottom face | flatness |  |  |  |  | 0.05 | 0.036 |  |  |
| 2 | datum feature B, long edge | perpendicularity | A |  |  |  | 0.1 | 0.104 |  |  |
| 3 | mount hole 1 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.004 |  |  |
| 4 | mount hole 2 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.119 |  |  |
| 5 | mount hole 3 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.203 |  |  |
| 6 | mount hole 4 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.057 |  |  |
| 7 | mount hole 1 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.020 | -0.120 |
| 8 | mount hole 2 | position (RFS) | A B C |  |  |  | 0.25 |  | +0.070 | -0.050 |
| 9 | mount hole 3 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.040 | -0.060 |
| 10 | mount hole 4 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.100 | +0.100 |
| 11 | dowel hole 1 | diameter |  | 8.000 | 8.000 | 8.015 |  | 8.004 |  |  |
| 12 | dowel hole 2 | diameter |  | 8.000 | 8.000 | 8.015 |  | 8.017 |  |  |

Formulas: size passes when lower limit <= measured <= upper limit. Flatness and perpendicularity pass when measured <= tolerance. Position: actual position (diameter) = 2 x sqrt(dx^2 + dy^2), passes when <= tolerance.

| Line | Feature | Characteristic | Working | Verdict |
|---|---|---|---|---|
| 1 | datum feature A, bottom face | flatness | 0.036 against 0.05: difference 0.014 [S08-E1-N01] | PASS |
| 2 | datum feature B, long edge | perpendicularity | 0.104 against 0.1: difference 0.004 [S08-E1-N02] | FAIL (borderline, 0.0040 mm outside) |
| 3 | mount hole 1 | diameter | 9.000 <= 9.004 <= 9.200? distance to nearest limit 0.004 [S08-E1-N03] | PASS (borderline, 0.0040 mm inside) |
| 4 | mount hole 2 | diameter | 9.000 <= 9.119 <= 9.200? distance to nearest limit 0.081 [S08-E1-N04] | PASS |
| 5 | mount hole 3 | diameter | 9.000 <= 9.203 <= 9.200? distance to nearest limit 0.003 [S08-E1-N05] | FAIL (borderline, 0.0030 mm outside) |
| 6 | mount hole 4 | diameter | 9.000 <= 9.057 <= 9.200? distance to nearest limit 0.057 [S08-E1-N06] | PASS |
| 7 | mount hole 1 | position (RFS) | 2 x sqrt(0.000400 + 0.014400) = 0.2433 [S08-E1-N07] against 0.25 | PASS (borderline, 0.0067 mm inside) |
| 8 | mount hole 2 | position (RFS) | 2 x sqrt(0.004900 + 0.002500) = 0.1720 [S08-E1-N08] against 0.25 | PASS |
| 9 | mount hole 3 | position (RFS) | 2 x sqrt(0.001600 + 0.003600) = 0.1442 [S08-E1-N09] against 0.25 | PASS |
| 10 | mount hole 4 | position (RFS) | 2 x sqrt(0.010000 + 0.010000) = 0.2828 [S08-E1-N10] against 0.25 | FAIL |
| 11 | dowel hole 1 | diameter | 8.000 <= 8.004 <= 8.015? distance to nearest limit 0.004 [S08-E1-N11] | PASS |
| 12 | dowel hole 2 | diameter | 8.000 <= 8.017 <= 8.015? distance to nearest limit 0.002 [S08-E1-N12] | FAIL (borderline, 0.0020 mm outside) |

Summary: 8 [S08-E1-N13] lines pass and 4 [S08-E1-N14] lines fail, so the part is rejected. Reading trap: on 1 [S08-E1-N15] position line the radial distance sqrt(dx^2 + dy^2) is smaller than the tolerance number, yet the hole fails, because the tolerance is a diameter and the distance must be doubled first.


### S08-E2: The end-to-end bracket: our example report

Data file: `s08_e2_end_to_end_report.csv` (synthetic, designed values, no random draw).

New in v0.9 (request F10-1). The bracket from drawing to report, in our own report layout: the S07-E2 hole errors, hole sizes inside 9.1 ± 0.1 (seeded), line 9 the perpendicularity of bracket P1 (S06-E4 B1, its range), the slot widths of bracket R1 (S06-E6) and the slot centre-plane position of bracket R1 (S07-E5: the largest offset over the thickness, rounded up to 0.0001). Every value is copied by the generator from those files.

| line | feature | characteristic | datum_refs | specified_mm | lower_limit_mm | upper_limit_mm | geo_tol_mm | measured_mm | dev_x_mm | dev_y_mm | source |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | mount hole 1 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.107 |  |  | seeded inside 9.1 +/- 0.1 |
| 2 | mount hole 2 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.038 |  |  | seeded inside 9.1 +/- 0.1 |
| 3 | mount hole 3 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.033 |  |  | seeded inside 9.1 +/- 0.1 |
| 4 | mount hole 4 | diameter |  | 9.100 | 9.000 | 9.200 |  | 9.116 |  |  | seeded inside 9.1 +/- 0.1 |
| 5 | mount hole 1 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.010 | -0.120 | S07-E2 |
| 6 | mount hole 2 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.050 | +0.030 | S07-E2 |
| 7 | mount hole 3 | position (RFS) | A B C |  |  |  | 0.25 |  | +0.110 | -0.040 | S07-E2 |
| 8 | mount hole 4 | position (RFS) | A B C |  |  |  | 0.25 |  | -0.090 | +0.090 | S07-E2 |
| 9 | datum feature B, long edge | perpendicularity | A |  |  |  | 0.1 | 0.062 |  |  | S06-E4 bracket P1 (range) |
| 10 | slot width at z = 2 | width |  | 12.000 | 11.950 | 12.050 |  | 12.016 |  |  | S06-E6 bracket R1 |
| 11 | slot width at z = 8 | width |  | 12.000 | 11.950 | 12.050 |  | 12.009 |  |  | S06-E6 bracket R1 |
| 12 | slot centre plane | position (RFS) | A B C |  |  |  | 0.08 |  | +0.0184 |  | S07-E5 bracket R1 (largest offset over the thickness, rounded up to 0.0001) |

| Line | Feature | Actual position | Tolerance |
|---|---|---|---|
| 5 | mount hole 1 | 2 x sqrt(0.000100 + 0.014400) = 0.2408 [S08-E2-N01] | 0.25 |
| 6 | mount hole 2 | 2 x sqrt(0.002500 + 0.000900) = 0.1166 [S08-E2-N02] | 0.25 |
| 7 | mount hole 3 | 2 x sqrt(0.012100 + 0.001600) = 0.2341 [S08-E2-N03] | 0.25 |
| 8 | mount hole 4 | 2 x sqrt(0.008100 + 0.008100) = 0.2546 [S08-E2-N04] | 0.25 |
| 12 | slot centre plane | 2 x 0.0184 = 0.0368 [S08-E2-N05] | 0.08 |

Every line is judged in S08-E3 under the rule with both position options.


### S08-E3: The uncertainty rule on both reports (position options a and b)

Data file: `s08_u_rule.csv` (synthetic, designed values, no random draw).

New in v0.9 (requests F10-2 to F10-4). assumed measurement uncertainty for this example: ±0.005. The band is the result ± U. A band entirely inside the limits passes. A band entirely outside fails. A band that overlaps a limit: cannot decide from this result: remeasure with a suitable method, or use an agreed decision rule. Uncertainty is not the drawing tolerance. Position lines: option (a) ± U on the actual position (the diameter); option (b) ± U on each measured coordinate (dx and dy), carried to the actual position as the worst case. seat 16 rules which position option is used (F10-2). Band ends are shown rounded outward (lower end down, upper end up); the verdict comes from the unrounded band.

S08-E1:

| Line | Feature | Kind | Value | Band (a) | Verdict (a) | Band (b) | Verdict (b) | Limit | Verdict without U |
|---|---|---|---|---|---|---|---|---|---|
| 1 | datum feature A, bottom face | zone | 0.036 | 0.031 to 0.041 | PASS | same as (a) | PASS | <= 0.05 | PASS |
| 2 | datum feature B, long edge | zone | 0.104 | 0.099 to 0.109 | CANNOT DECIDE | same as (a) | CANNOT DECIDE | <= 0.1 | FAIL |
| 3 | mount hole 1 | size | 9.004 | 8.999 to 9.009 | CANNOT DECIDE | same as (a) | CANNOT DECIDE | 9.000 to 9.200 | PASS |
| 4 | mount hole 2 | size | 9.119 | 9.114 to 9.124 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 5 | mount hole 3 | size | 9.203 | 9.198 to 9.208 | CANNOT DECIDE | same as (a) | CANNOT DECIDE | 9.000 to 9.200 | FAIL |
| 6 | mount hole 4 | size | 9.057 | 9.052 to 9.062 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 7 | mount hole 1 | position | 0.2433 | 0.238 to 0.249 | PASS | 0.231 to 0.255 | CANNOT DECIDE | <= 0.25 | PASS |
| 8 | mount hole 2 | position | 0.172 | 0.167 to 0.178 | PASS | 0.158 to 0.187 | PASS | <= 0.25 | PASS |
| 9 | mount hole 3 | position | 0.1442 | 0.139 to 0.15 | PASS | 0.13 to 0.159 | PASS | <= 0.25 | PASS |
| 10 | mount hole 4 | position | 0.2828 | 0.277 to 0.288 | FAIL | 0.268 to 0.297 | FAIL | <= 0.25 | FAIL |
| 11 | dowel hole 1 | size | 8.004 | 7.999 to 8.009 | CANNOT DECIDE | same as (a) | CANNOT DECIDE | 8.000 to 8.015 | PASS |
| 12 | dowel hole 2 | size | 8.017 | 8.012 to 8.022 | CANNOT DECIDE | same as (a) | CANNOT DECIDE | 8.000 to 8.015 | FAIL |

S08-E1, option (a): PASS 6 [S08-E3-N01], FAIL 1 [S08-E3-N02], CANNOT DECIDE 5 [S08-E3-N03]. The part fails if any line fails.

S08-E1, option (b): PASS 5 [S08-E3-N04], FAIL 1 [S08-E3-N05], CANNOT DECIDE 6 [S08-E3-N06]. The part fails if any line fails.

S08-E2:

| Line | Feature | Kind | Value | Band (a) | Verdict (a) | Band (b) | Verdict (b) | Limit | Verdict without U |
|---|---|---|---|---|---|---|---|---|---|
| 1 | mount hole 1 | size | 9.107 | 9.102 to 9.112 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 2 | mount hole 2 | size | 9.038 | 9.033 to 9.043 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 3 | mount hole 3 | size | 9.033 | 9.028 to 9.038 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 4 | mount hole 4 | size | 9.116 | 9.111 to 9.121 | PASS | same as (a) | PASS | 9.000 to 9.200 | PASS |
| 5 | mount hole 1 | position | 0.2408 | 0.235 to 0.246 | PASS | 0.23 to 0.252 | CANNOT DECIDE | <= 0.25 | PASS |
| 6 | mount hole 2 | position | 0.1166 | 0.111 to 0.122 | PASS | 0.102 to 0.131 | PASS | <= 0.25 | PASS |
| 7 | mount hole 3 | position | 0.2341 | 0.229 to 0.24 | PASS | 0.221 to 0.247 | PASS | <= 0.25 | PASS |
| 8 | mount hole 4 | position | 0.2546 | 0.249 to 0.26 | CANNOT DECIDE | 0.24 to 0.269 | CANNOT DECIDE | <= 0.25 | FAIL |
| 9 | datum feature B, long edge | zone | 0.062 | 0.057 to 0.067 | PASS | same as (a) | PASS | <= 0.1 | PASS |
| 10 | slot width at z = 2 | size | 12.016 | 12.011 to 12.021 | PASS | same as (a) | PASS | 11.950 to 12.050 | PASS |
| 11 | slot width at z = 8 | size | 12.009 | 12.004 to 12.014 | PASS | same as (a) | PASS | 11.950 to 12.050 | PASS |
| 12 | slot centre plane | position (centre plane) | 0.0368 | 0.031 to 0.042 | PASS | 0.026 to 0.047 | PASS | <= 0.08 | PASS |

S08-E2, option (a): PASS 11 [S08-E3-N07], FAIL 0 [S08-E3-N08], CANNOT DECIDE 1 [S08-E3-N09]. The part fails if any line fails.

S08-E2, option (b): PASS 10 [S08-E3-N10], FAIL 0 [S08-E3-N11], CANNOT DECIDE 2 [S08-E3-N12]. The part fails if any line fails.

Line 10 of S08-E1: distance from true position 0.1414 [S08-E3-N13] (about 0.141), smaller than 0.25, yet the actual position (twice the distance) fails.


### S08-E4: The slot band from the wall readings (bracket R1)

Data file: `s06_e6_slot_walls.csv` (synthetic, seeded).

New in v0.9.1 (request F11-1; seat 16 model, PMO ruling 1). The measured values on S08-E2 line 12 are the four wall readings of bracket R1. Each may be off by 0.005. The centre plane is carried over the full thickness 10, so an error at the readings grows to 10 / 3 x the reading error on the actual position at the far face. Worst case over every combination of the four readings. This adds to the v0.9 S08-E3 row, which puts the band on the printed offset.

Actual position from the readings = 0.0367 [S08-E4-N01]; band 0.02 [S08-E4-N02] to 0.0533 [S08-E4-N03], against 0.08: PASS.


## S09: Capstone 1: tolerance the bracket, then a checker review

Hands-on in the curriculum: Learner drawing and solution.


### S09-E1: Capstone: the bracket callout set and a ten-item checker list

Data file: `s09_e1_capstone_callouts.csv` (synthetic).

The solution callout set for the bracket, as structured text. All position tolerances are RFS (no modifier). Rows marked assumed use values that are not in the family file (see the notes).

| item | feature | count | size_limits_mm | datum_feature | control | tolerance_mm | diameter_symbol | datum_refs | basic_dimensions_mm | value_source |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | bottom mounting face | 1 |  | A | flatness | 0.05 | no |  |  | family |
| 2 | long edge | 1 |  | B | perpendicularity | 0.1 | no | A |  | family |
| 3 | short edge | 1 |  | C | perpendicularity | 0.1 | no | A B |  | assumed |
| 4 | mount holes | 4 | 9.000 to 9.200 |  | position | 0.25 | yes | A B C | X 10 and 110 from C; Y 10 and 70 from B | family |
| 5 | dowel holes | 2 | 8.000 to 8.015 |  | position | 0.1 | yes | A B C | X 30 and 90 from C; Y 40 from B | assumed |

Numbers a checker recomputes:

| Check | Working |
|---|---|
| Basic distance of the first mount hole from datum C | (120 - 100) / 2 = 10.000 [S09-E1-N01] |
| Basic distance of the first mount hole from datum B | (80 - 60) / 2 = 10.000 [S09-E1-N02] |
| Basic x of the far mount holes from datum C | 10 + 100 = 110.000 [S09-E1-N03] |
| Basic y of the far mount holes from datum B | 10 + 60 = 70.000 [S09-E1-N04] |
| Spacing of the two dowel holes | 90 - 30 = 60.000 [S09-E1-N05] |
| Smallest wall between a mount hole and datum edge B or C (the far edges also depend on the plate size, not included) | 10 - 9.2 / 2 - 0.25 / 2 = 5.275 [S09-E1-N06] |
| Largest offset of a mount hole axis from true position | 0.25 / 2 = 0.125 [S09-E1-N07] |

Ten-item checker list, with the finding on the solution set:

| # | Check | Finding on the solution set |
|---|---|---|
| 1 | Datum features are chosen from how the part mounts and are marked on real surfaces. | A is the mounting face, B the long edge, C the short edge: 3 [S09-E1-N08] datum features. |
| 2 | Each datum feature is itself controlled. | A has flatness 0.05; B has perpendicularity 0.1 to A; C has perpendicularity 0.1 to A and B. |
| 3 | Datum references in each frame are in the order the part is located in use (primary, secondary, tertiary). | Every frame locates the bracket on its mounting face first, then the long edge, then the short edge. The letters are only labels; their order in the alphabet does not matter. |
| 4 | Every feature of size has complete size limits. | 2 [S09-E1-N09] hole groups, 6 [S09-E1-N10] holes, all with two limits. |
| 5 | Position is applied to features of size, with the diameter symbol for a cylindrical zone. | Position appears only on the two hole groups, both with the diameter symbol. |
| 6 | Holes are located with basic dimensions from the datums; no plus/minus on a located dimension. | Mount holes: basic 10, 110 from C and 10, 70 from B. Dowel holes: basic 30, 90 from C and 40 from B. |
| 7 | Each pattern states its count. | 4 x for the mount holes and 2 x for the dowel holes. |
| 8 | Good practice (not a rule of the standard): a refinement is smaller than what it refines; here flatness of A, orientation of B and the mount hole position step up. | 0.05 < 0.1 < 0.25: true. Dowel position 0.1 is not larger than the mount hole position 0.25: true. |
| 9 | Material condition is intended: no modifier means RFS; no concentricity or symmetry symbols (removed in 2018). | None of the 5 [S09-E1-N11] frames carries a modifier, so both position frames apply RFS; no removed symbol is used. |
| 10 | Title block and notes are complete: units, the standard used, general tolerance, projection method. | Units mm; ASME Y14.5-2018 named; general tolerance plus/minus 0.2 mm; projection method shown. |

Note (v0.10, request F12-1): the S04-E4 slot (S06-E6, S07-E5, S08-E2) was added for those examples; it is not in the capstone callout set or on the S01 solution sheet. No new numbers.


### S09-E2: The first draft: one slip for each check

Data file: `s09_e2_draft_callouts.csv` (synthetic, designed values, no random draw).

New in v0.10 (request F12-2). The first draft is the model answer (S09-E1) with ten planted slips, one for each check of our checker's list. Every value is from S09-E1, except that the datum A flatness takes the mount hole position value (slip 8). The checks run as code on the model answer (no finding) and on the draft (one finding each). The brief (request F12-4):

| key | value |
|---|---|
| part | bracket EXT-GDT-1001, aluminium 6061-T6 plate 120 x 80 x 10, fictional |
| sits on | bottom mounting face |
| against the fence | long edge |
| meets the stop | short edge |
| order of use | bottom mounting face, then long edge, then short edge |
| screws | 4 through the mount holes |
| dowel pins | 2, locating the part on top |
| material condition | every frame at RFS (course 1) |

| item | feature | count | count_shown | size_limits_mm | datum_feature | control | tolerance_mm | diameter_symbol | modifier | datum_refs | basic_dimensions_mm | unboxed | slip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | top face | 1 | yes |  | A | flatness | 0.25 | no | none |  |  |  | 1, 8 |
| 2 | long edge | 1 | yes |  | B | perpendicularity | 0.1 | no | none | A |  |  |  |
| 3 | short edge | 1 | yes |  | C |  |  | no | none |  |  |  | 2 |
| 4 | mount holes | 4 | no | 9.000 to 9.200 |  | position | 0.25 | no | none | A B C | X 10 and 110 from C; Y 10 and 70 from B |  | 5, 7 |
| 5 | dowel holes | 2 | yes | 8.015 only |  | position | 0.1 | yes | M | A C B | X 30 and 90 from C; Y 40 from B | Y 40 | 3, 4, 6, 9 |

| sheet | units | standard_note | general_tolerance_mm | projection_symbol |
|---|---|---|---|---|
| model answer | mm | yes | 0.2 | yes |
| first draft | mm | yes | 0.2 | no |

| Slip | Check | Item | What the draft shows | Checker finding (by code) | The fix |
|---|---|---|---|---|---|
| 1 | 1 | 1 | Datum A on the top face | datum A is not on the bottom mounting face | A goes on the bottom face, where the part sits |
| 2 | 2 | 3 | Datum feature C has no frame | datum feature C has no control | C gets its own control, like B |
| 3 | 3 | 5 | The dowel frame reads A, C, B | datum order A C B | A, then B, then C: the order of use |
| 4 | 4 | 5 | Dowel size with only the upper limit | size '8.015 only' is not two limits equal to the family limits | add the lower limit: limits 8.000 to 8.015 |
| 5 | 5 | 4 | The mount hole position frame has no diameter sign | position without a feature of size or without the diameter sign | add the sign before the tolerance |
| 6 | 6 | 5 | A dowel basic dimension is not in a box | basic dimension not boxed: Y 40 | put it in a box |
| 7 | 7 | 4 | The mount hole callout has no count | the count is not shown | add the count |
| 8 | 8 | 1 | Datum A flatness equal to the mount hole position value | values do not step up (0.25, 0.1, 0.25; dowel 0.1) | the values step up: flatness, then perpendicularity, then position |
| 9 | 9 | 5 | A circled M in the dowel frame | modifier M or a removed symbol | the brief asks for RFS: remove it |
| 10 | 10 | title block | No projection symbol in the title block | units, standard note, general tolerance or projection symbol missing | add it |

Findings by code: model answer 0 [S09-E2-N01]; first draft 10 [S09-E2-N02] (one per check).


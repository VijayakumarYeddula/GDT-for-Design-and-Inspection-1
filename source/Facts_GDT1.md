# Facts: GD&T for Design and Inspection 1 (examples)

Version 0.10.3. All data are synthetic and seeded (fictional Engxtech part family). Units: mm. Status: built, NOT verified. An independent checker must recompute the numbers by hand before use. Written by make_facts.py from the CSV files in the data folder; do not edit by hand.

Examples: 53. Computed numbers: 441.

## Examples

| Example | Title | Data file | Measured readings |
|---|---|---|---|
| S01-E1 | Read the bracket sheet | s01_e1_bracket_sheet.csv | 0 |
| S01-E2 | One bracket, two set-ups: what plus/minus leaves unclear | s01_e2_two_setups.csv | 8 |
| S02-E1 | Pin: local size checks | s02_e1_pin_local_size.csv | 12 |
| S02-E2 | Pin: Rule #1 envelope check | s02_e2_pin_envelope.csv | 12 |
| S02-E3 | Mating bore: Rule #1 envelope check and the fit | s02_e3_bore_envelope.csv | 12 |
| S02-E4 | New S02 lesson cases: grey zone, safe bend, a bore and a flange pilot | s02_e4_new_envelope_cases.csv | 12 |
| S02-E5 | S02 quiz values and case counts | s02_e5_quiz_values.csv | 1 |
| S03-E1 | Read ten feature control frames | s03_e1_ten_frames.csv | 0 |
| S03-E2 | Basic coordinates of the bracket mount holes | s07_e2_bracket_position.csv | 0 |
| S03-E3 | Two reading-only modifier frames (course 2 badge) | s03_e3_reading_frames.csv | 0 |
| S04-E1 | A datum reference frame on the housing | s04_e1_housing_drf.csv | 0 |
| S04-E2 | Contacts and freedoms: both housing schemes, frame order A, C, B, and a counter-example | s04_e2_contact_model.csv | 0 |
| S04-E3 | The S01 two-set-up story under the datum reference frame A, B, C | s04_e3_setup_edges.csv | 0 |
| S04-E4 | A width feature of size: the bracket slot and its centre plane | s04_e4_width_feature.csv | 0 |
| S04-E5 | Datum targets on the housing as cast | s04_e5_datum_targets.csv | 0 |
| S04-E6 | The face of the housing tapped holes | s04_e6_tapped_hole_face.csv | 0 |
| S05-E1 | Flatness of the bracket mounting face | s05_e1_flatness.csv | 12 |
| S05-E2 | Straightness of a surface line element on the pin | s05_e2_straightness_surface.csv | 12 |
| S05-E3 | Straightness of the derived median line of the pin | s05_e3_straightness_median_line.csv | 12 |
| S05-E4 | Circularity of the flange pilot | s05_e4_circularity.csv | 12 |
| S05-E5 | Cylindricity of the housing bore | s05_e5_cylindricity.csv | 12 |
| S05-E6 | Flatness practice part F3 (bracket face) | s05_e6_flatness_practice.csv | 6 |
| S05-E7 | One more surface line element (180 deg) | s05_e7_line_element_practice.csv | 6 |
| S05-E8 | Circularity part K3: two software methods, two verdicts | s05_e8_circularity_two_methods.csv | 6 |
| S05-E9 | Median-line straightness from raw centres (tilt removed) | s05_e9_median_line_raw.csv | 10 |
| S05-E10 | A straight pin set tilted: the raw offset trap | s05_e10_median_line_tilted.csv | 5 |
| S05-E11 | Hands-on H1: flatness | s05_e11_h1_flatness.csv | 6 |
| S05-E12 | Hands-on H2: circularity | s05_e12_h2_circularity.csv | 6 |
| S05-E13 | Hands-on H3: surface straightness | s05_e13_h3_line_element.csv | 6 |
| S05-E14 | Hands-on H4: cylindricity of a bore | s05_e14_h4_cylindricity.csv | 12 |
| S06-E1 | Hands-on: tolerance the housing mounting face | s06_e1_design_mounting_face.csv | 0 |
| S06-E2 | Check the bore axis perpendicularity from two centre points | s06_e2_bore_axis_perp.csv | 12 |
| S06-E3 | Parallelism of the housing top face to the mounting face | s06_e3_parallelism.csv | 12 |
| S06-E4 | Perpendicularity of the bracket long edge to the mounting face | s06_e4_perpendicularity.csv | 12 |
| S06-E5 | Angularity of an angled face to the mounting face | s06_e5_angularity.csv | 12 |
| S06-E6 | Perpendicularity of the bracket slot centre plane to A | s06_e6_slot_walls.csv | 8 |
| S06-E7 | Bore V2 with a third centre (option (a) for the F6-5 ruling) | s06_e7_bore_axis_three_centres.csv | 6 |
| S06-E8 | Orientation zones by linear programming (S06-E3, E4, E5 with reading points) | s06_reading_points.csv | 0 |
| S06-E9 | The angled face of the housing | s06_angled_face.csv | 0 |
| S07-E1 | Position of the 4 holes on the flange (RFS) | s07_e1_flange_position.csv | 8 |
| S07-E2 | Position of the 4 mount holes on the bracket (RFS) | s07_e2_bracket_position.csv | 8 |
| S07-E3 | From a plus/minus coordinate tolerance to a position tolerance | s07_e3_coordinate_vs_position.csv | 12 |
| S07-E4 | Acceptance simulation: the plus/minus square against the corner circle | s07_e4_acceptance_sim.csv | 0 |
| S07-E5 | Position of the bracket slot centre plane (RFS) | s06_e6_slot_walls.csv | 8 |
| S07-E6 | Bracket hole 2 measured at two depths (the one-centre assumption) | s07_e6_hole_two_depths.csv | 4 |
| S07-E7 | Card values: hole size, flange datum C, names and distances | s07_hole_size.csv | 0 |
| S07-E8 | S07.1 practice: one centre against the 0.25 zone | s07_e8_practice_centre.csv | 2 |
| S08-E1 | A CMM report on one bracket (RFS) | s08_e1_cmm_report.csv | 12 |
| S08-E2 | The end-to-end bracket: our example report | s08_e2_end_to_end_report.csv | 12 |
| S08-E3 | The uncertainty rule on both reports (position options a and b) | s08_u_rule.csv | 0 |
| S08-E4 | The slot band from the wall readings (bracket R1) | s06_e6_slot_walls.csv | 4 |
| S09-E1 | Capstone: the bracket callout set and a ten-item checker list | s09_e1_capstone_callouts.csv | 0 |
| S09-E2 | The first draft: one slip for each check | s09_e2_draft_callouts.csv | 0 |

## Specification values used

Source is the family file, or an assumption of this builder (see the notes).

| Key | Value | Unit | Source |
|---|---|---|---|
| bracket_length | 120 | mm | family |
| bracket_width | 80 | mm | family |
| bracket_thickness | 10 | mm | family |
| mount_n | 4 | count | family |
| mount_dia_min | 9 | mm | family |
| mount_dia_max | 9.2 | mm | family |
| pattern_x | 100 | mm | family |
| pattern_y | 60 | mm | family |
| mount_pos_rfs | 0.25 | mm | family |
| dowel_n | 2 | count | family |
| dowel_dia_min | 8 | mm | family |
| dowel_dia_max | 8.015 | mm | family |
| flatness_A | 0.05 | mm | family |
| bracket_perp_B | 0.1 | mm | family |
| housing_length | 100 | mm | family |
| housing_width | 80 | mm | family |
| housing_height | 50 | mm | family |
| housing_bore_min | 40 | mm | family |
| housing_bore_max | 40.025 | mm | family |
| housing_tapped_n | 4 | count | family |
| housing_pcd | 70 | mm | family |
| pin_min | 11.983 | mm | family |
| pin_max | 11.994 | mm | family |
| pin_length | 40 | mm | family |
| pinbore_min | 12 | mm | family |
| pinbore_max | 12.018 | mm | family |
| pilot_min | 39.975 | mm | family |
| pilot_max | 39.991 | mm | family |
| flange_hole_n | 4 | count | family |
| flange_pcd | 70 | mm | family |
| flange_hole_min | 9 | mm | family |
| flange_hole_max | 9.2 | mm | family |
| flange_pos_mmc | 0.2 | mm | family |
| shaft_circular_runout | 0.03 | mm | family |
| shaft_total_runout | 0.05 | mm | family |
| general_tol | 0.2 | mm | assumed: title-block general tolerance, plus/minus, linear |
| edge_squareness_demo | 0.08 | mm | assumed: S01 demo: short edge out of square to long edge over the 80 width |
| pin_straightness_surface | 0.006 | mm | assumed: straightness of pin surface line elements |
| pin_straightness_dml | 0.005 | mm | assumed: straightness of pin derived median line, diameter zone |
| pilot_circularity | 0.008 | mm | assumed: circularity of flange pilot |
| bore_cylindricity | 0.01 | mm | assumed: cylindricity of housing bore |
| housing_top_parallelism | 0.08 | mm | assumed: parallelism of housing top face to datum A |
| bracket_perp_C | 0.1 | mm | assumed: perpendicularity of bracket short edge to A and B |
| housing_angle_basic | 30 | deg | assumed: basic angle of an assumed angled face on the housing, to datum A |
| housing_angularity | 0.1 | mm | assumed: angularity of the assumed angled face to datum A |
| sine_length | 100 | mm | assumed: sine plate roll centre distance |
| flange_pos_rfs | 0.2 | mm | assumed: flange bolt hole position at RFS (family gives 0.2 at MMC) |
| flange_hole_start_angle | 0 | deg | assumed: angle of flange hole 1 from the X axis (clocked by an assumed datum C) |
| housing_flatness_A | 0.03 | mm | assumed: flatness of the housing mounting face (datum feature A) |
| housing_bore_perp | 0.02 | mm | assumed: perpendicularity of the housing bore axis to A, diameter zone |
| housing_side_perp | 0.1 | mm | assumed: perpendicularity of the housing side face (datum feature C) to A |
| bore_station_1 | 3 | mm | assumed: depth of the first bore-centre station from the mounting face |
| bore_station_2 | 47 | mm | assumed: depth of the second bore-centre station from the mounting face |
| coord_tol_demo | 0.1 | mm | assumed: plus/minus coordinate tolerance used for the conversion demo |
| dowel_pos | 0.1 | mm | assumed: bracket dowel hole position at RFS |
| dowel_x1 | 30 | mm | assumed: basic X of dowel hole 1 from datum C |
| dowel_x2 | 90 | mm | assumed: basic X of dowel hole 2 from datum C |
| dowel_y | 40 | mm | assumed: basic Y of both dowel holes from datum B |

## Computed numbers

| Id | What | Value | Unit | Formula |
|---|---|---|---|---|
| S01-E1-N01 | total holes | 6 | count | mount count + dowel count |
| S01-E1-N02 | mount hole size band | 0.200 | mm | largest - smallest |
| S01-E1-N03 | dowel hole size band | 0.015 | mm | largest - smallest |
| S01-E1-N04 | mount hole to short edge | 10.000 | mm | (plate length - pattern spacing along length) / 2 |
| S01-E1-N05 | mount hole to long edge | 10.000 | mm | (plate width - pattern spacing along width) / 2 |
| S01-E1-N06 | plate length lower limit | 119.800 | mm | length - general tolerance |
| S01-E1-N07 | plate length upper limit | 120.200 | mm | length + general tolerance |
| S01-E1-N08 | plate thickness lower limit | 9.800 | mm | thickness - general tolerance |
| S01-E1-N09 | plate thickness upper limit | 10.200 | mm | thickness + general tolerance |
| S01-E2-N01 | hole 1 deviation, set-up 1 | 0.050 | mm | reading - nominal |
| S01-E2-N02 | hole 1 deviation, set-up 2 | 0.060 | mm | reading - nominal |
| S01-E2-N03 | hole 1 shift between set-ups | 0.010 | mm | set-up 2 reading - set-up 1 reading |
| S01-E2-N04 | hole 2 deviation, set-up 1 | -0.085 | mm | reading - nominal |
| S01-E2-N05 | hole 2 deviation, set-up 2 | -0.075 | mm | reading - nominal |
| S01-E2-N06 | hole 2 shift between set-ups | 0.010 | mm | set-up 2 reading - set-up 1 reading |
| S01-E2-N07 | hole 3 deviation, set-up 1 | 0.155 | mm | reading - nominal |
| S01-E2-N08 | hole 3 deviation, set-up 2 | 0.225 | mm | reading - nominal |
| S01-E2-N09 | hole 3 shift between set-ups | 0.070 | mm | set-up 2 reading - set-up 1 reading |
| S01-E2-N10 | hole 4 deviation, set-up 1 | -0.122 | mm | reading - nominal |
| S01-E2-N11 | hole 4 deviation, set-up 2 | -0.052 | mm | reading - nominal |
| S01-E2-N12 | hole 4 shift between set-ups | 0.070 | mm | set-up 2 reading - set-up 1 reading |
| S01-E2-N13 | holes whose verdict changes with the set-up | 1 | count | count of holes with different verdicts |
| S02-E1-N01 | pin P1 smallest local size | 11.985 | mm | min of the readings |
| S02-E1-N02 | pin P1 largest local size | 11.991 | mm | max of the readings |
| S02-E1-N03 | pin P2 smallest local size | 11.980 | mm | min of the readings |
| S02-E1-N04 | pin P2 largest local size | 11.991 | mm | max of the readings |
| S02-E1-N05 | pin P3 smallest local size | 11.986 | mm | min of the readings |
| S02-E1-N06 | pin P3 largest local size | 11.992 | mm | max of the readings |
| S02-E2-N01 | pin Q1 bow allowed by Rule #1 | 0.007 | mm | maximum material size - largest local size |
| S02-E2-N02 | pin Q1 envelope, upper value | 11.991 | mm | D_max + bow |
| S02-E2-N03 | pin Q1 envelope, lower value | 11.989 | mm | max(D_max, D_min + bow) |
| S02-E2-N04 | pin Q2 bow allowed by Rule #1 | 0.006 | mm | maximum material size - largest local size |
| S02-E2-N05 | pin Q2 envelope, upper value | 11.991 | mm | D_max + bow |
| S02-E2-N06 | pin Q2 envelope, lower value | 11.989 | mm | max(D_max, D_min + bow) |
| S02-E2-N07 | pin Q3 bow allowed by Rule #1 | 0.003 | mm | maximum material size - largest local size |
| S02-E2-N08 | pin Q3 envelope, upper value | 11.998 | mm | D_max + bow |
| S02-E2-N09 | pin Q3 envelope, lower value | 11.997 | mm | max(D_max, D_min + bow) |
| S02-E2-N10 | pin Q4 bow allowed by Rule #1 | 0.004 | mm | maximum material size - largest local size |
| S02-E2-N11 | pin Q4 envelope, upper value | 11.992 | mm | D_max + bow |
| S02-E2-N12 | pin Q4 envelope, lower value | 11.990 | mm | max(D_max, D_min + bow) |
| S02-E3-N01 | bore R1 envelope, lower value | 12.011 | mm | D_min - bow |
| S02-E3-N02 | bore R1 envelope, upper value | 12.012 | mm | min(D_min, D_max - bow) |
| S02-E3-N03 | bore R2 envelope, lower value | 12.004 | mm | D_min - bow |
| S02-E3-N04 | bore R2 envelope, upper value | 12.006 | mm | min(D_min, D_max - bow) |
| S02-E3-N05 | bore R3 envelope, lower value | 12.002 | mm | D_min - bow |
| S02-E3-N06 | bore R3 envelope, upper value | 12.004 | mm | min(D_min, D_max - bow) |
| S02-E3-N07 | bore R4 envelope, lower value | 11.996 | mm | D_min - bow |
| S02-E3-N08 | bore R4 envelope, upper value | 11.997 | mm | min(D_min, D_max - bow) |
| S02-E3-N09 | smallest clearance of the pin fit | 0.006 | mm | bore smallest limit - pin largest limit |
| S02-E3-N10 | largest clearance of the pin fit | 0.035 | mm | bore largest limit - pin smallest limit |
| S02-E4-N01 | Q5 safe bend at the largest local size | 0.004 | mm | size at MMC - D_max |
| S02-E4-N02 | Q5 envelope, lower value | 11.992 | mm | max(D_max, D_min + bend) |
| S02-E4-N03 | Q5 envelope, upper value | 11.996 | mm | D_max + bend |
| S02-E4-N04 | Q6 safe bend at the largest local size | 0.005 | mm | size at MMC - D_max |
| S02-E4-N05 | Q6 envelope, lower value | 11.989 | mm | max(D_max, D_min + bend) |
| S02-E4-N06 | Q6 envelope, upper value | 11.991 | mm | D_max + bend |
| S02-E4-N07 | R5 safe bend at the smallest local size | 0.007 | mm | D_min - size at MMC |
| S02-E4-N08 | R5 envelope, lower value | 12.004 | mm | D_min - bend |
| S02-E4-N09 | R5 envelope, upper value | 12.007 | mm | min(D_min, D_max - bend) |
| S02-E4-N10 | F1 safe bend at the largest local size | 0.002 | mm | size at MMC - D_max |
| S02-E4-N11 | F1 envelope, lower value | 39.989 | mm | max(D_max, D_min + bend) |
| S02-E4-N12 | F1 envelope, upper value | 39.993 | mm | D_max + bend |
| S02-E5-N01 | P4 quiz reading | 11.990 | mm | reading from the data file |
| S02-E5-N02 | pin size room | 0.011 | mm | pin_max - pin_min |
| S02-E5-N03 | pin safe bend at the size at MMC | 0 | mm | pin_max - pin_max |
| S02-E5-N04 | mount hole 1 distance from the short edge | 10 | mm | from the data file |
| S02-E5-N05 | mount hole 2 distance from the short edge | 110 | mm | from the data file |
| S02-E5-N06 | smallest hole spacing | 99.6 | mm | (x2 - tol) - (x1 + tol) |
| S02-E5-N07 | largest hole spacing | 100.4 | mm | (x2 + tol) - (x1 - tol) |
| S02-E5-N08 | S02.4 answer table: cases | 12 | count | count |
| S02-E5-N09 | S02.4: cases whose local sizes all pass | 10 | count | count |
| S02-E5-N10 | pins Q1 to Q5: envelope PASS | 3 | count | count |
| S02-E5-N11 | pins Q1 to Q5: envelope FAIL | 1 | count | count |
| S02-E5-N12 | pins Q1 to Q5: envelope cannot decide | 1 | count | count |
| S02-E5-N13 | bores R1 to R4: envelope PASS | 3 | count | count |
| S02-E5-N14 | bores R1 to R4: envelope FAIL | 1 | count | count |
| S02-E5-N15 | bores R1 to R4: envelope cannot decide | 0 | count | count |
| S02-E5-N16 | S02.4 answer table: borderline checks | 5 | count | count of checks with margin <= max(0.002, 6 % of the size band) |
| S03-E1-N01 | frame 1 tolerance (flatness, bracket) | 0.05 | mm | read from the frame |
| S03-E1-N02 | frame 2 tolerance (perpendicularity, bracket) | 0.1 | mm | read from the frame |
| S03-E1-N03 | frame 3 tolerance (position, bracket) | 0.25 | mm | read from the frame |
| S03-E1-N04 | frame 4 tolerance (straightness, pin) | 0.005 | mm | read from the frame |
| S03-E1-N05 | frame 5 tolerance (circularity, flange) | 0.008 | mm | read from the frame |
| S03-E1-N06 | frame 6 tolerance (cylindricity, housing) | 0.01 | mm | read from the frame |
| S03-E1-N07 | frame 7 tolerance (parallelism, housing) | 0.08 | mm | read from the frame |
| S03-E1-N08 | frame 8 tolerance (angularity, housing) | 0.1 | mm | read from the frame |
| S03-E1-N09 | frame 9 tolerance (circular runout, shaft) | 0.03 | mm | read from the frame |
| S03-E1-N10 | frame 10 tolerance (total runout, shaft) | 0.05 | mm | read from the frame |
| S03-E1-N11 | frames in the form family | 4 | count | count of frames |
| S03-E1-N12 | frames in the orientation family | 3 | count | count of frames |
| S03-E1-N13 | frames in the location family | 1 | count | count of frames |
| S03-E1-N14 | frames in the runout family | 2 | count | count of frames |
| S03-E2-N01 | mount hole 1 basic x from datum C | 10 | mm | S07-E2 basic_x_mm |
| S03-E2-N02 | mount hole 1 basic y from datum B | 10 | mm | S07-E2 basic_y_mm |
| S03-E2-N03 | mount hole 2 basic x from datum C | 110 | mm | S07-E2 basic_x_mm |
| S03-E2-N04 | mount hole 2 basic y from datum B | 10 | mm | S07-E2 basic_y_mm |
| S03-E2-N05 | mount hole 3 basic x from datum C | 10 | mm | S07-E2 basic_x_mm |
| S03-E2-N06 | mount hole 3 basic y from datum B | 70 | mm | S07-E2 basic_y_mm |
| S03-E2-N07 | mount hole 4 basic x from datum C | 110 | mm | S07-E2 basic_x_mm |
| S03-E2-N08 | mount hole 4 basic y from datum B | 70 | mm | S07-E2 basic_y_mm |
| S03-E3-N01 | frame 11 tolerance (position, flange, MMC modifier) | 0.2 | mm | read from the frame |
| S03-E3-N02 | frame 12 tolerance (position, housing, LMC modifier) | 0.1 | mm | read from the frame |
| S04-E1-N01 | functional scheme: degrees stopped by datum A | 3 | count | translations stopped + rotations stopped |
| S04-E1-N02 | functional scheme: degrees left after datum A | 3 | count | degrees left before - degrees stopped |
| S04-E1-N03 | functional scheme: degrees stopped by datum B | 2 | count | translations stopped + rotations stopped |
| S04-E1-N04 | functional scheme: degrees left after datum B | 1 | count | degrees left before - degrees stopped |
| S04-E1-N05 | functional scheme: degrees stopped by datum C | 1 | count | translations stopped + rotations stopped |
| S04-E1-N06 | functional scheme: degrees left after datum C | 0 | count | degrees left before - degrees stopped |
| S04-E1-N07 | three planes scheme: degrees stopped by datum A | 3 | count | translations stopped + rotations stopped |
| S04-E1-N08 | three planes scheme: degrees left after datum A | 3 | count | degrees left before - degrees stopped |
| S04-E1-N09 | three planes scheme: degrees stopped by datum B | 2 | count | translations stopped + rotations stopped |
| S04-E1-N10 | three planes scheme: degrees left after datum B | 1 | count | degrees left before - degrees stopped |
| S04-E1-N11 | three planes scheme: degrees stopped by datum C | 1 | count | translations stopped + rotations stopped |
| S04-E1-N12 | three planes scheme: degrees left after datum C | 0 | count | degrees left before - degrees stopped |
| S04-E2-N01 | functional, order A B C: datum A, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N02 | functional, order A B C: datum A, freedoms stopped | 3 | count | rank added by the datum |
| S04-E2-N03 | functional, order A B C: datum A, freedoms left | 3 | count | 6 - total rank |
| S04-E2-N04 | functional, order A B C: datum B, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N05 | functional, order A B C: datum B, freedoms stopped | 2 | count | rank added by the datum |
| S04-E2-N06 | functional, order A B C: datum B, freedoms left | 1 | count | 6 - total rank |
| S04-E2-N07 | functional, order A B C: datum C, minimum contact points | 1 | count | count of contacts in the model |
| S04-E2-N08 | functional, order A B C: datum C, freedoms stopped | 1 | count | rank added by the datum |
| S04-E2-N09 | functional, order A B C: datum C, freedoms left | 0 | count | 6 - total rank |
| S04-E2-N10 | functional, C on the bore-axis line (counter-example), order A B C: datum A, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N11 | functional, C on the bore-axis line (counter-example), order A B C: datum A, freedoms stopped | 3 | count | rank added by the datum |
| S04-E2-N12 | functional, C on the bore-axis line (counter-example), order A B C: datum A, freedoms left | 3 | count | 6 - total rank |
| S04-E2-N13 | functional, C on the bore-axis line (counter-example), order A B C: datum B, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N14 | functional, C on the bore-axis line (counter-example), order A B C: datum B, freedoms stopped | 2 | count | rank added by the datum |
| S04-E2-N15 | functional, C on the bore-axis line (counter-example), order A B C: datum B, freedoms left | 1 | count | 6 - total rank |
| S04-E2-N16 | functional, C on the bore-axis line (counter-example), order A B C: datum C, minimum contact points | 1 | count | count of contacts in the model |
| S04-E2-N17 | functional, C on the bore-axis line (counter-example), order A B C: datum C, freedoms stopped | 0 | count | rank added by the datum |
| S04-E2-N18 | functional, C on the bore-axis line (counter-example), order A B C: datum C, freedoms left | 1 | count | 6 - total rank |
| S04-E2-N19 | three planes, order A B C: datum A, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N20 | three planes, order A B C: datum A, freedoms stopped | 3 | count | rank added by the datum |
| S04-E2-N21 | three planes, order A B C: datum A, freedoms left | 3 | count | 6 - total rank |
| S04-E2-N22 | three planes, order A B C: datum B, minimum contact points | 2 | count | count of contacts in the model |
| S04-E2-N23 | three planes, order A B C: datum B, freedoms stopped | 2 | count | rank added by the datum |
| S04-E2-N24 | three planes, order A B C: datum B, freedoms left | 1 | count | 6 - total rank |
| S04-E2-N25 | three planes, order A B C: datum C, minimum contact points | 1 | count | count of contacts in the model |
| S04-E2-N26 | three planes, order A B C: datum C, freedoms stopped | 1 | count | rank added by the datum |
| S04-E2-N27 | three planes, order A B C: datum C, freedoms left | 0 | count | 6 - total rank |
| S04-E2-N28 | three planes, order A C B: datum A, minimum contact points | 3 | count | count of contacts in the model |
| S04-E2-N29 | three planes, order A C B: datum A, freedoms stopped | 3 | count | rank added by the datum |
| S04-E2-N30 | three planes, order A C B: datum A, freedoms left | 3 | count | 6 - total rank |
| S04-E2-N31 | three planes, order A C B: datum C, minimum contact points | 2 | count | count of contacts in the model |
| S04-E2-N32 | three planes, order A C B: datum C, freedoms stopped | 2 | count | rank added by the datum |
| S04-E2-N33 | three planes, order A C B: datum C, freedoms left | 1 | count | 6 - total rank |
| S04-E2-N34 | three planes, order A C B: datum B, minimum contact points | 1 | count | count of contacts in the model |
| S04-E2-N35 | three planes, order A C B: datum B, freedoms stopped | 1 | count | rank added by the datum |
| S04-E2-N36 | three planes, order A C B: datum B, freedoms left | 0 | count | 6 - total rank |
| S04-E3-N01 | S01-E2 set-up 1: hole 3 reading | 10.155 | mm | S01-E2 data |
| S04-E3-N02 | S01-E2 set-up 2: hole 3 reading | 10.225 | mm | S01-E2 data |
| S04-E3-N03 | S01-E2 set-up that follows A, B, C | 1 | count | set-up with B against the fence |
| S04-E4-N01 | slot width lower limit | 11.950 | mm | nominal - tolerance |
| S04-E4-N02 | slot width upper limit | 12.050 | mm | nominal + tolerance |
| S04-E4-N03 | slot centre plane, basic x from datum C | 60 | mm | bracket length / 2 |
| S04-E4-N04 | slot depth | 15 | mm | from the data file |
| S04-E5-N01 | target A1 basic x | 15 | mm | from the data file |
| S04-E5-N02 | target A1 basic y | 15 | mm | from the data file |
| S04-E5-N03 | target A2 basic x | 85 | mm | from the data file |
| S04-E5-N04 | target A2 basic y | 15 | mm | from the data file |
| S04-E5-N05 | target A3 basic x | 50 | mm | from the data file |
| S04-E5-N06 | target A3 basic y | 65 | mm | from the data file |
| S04-E5-N07 | target B1 basic x | 20 | mm | from the data file |
| S04-E5-N08 | target B1 basic z | 25 | mm | from the data file |
| S04-E5-N09 | target B2 basic x | 80 | mm | from the data file |
| S04-E5-N10 | target B2 basic z | 25 | mm | from the data file |
| S04-E5-N11 | target C1 basic y | 20 | mm | from the data file |
| S04-E5-N12 | target C1 basic z | 25 | mm | from the data file |
| S04-E5-N13 | datum A targets | 3 | count | count of targets |
| S04-E5-N14 | datum A targets: freedoms stopped | 3 | count | rank added |
| S04-E5-N15 | datum B targets | 2 | count | count of targets |
| S04-E5-N16 | datum B targets: freedoms stopped | 2 | count | rank added |
| S04-E5-N17 | datum C targets | 1 | count | count of targets |
| S04-E5-N18 | datum C targets: freedoms stopped | 1 | count | rank added |
| S04-E6-N01 | housing tapped holes | 4 | count | family housing_tapped_n |
| S04-E6-N02 | housing tapped-hole PCD | 70 | mm | family housing_pcd |
| S05-E1-N01 | part F1 flatness, upper value | 0.047 | mm | highest - lowest reading |
| S05-E1-N02 | part F1 flatness, lower value | 0.0455 | mm | largest of the four midpoint differences |
| S05-E1-N03 | part F2 flatness, upper value | 0.067 | mm | highest - lowest reading |
| S05-E1-N04 | part F2 flatness, lower value | 0.0585 | mm | largest of the four midpoint differences |
| S05-E2-N01 | line element 0 deg: slope of end-point line | 0.00050 | mm per mm | (last reading - first reading) / (last station - first station) |
| S05-E2-N02 | line element 0 deg: straightness, upper value | 0.0040 | mm | highest corrected - lowest corrected |
| S05-E2-N03 | line element 0 deg: straightness, lower value | 0.0035 | mm | largest height of a station above the line through two outer stations |
| S05-E2-N04 | line element 90 deg: slope of end-point line | 0.00033 | mm per mm | (last reading - first reading) / (last station - first station) |
| S05-E2-N05 | line element 90 deg: straightness, upper value | 0.0090 | mm | highest corrected - lowest corrected |
| S05-E2-N06 | line element 90 deg: straightness, lower value | 0.0090 | mm | largest height of a station above the line through two outer stations |
| S05-E3-N01 | pin M1 station 10: radial offset | 0.00142 | mm | sqrt(y^2 + z^2) |
| S05-E3-N02 | pin M1 station 20: radial offset | 0.00051 | mm | sqrt(y^2 + z^2) |
| S05-E3-N03 | pin M1 station 30: radial offset | 0.00078 | mm | sqrt(y^2 + z^2) |
| S05-E3-N04 | pin M1: median line straightness, upper value | 0.00284 | mm | 2 x largest radial offset |
| S05-E3-N05 | pin M1: median line straightness, lower value | 0.00142 | mm | largest radial offset |
| S05-E3-N06 | pin M2 station 10: radial offset | 0.00082 | mm | sqrt(y^2 + z^2) |
| S05-E3-N07 | pin M2 station 20: radial offset | 0.00149 | mm | sqrt(y^2 + z^2) |
| S05-E3-N08 | pin M2 station 30: radial offset | 0.00750 | mm | sqrt(y^2 + z^2) |
| S05-E3-N09 | pin M2: median line straightness, upper value | 0.01500 | mm | 2 x largest radial offset |
| S05-E3-N10 | pin M2: median line straightness, lower value | 0.00750 | mm | largest radial offset |
| S05-E3-N11 | pin boundary with median line straightness (not used: D-C1-05 / S5-4b HELD) | 11.999 | mm | largest pin limit + straightness tolerance |
| S05-E4-N01 | part K1 circularity, upper value | 0.005 | mm | largest - smallest radial deviation |
| S05-E4-N02 | part K1 circularity, lower value | 0.0020 | mm | (largest - smallest two-point diameter change) / 2 |
| S05-E4-N03 | part K2 circularity, upper value | 0.011 | mm | largest - smallest radial deviation |
| S05-E4-N04 | part K2 circularity, lower value | 0.0105 | mm | (largest - smallest two-point diameter change) / 2 |
| S05-E5-N01 | section at depth 8: range | 0.003 | mm | largest - smallest in the section |
| S05-E5-N02 | section at depth 25: range | 0.003 | mm | largest - smallest in the section |
| S05-E5-N03 | section at depth 42: range | 0.003 | mm | largest - smallest in the section |
| S05-E5-N04 | bore cylindricity, upper value | 0.017 | mm | largest - smallest of all readings |
| S05-E5-N05 | bore cylindricity, lower value | 0.0155 | mm | (largest - smallest two-point diameter change) / 2 |
| S05-E6-N01 | F3 flatness, upper value | 0.038 | mm | course hand method (upper) |
| S05-E6-N02 | F3 flatness, lower value | 0.023 | mm | course hand method (lower) |
| S05-E6-N03 | F3 flatness, minimum zone | 0.023 | mm | linear programme over the free zone parameters |
| S05-E6-N04 | F3 flatness, least squares | 0.028 | mm | least-squares fit; spread of residuals |
| S05-E7-N01 | line 180 deg surface straightness, upper value | 0.003 | mm | course hand method (upper) |
| S05-E7-N02 | line 180 deg surface straightness, lower value | 0.0027 | mm | course hand method (lower) |
| S05-E7-N03 | line 180 deg surface straightness, minimum zone | 0.0027 | mm | linear programme over the free zone parameters |
| S05-E7-N04 | line 180 deg surface straightness, least squares | 0.0029 | mm | least-squares fit; spread of residuals |
| S05-E8-N01 | K3 circularity, upper value | 0.011 | mm | course hand method (upper) |
| S05-E8-N02 | K3 circularity, lower value | 0.007 | mm | course hand method (lower) |
| S05-E8-N03 | K3 circularity, minimum zone | 0.0073 | mm | linear programme over the free zone parameters |
| S05-E8-N04 | K3 circularity, least squares | 0.0097 | mm | least-squares fit; spread of residuals |
| S05-E9-N01 | M1 median-line straightness, upper value | 0.0028 | mm | course hand method (upper) |
| S05-E9-N02 | M1 median-line straightness, lower value | 0.0014 | mm | course hand method (lower) |
| S05-E9-N03 | M1 median-line straightness, minimum zone | 0.0015 | mm | linear programme over the free zone parameters |
| S05-E9-N04 | M1 median-line straightness, least squares | 0.0018 | mm | least-squares fit; spread of residuals |
| S05-E9-N05 | M1: raw largest centre offset (teaching contrast only, NOT a form value) | 0.0043 | mm | largest distance of a raw centre from the measuring machine's axis |
| S05-E9-N06 | M2 median-line straightness, upper value | 0.015 | mm | course hand method (upper) |
| S05-E9-N07 | M2 median-line straightness, lower value | 0.0075 | mm | course hand method (lower) |
| S05-E9-N08 | M2 median-line straightness, minimum zone | 0.0077 | mm | linear programme over the free zone parameters |
| S05-E9-N09 | M2 median-line straightness, least squares | 0.01 | mm | least-squares fit; spread of residuals |
| S05-E9-N10 | M2: raw largest centre offset (teaching contrast only, NOT a form value) | 0.0112 | mm | largest distance of a raw centre from the measuring machine's axis |
| S05-E10-N01 | M3 median-line straightness, upper value | 0 | mm | course hand method (upper) |
| S05-E10-N02 | M3 median-line straightness, lower value | 0 | mm | course hand method (lower) |
| S05-E10-N03 | M3 median-line straightness, minimum zone | 0 | mm | linear programme over the free zone parameters |
| S05-E10-N04 | M3 median-line straightness, least squares | 0 | mm | least-squares fit; spread of residuals |
| S05-E10-N05 | M3: raw largest centre offset (teaching contrast only, NOT a form value) | 0.0065 | mm | largest distance of a raw centre from the measuring machine's axis |
| S05-E11-N01 | H1 flatness, upper value | 0.034 | mm | course hand method (upper) |
| S05-E11-N02 | H1 flatness, lower value | 0.028 | mm | course hand method (lower) |
| S05-E11-N03 | H1 flatness, minimum zone | 0.0283 | mm | linear programme over the free zone parameters |
| S05-E11-N04 | H1 flatness, least squares | 0.0353 | mm | least-squares fit; spread of residuals |
| S05-E12-N01 | H2 circularity, upper value | 0.013 | mm | course hand method (upper) |
| S05-E12-N02 | H2 circularity, lower value | 0.011 | mm | course hand method (lower) |
| S05-E12-N03 | H2 circularity, minimum zone | 0.0125 | mm | linear programme over the free zone parameters |
| S05-E12-N04 | H2 circularity, least squares | 0.014 | mm | least-squares fit; spread of residuals |
| S05-E13-N01 | H3 surface straightness, upper value | 0.007 | mm | course hand method (upper) |
| S05-E13-N02 | H3 surface straightness, lower value | 0.005 | mm | course hand method (lower) |
| S05-E13-N03 | H3 surface straightness, minimum zone | 0.005 | mm | linear programme over the free zone parameters |
| S05-E13-N04 | H3 surface straightness, least squares | 0.0058 | mm | least-squares fit; spread of residuals |
| S05-E14-N01 | H4 cylindricity, upper value | 0.006 | mm | course hand method (upper) |
| S05-E14-N02 | H4 cylindricity, lower value | 0.005 | mm | course hand method (lower) |
| S05-E14-N03 | H4 cylindricity, minimum zone | 0.005 | mm | linear programme over the free zone parameters |
| S05-E14-N04 | H4 cylindricity, least squares | 0.0063 | mm | least-squares fit; spread of residuals |
| S06-E1-N01 | housing height size band | 0.400 | mm | 2 x general tolerance |
| S06-E1-N02 | height band minus parallelism tolerance | 0.320 | mm | height size band - parallelism tolerance |
| S06-E1-N03 | largest bore axis tilt | 0.00040 | rad | zone diameter / bore depth |
| S06-E1-N04 | largest bore axis tilt in degrees | 0.0229 | deg | tilt in rad x 180 / pi |
| S06-E2-N01 | housing V1 centre offset | 0.0150 | mm | sqrt(dx^2 + dy^2) |
| S06-E2-N02 | housing V1 bore perpendicularity | 0.0170 | mm | centre offset x depth / station spacing |
| S06-E2-N03 | housing V2 centre offset | 0.0200 | mm | sqrt(dx^2 + dy^2) |
| S06-E2-N04 | housing V2 bore perpendicularity | 0.0227 | mm | centre offset x depth / station spacing |
| S06-E2-N05 | housing V3 centre offset | 0.0100 | mm | sqrt(dx^2 + dy^2) |
| S06-E2-N06 | housing V3 bore perpendicularity | 0.0114 | mm | centre offset x depth / station spacing |
| S06-E3-N01 | part H1 parallelism | 0.031 | mm | highest reading - lowest reading |
| S06-E3-N02 | part H2 parallelism | 0.084 | mm | highest reading - lowest reading |
| S06-E4-N01 | part B1 perpendicularity | 0.062 | mm | highest reading - lowest reading |
| S06-E4-N02 | part B2 perpendicularity | 0.097 | mm | highest reading - lowest reading |
| S06-E5-N01 | gauge block height for the sine plate | 50.000 | mm | sine plate length x sin(basic angle) |
| S06-E5-N02 | part G1 angularity | 0.045 | mm | highest reading - lowest reading |
| S06-E5-N03 | part G2 angularity | 0.130 | mm | highest reading - lowest reading |
| S06-E6-N01 | slot S1: centre point at z = 2 | 60.003 | mm | (left wall + right wall) / 2 |
| S06-E6-N02 | slot S1: centre point at z = 8 | 60.0145 | mm | (left wall + right wall) / 2 |
| S06-E6-N03 | slot S1: width at z = 2 | 12.016 | mm | right wall - left wall |
| S06-E6-N04 | slot S1: width at z = 8 | 12.009 | mm | right wall - left wall |
| S06-E6-N05 | slot S1: centre-plane perpendicularity | 0.0192 | mm | centre lean x thickness / height between readings |
| S06-E6-N06 | slot S2: centre point at z = 2 | 60.004 | mm | (left wall + right wall) / 2 |
| S06-E6-N07 | slot S2: centre point at z = 8 | 60.0525 | mm | (left wall + right wall) / 2 |
| S06-E6-N08 | slot S2: width at z = 2 | 12.010 | mm | right wall - left wall |
| S06-E6-N09 | slot S2: width at z = 8 | 12.023 | mm | right wall - left wall |
| S06-E6-N10 | slot S2: centre-plane perpendicularity | 0.0808 | mm | centre lean x thickness / height between readings |
| S06-E7-N01 | V2: middle centre off the end-centre line | 0.0014 | mm | distance of the depth-25 centre from the line |
| S06-E7-N02 | V2: zone needed for the measured centres (lower value) | 0.02 | mm | smallest circle holding the centres |
| S06-E7-N03 | V2: zone needed if the axis is straight to the ends (upper value) | 0.0227 | mm | offset x 50 / 44 |
| S06-E8-N01 | H1 parallelism: range (S06 hand value) | 0.031 | mm | highest - lowest reading |
| S06-E8-N02 | H1 parallelism: zone by LP (allowed freedom) | 0.031 | mm | linear programme |
| S06-E8-N03 | H1 parallelism: hand lower value | 0.031 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N04 | H1: flatness of the same points (LP) | 0.0285 | mm | linear programme, free tilt |
| S06-E8-N05 | H2 parallelism: range (S06 hand value) | 0.084 | mm | highest - lowest reading |
| S06-E8-N06 | H2 parallelism: zone by LP (allowed freedom) | 0.084 | mm | linear programme |
| S06-E8-N07 | H2 parallelism: hand lower value | 0.084 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N08 | H2: flatness of the same points (LP) | 0.0128 | mm | linear programme, free tilt |
| S06-E8-N09 | B1 perpendicularity: range (S06 hand value) | 0.062 | mm | highest - lowest reading |
| S06-E8-N10 | B1 perpendicularity: zone by LP (allowed freedom) | 0.047 | mm | linear programme |
| S06-E8-N11 | B1 perpendicularity: hand lower value | 0.047 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N12 | B1: flatness of the same points (LP) | 0.0243 | mm | linear programme, free tilt |
| S06-E8-N13 | B2 perpendicularity: range (S06 hand value) | 0.097 | mm | highest - lowest reading |
| S06-E8-N14 | B2 perpendicularity: zone by LP (allowed freedom) | 0.06 | mm | linear programme |
| S06-E8-N15 | B2 perpendicularity: hand lower value | 0.06 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N16 | B2: flatness of the same points (LP) | 0.045 | mm | linear programme, free tilt |
| S06-E8-N17 | G1 angularity: range (S06 hand value) | 0.045 | mm | highest - lowest reading |
| S06-E8-N18 | G1 angularity: zone by LP (allowed freedom) | 0.043 | mm | linear programme |
| S06-E8-N19 | G1 angularity: hand lower value | 0.043 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N20 | G1: flatness of the same points (LP) | 0.043 | mm | linear programme, free tilt |
| S06-E8-N21 | G2 angularity: range (S06 hand value) | 0.13 | mm | highest - lowest reading |
| S06-E8-N22 | G2 angularity: zone by LP (allowed freedom) | 0.1215 | mm | linear programme |
| S06-E8-N23 | G2 angularity: hand lower value | 0.108 | mm | same-place difference or S05 midpoint difference |
| S06-E8-N24 | G2: flatness of the same points (LP) | 0.108 | mm | linear programme, free tilt |
| S06-E9-N01 | angled face slope length | 10 | mm | drop / sin(basic angle) |
| S06-E9-N02 | angled face run on the top face | 8.66 | mm | drop / tan(basic angle) |
| S06-E9-N03 | angled face lower edge height from A | 45 | mm | housing height - drop |
| S07-E1-N01 | flange hole circle radius | 35.000 | mm | basic circle diameter / 2 |
| S07-E1-N02 | hole 1 dx | -0.090 | mm | measured x - basic x |
| S07-E1-N03 | hole 1 dy | 0.060 | mm | measured y - basic y |
| S07-E1-N04 | hole 1 actual position (diameter) | 0.2163 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E1-N05 | hole 2 dx | 0.070 | mm | measured x - basic x |
| S07-E1-N06 | hole 2 dy | 0.069 | mm | measured y - basic y |
| S07-E1-N07 | hole 2 actual position (diameter) | 0.1966 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E1-N08 | hole 3 dx | -0.030 | mm | measured x - basic x |
| S07-E1-N09 | hole 3 dy | 0.040 | mm | measured y - basic y |
| S07-E1-N10 | hole 3 actual position (diameter) | 0.1000 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E1-N11 | hole 4 dx | 0.020 | mm | measured x - basic x |
| S07-E1-N12 | hole 4 dy | -0.010 | mm | measured y - basic y |
| S07-E1-N13 | hole 4 actual position (diameter) | 0.0447 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E2-N01 | hole 1 dx | -0.010 | mm | measured x - basic x |
| S07-E2-N02 | hole 1 dy | -0.120 | mm | measured y - basic y |
| S07-E2-N03 | hole 1 actual position (diameter) | 0.2408 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E2-N04 | hole 2 dx | -0.050 | mm | measured x - basic x |
| S07-E2-N05 | hole 2 dy | 0.030 | mm | measured y - basic y |
| S07-E2-N06 | hole 2 actual position (diameter) | 0.1166 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E2-N07 | hole 3 dx | 0.110 | mm | measured x - basic x |
| S07-E2-N08 | hole 3 dy | -0.040 | mm | measured y - basic y |
| S07-E2-N09 | hole 3 actual position (diameter) | 0.2341 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E2-N10 | hole 4 dx | -0.090 | mm | measured x - basic x |
| S07-E2-N11 | hole 4 dy | 0.090 | mm | measured y - basic y |
| S07-E2-N12 | hole 4 actual position (diameter) | 0.2546 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N01 | position tolerance equal to the coordinate tolerance | 0.2828 | mm | 2 x sqrt(2) x coordinate tolerance |
| S07-E3-N02 | zone area ratio, round over square | 1.5708 | ratio | pi / 2 |
| S07-E3-N03 | extra zone area of the round zone | 57.1 | percent | (pi / 2 - 1) x 100 |
| S07-E3-N04 | coordinate tolerance inside the bracket position zone | 0.0884 | mm | position tolerance / (2 x sqrt(2)) |
| S07-E3-N05 | hole 1 actual position (diameter) | 0.2772 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N06 | hole 2 actual position (diameter) | 0.3053 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N07 | hole 3 actual position (diameter) | 0.1166 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N08 | hole 4 actual position (diameter) | 0.2433 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N09 | hole 5 actual position (diameter) | 0.2546 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N10 | hole 6 actual position (diameter) | 0.2955 | mm | 2 x sqrt(dx^2 + dy^2) |
| S07-E3-N11 | holes rejected by the square zone but accepted by the round zone | 1 | count | count of holes that fail the coordinate check and pass the position check |
| S07-E4-N01 | sim centred sigma 0.03: square accept (re-run) | 0.9983 | fraction | square_accept_n / n |
| S07-E4-N02 | sim centred sigma 0.03: round accept (re-run) | 1.0000 | fraction | round_accept_n / n |
| S07-E4-N03 | sim centred sigma 0.03: rescued (re-run) | 0.0017 | fraction | rescued_n / n |
| S07-E4-N04 | sim centred sigma 0.04: square accept (re-run) | 0.9753 | fraction | square_accept_n / n |
| S07-E4-N05 | sim centred sigma 0.04: round accept (re-run) | 0.9980 | fraction | round_accept_n / n |
| S07-E4-N06 | sim centred sigma 0.04: rescued (re-run) | 0.0227 | fraction | rescued_n / n |
| S07-E4-N07 | sim centred sigma 0.05: square accept (re-run) | 0.9111 | fraction | square_accept_n / n |
| S07-E4-N08 | sim centred sigma 0.05: round accept (re-run) | 0.9817 | fraction | round_accept_n / n |
| S07-E4-N09 | sim centred sigma 0.05: rescued (re-run) | 0.0706 | fraction | rescued_n / n |
| S07-E4-N10 | sim centred sigma 0.06: square accept (re-run) | 0.8188 | fraction | square_accept_n / n |
| S07-E4-N11 | sim centred sigma 0.06: round accept (re-run) | 0.9383 | fraction | round_accept_n / n |
| S07-E4-N12 | sim centred sigma 0.06: rescued (re-run) | 0.1195 | fraction | rescued_n / n |
| S07-E4-N13 | sim centred sigma 0.08: square accept (re-run) | 0.6223 | fraction | square_accept_n / n |
| S07-E4-N14 | sim centred sigma 0.08: round accept (re-run) | 0.7905 | fraction | round_accept_n / n |
| S07-E4-N15 | sim centred sigma 0.08: rescued (re-run) | 0.1681 | fraction | rescued_n / n |
| S07-E4-N16 | sim offset sigma 0.04 offset 0.05: square accept (re-run) | 0.8826 | fraction | square_accept_n / n |
| S07-E4-N17 | sim offset sigma 0.04 offset 0.05: round accept (re-run) | 0.9797 | fraction | round_accept_n / n |
| S07-E4-N18 | sim offset sigma 0.04 offset 0.05: rescued (re-run) | 0.0972 | fraction | rescued_n / n |
| S07-E4-N19 | sim sigma 0.06: square accept per 1000 (C1 file) | 818 | count | C1 square_accept x 1000 |
| S07-E4-N20 | sim sigma 0.06: round accept per 1000 (C1 file) | 938 | count | C1 round_accept x 1000 |
| S07-E4-N21 | sim sigma 0.06: rescued per 1000 (C1 file) | 119 | count | C1 rescued x 1000 |
| S07-E4-N22 | sim sigma 0.06: square accept per 100 (C1 file) | 82 | count | C1 square_accept x 100 |
| S07-E4-N23 | sim sigma 0.06: round accept per 100 (C1 file) | 94 | count | C1 round_accept x 100 |
| S07-E4-N24 | sim sigma 0.06: rescued per 100 (C1 file) | 12 | count | C1 rescued x 100 |
| S07-E4-N25 | sim sigma 0.04 centred: square accept percent (C1 file) | 97.5 | percent | C1 x 100 |
| S07-E4-N26 | sim sigma 0.04 centred: round accept percent (C1 file) | 99.8 | percent | C1 x 100 |
| S07-E4-N27 | sim sigma 0.04 offset 0.05: square accept percent (re-run) | 88.3 | percent | re-run x 100 |
| S07-E4-N28 | sim sigma 0.04 offset 0.05: round accept percent (re-run) | 98.0 | percent | re-run x 100 |
| S07-E4-N29 | sim sigma 0.04 offset 0.05: square accept per 1000 (re-run) | 883 | count | re-run x 1000 |
| S07-E4-N30 | sim sigma 0.04 offset 0.05: round accept per 1000 (re-run) | 980 | count | re-run x 1000 |
| S07-E4-N31 | sim sigma 0.04 offset 0.05: rescued per 1000 (re-run) | 97 | count | re-run x 1000 |
| S07-E4-N32 | sample: square accept | 804 | count | count from the sample file |
| S07-E4-N33 | sample: round accept | 931 | count | count from the sample file |
| S07-E5-N01 | slot S1: largest measured offset from 60 | 0.0145 | mm | max \|centre point - 60\| |
| S07-E5-N02 | slot S1: actual position, measured points (lower value) | 0.029 | mm | 2 x largest measured offset |
| S07-E5-N03 | slot S1: actual position over the full thickness (upper value) | 0.0367 | mm | 2 x largest offset, walls flat |
| S07-E5-N04 | slot S2: largest measured offset from 60 | 0.0525 | mm | max \|centre point - 60\| |
| S07-E5-N05 | slot S2: actual position, measured points (lower value) | 0.105 | mm | 2 x largest measured offset |
| S07-E5-N06 | slot S2: actual position over the full thickness (upper value) | 0.1373 | mm | 2 x largest offset, walls flat |
| S07-E6-N01 | hole 2 two depths: actual position, measured centres (lower value) | 0.1208 | mm | 2 x largest centre distance |
| S07-E6-N02 | hole 2 two depths: actual position over the full thickness (upper value) | 0.1237 | mm | 2 x largest distance at z = 0 or T |
| S07-E7-N01 | bracket mount hole specified size | 9.1 | mm | middle of the family limits |
| S07-E7-N02 | bracket mount hole plus/minus | 0.1 | mm | half the family band |
| S07-E7-N03 | bracket hole 1: distance from true position | 0.1204 | mm | sqrt(dx^2 + dy^2) |
| S07-E7-N04 | bracket hole 2: distance from true position | 0.0583 | mm | sqrt(dx^2 + dy^2) |
| S07-E7-N05 | bracket hole 3: distance from true position | 0.117 | mm | sqrt(dx^2 + dy^2) |
| S07-E7-N06 | bracket hole 4: distance from true position | 0.1273 | mm | sqrt(dx^2 + dy^2) |
| S07-E8-N01 | S07.1 practice: distance from true position | 0.15 | mm | sqrt(dx^2 + dy^2) |
| S07-E8-N02 | S07.1 practice: actual position (diameter) | 0.3 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E1-N01 | line 1 distance to the tolerance | 0.014 | mm | \|measured - tolerance\| |
| S08-E1-N02 | line 2 distance to the tolerance | 0.004 | mm | \|measured - tolerance\| |
| S08-E1-N03 | line 3 distance to nearest limit | 0.004 | mm | smallest of \|measured - limit\| |
| S08-E1-N04 | line 4 distance to nearest limit | 0.081 | mm | smallest of \|measured - limit\| |
| S08-E1-N05 | line 5 distance to nearest limit | 0.003 | mm | smallest of \|measured - limit\| |
| S08-E1-N06 | line 6 distance to nearest limit | 0.057 | mm | smallest of \|measured - limit\| |
| S08-E1-N07 | line 7 actual position (diameter) | 0.2433 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E1-N08 | line 8 actual position (diameter) | 0.1720 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E1-N09 | line 9 actual position (diameter) | 0.1442 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E1-N10 | line 10 actual position (diameter) | 0.2828 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E1-N11 | line 11 distance to nearest limit | 0.004 | mm | smallest of \|measured - limit\| |
| S08-E1-N12 | line 12 distance to nearest limit | 0.002 | mm | smallest of \|measured - limit\| |
| S08-E1-N13 | report lines that pass | 8 | count | count of PASS lines |
| S08-E1-N14 | report lines that fail | 4 | count | count of FAIL lines |
| S08-E1-N15 | position lines where the radial deviation alone looks acceptable | 1 | count | count of lines where sqrt(dx^2 + dy^2) <= tolerance but 2 x sqrt(dx^2 + dy^2) > tolerance |
| S08-E2-N01 | S08-E2 line 5 actual position (diameter) | 0.2408 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E2-N02 | S08-E2 line 6 actual position (diameter) | 0.1166 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E2-N03 | S08-E2 line 7 actual position (diameter) | 0.2341 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E2-N04 | S08-E2 line 8 actual position (diameter) | 0.2546 | mm | 2 x sqrt(dx^2 + dy^2) |
| S08-E2-N05 | S08-E2 line 12 actual position (diameter) | 0.0368 | mm | 2 x offset |
| S08-E3-N01 | S08-E1 option (a): lines PASS | 6 | count | count of lines |
| S08-E3-N02 | S08-E1 option (a): lines FAIL | 1 | count | count of lines |
| S08-E3-N03 | S08-E1 option (a): lines CANNOT DECIDE | 5 | count | count of lines |
| S08-E3-N04 | S08-E1 option (b): lines PASS | 5 | count | count of lines |
| S08-E3-N05 | S08-E1 option (b): lines FAIL | 1 | count | count of lines |
| S08-E3-N06 | S08-E1 option (b): lines CANNOT DECIDE | 6 | count | count of lines |
| S08-E3-N07 | S08-E2 option (a): lines PASS | 11 | count | count of lines |
| S08-E3-N08 | S08-E2 option (a): lines FAIL | 0 | count | count of lines |
| S08-E3-N09 | S08-E2 option (a): lines CANNOT DECIDE | 1 | count | count of lines |
| S08-E3-N10 | S08-E2 option (b): lines PASS | 10 | count | count of lines |
| S08-E3-N11 | S08-E2 option (b): lines FAIL | 0 | count | count of lines |
| S08-E3-N12 | S08-E2 option (b): lines CANNOT DECIDE | 2 | count | count of lines |
| S08-E3-N13 | S08-E1 line 10 distance from true position | 0.1414 | mm | sqrt(dx^2 + dy^2) |
| S08-E4-N01 | S08-E4 slot R1: actual position from the wall readings | 0.0367 | mm | 2 x largest centre-plane offset over the thickness |
| S08-E4-N02 | S08-E4 slot R1: band lower end (wall readings off by U) | 0.02 | mm | worst case, lowest |
| S08-E4-N03 | S08-E4 slot R1: band upper end (wall readings off by U) | 0.0533 | mm | worst case, highest |
| S09-E1-N01 | basic x of first mount hole | 10.000 | mm | (plate length - pattern spacing) / 2 |
| S09-E1-N02 | basic y of first mount hole | 10.000 | mm | (plate width - pattern spacing) / 2 |
| S09-E1-N03 | basic x of far mount holes | 110.000 | mm | first hole x + pattern spacing along length |
| S09-E1-N04 | basic y of far mount holes | 70.000 | mm | first hole y + pattern spacing along width |
| S09-E1-N05 | dowel hole spacing | 60.000 | mm | dowel x2 - dowel x1 |
| S09-E1-N06 | smallest wall, mount hole to datum edge | 5.275 | mm | basic edge distance - largest hole diameter / 2 - position tolerance / 2 |
| S09-E1-N07 | largest radial offset of a mount hole axis | 0.125 | mm | position tolerance / 2 |
| S09-E1-N08 | datum features marked | 3 | count | count of rows with a datum feature letter |
| S09-E1-N09 | features of size with limits | 2 | count | count of rows with size limits |
| S09-E1-N10 | holes covered by size limits | 6 | count | sum of the hole counts |
| S09-E1-N11 | feature control frames in the solution set | 5 | count | count of rows |
| S09-E2-N01 | S09 checks: findings on the model answer | 0 | count | count |
| S09-E2-N02 | S09 checks: findings on the first draft | 10 | count | count |

## Verdicts

Margin is the distance of the unrounded result from its limit, in mm.

| Example | Check | Verdict | Margin | Borderline |
|---|---|---|---|---|
| S01-E2 | hole 1 set-up 1 | PASS | 0.1500 | no |
| S01-E2 | hole 1 set-up 2 | PASS | 0.1400 | no |
| S01-E2 | hole 2 set-up 1 | PASS | 0.1150 | no |
| S01-E2 | hole 2 set-up 2 | PASS | 0.1250 | no |
| S01-E2 | hole 3 set-up 1 | PASS | 0.0450 | no |
| S01-E2 | hole 3 set-up 2 | FAIL | 0.0250 | no |
| S01-E2 | hole 4 set-up 1 | PASS | 0.0780 | no |
| S01-E2 | hole 4 set-up 2 | PASS | 0.1480 | no |
| S02-E1 | P1 smallest | PASS | 0.0020 | yes |
| S02-E1 | P1 largest | PASS | 0.0030 | no |
| S02-E1 | P2 smallest | FAIL | 0.0030 | no |
| S02-E1 | P2 largest | PASS | 0.0030 | no |
| S02-E1 | P3 smallest | PASS | 0.0030 | no |
| S02-E1 | P3 largest | PASS | 0.0020 | yes |
| S02-E2 | Q1 smallest | PASS | 0.0020 | yes |
| S02-E2 | Q1 largest | PASS | 0.0070 | no |
| S02-E2 | Q1 envelope | PASS | 0.0030 | no |
| S02-E2 | Q2 smallest | PASS | 0.0030 | no |
| S02-E2 | Q2 largest | PASS | 0.0060 | no |
| S02-E2 | Q2 envelope | PASS | 0.0030 | no |
| S02-E2 | Q3 smallest | PASS | 0.0070 | no |
| S02-E2 | Q3 largest | PASS | 0.0030 | no |
| S02-E2 | Q3 envelope | FAIL | 0.0030 | no |
| S02-E2 | Q4 smallest | PASS | 0.0040 | no |
| S02-E2 | Q4 largest | PASS | 0.0040 | no |
| S02-E2 | Q4 envelope | PASS | 0.0020 | yes |
| S02-E3 | R1 largest | FAIL | 0.0030 | no |
| S02-E3 | R1 envelope | PASS | 0.0110 | no |
| S02-E3 | R2 largest | PASS | 0.0080 | no |
| S02-E3 | R2 envelope | PASS | 0.0040 | no |
| S02-E3 | R3 largest | PASS | 0.0090 | no |
| S02-E3 | R3 envelope | PASS | 0.0020 | yes |
| S02-E3 | R4 largest | PASS | 0.0140 | no |
| S02-E3 | R4 envelope | FAIL | 0.0030 | no |
| S02-E4 | Q5 smallest | PASS | 0.0030 | no |
| S02-E4 | Q5 largest | PASS | 0.0040 | no |
| S02-E4 | Q5 envelope | CANNOT DECIDE | n/a | n/a |
| S02-E4 | Q6 smallest | PASS | 0.0030 | no |
| S02-E4 | Q6 largest | PASS | 0.0050 | no |
| S02-E4 | Q6 envelope | PASS | 0.0030 | no |
| S02-E4 | R5 largest | PASS | 0.0070 | no |
| S02-E4 | R5 smallest | PASS | 0.0070 | no |
| S02-E4 | R5 envelope | PASS | 0.0040 | no |
| S02-E4 | F1 smallest | PASS | 0.0090 | no |
| S02-E4 | F1 largest | PASS | 0.0020 | yes |
| S02-E4 | F1 envelope | CANNOT DECIDE | n/a | n/a |
| S02-E5 | P4 smallest | PASS | 0.0070 | no |
| S02-E5 | P4 largest | PASS | 0.0040 | no |
| S05-E1 | F1 flatness | PASS | 0.0030 | yes |
| S05-E1 | F2 flatness | FAIL | 0.0085 | no |
| S05-E2 | line 0 deg | PASS | 0.0020 | yes |
| S05-E2 | line 90 deg | FAIL | 0.0030 | no |
| S05-E3 | M1 median line | PASS | 0.0022 | no |
| S05-E3 | M2 median line | FAIL | 0.0025 | no |
| S05-E4 | K1 circularity | PASS | 0.0030 | no |
| S05-E4 | K2 circularity | FAIL | 0.0025 | no |
| S05-E5 | bore cylindricity | FAIL | 0.0055 | no |
| S05-E6 | F3 flatness | PASS | 0.0120 | no |
| S05-E7 | line 180 deg surface straightness | PASS | 0.0030 | no |
| S05-E8 | K3 circularity | CANNOT DECIDE | n/a | n/a |
| S05-E9 | M1 median-line straightness | PASS | 0.0022 | no |
| S05-E9 | M2 median-line straightness | FAIL | 0.0025 | no |
| S05-E10 | M3 median-line straightness | PASS | 0.0050 | no |
| S05-E11 | H1 flatness | PASS | 0.0160 | no |
| S05-E12 | H2 circularity | FAIL | 0.0030 | no |
| S05-E13 | H3 surface straightness | CANNOT DECIDE | n/a | n/a |
| S05-E14 | H4 cylindricity | PASS | 0.0040 | no |
| S06-E2 | V1 bore perpendicularity | PASS | 0.0030 | no |
| S06-E2 | V2 bore perpendicularity | FAIL | 0.0027 | no |
| S06-E2 | V3 bore perpendicularity | PASS | 0.0086 | no |
| S06-E3 | H1 parallelism | PASS | 0.0490 | no |
| S06-E3 | H2 parallelism | FAIL | 0.0040 | yes |
| S06-E4 | B1 perpendicularity | PASS | 0.0380 | no |
| S06-E4 | B2 perpendicularity | PASS | 0.0030 | yes |
| S06-E5 | G1 angularity | PASS | 0.0550 | no |
| S06-E5 | G2 angularity | FAIL | 0.0300 | no |
| S06-E6 | S1 slot centre-plane perpendicularity | PASS | 0.0308 | no |
| S06-E6 | S2 slot centre-plane perpendicularity | FAIL | 0.0308 | no |
| S06-E7 | V2 bore perpendicularity (three centres) | CANNOT DECIDE | n/a | n/a |
| S06-E8 | H1 parallelism (LP) | PASS | 0.0490 | no |
| S06-E8 | H2 parallelism (LP) | FAIL | 0.0040 | yes |
| S06-E8 | B1 perpendicularity (LP) | PASS | 0.0530 | no |
| S06-E8 | B2 perpendicularity (LP) | PASS | 0.0400 | no |
| S06-E8 | G1 angularity (LP) | PASS | 0.0570 | no |
| S06-E8 | G2 angularity (LP) | FAIL | 0.0215 | no |
| S07-E1 | hole 1 position | FAIL | 0.0163 | no |
| S07-E1 | hole 2 position | PASS | 0.0034 | yes |
| S07-E1 | hole 3 position | PASS | 0.1000 | no |
| S07-E1 | hole 4 position | PASS | 0.1553 | no |
| S07-E2 | hole 1 position | PASS | 0.0092 | yes |
| S07-E2 | hole 2 position | PASS | 0.1334 | no |
| S07-E2 | hole 3 position | PASS | 0.0159 | no |
| S07-E2 | hole 4 position | FAIL | 0.0046 | yes |
| S07-E3 | hole 1 dx | PASS | 0.0020 | yes |
| S07-E3 | hole 1 dy | PASS | 0.0020 | yes |
| S07-E3 | hole 1 position | PASS | 0.0057 | yes |
| S07-E3 | hole 2 dx | FAIL | 0.0300 | no |
| S07-E3 | hole 2 dy | PASS | 0.0200 | no |
| S07-E3 | hole 2 position | FAIL | 0.0224 | no |
| S07-E3 | hole 3 dx | PASS | 0.0700 | no |
| S07-E3 | hole 3 dy | PASS | 0.0500 | no |
| S07-E3 | hole 3 position | PASS | 0.1662 | no |
| S07-E3 | hole 4 dx | FAIL | 0.0200 | no |
| S07-E3 | hole 4 dy | PASS | 0.0800 | no |
| S07-E3 | hole 4 position | PASS | 0.0395 | no |
| S07-E3 | hole 5 dx | PASS | 0.0100 | no |
| S07-E3 | hole 5 dy | PASS | 0.0100 | no |
| S07-E3 | hole 5 position | PASS | 0.0283 | no |
| S07-E3 | hole 6 dx | PASS | 0.0400 | no |
| S07-E3 | hole 6 dy | FAIL | 0.0350 | no |
| S07-E3 | hole 6 position | FAIL | 0.0126 | yes |
| S07-E5 | S1 slot centre-plane position | PASS | 0.0433 | no |
| S07-E5 | S2 slot centre-plane position | FAIL | 0.0250 | no |
| S07-E6 | hole 2 position (two depths) | PASS | 0.1263 | no |
| S07-E8 | S07.1 practice position | FAIL | 0.0500 | no |
| S08-E1 | line 1 flatness | PASS | 0.0140 | no |
| S08-E1 | line 2 perpendicularity | FAIL | 0.0040 | yes |
| S08-E1 | line 3 lower | PASS | 0.0040 | yes |
| S08-E1 | line 3 upper | PASS | 0.1960 | no |
| S08-E1 | line 4 lower | PASS | 0.1190 | no |
| S08-E1 | line 4 upper | PASS | 0.0810 | no |
| S08-E1 | line 5 lower | PASS | 0.2030 | no |
| S08-E1 | line 5 upper | FAIL | 0.0030 | yes |
| S08-E1 | line 6 lower | PASS | 0.0570 | no |
| S08-E1 | line 6 upper | PASS | 0.1430 | no |
| S08-E1 | line 7 position | PASS | 0.0067 | yes |
| S08-E1 | line 8 position | PASS | 0.0780 | no |
| S08-E1 | line 9 position | PASS | 0.1058 | no |
| S08-E1 | line 10 position | FAIL | 0.0328 | no |
| S08-E1 | line 11 lower | PASS | 0.0040 | no |
| S08-E1 | line 11 upper | PASS | 0.0110 | no |
| S08-E1 | line 12 lower | PASS | 0.0170 | no |
| S08-E1 | line 12 upper | FAIL | 0.0020 | yes |

## S02 check register (v0.3)

Every S02 size and envelope check, recomputed by code from the CSV files. Pins and the flange pilot: smallest against the size at LMC, largest and envelope against the size at MMC. Bores: largest against the size at LMC, smallest and envelope against the size at MMC (bore smallest checks are new in this table). Envelope margin is measured with the bound that proves the verdict; a grey-zone check has no margin (n/a). Borderline: margin at most 0.002 mm or 6 percent of the size band, whichever is larger.

| Case | Spoken | Check | Limit | Value | Margin | Verdict | Borderline | Envelope bounds |
|---|---|---|---|---|---|---|---|---|
| P1 | pin one | smallest | 11.983 | 11.985 | 0.002 | PASS | yes | - |
| P1 | pin one | largest | 11.994 | 11.991 | 0.003 | PASS | no | - |
| P2 | pin two | smallest | 11.983 | 11.980 | 0.003 | FAIL | no | - |
| P2 | pin two | largest | 11.994 | 11.991 | 0.003 | PASS | no | - |
| P3 | pin three | smallest | 11.983 | 11.986 | 0.003 | PASS | no | - |
| P3 | pin three | largest | 11.994 | 11.992 | 0.002 | PASS | yes | - |
| Q1 | pin four | smallest | 11.983 | 11.985 | 0.002 | PASS | yes | - |
| Q1 | pin four | largest | 11.994 | 11.987 | 0.007 | PASS | no | - |
| Q1 | pin four | envelope | 11.994 | upper 11.991 | 0.003 | PASS | no | 11.989 to 11.991 |
| Q2 | pin five | smallest | 11.983 | 11.986 | 0.003 | PASS | no | - |
| Q2 | pin five | largest | 11.994 | 11.988 | 0.006 | PASS | no | - |
| Q2 | pin five | envelope | 11.994 | upper 11.991 | 0.003 | PASS | no | 11.989 to 11.991 |
| Q3 | pin six | smallest | 11.983 | 11.990 | 0.007 | PASS | no | - |
| Q3 | pin six | largest | 11.994 | 11.991 | 0.003 | PASS | no | - |
| Q3 | pin six | envelope | 11.994 | lower 11.997 | 0.003 | FAIL | no | 11.997 to 11.998 |
| Q4 | pin seven | smallest | 11.983 | 11.987 | 0.004 | PASS | no | - |
| Q4 | pin seven | largest | 11.994 | 11.990 | 0.004 | PASS | no | - |
| Q4 | pin seven | envelope | 11.994 | upper 11.992 | 0.002 | PASS | yes | 11.990 to 11.992 |
| R1 | bore one | largest | 12.018 | 12.021 | 0.003 | FAIL | no | - |
| R1 | bore one | smallest | 12.000 | 12.012 | 0.012 | PASS | no | - |
| R1 | bore one | envelope | 12.000 | lower 12.011 | 0.011 | PASS | no | 12.011 to 12.012 |
| R2 | bore two | largest | 12.018 | 12.010 | 0.008 | PASS | no | - |
| R2 | bore two | smallest | 12.000 | 12.006 | 0.006 | PASS | no | - |
| R2 | bore two | envelope | 12.000 | lower 12.004 | 0.004 | PASS | no | 12.004 to 12.006 |
| R3 | bore three | largest | 12.018 | 12.009 | 0.009 | PASS | no | - |
| R3 | bore three | smallest | 12.000 | 12.004 | 0.004 | PASS | no | - |
| R3 | bore three | envelope | 12.000 | lower 12.002 | 0.002 | PASS | yes | 12.002 to 12.004 |
| R4 | bore four | largest | 12.018 | 12.004 | 0.014 | PASS | no | - |
| R4 | bore four | smallest | 12.000 | 12.003 | 0.003 | PASS | no | - |
| R4 | bore four | envelope | 12.000 | upper 11.997 | 0.003 | FAIL | no | 11.996 to 11.997 |
| Q5 | pin eight | smallest | 11.983 | 11.986 | 0.003 | PASS | no | - |
| Q5 | pin eight | largest | 11.994 | 11.990 | 0.004 | PASS | no | - |
| Q5 | pin eight | envelope | 11.994 | 11.992 to 11.996 | n/a | CANNOT DECIDE | n/a | 11.992 to 11.996 |
| Q6 | a new pin | smallest | 11.983 | 11.986 | 0.003 | PASS | no | - |
| Q6 | a new pin | largest | 11.994 | 11.989 | 0.005 | PASS | no | - |
| Q6 | a new pin | envelope | 11.994 | upper 11.991 | 0.003 | PASS | no | 11.989 to 11.991 |
| R5 | a new bore | largest | 12.018 | 12.011 | 0.007 | PASS | no | - |
| R5 | a new bore | smallest | 12.000 | 12.007 | 0.007 | PASS | no | - |
| R5 | a new bore | envelope | 12.000 | lower 12.004 | 0.004 | PASS | no | 12.004 to 12.007 |
| F1 | a flange pilot | smallest | 39.975 | 39.984 | 0.009 | PASS | no | - |
| F1 | a flange pilot | largest | 39.991 | 39.989 | 0.002 | PASS | yes | - |
| F1 | a flange pilot | envelope | 39.991 | 39.989 to 39.993 | n/a | CANNOT DECIDE | n/a | 39.989 to 39.993 |
| P4 | a pin reading | smallest | 11.983 | 11.990 | 0.007 | PASS | no | - |
| P4 | a pin reading | largest | 11.994 | 11.990 | 0.004 | PASS | no | - |

## S02 borderline checks (v0.3)

v0.2 case data: 5 borderline checks.

- P1 (pin one) smallest: value 11.985, limit 11.983, margin 0.002, PASS
- P3 (pin three) largest: value 11.992, limit 11.994, margin 0.002, PASS
- Q1 (pin four) smallest: value 11.985, limit 11.983, margin 0.002, PASS
- Q4 (pin seven) envelope: value upper 11.992, limit 11.994, margin 0.002, PASS
- R3 (bore three) envelope: value lower 12.002, limit 12.000, margin 0.002, PASS

New v0.3 cases: 1 borderline checks.

- F1 (a flange pilot) largest: value 39.989, limit 39.991, margin 0.002, PASS

Grey zone (cannot decide, margin n/a): 2 checks.

- Q5 (pin eight) envelope: 11.992 to 11.996 against 11.994
- F1 (a flange pilot) envelope: 39.989 to 39.993 against 39.991

## S02 display values (v0.3.1)

Display rule (v0.3.1): mm; pin, bore and pilot sizes, readings, limits and envelope bounds always show 3 decimals, matching their limit pair (11.980; 11.983 / 11.994; 12.000 / 12.018; 39.975 / 39.991); bends, safe bends, size room, clearances and margins at most 3 decimals with no trailing zeros (2 decimals would change their values); other mm values at most 2 decimals with no trailing zeros; plus/minus tolerances symmetric. Scripts copy the display column, never the value column.

| Id | Value | Display |
|---|---|---|
| S02-E1-N01 | 11.985 | 11.985 |
| S02-E1-N02 | 11.991 | 11.991 |
| S02-E1-N03 | 11.980 | 11.980 |
| S02-E1-N04 | 11.991 | 11.991 |
| S02-E1-N05 | 11.986 | 11.986 |
| S02-E1-N06 | 11.992 | 11.992 |
| S02-E2-N01 | 0.007 | 0.007 |
| S02-E2-N02 | 11.991 | 11.991 |
| S02-E2-N03 | 11.989 | 11.989 |
| S02-E2-N04 | 0.006 | 0.006 |
| S02-E2-N05 | 11.991 | 11.991 |
| S02-E2-N06 | 11.989 | 11.989 |
| S02-E2-N07 | 0.003 | 0.003 |
| S02-E2-N08 | 11.998 | 11.998 |
| S02-E2-N09 | 11.997 | 11.997 |
| S02-E2-N10 | 0.004 | 0.004 |
| S02-E2-N11 | 11.992 | 11.992 |
| S02-E2-N12 | 11.990 | 11.990 |
| S02-E3-N01 | 12.011 | 12.011 |
| S02-E3-N02 | 12.012 | 12.012 |
| S02-E3-N03 | 12.004 | 12.004 |
| S02-E3-N04 | 12.006 | 12.006 |
| S02-E3-N05 | 12.002 | 12.002 |
| S02-E3-N06 | 12.004 | 12.004 |
| S02-E3-N07 | 11.996 | 11.996 |
| S02-E3-N08 | 11.997 | 11.997 |
| S02-E3-N09 | 0.006 | 0.006 |
| S02-E3-N10 | 0.035 | 0.035 |
| S02-E4-N01 | 0.004 | 0.004 |
| S02-E4-N02 | 11.992 | 11.992 |
| S02-E4-N03 | 11.996 | 11.996 |
| S02-E4-N04 | 0.005 | 0.005 |
| S02-E4-N05 | 11.989 | 11.989 |
| S02-E4-N06 | 11.991 | 11.991 |
| S02-E4-N07 | 0.007 | 0.007 |
| S02-E4-N08 | 12.004 | 12.004 |
| S02-E4-N09 | 12.007 | 12.007 |
| S02-E4-N10 | 0.002 | 0.002 |
| S02-E4-N11 | 39.989 | 39.989 |
| S02-E4-N12 | 39.993 | 39.993 |
| S02-E5-N01 | 11.990 | 11.990 |
| S02-E5-N02 | 0.011 | 0.011 |
| S02-E5-N03 | 0 | 0 |
| S02-E5-N04 | 10 | 10 |
| S02-E5-N05 | 110 | 110 |
| S02-E5-N06 | 99.6 | 99.6 |
| S02-E5-N07 | 100.4 | 100.4 |
| S02-E5-N08 | 12 | 12 |
| S02-E5-N09 | 10 | 10 |
| S02-E5-N10 | 3 | 3 |
| S02-E5-N11 | 1 | 1 |
| S02-E5-N12 | 1 | 1 |
| S02-E5-N13 | 3 | 3 |
| S02-E5-N14 | 1 | 1 |
| S02-E5-N15 | 0 | 0 |
| S02-E5-N16 | 5 | 5 |

## Text facts (v0.4)

Text rows are not computed numbers; counts in them are computed from the data file. Use only with the status label.

| Id | Fact | Status | Source |
|---|---|---|---|
| S03-T1 | There are 12 geometric characteristics in 5 groups: form (4), profile (2), orientation (3), location (1), runout (2). Course 1 teaches 8 of them (form, orientation, location); course 2 teaches 4 (profile, runout). | VERIFIED (secondary-source checked; 2018 edition not read) | s03_t1_characteristics.csv (seat 20 source check S3-1a, S3-1b) |

## S03 frame display (v0.4)

Frames 1 to 10 from s03_e1_ten_frames.csv, frames 11 and 12 from s03_e3_reading_frames.csv. Tolerances exactly as on the frames. Frames 11 and 12 are reading only; the modifier sits only in the tolerance box.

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

Text notation, plain (copy from here; the table above escapes the bar):

- Frame 1: `[Flatness | 0.05]`
- Frame 2: `[Perpendicularity | 0.1 | A]`
- Frame 3: `[Position | Ø0.25 | A | B | C]`
- Frame 4: `[Straightness | Ø0.005]`
- Frame 5: `[Circularity | 0.008]`
- Frame 6: `[Cylindricity | 0.01]`
- Frame 7: `[Parallelism | 0.08 | A]`
- Frame 8: `[Angularity | 0.1 | A]`
- Frame 9: `[Circular runout | 0.03 | A]`
- Frame 10: `[Total runout | 0.05 | A]`
- Frame 11: `[Position | Ø0.2 Ⓜ | A | B | C]`
- Frame 12: `[Position | Ø0.1 Ⓛ | A | B | C]`

## S05 form values by code (v0.6)

Every S05 data set, v0.2 and v0.6. Minimum zone by linear programming over the free zone parameters (tilt and offset of a plane or line, centre of a circle, axis of a cylinder, position and direction of the median-line tube); least squares by fit. Hand values are the course formulas. Margin is the minimum-zone distance from the tolerance; borderline (20 %) when it is at most 20 percent of the tolerance (seat 18). Invariance: minimum zone, least squares and the tilt-free hand values are unchanged when a random tilt and displacement are added (5 trials each). The S05-E3 pins are evaluated with the two end centres at 0, as the S05-E3 text defines; on the three inner stations alone M2 would give 0.0022, which is not valid because it drops the end-centre reference.

| Data set | Control | Tol. | Instrument | Upper | Lower | Hand verdict | Min. zone | Least squares | Methods differ | Min. zone verdict | Margin | Borderline (20 %) | Raw largest offset | Tilt/displacement invariant |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | flatness | 0.05 | dial indicator, resolution 0.001 | 0.047 | 0.0455 | PASS (upper) | 0.0455 | 0.047 | yes | PASS | 0.0045 | yes | - | yes |
| F2 | flatness | 0.05 | dial indicator, resolution 0.001 | 0.067 | 0.0585 | FAIL (lower) | 0.0585 | 0.0603 | yes | FAIL | 0.0085 | yes | - | yes |
| F3 | flatness | 0.05 | dial indicator, resolution 0.001 | 0.038 | 0.023 | PASS (upper) | 0.023 | 0.028 | yes | PASS | 0.027 | no | - | yes |
| H1 | flatness | 0.05 | dial indicator, resolution 0.001 | 0.034 | 0.028 | PASS (upper) | 0.0283 | 0.0353 | yes | PASS | 0.0217 | no | - | yes |
| line 0 deg | surface straightness | 0.006 | dial indicator, resolution 0.001 | 0.004 | 0.0035 | PASS (upper) | 0.0035 | 0.0037 | yes | PASS | 0.0025 | no | - | yes |
| line 90 deg | surface straightness | 0.006 | dial indicator, resolution 0.001 | 0.009 | 0.009 | FAIL (lower) | 0.009 | 0.009 | no | FAIL | 0.003 | no | - | yes |
| line 180 deg | surface straightness | 0.006 | dial indicator, resolution 0.001 | 0.003 | 0.0027 | PASS (upper) | 0.0027 | 0.0029 | yes | PASS | 0.0033 | no | - | yes |
| H3 | surface straightness | 0.006 | dial indicator, resolution 0.001 | 0.007 | 0.005 | cannot decide by hand | 0.005 | 0.0058 | yes | PASS | 0.001 | yes | - | yes |
| M1 (S05-E3, end centres 0 by definition) | median-line straightness | 0.005 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.0028 | 0.0014 | PASS (upper) | 0.0015 | 0.0018 | yes | PASS | 0.0035 | no | 0.0014 (contrast only) | yes |
| M2 (S05-E3, end centres 0 by definition) | median-line straightness | 0.005 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.015 | 0.0075 | FAIL (lower) | 0.0077 | 0.01 | yes | FAIL | 0.0027 | no | 0.0075 (contrast only) | yes |
| M1 (raw centres) | median-line straightness | 0.005 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.0028 | 0.0014 | PASS (upper) | 0.0015 | 0.0018 | yes | PASS | 0.0035 | no | 0.0043 (contrast only) | yes |
| M2 (raw centres) | median-line straightness | 0.005 | measuring machine (centre of each cross-section), resolution 0.0001 | 0.015 | 0.0075 | FAIL (lower) | 0.0077 | 0.01 | yes | FAIL | 0.0027 | no | 0.0112 (contrast only) | yes |
| M3 (raw centres) | median-line straightness | 0.005 | measuring machine (centre of each cross-section), resolution 0.0001 | 0 | 0 | PASS (upper) | 0 | 0 | no | PASS | 0.005 | no | 0.0065 (contrast only) | yes |
| K1 | circularity | 0.008 | dial indicator on a rotary table, resolution 0.001 | 0.005 | 0.002 | PASS (upper) | 0.0035 | 0.004 | yes | PASS | 0.0045 | no | - | yes |
| K2 | circularity | 0.008 | dial indicator on a rotary table, resolution 0.001 | 0.011 | 0.0105 | FAIL (lower) | 0.0105 | 0.0108 | yes | FAIL | 0.0025 | no | - | yes |
| K3 | circularity | 0.008 | dial indicator on a rotary table, resolution 0.001 | 0.011 | 0.007 | cannot decide by hand | 0.0073 | 0.0097 | yes | PASS | 0.0007 | yes | - | yes |
| H2 | circularity | 0.008 | dial indicator on a rotary table, resolution 0.001 | 0.013 | 0.011 | FAIL (lower) | 0.0125 | 0.014 | yes | FAIL | 0.0045 | no | - | yes |
| bore | cylindricity | 0.01 | dial indicator, resolution 0.001 | 0.017 | 0.0155 | FAIL (lower) | 0.0155 | 0.0163 | yes | FAIL | 0.0055 | no | - | yes |
| H4 | cylindricity | 0.01 | dial indicator, resolution 0.001 | 0.006 | 0.005 | PASS (upper) | 0.005 | 0.0063 | yes | PASS | 0.005 | no | - | yes |

## S06 rules and display (v0.7)

| Rule id | Rule | Value | Source |
|---|---|---|---|
| S06-R1 | borderline_rule | margin at most the larger of 0.002 mm and 6 % of the tolerance (the S05 rule) | request F6-4; applied by code in every S06 verdict |

N1 display rows (request F6-0): 3 decimals. A value that proves a PASS is rounded up and a value that proves a FAIL is rounded down, so the display can only make the verdict harder; the verdict on the display is checked equal to the verdict on the unrounded value.

| Id | What | Facts value | Unrounded | Display (3 decimals) | Rounding | Verdict | Verdict unchanged |
|---|---|---|---|---|---|---|---|
| S06-E2-N02 | V1 bore perpendicularity | 0.0170 | 0.017045 | 0.018 | rounded up | PASS | yes |
| S06-E2-N04 | V2 bore perpendicularity | 0.0227 | 0.022727 | 0.022 | rounded down | FAIL | yes |
| S06-E2-N06 | V3 bore perpendicularity | 0.0114 | 0.011364 | 0.012 | rounded up | PASS | yes |
| S06-E3-N01 | H1 parallelism (range) | 0.031 | 0.031 | 0.031 | exact | PASS | yes |
| S06-E3-N02 | H2 parallelism (range) | 0.084 | 0.084 | 0.084 | exact | FAIL | yes |
| S06-E4-N01 | B1 perpendicularity (range) | 0.062 | 0.062 | 0.062 | exact | PASS | yes |
| S06-E4-N02 | B2 perpendicularity (range) | 0.097 | 0.097 | 0.097 | exact | PASS | yes |
| S06-E5-N02 | G1 angularity (range) | 0.045 | 0.045 | 0.045 | exact | PASS | yes |
| S06-E5-N03 | G2 angularity (range) | 0.130 | 0.13 | 0.13 | exact | FAIL | yes |
| S06-E6-N05 | slot S1 centre-plane perpendicularity | 0.0192 | 0.019167 | 0.02 | rounded up | PASS | yes |
| S06-E6-N10 | slot S2 centre-plane perpendicularity | 0.0808 | 0.080833 | 0.08 | rounded down | FAIL | yes |
| S06-E7-N02 | V2: zone needed for the measured centres (lower value) | 0.02 | 0.02 | 0.02 | exact | FAIL not proven | yes |
| S06-E7-N03 | V2: zone needed if the axis is straight to the ends (upper value) | 0.0227 | 0.022727 | 0.023 | rounded up | PASS not proven | yes |
| S06-E8-N02 | H1 parallelism (LP) | 0.031 | 0.031 | 0.031 | exact | PASS | yes |
| S06-E8-N06 | H2 parallelism (LP) | 0.084 | 0.084 | 0.084 | exact | FAIL | yes |
| S06-E8-N10 | B1 perpendicularity (LP) | 0.047 | 0.047 | 0.047 | exact | PASS | yes |
| S06-E8-N14 | B2 perpendicularity (LP) | 0.06 | 0.06 | 0.06 | exact | PASS | yes |
| S06-E8-N18 | G1 angularity (LP) | 0.043 | 0.043 | 0.043 | exact | PASS | yes |
| S06-E8-N22 | G2 angularity (LP) | 0.1215 | 0.1215 | 0.121 | rounded down | FAIL | yes |

## S06 additions (v0.7.1)

F7-1 display row (S06.3 beat 7, flat but tilted). An upper display: rounded up, so it can only overstate. Verdict check against the parallelism tolerance of the same face (flatness is never larger than the orientation value).

| Id | What | Unrounded | Display (3 decimals) | Rounding | Spoken form | Compared with | Verdict unchanged |
|---|---|---|---|---|---|---|---|
| S06-E8-N08 | H2 flatness of the top-face points (LP, free tilt) | 0.01275 | 0.013 | rounded up | at most 0.013 | 0.08 (parallelism) | yes |

F7-2 name map (PMO ruling 2): the Facts ids stay; cards and speech use the names below.

| Facts id | Card and spoken name | Source |
|---|---|---|
| B1 | bracket P1 | PMO ruling 2 |
| B2 | bracket P2 | PMO ruling 2 |
| S1 | bracket R1 | content_s06.py (S06-E6 slot parts) |
| S2 | bracket R2 | content_s06.py (S06-E6 slot parts) |
| H1 | housing H1 | content_s06.py |
| H2 | housing H2 | content_s06.py |
| V1 | housing V1 | content_s06.py |
| V3 | housing V3 | content_s06.py |
| G1 | housing G1 | content_s06.py |
| G2 | housing G2 | content_s06.py |

## S07 display rows (v0.8)

Request F8-0, rule N1 (as S06): a value that proves a PASS is rounded up ("at most"), one that proves a FAIL is rounded down ("at least"); exact values are shown as they are. The corner circle is "about 0.283" (D-C1-02, nearest); the plus/minus that fits inside the 0.25 circle is rounded down so that the square really fits. Borderline is judged on the unrounded value (S06-R1). The verdict on every display equals the verdict on the unrounded value (selfcheck).

| Id | What | Unrounded | Display | Rounding | Spoken | Limit | Verdict | Verdict unchanged |
|---|---|---|---|---|---|---|---|---|
| S07-E1-N04 | flange hole 1 actual position (diameter) | 0.216333 | 0.216 | rounded down | at least 0.216 | 0.2 | FAIL | yes |
| S07-E1-N07 | flange hole 2 actual position (diameter) | 0.196581 | 0.197 | rounded up | at most 0.197 | 0.2 | PASS | yes |
| S07-E1-N10 | flange hole 3 actual position (diameter) | 0.1 | 0.1 | exact | 0.1 | 0.2 | PASS | yes |
| S07-E1-N13 | flange hole 4 actual position (diameter) | 0.044721 | 0.045 | rounded up | at most 0.045 | 0.2 | PASS | yes |
| S07-E2-N03 | bracket hole 1 actual position (diameter) | 0.240832 | 0.241 | rounded up | at most 0.241 | 0.25 | PASS | yes |
| S07-E2-N06 | bracket hole 2 actual position (diameter) | 0.116619 | 0.117 | rounded up | at most 0.117 | 0.25 | PASS | yes |
| S07-E2-N09 | bracket hole 3 actual position (diameter) | 0.234094 | 0.235 | rounded up | at most 0.235 | 0.25 | PASS | yes |
| S07-E2-N12 | bracket hole 4 actual position (diameter) | 0.254558 | 0.254 | rounded down | at least 0.254 | 0.25 | FAIL | yes |
| S07-E3-N01 | corner circle diameter | 0.282843 | 0.283 | nearest (D-C1-02: 'about') | about 0.283 | - | - | yes |
| S07-E3-N04 | plus/minus that fits inside the 0.25 circle | 0.088388 | 0.088 | rounded down | about plus or minus 0.088 | - | - | yes |
| S07-E3-N05 | test hole 1 actual position (diameter) | 0.277186 | 0.278 | rounded up | at most 0.278 | 0.282843 | PASS | yes |
| S07-E3-N06 | test hole 2 actual position (diameter) | 0.305287 | 0.305 | rounded down | at least 0.305 | 0.282843 | FAIL | yes |
| S07-E3-N07 | test hole 3 actual position (diameter) | 0.116619 | 0.117 | rounded up | at most 0.117 | 0.282843 | PASS | yes |
| S07-E3-N08 | test hole 4 actual position (diameter) | 0.243311 | 0.244 | rounded up | at most 0.244 | 0.282843 | PASS | yes |
| S07-E3-N09 | test hole 5 actual position (diameter) | 0.254558 | 0.255 | rounded up | at most 0.255 | 0.282843 | PASS | yes |
| S07-E3-N10 | test hole 6 actual position (diameter) | 0.295466 | 0.295 | rounded down | at least 0.295 | 0.282843 | FAIL | yes |
| S07-E5-N01 | slot S1: largest measured offset from 60 | 0.0145 | 0.014 | rounded down | at least 0.014 | 0.04 | FAIL not proven (lower value) | yes |
| S07-E5-N02 | slot S1: actual position, measured points (lower value) | 0.029 | 0.029 | exact | 0.029 | 0.08 | FAIL not proven (lower value) | yes |
| S07-E5-N03 | slot S1: actual position over the full thickness (upper value) | 0.036667 | 0.037 | rounded up | at most 0.037 | 0.08 | PASS proven | yes |
| S07-E5-N04 | slot S2: largest measured offset from 60 | 0.0525 | 0.052 | rounded down | at least 0.052 | 0.04 | FAIL proven | yes |
| S07-E5-N05 | slot S2: actual position, measured points (lower value) | 0.105 | 0.105 | exact | 0.105 | 0.08 | FAIL proven | yes |
| S07-E5-N06 | slot S2: actual position over the full thickness (upper value) | 0.137333 | 0.138 | rounded up | at most 0.138 | 0.08 | PASS not proven (upper value) | yes |
| S07-E6-N01 | hole 2 two depths: actual position, measured centres (lower value) | 0.12083 | 0.12 | rounded down | at least 0.12 | 0.25 | FAIL not proven (lower value) | yes |
| S07-E6-N02 | hole 2 two depths: actual position over the full thickness (upper value) | 0.123738 | 0.124 | rounded up | at most 0.124 | 0.25 | PASS proven | yes |
| S07-E7-N03 | bracket hole 1: distance from true position | 0.120416 | 0.121 | rounded up | at most 0.121 | 0.125 | PASS | yes |
| S07-E7-N04 | bracket hole 2: distance from true position | 0.05831 | 0.059 | rounded up | at most 0.059 | 0.125 | PASS | yes |
| S07-E7-N05 | bracket hole 3: distance from true position | 0.117047 | 0.118 | rounded up | at most 0.118 | 0.125 | PASS | yes |
| S07-E7-N06 | bracket hole 4: distance from true position | 0.127279 | 0.127 | rounded down | at least 0.127 | 0.125 | FAIL | yes |

## S07 additions (v0.8.1)

F9-1 display rows (S07.1 practice), rule N1 as above. F9-3: the S07 name map now also maps the S07-E5 slot parts S1 and S2 to bracket R1 and R2 (data/s07_name_map.csv).

| Id | What | Unrounded | Display | Rounding | Spoken | Limit | Verdict | Verdict unchanged |
|---|---|---|---|---|---|---|---|---|
| S07-E8-N01 | S07.1 practice: distance from true position | 0.15 | 0.15 | exact | 0.15 | 0.125 | FAIL | yes |
| S07-E8-N02 | S07.1 practice: actual position (diameter) | 0.3 | 0.3 | exact | 0.3 | 0.25 | FAIL | yes |

## S08 decision rule (v0.9)

| Id | Key | Value |
|---|---|---|
| S08-U1 | U | 0.005 |
| S08-U2 | U text | assumed measurement uncertainty for this example: ±0.005 |
| S08-U3 | rule | The band is the result ± U. A band entirely inside the limits passes. A band entirely outside fails. A band that overlaps a limit: cannot decide from this result: remeasure with a suitable method, or use an agreed decision rule. |
| S08-U4 | note | Uncertainty is not the drawing tolerance. |
| S08-U5 | position option a | ± U on the actual position (the diameter) |
| S08-U6 | position option b | ± U on each measured coordinate (dx and dy), carried to the actual position as the worst case |
| S08-U7 | ruling | seat 16 rules which position option is used (F10-2) |

Display rows (request F10-3): computed values shown to 3 decimals, "about" when rounded; with a band no bound direction is needed.

| Id | What | Unrounded | Display | Spoken |
|---|---|---|---|---|
| S08-E1-N07 | line 7 actual position (diameter) | 0.243311 | 0.243 | about 0.243 |
| S08-E1-N08 | line 8 actual position (diameter) | 0.172047 | 0.172 | about 0.172 |
| S08-E1-N09 | line 9 actual position (diameter) | 0.144222 | 0.144 | about 0.144 |
| S08-E1-N10 | line 10 actual position (diameter) | 0.282843 | 0.283 | about 0.283 |
| S08-E2-N01 | S08-E2 line 5 actual position (diameter) | 0.240832 | 0.241 | about 0.241 |
| S08-E2-N02 | S08-E2 line 6 actual position (diameter) | 0.116619 | 0.117 | about 0.117 |
| S08-E2-N03 | S08-E2 line 7 actual position (diameter) | 0.234094 | 0.234 | about 0.234 |
| S08-E2-N04 | S08-E2 line 8 actual position (diameter) | 0.254558 | 0.255 | about 0.255 |
| S08-E2-N05 | S08-E2 line 12 actual position (diameter) | 0.0368 | 0.037 | about 0.037 |
| S08-E3-N13 | S08-E1 line 10 distance from true position | 0.141421 | 0.141 | about 0.141 |

Bands (both reports; ends rounded outward):

| Report | Line | Kind | Band (a) | Verdict (a) | Band (b) | Verdict (b) | Verdict without U |
|---|---|---|---|---|---|---|---|
| S08-E1 | 1 | zone | 0.031 to 0.041 | PASS | 0.031 to 0.041 | PASS | PASS |
| S08-E1 | 2 | zone | 0.099 to 0.109 | CANNOT DECIDE | 0.099 to 0.109 | CANNOT DECIDE | FAIL |
| S08-E1 | 3 | size | 8.999 to 9.009 | CANNOT DECIDE | 8.999 to 9.009 | CANNOT DECIDE | PASS |
| S08-E1 | 4 | size | 9.114 to 9.124 | PASS | 9.114 to 9.124 | PASS | PASS |
| S08-E1 | 5 | size | 9.198 to 9.208 | CANNOT DECIDE | 9.198 to 9.208 | CANNOT DECIDE | FAIL |
| S08-E1 | 6 | size | 9.052 to 9.062 | PASS | 9.052 to 9.062 | PASS | PASS |
| S08-E1 | 7 | position | 0.238 to 0.249 | PASS | 0.231 to 0.255 | CANNOT DECIDE | PASS |
| S08-E1 | 8 | position | 0.167 to 0.178 | PASS | 0.158 to 0.187 | PASS | PASS |
| S08-E1 | 9 | position | 0.139 to 0.15 | PASS | 0.13 to 0.159 | PASS | PASS |
| S08-E1 | 10 | position | 0.277 to 0.288 | FAIL | 0.268 to 0.297 | FAIL | FAIL |
| S08-E1 | 11 | size | 7.999 to 8.009 | CANNOT DECIDE | 7.999 to 8.009 | CANNOT DECIDE | PASS |
| S08-E1 | 12 | size | 8.012 to 8.022 | CANNOT DECIDE | 8.012 to 8.022 | CANNOT DECIDE | FAIL |
| S08-E2 | 1 | size | 9.102 to 9.112 | PASS | 9.102 to 9.112 | PASS | PASS |
| S08-E2 | 2 | size | 9.033 to 9.043 | PASS | 9.033 to 9.043 | PASS | PASS |
| S08-E2 | 3 | size | 9.028 to 9.038 | PASS | 9.028 to 9.038 | PASS | PASS |
| S08-E2 | 4 | size | 9.111 to 9.121 | PASS | 9.111 to 9.121 | PASS | PASS |
| S08-E2 | 5 | position | 0.235 to 0.246 | PASS | 0.23 to 0.252 | CANNOT DECIDE | PASS |
| S08-E2 | 6 | position | 0.111 to 0.122 | PASS | 0.102 to 0.131 | PASS | PASS |
| S08-E2 | 7 | position | 0.229 to 0.24 | PASS | 0.221 to 0.247 | PASS | PASS |
| S08-E2 | 8 | position | 0.249 to 0.26 | CANNOT DECIDE | 0.24 to 0.269 | CANNOT DECIDE | FAIL |
| S08-E2 | 9 | zone | 0.057 to 0.067 | PASS | 0.057 to 0.067 | PASS | PASS |
| S08-E2 | 10 | size | 12.011 to 12.021 | PASS | 12.011 to 12.021 | PASS | PASS |
| S08-E2 | 11 | size | 12.004 to 12.014 | PASS | 12.004 to 12.014 | PASS | PASS |
| S08-E2 | 12 | position (centre plane) | 0.031 to 0.042 | PASS | 0.026 to 0.047 | PASS | PASS |

S05 to S07 verdicts under the rule (seat 20 note; U = 0.005 on the deciding value; position lines by option (a) on the actual position, or option (b) on each coordinate with the worst case carried to the actual position; designed grey cases stay cannot decide and are not listed). Verdicts that change:

| Example | Check | Verdict without U | Option (a) | Option (b) |
|---|---|---|---|---|
| S05-E1 | F1 flatness | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E2 | line 0 deg | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E2 | line 90 deg | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S05-E3 | M1 median line | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E3 | M2 median line | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S05-E4 | K1 circularity | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E4 | K2 circularity | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S05-E7 | line 180 deg surface straightness | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E9 | M1 median-line straightness | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S05-E9 | M2 median-line straightness | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S05-E12 | H2 circularity | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S05-E14 | H4 cylindricity | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S06-E2 | V1 bore perpendicularity | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S06-E2 | V2 bore perpendicularity | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S06-E3 | H2 parallelism | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S06-E4 | B2 perpendicularity | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S06-E8 | H2 parallelism (LP) | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S07-E1 | hole 2 position | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S07-E2 | hole 1 position | PASS | PASS | CANNOT DECIDE |
| S07-E2 | hole 4 position | FAIL | CANNOT DECIDE | CANNOT DECIDE |
| S07-E3 | hole 1 dx | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S07-E3 | hole 1 dy | PASS | CANNOT DECIDE | CANNOT DECIDE |
| S07-E3 | hole 1 position | PASS | PASS | CANNOT DECIDE |
| S07-E3 | hole 6 position | FAIL | FAIL | CANNOT DECIDE |

Count of S05 to S07 verdicts that change: option (a) 21, option (b) 24, of 64 decided verdicts.

## S08 additions (v0.9.1)

| Id | Key | Value |
|---|---|---|
| S08-U8 | scope | The U row and the decision rule apply to the S08 examples only (S08-E1 to S08-E4). In S05 to S07 the readings are taken as exact (PMO ruling). The S05 to S07 change table above is kept as information only. |
| S08-N1 | display-rule note | S07 shows a bound by rule N1 (bracket hole 4, S07-E2-N12: "at least 0.254", rounded down, readings taken as exact). S08 shows a value with a band (the same hole, S08-E2 line 8: "about 0.255", band 0.249 to 0.26 by option a). They are different things under different rules; scripts state them as different things and never as two values of one quantity. |

F11-1 display row:

| Id | What | Unrounded | Display | Rounding | Spoken | Limit | Verdict | Verdict unchanged |
|---|---|---|---|---|---|---|---|---|
| S08-E4-N03 | slot R1 band upper end, wall readings off by U | 0.053333 | 0.054 | rounded up | at most 0.054 | 0.08 | PASS | yes |

## S09 additions (v0.10)

| Id | Key | Value | Source |
|---|---|---|---|
| S09-T1 | general_tol | 0.2 | spec.csv (linear) |
| S09-T2 | angle_tol_deg | 0.5 | assumed: S01 sheet note 3, 'ANGLES ±0.5°' |
| S09-T3 | dowel callout | Ø8 +0.015/0 | S01 sheet; a fit, exempt from the symmetric rule (PMO) |
| S09-T4 | mount hole callout | Ø9.1 ±0.1 | S01 sheet; S07-E7 |
| S09-T5 | slot | the S04-E4 slot (S06-E6, S07-E5, S08-E2) was added for those examples; it is not in the capstone callout set or on the S01 solution sheet | F12-1 |
| S09-T6 | brief | part: bracket EXT-GDT-1001, aluminium 6061-T6 plate 120 x 80 x 10, fictional; sits on: bottom mounting face; against the fence: long edge; meets the stop: short edge; order of use: bottom mounting face, then long edge, then short edge; screws: 4 through the mount holes; dowel pins: 2, locating the part on top; material condition: every frame at RFS (course 1) | F12-4 |

Title block field set (request F12-3; "SIGNED OFF" replaces "APPROVED"). Note for the coordinator and seat 20: the signed S01 sheet still shows "APPROVED" in its title block and revision table; that sheet is not changed here.

| Page | Field | Value |
|---|---|---|
| start | TITLE | BRACKET (CAPSTONE START) |
| start | DWG NO | EXT-GDT-1001 |
| start | REV | – |
| start | MATERIAL | ALUMINIUM 6061-T6 PLATE |
| start | SCALE | 1:1 |
| start | SIZE | A4 |
| start | DRAWN | (blank) |
| start | CHECKED | (blank) |
| start | SIGNED OFF | (blank) |
| start | DATE | (blank) |
| start | PART LINE | ENGXTECH - FICTIONAL PART / FOR LEARNING ONLY |
| solution | TITLE | BRACKET (MODEL ANSWER) |
| solution | DWG NO | EXT-GDT-1001 |
| solution | REV | A |
| solution | MATERIAL | ALUMINIUM 6061-T6 PLATE |
| solution | SCALE | 1:1 |
| solution | SIZE | A4 |
| solution | DRAWN | COURSE TEAM |
| solution | CHECKED | REVIEW SEATS |
| solution | SIGNED OFF | COURSE OWNER |
| solution | DATE | 2026-09-12 |
| solution | PART LINE | ENGXTECH - FICTIONAL PART / FOR LEARNING ONLY |
| draft | TITLE | BRACKET (FIRST DRAFT) |
| draft | DWG NO | EXT-GDT-1001 |
| draft | REV | – |
| draft | MATERIAL | ALUMINIUM 6061-T6 PLATE |
| draft | SCALE | 1:1 |
| draft | SIZE | A4 |
| draft | DRAWN | (blank) |
| draft | CHECKED | (blank) |
| draft | SIGNED OFF | (blank) |
| draft | DATE | (blank) |
| draft | PART LINE | ENGXTECH - FICTIONAL PART / FOR LEARNING ONLY |

Revision block (v0.10.1, request F12-6; the start page has no revision rows):

| page | REV | DESCRIPTION | DATE | SIGNED OFF |
|---|---|---|---|---|
| solution | A | INITIAL ISSUE | 2026-09-12 | COURSE OWNER |

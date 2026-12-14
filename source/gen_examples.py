#!/usr/bin/env python3
"""Seeded generator of the synthetic example data for GD&T course 1 (v0.9).

v0.3 adds new CSV files only (S02 lesson cases); v0.4 adds new CSV files only
(S03 reading frames 11 and 12, the characteristics list); v0.5 adds new CSV files
only (S04 requests F1-F5, F7); every older file is written byte for byte as before.

Writes data/*.csv. All values are synthetic. Nominal sizes and fit limits
come from shared/family.json; every other tolerance is an assumption listed
in ASSUMED (and in NOTES.md). Edit this file, never the CSV files.
Run:  python3 gen_examples.py
"""
import csv
import io
import json
import math
import os

import numpy as np

import form_fit

HERE = os.path.dirname(os.path.abspath(__file__))
FAMILY = os.path.join(HERE, "..", "shared", "family.json")
DATA = os.path.join(HERE, "data")
INPUTS = os.path.join(HERE, "inputs")   # v0.8: files brought in verbatim from review (sha256 in CHANGES_v0.8.md)

# Fixed seed offset per example (seed = seed_base + offset).
OFFSET = {
    "s01_e2": 12, "s02_e1": 21, "s02_e2": 22, "s02_e3": 23,
    "s05_e1": 51, "s05_e2": 52, "s05_e3": 53, "s05_e4": 54, "s05_e5": 55,
    "s05_f3": 56, "s05_f4": 57, "s05_k3": 58, "s05_m": 59, "s05_h1": 151, "s05_h2": 152, "s05_h3": 153, "s05_h4": 154,
    "s06_slot": 161, "s06_v2c": 162,
    "s06_e1": 61, "s06_e2": 62, "s06_e3": 63, "s06_axis": 64,
    "s07_e1": 71, "s07_e2": 72, "s07_e3": 73, "s08_e1": 81,
    "s07_sim": 74, "s07_sample": 75, "s07_twodepth": 76, "s08_e2": 82,
}

# Values that are NOT in family.json (assumptions, see NOTES.md).
ASSUMED = [
    ("general_tol", 0.2, "mm", "title-block general tolerance, plus/minus, linear"),
    ("edge_squareness_demo", 0.08, "mm", "S01 demo: short edge out of square to long edge over the 80 width"),
    ("pin_straightness_surface", 0.006, "mm", "straightness of pin surface line elements"),
    ("pin_straightness_dml", 0.005, "mm", "straightness of pin derived median line, diameter zone"),
    ("pilot_circularity", 0.008, "mm", "circularity of flange pilot"),
    ("bore_cylindricity", 0.010, "mm", "cylindricity of housing bore"),
    ("housing_top_parallelism", 0.08, "mm", "parallelism of housing top face to datum A"),
    ("bracket_perp_C", 0.1, "mm", "perpendicularity of bracket short edge to A and B"),
    ("housing_angle_basic", 30.0, "deg", "basic angle of an assumed angled face on the housing, to datum A"),
    ("housing_angularity", 0.1, "mm", "angularity of the assumed angled face to datum A"),
    ("sine_length", 100.0, "mm", "sine plate roll centre distance"),
    ("flange_pos_rfs", 0.2, "mm", "flange bolt hole position at RFS (family gives 0.2 at MMC)"),
    ("flange_hole_start_angle", 0.0, "deg", "angle of flange hole 1 from the X axis (clocked by an assumed datum C)"),
    ("housing_flatness_A", 0.03, "mm", "flatness of the housing mounting face (datum feature A)"),
    ("housing_bore_perp", 0.02, "mm", "perpendicularity of the housing bore axis to A, diameter zone"),
    ("housing_side_perp", 0.1, "mm", "perpendicularity of the housing side face (datum feature C) to A"),
    ("bore_station_1", 3.0, "mm", "depth of the first bore-centre station from the mounting face"),
    ("bore_station_2", 47.0, "mm", "depth of the second bore-centre station from the mounting face"),
    ("coord_tol_demo", 0.1, "mm", "plus/minus coordinate tolerance used for the conversion demo"),
    ("dowel_pos", 0.1, "mm", "bracket dowel hole position at RFS"),
    ("dowel_x1", 30.0, "mm", "basic X of dowel hole 1 from datum C"),
    ("dowel_x2", 90.0, "mm", "basic X of dowel hole 2 from datum C"),
    ("dowel_y", 40.0, "mm", "basic Y of both dowel holes from datum B"),
]
# v0.4: kept apart from ASSUMED so that spec.csv of v0.3.1 stays byte-identical.
ASSUMED_V04 = {"housing_bore_pos_lmc": 0.1}
ASSUMED_V10 = {"angle_tol_deg": 0.5}         # S01 sheet note 3 "ANGLES ±0.5°" (F12-5); kept out of spec.csv   # S03 frame 12: housing bore position at LMC (reading only)


def load_family():
    with open(FAMILY, encoding="utf-8") as fh:
        return json.load(fh)


def spec_rows(fam):
    b, h, p, f, s = fam["bracket"], fam["housing"], fam["pin"], fam["flange"], fam["shaft"]
    mh = b["mount_holes"]
    rows = [
        ("bracket_length", b["plate"][0], "mm"), ("bracket_width", b["plate"][1], "mm"),
        ("bracket_thickness", b["plate"][2], "mm"),
        ("mount_n", mh["n"], "count"),
        ("mount_dia_min", mh["dia"] + mh["dia_tol"][0], "mm"),
        ("mount_dia_max", mh["dia"] + mh["dia_tol"][1], "mm"),
        ("pattern_x", mh["pattern"][0], "mm"), ("pattern_y", mh["pattern"][1], "mm"),
        ("mount_pos_rfs", mh["position_tol_rfs"], "mm"),
        ("dowel_n", b["dowel_holes"]["n"], "count"),
        ("dowel_dia_min", b["dowel_holes"]["limits"][0], "mm"),
        ("dowel_dia_max", b["dowel_holes"]["limits"][1], "mm"),
        ("flatness_A", b["flatness_A"], "mm"), ("bracket_perp_B", b["perp_edge_to_A"], "mm"),
        ("housing_length", h["block"][0], "mm"), ("housing_width", h["block"][1], "mm"),
        ("housing_height", h["block"][2], "mm"),
        ("housing_bore_min", h["bore"]["limits"][0], "mm"), ("housing_bore_max", h["bore"]["limits"][1], "mm"),
        ("housing_tapped_n", h["tapped_holes"]["n"], "count"), ("housing_pcd", h["tapped_holes"]["pcd"], "mm"),
        ("pin_min", p["limits"][0], "mm"), ("pin_max", p["limits"][1], "mm"), ("pin_length", p["length"], "mm"),
        ("pinbore_min", p["mating_bore"]["limits"][0], "mm"), ("pinbore_max", p["mating_bore"]["limits"][1], "mm"),
        ("pilot_min", f["pilot"]["limits"][0], "mm"), ("pilot_max", f["pilot"]["limits"][1], "mm"),
        ("flange_hole_n", f["bolt_holes"]["n"], "count"), ("flange_pcd", f["bolt_holes"]["pcd"], "mm"),
        ("flange_hole_min", f["bolt_holes"]["dia_limits"][0], "mm"),
        ("flange_hole_max", f["bolt_holes"]["dia_limits"][1], "mm"),
        ("flange_pos_mmc", f["bolt_holes"]["position_tol_mmc"], "mm"),
        ("shaft_circular_runout", s["circular_runout_tol"], "mm"),
        ("shaft_total_runout", s["total_runout_tol"], "mm"),
    ]
    out = [(k, repr(float(v)) if u != "count" else str(v), u, "family") for k, v, u in rows]
    out += [(k, repr(float(v)), u, "assumed: " + note) for k, v, u, note in ASSUMED]
    return out


def groups_rows(text, key):
    out = {}
    for r in csv.DictReader(io.StringIO(text)):
        out.setdefault(r[key], []).append(r)
    return out


def rows_of(text):
    """CSV rows of a data file, skipping '#' header comments (v0.7.1 on)."""
    return list(csv.DictReader(io.StringIO("".join(l for l in text.splitlines(True) if not l.startswith("#")))))


def to_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def mm(um, nd=3):
    """Integer micrometres to a mm string."""
    return f"{um / 1000:.{nd}f}"


def pair_str(a, b, nd):
    """A limit pair with matching decimals."""
    return f"{a:.{nd}f}", f"{b:.{nd}f}"


def smm(um):
    return f"{um / 1000:+.3f}"


def spread(rng, n, span, zero_first=True):
    """n integer readings (um) whose max - min is exactly span."""
    v = rng.integers(1, span, n)
    i, j = rng.choice(n, 2, replace=False)
    v[i], v[j] = 0, span
    return v - v[0] if zero_first else v - span // 2


def flips(rng, cases):
    """Shuffle the designed (dx, dy) cases and flip signs at random."""
    order = rng.permutation(len(cases))
    out = []
    for k in order:
        sx, sy = rng.choice([-1, 1], 2)
        out.append((int(sx) * cases[k][0], int(sy) * cases[k][1]))
    return out


def build():
    fam = load_family()
    base = fam["seed_base"]
    S = {k: float(v) if u != "count" else int(v) for k, v, u, _ in spec_rows(fam)}
    S.update(ASSUMED_V04)
    R = lambda key: np.random.default_rng(base + OFFSET[key])
    files = {}
    files["spec.csv"] = to_csv(["key", "value", "unit", "source"], spec_rows(fam))

    # ---- S01 E1: the bracket sheet as a table (no random values) -------------
    b = fam["bracket"]
    files["s01_e1_bracket_sheet.csv"] = to_csv(["item", "value", "unit"], [
        ("plate length", S["bracket_length"], "mm"), ("plate width", S["bracket_width"], "mm"),
        ("plate thickness", S["bracket_thickness"], "mm"), ("material", b["material"], ""),
        ("general tolerance (plus/minus)", S["general_tol"], "mm"),
        ("mount holes: count", S["mount_n"], ""), ("mount holes: smallest diameter", S["mount_dia_min"], "mm"),
        ("mount holes: largest diameter", S["mount_dia_max"], "mm"),
        ("mount hole pattern: spacing along length", S["pattern_x"], "mm"),
        ("mount hole pattern: spacing along width", S["pattern_y"], "mm"),
        ("dowel holes: count", S["dowel_n"], ""), ("dowel holes: smallest diameter", f"{S['dowel_dia_min']:.3f}", "mm"),
        ("dowel holes: largest diameter", f"{S['dowel_dia_max']:.3f}", "mm"),
        ("datum feature A", b["datum_A"], ""), ("datum feature B", b["datum_B"], ""),
        ("datum feature C", b["datum_C"], ""),
    ])

    # ---- S01 E2: one part, two set-ups ---------------------------------------
    rng = R("s01_e2")
    edge = (S["bracket_length"] - S["pattern_x"]) / 2
    edge_y = (S["bracket_width"] - S["pattern_y"]) / 2
    k = S["edge_squareness_demo"] / S["bracket_width"]
    dev = np.array([50, -80, 150, -120]) + rng.integers(-5, 6, 4)
    rows = []
    for i in range(4):
        bx = edge if i % 2 == 0 else edge + S["pattern_x"]
        by = edge_y if i < 2 else edge_y + S["pattern_y"]
        s1 = int(round(bx * 1000)) + int(dev[i])
        s2 = s1 + int(round(k * by * 1000))
        rows.append((i + 1, f"{bx:.1f}", f"{by:.1f}", mm(s1), mm(s2)))
    files["s01_e2_two_setups.csv"] = to_csv(
        ["hole", "nominal_x_mm", "hole_height_y_mm", "setup1_x_mm", "setup2_x_mm"], rows)

    # ---- S02 E1: pin local sizes ---------------------------------------------
    rng = R("s02_e1")
    places = ["5 mm from end, 0 deg", "20 mm from end, 0 deg", "20 mm from end, 90 deg", "35 mm from end, 0 deg"]
    p1 = rng.integers(11985, 11992, 4)
    p2 = rng.integers(11985, 11992, 4); p2[rng.integers(4)] = 11980
    p3 = rng.integers(11986, 11991, 4); p3[rng.integers(4)] = 11992
    rows = [(f"P{n + 1}", places[i], mm(int(v))) for n, p in enumerate([p1, p2, p3]) for i, v in enumerate(p)]
    files["s02_e1_pin_local_size.csv"] = to_csv(["pin", "place", "local_dia_mm"], rows)

    # ---- S02 E2: pin envelope (Rule #1) --------------------------------------
    rng = R("s02_e2")
    cases = [(11986, 11988, 3), (11987, 11990, 2), (11990, 11991, 7), (11985, 11987, 4)]
    rows = [(f"Q{n + 1}", mm(cases[k][0]), mm(cases[k][1]), mm(cases[k][2]))
            for n, k in enumerate(rng.permutation(4))]
    files["s02_e2_pin_envelope.csv"] = to_csv(["pin", "min_local_dia_mm", "max_local_dia_mm", "axis_bow_dia_mm"], rows)

    # ---- S02 E3: bore envelope (Rule #1) -------------------------------------
    rng = R("s02_e3")
    cases = [(12006, 12010, 2), (12004, 12009, 2), (12003, 12004, 7), (12012, 12021, 1)]
    rows = [(f"R{n + 1}", mm(cases[k][0]), mm(cases[k][1]), mm(cases[k][2]))
            for n, k in enumerate(rng.permutation(4))]
    files["s02_e3_bore_envelope.csv"] = to_csv(["bore", "min_local_dia_mm", "max_local_dia_mm", "axis_bow_dia_mm"], rows)

    # ---- v0.3: new S02 lesson cases (designed values, no random draw) --------
    # Values asked for by the S02 blueprint v3 (section 7.3); where the blueprint
    # gives only some values, the rest are chosen so each case does its job:
    #   Q5 grey zone: lower value <= pin MMC < upper value (cannot decide).
    #   Q6 safe-bend practice: largest 11.989; D_min and bend chosen to pass clearly.
    #   R5 bore quiz: all four values from the blueprint.
    #   F1 flange pilot (external, MMC = pilot_max): largest 39.989, bend 0.004 from
    #      the blueprint; D_min chosen so D_min + bend <= 39.991 (grey zone).
    # Integer micrometres: (case, kind, use, D_min, D_max, bend)
    new_cases = [
        ("Q5", "pin", "S02.4 worked C (grey zone)", 11986, 11990, 6),
        ("Q6", "pin", "S02.2A faded practice (safe bend)", 11986, 11989, 2),
        ("R5", "bore", "S02.2B quiz 3", 12007, 12011, 3),
        ("F1", "pilot", "S02.4 quiz 3 (transfer, grey zone)", 39984, 39989, 4),
    ]
    files["s02_e4_new_envelope_cases.csv"] = to_csv(
        ["case", "kind", "use", "min_local_dia_mm", "max_local_dia_mm", "bend_dia_mm"],
        [(c, k, u, mm(a), mm(b_), mm(w)) for c, k, u, a, b_, w in new_cases])
    # P4: one quiz reading (S02.1A quiz 1); hole spacing (S02.3 quiz 3) from the
    # S01 sheet: first mount hole at (length - spacing) / 2, second one spacing further.
    x1 = (S["bracket_length"] - S["pattern_x"]) / 2
    files["s02_e5_quiz_values.csv"] = to_csv(
        ["case", "use", "item", "value_mm", "tol_plus_minus_mm"],
        [("P4", "S02.1A quiz 1", "single local size reading", mm(11990), ""),
         ("H1", "S02.3 quiz 3", "mount hole 1 distance from short edge", f"{x1:g}", f"{S['general_tol']:g}"),
         ("H2", "S02.3 quiz 3", "mount hole 2 distance from short edge", f"{x1 + S['pattern_x']:g}", f"{S['general_tol']:g}")])
    # Spoken and on-screen labels (S02 blueprint v3, section 0.7). New-case labels
    # are proposals for the script seat to confirm.
    labels = [("P1", "pin one", "Pin 1", "v0.2"), ("P2", "pin two", "Pin 2", "v0.2"),
              ("P3", "pin three", "Pin 3", "v0.2"), ("Q1", "pin four", "Pin 4", "v0.2"),
              ("Q2", "pin five", "Pin 5", "v0.2"), ("Q3", "pin six", "Pin 6", "v0.2"),
              ("Q4", "pin seven", "Pin 7", "v0.2"), ("Q5", "pin eight", "Pin 8", "v0.3"),
              ("R1", "bore one", "Bore 1", "v0.2"), ("R2", "bore two", "Bore 2", "v0.2"),
              ("R3", "bore three", "Bore 3", "v0.2"), ("R4", "bore four", "Bore 4", "v0.2"),
              ("Q6", "a new pin", "New pin", "v0.3 (proposed)"),
              ("R5", "a new bore", "New bore", "v0.3 (proposed)"),
              ("F1", "a flange pilot", "Flange pilot", "v0.3 (proposed)"),
              ("P4", "a pin reading", "Pin reading", "v0.3 (proposed)")]
    files["s02_case_labels.csv"] = to_csv(["case", "spoken", "on_screen", "since"], labels)

    # ---- v0.4: S03 reading-only modifier frames 11 and 12 ---------------------
    # Course 2 reading frames: the modifier sits only in the tolerance box; no
    # modifier after a datum letter (placement rule HELD, unverified at source).
    # Frame 11: family value 0.2 at MMC; datums A, B, C as assumed in S07-E1.
    # Frame 12: an assumed LMC frame on the housing bore (three-planes scheme of S04).
    fl, hb = fam["flange"], fam["housing"]["bore"]
    h0, h1 = pair_str(S["flange_hole_min"], S["flange_hole_max"], 1)
    b0, b1 = pair_str(hb["limits"][0], hb["limits"][1], 3)
    files["s03_e3_reading_frames.csv"] = to_csv(
        ["frame", "part", "feature", "characteristic", "family", "diameter_symbol", "tolerance_mm", "modifier",
         "datum_refs", "controlled_element", "zone_shape", "zone_relation", "value_source"],
        [(11, "flange", f"{fl['bolt_holes']['n']} bolt holes, diameter {h0} to {h1}", "position", "location", "yes",
          f"{S['flange_pos_mmc']:g}", "MMC", "A, B, C", "the axis of each hole",
          f"a cylinder of diameter {S['flange_pos_mmc']:g} mm", "reading only: the modifier is named, its use is taught in course 2",
          "family value; datums assumed (A flange face, B pilot axis, C clocking flat, as S07-E1)"),
         (12, "housing", f"bore diameter 40 H7, {b0} to {b1}", "position", "location", "yes",
          f"{S['housing_bore_pos_lmc']:g}", "LMC", "A, B, C", "the axis of the bore",
          f"a cylinder of diameter {S['housing_bore_pos_lmc']:g} mm", "reading only: the modifier is named, its use is taught in course 2",
          "assumed (value and frame; datums A, B, C of the S04 three-planes scheme)")])
    # ---- v0.4: the 12 geometric characteristics in 5 groups (text facts) -----
    # Source: seat 20 source check S3-1a and S3-1b, VERIFIED (secondary);
    # label "secondary-source checked; 2018 edition not read". Counts are computed.
    chars = [("straightness", "form", "course 1"), ("flatness", "form", "course 1"),
             ("circularity", "form", "course 1"), ("cylindricity", "form", "course 1"),
             ("profile of a line", "profile", "course 2"), ("profile of a surface", "profile", "course 2"),
             ("angularity", "orientation", "course 1"), ("perpendicularity", "orientation", "course 1"),
             ("parallelism", "orientation", "course 1"), ("position", "location", "course 1"),
             ("circular runout", "runout", "course 2"), ("total runout", "runout", "course 2")]
    files["s03_t1_characteristics.csv"] = to_csv(
        ["characteristic", "group", "taught_in", "status"],
        [(c, g, t, "VERIFIED (secondary-source checked; 2018 edition not read)") for c, g, t in chars])

    # ---- v0.5: S04 requests (designed values, no random draw) ----------------
    # Housing frame: origin at the corner; x along the length, y along the width,
    # z square to the mounting face (z = 0). Long side face y = 0, short side face x = 0.
    L, W, H = S["housing_length"], S["housing_width"], S["housing_height"]
    g_ = lambda v: f"{v:g}"
    # Bore axis for the contact model only (assumed: centred on the block).
    bx, by, br = L / 2, W / 2, fam["housing"]["bore"]["dia"] / 2
    # Bore wall contacts at 0, about 127 and about 233 degrees (exact 3-4-5 normals):
    # not all within half the circle, so a one-sided pin cannot slide out.
    bore_n = [(1, 0), (-0.6, 0.8), (-0.6, -0.8)]
    planeA = [(L * 0.1, W * 0.125, 0), (L * 0.9, W * 0.125, 0), (L * 0.5, W * 0.875, 0)]
    long2 = [(L * 0.15, 0, H / 2), (L * 0.85, 0, H / 2)]     # 2 points spread along the long face
    short2 = [(0, W * 0.1875, H / 2), (0, W * 0.8125, H / 2)]  # 2 points spread along the short face
    rows = []
    def add(scheme, order, datum, prec, feature, sim, pts, normal, cond):
        for i, (pt, n) in enumerate(zip(pts, normal if isinstance(normal, list) else [normal] * len(pts))):
            rows.append((scheme, order, datum, prec, feature, sim, i + 1, *map(g_, pt), *map(g_, n), cond))
    A_cond = "3 points not in one line, spread over the face"
    for scheme, order, parts in [
        ("functional", "A B C", [
            ("A", "primary", "mounting face", "plane", planeA, (0, 0, 1), A_cond),
            ("B", "secondary", "bore diameter 40 H7 (axis square to A)", "self-sizing pin or expanding mandrel, set square to datum A (RMB)",
             [(bx + br * nx, by + br * ny, H / 2) for nx, ny in bore_n], [(nx, ny, 0) for nx, ny in bore_n],
             "3 contacts: the self-sizing simulator touches the bore at 3 points, not all within half the circle"),
            ("C", "tertiary", "one side face (short face)", "plane", [(0, W * 0.125, H / 2)], (1, 0, 0),
             "1 point off the line through the bore axis square to the face")]),
        ("functional, C on the bore-axis line (counter-example)", "A B C", [
            ("A", "primary", "mounting face", "plane", planeA, (0, 0, 1), A_cond),
            ("B", "secondary", "bore diameter 40 H7 (axis square to A)", "self-sizing pin or expanding mandrel, set square to datum A (RMB)",
             [(bx + br * nx, by + br * ny, H / 2) for nx, ny in bore_n], [(nx, ny, 0) for nx, ny in bore_n],
             "3 contacts: the self-sizing simulator touches the bore at 3 points, not all within half the circle"),
            ("C", "tertiary", "one side face (short face)", "plane", [(0, by, H / 2)], (1, 0, 0),
             "counter-example: the point lies on the line through the bore axis")]),
        ("three planes", "A B C", [
            ("A", "primary", "mounting face", "plane", planeA, (0, 0, 1), A_cond),
            ("B", "secondary", "long side face", "plane", long2, (0, 1, 0), "2 points spread along the face, not stacked"),
            ("C", "tertiary", "short side face", "plane", [(0, W / 2, H / 2)], (1, 0, 0), "1 point")]),
        ("three planes", "A C B", [
            ("A", "primary", "mounting face", "plane", planeA, (0, 0, 1), A_cond),
            ("C", "secondary", "short side face", "plane", short2, (1, 0, 0), "2 points spread along the face, not stacked"),
            ("B", "tertiary", "long side face", "plane", [(L / 2, 0, H / 2)], (0, 1, 0), "1 point")]),
    ]:
        for d in parts:
            add(scheme, order, *d)
    files["s04_e2_contact_model.csv"] = to_csv(
        ["scheme", "frame_order", "datum", "precedence", "datum_feature", "simulator", "point", "x_mm", "y_mm", "z_mm",
         "nx", "ny", "nz", "contact_condition"], rows)
    # F1: which edge each S01-E2 set-up puts against the fence (from the S01-E2 text).
    files["s04_e3_setup_edges.csv"] = to_csv(["setup", "edge_against_fence", "edge_touching_stop"],
                                             [(1, "long edge", "short edge"), (2, "short edge", "long edge")])
    # F4: one width feature of size, symmetric limits (assumed): an open slot in the bracket.
    bl = S["bracket_length"]
    files["s04_e4_width_feature.csv"] = to_csv(
        ["part", "feature", "nominal_width_mm", "plus_minus_mm", "centre_plane_basic_x_mm", "open_at", "depth_mm", "value_source"],
        [("bracket", "locating slot, open at the long edge opposite datum B", "12", "0.05", g_(bl / 2),
          "long edge opposite datum B", "15", "assumed (not in the family file)")])
    # F5: point datum targets on the housing as cast (three planes: bottom, long side, short side).
    t = [("A1", "A", "bottom face (z = 0)", "x", L * 0.15, "y", W * 0.1875), ("A2", "A", "bottom face (z = 0)", "x", L * 0.85, "y", W * 0.1875),
         ("A3", "A", "bottom face (z = 0)", "x", L * 0.5, "y", W * 0.8125),
         ("B1", "B", "long side (y = 0)", "x", L * 0.2, "z", H * 0.5), ("B2", "B", "long side (y = 0)", "x", L * 0.8, "z", H * 0.5),
         ("C1", "C", "short side (x = 0)", "y", W * 0.25, "z", H * 0.5)]
    files["s04_e5_datum_targets.csv"] = to_csv(
        ["target", "datum", "face", "kind", "basic_1_axis", "basic_1_mm", "basic_2_axis", "basic_2_mm", "value_source"],
        [(n, d, f, "point", a1, g_(v1), a2, g_(v2), "assumed (housing as cast)") for n, d, f, a1, v1, a2, v2 in t])
    # F7: the face that carries the 4 tapped holes on PCD 70 (assumed: the top face, where the
    # flange pilot enters the bore and the flange bolts on; PCD centred on the bore axis).
    th = fam["housing"]["tapped_holes"]
    files["s04_e6_tapped_hole_face.csv"] = to_csv(
        ["part", "holes", "thread", "pcd_mm", "face", "pcd_centre", "value_source"],
        [("housing", th["n"], th["thread"], g_(th["pcd"]), "top face (opposite mounting face A)", "bore axis",
          "family count, thread and PCD; face and centre assumed (the flange bolts on here)")])

    # ---- S03 E1: ten feature control frames ----------------------------------
    t = S
    fr = [
        ("bracket", "bottom mounting face (datum feature A)", "flatness", "form", "no", t["flatness_A"], "none", "none",
         "every point of the surface", "two parallel planes {t} mm apart", "the zone is not tied to any datum", "family"),
        ("bracket", "long edge (datum feature B)", "perpendicularity", "orientation", "no", t["bracket_perp_B"], "none", "A",
         "every point of the edge surface", "two parallel planes {t} mm apart", "the planes are exactly 90 degrees to datum plane A", "family"),
        ("bracket", "4 mount holes, diameter 9.0 to 9.2", "position", "location", "yes", t["mount_pos_rfs"], "none (RFS by default)", "A, B, C",
         "the axis of each hole", "a cylinder of diameter {t} mm", "each cylinder is square to datum A and sits at the basic dimensions from datums B and C", "family"),
        ("pin", "diameter 12 g6, frame attached to the size dimension", "straightness", "form", "yes", t["pin_straightness_dml"], "none (RFS by default)", "none",
         "the derived median line of the pin", "a cylinder of diameter {t} mm", "the zone is not tied to any datum", "assumed"),
        ("flange", "pilot diameter 40 g6", "circularity", "form", "no", t["pilot_circularity"], "none", "none",
         "each circular cross-section of the surface", "two concentric circles {t} mm apart in radius", "each cross-section is judged on its own", "assumed"),
        ("housing", "bore diameter 40 H7", "cylindricity", "form", "no", t["bore_cylindricity"], "none", "none",
         "the whole bore surface", "two coaxial cylinders {t} mm apart in radius", "the zone is not tied to any datum", "assumed"),
        ("housing", "top face", "parallelism", "orientation", "no", t["housing_top_parallelism"], "none", "A",
         "every point of the top face", "two parallel planes {t} mm apart", "the planes are exactly parallel to datum plane A", "assumed"),
        ("housing", "angled face (assumed feature)", "angularity", "orientation", "no", t["housing_angularity"], "none", "A",
         "every point of the angled face", "two parallel planes {t} mm apart", f"the planes are at the basic angle of {t['housing_angle_basic']:.0f} degrees to datum plane A", "assumed"),
        ("shaft", "journal diameter 20", "circular runout", "runout", "no", t["shaft_circular_runout"], "none", "A",
         "the indicator reading on each circular element of the journal", "a full indicator movement of {t} mm", "one element at a time, while the shaft is turned one full turn about datum axis A (the axis of the other bearing journal)", "family value, datum assumed"),
        ("shaft", "journal diameter 20", "total runout", "runout", "no", t["shaft_total_runout"], "none", "A",
         "every point of the whole journal surface", "a full indicator movement of {t} mm",
         "the indicator travels along the journal while the shaft turns about datum axis A (the axis of the other bearing journal)", "family value, datum assumed"),
    ]
    rows = []
    for n, f in enumerate(fr):
        tol = f"{f[5]:g}"
        rows.append((n + 1, f[0], f[1], f[2], f[3], f[4], tol, f[6], f[7], f[8], f[9].format(t=tol), f[10], f[11]))
    files["s03_e1_ten_frames.csv"] = to_csv(
        ["frame", "part", "feature", "characteristic", "family", "diameter_symbol", "tolerance_mm", "modifier",
         "datum_refs", "controlled_element", "zone_shape", "zone_relation", "value_source"], rows)

    # ---- S04 E1: datum reference frame on the housing ------------------------
    rows = [
        ("functional", "A", "mounting face", "plane", "primary", "z", "u v", 3),
        ("functional", "B", "bore diameter 40 H7 (axis square to A)", "cylinder", "secondary", "x y", "", ""),
        ("functional", "C", "one side face", "plane", "tertiary", "", "w", 1),
        ("three planes", "A", "mounting face", "plane", "primary", "z", "u v", 3),
        ("three planes", "B", "long side face", "plane", "secondary", "y", "w", 2),
        ("three planes", "C", "short side face", "plane", "tertiary", "x", "", 1),
    ]
    files["s04_e1_housing_drf.csv"] = to_csv(
        ["scheme", "datum", "datum_feature", "feature_type", "precedence", "translations_stopped",
         "rotations_stopped", "min_contact_points"], rows)

    # ---- S05 E1: flatness ----------------------------------------------------
    rng = R("s05_e1")
    pts = [(10, 10), (110, 10), (110, 70), (10, 70), (60, 40), (60, 10)]
    rows = []
    v = spread(rng, 6, 47)
    rows += [("F1", i + 1, pts[i][0], pts[i][1], smm(int(x))) for i, x in enumerate(v)]
    c2, c4 = int(rng.integers(8, 15)), int(rng.integers(4, 11))
    c3 = c2 + c4 + int(rng.integers(-2, 3))
    p6 = c2 // 2 + int(rng.integers(-1, 2))
    p5 = (c2 + c3 + c4) // 4 - 58
    v = [0, c2, c3, c4, p5, p6]
    rows += [("F2", i + 1, pts[i][0], pts[i][1], smm(int(x))) for i, x in enumerate(v)]
    files["s05_e1_flatness.csv"] = to_csv(["part", "point", "x_mm", "y_mm", "reading_mm"], rows)

    # ---- S05 E2: straightness of a surface line element ----------------------
    rng = R("s05_e2")
    xs = [5, 11, 17, 23, 29, 35]
    rows = []
    for line, lo, hi in (("0 deg", -1, 3), ("90 deg", -3, 6)):
        d = rng.integers(lo, hi + 1, 6)
        i, j = rng.choice([1, 2, 3, 4], 2, replace=False)
        d[i], d[j] = lo, hi
        d[0] = d[5] = 0
        a, step = int(rng.integers(-5, 6)), int(rng.integers(-4, 5))
        rows += [(line, xs[n], smm(a + step * n + int(d[n]))) for n in range(6)]
    files["s05_e2_straightness_surface.csv"] = to_csv(["line_element", "station_x_mm", "reading_mm"], rows)

    # ---- S05 E3: straightness of a derived median line (0.0001 mm steps) -----
    rng = R("s05_e3")
    rows = []
    for pin, peak, lim in (("M1", (11, 9), 6), ("M2", (60, 45), 15)):
        hot = int(rng.integers(3))
        for n, x in enumerate((10, 20, 30)):
            if n == hot:
                sx, sy = rng.choice([-1, 1], 2)
                c = (int(sx) * peak[0], int(sy) * peak[1])
            else:
                c = tuple(int(q) for q in rng.integers(-lim, lim + 1, 2))
            rows.append((pin, x, f"{c[0] / 10000:+.4f}", f"{c[1] / 10000:+.4f}"))
    files["s05_e3_straightness_median_line.csv"] = to_csv(["pin", "station_x_mm", "centre_y_mm", "centre_z_mm"], rows)

    # ---- S05 E4: circularity -------------------------------------------------
    rng = R("s05_e4")
    rows = []
    v = spread(rng, 6, 5, zero_first=False)
    rows += [("K1", 60 * i, smm(int(x))) for i, x in enumerate(v)]
    v = np.roll([7, -4, -3, 6, -4, -3], int(rng.integers(6)))
    rows += [("K2", 60 * i, smm(int(x))) for i, x in enumerate(v)]
    files["s05_e4_circularity.csv"] = to_csv(["part", "angle_deg", "radial_dev_mm"], rows)

    # ---- S05 E5: cylindricity ------------------------------------------------
    rng = R("s05_e5")
    rows = []
    for z, lift in ((8, 0), (25, 6), (42, 14)):
        v = rng.permutation(4) + lift - 6
        rows += [(z, 90 * i, smm(int(x))) for i, x in enumerate(v)]
    files["s05_e5_cylindricity.csv"] = to_csv(["section_depth_mm", "angle_deg", "radial_dev_mm"], rows)

    # ---- v0.6: S05 new cases (seeded search; every form value by form_fit) -----
    # Margins: a hands-on or practice case must clear its limit by more than 20 % of the
    # tolerance (seat 18), except where a case is designed to sit near a limit (K3).
    def need(cond, what):
        if not cond:
            raise RuntimeError("no seeded case found: " + what)
    fpts = [(10, 10), (110, 10), (110, 70), (10, 70), (60, 40), (60, 10)]
    tf = S["flatness_A"]

    def flat_case(key, label, avoid=None):
        rng = R(key)
        for _ in range(2000):
            span = int(rng.integers(30, 41))
            v = [int(q) for q in spread(rng, 6, span)]
            r = [q / 1000 for q in v]
            up, low = form_fit.hand_flat(r)
            if avoid and v == avoid:
                continue
            m, l = form_fit.mz("plane", fpts, r), form_fit.lsq("plane", fpts, r)
            if up <= 0.8 * tf + 1e-9 and l <= 0.8 * tf + 1e-9 and low > 0:
                return v
        need(False, label)
    v_f3 = flat_case("s05_f3", "F3")
    v_h1 = flat_case("s05_h1", "H1", avoid=v_f3)
    files["s05_e6_flatness_practice.csv"] = to_csv(
        ["part", "point", "x_mm", "y_mm", "reading_mm", "instrument"],
        [("F3", i + 1, fpts[i][0], fpts[i][1], smm(q), "dial indicator, resolution 0.001") for i, q in enumerate(v_f3)])

    # F4: one more surface line element at 180 deg (S05-E2 layout); raw readings with a
    # seeded tilt; the corrected readings are computed in make_facts.py.
    xs6 = [5, 11, 17, 23, 29, 35]
    ts = S["pin_straightness_surface"]

    def line_case(key, label, ok):
        rng = R(key)
        for _ in range(5000):
            d = [0] + [int(q) for q in rng.integers(-5, 6, 4)] + [0]
            a, step = int(rng.integers(-5, 6)), int(rng.integers(-4, 5))
            raw = [(a + step * n + d[n]) / 1000 for n in range(6)]
            up, low, _ = form_fit.hand_line(xs6, raw)
            m, l = form_fit.mz("line", [(x,) for x in xs6], raw), form_fit.lsq("line", [(x,) for x in xs6], raw)
            if ok(up, low, m, l):
                return raw
        need(False, label)
    tol20 = 0.2 * ts
    raw_f4 = line_case("s05_f4", "F4", lambda up, low, m, l: up <= ts - max(tol20, 0.002) + 1e-9 and l <= ts - tol20)
    files["s05_e7_line_element_practice.csv"] = to_csv(
        ["line_element", "station_x_mm", "reading_mm", "instrument"],
        [("180 deg", x, smm(round(v * 1000)), "dial indicator, resolution 0.001") for x, v in zip(xs6, raw_f4)])

    # F5: K3, circularity where minimum zone passes 0.008 and least squares does not.
    # With 6 readings least squares exceeds the minimum zone by about a third at most, so the
    # shape is designed (best margins found by a search of integer readings); the seed sets
    # the rotation, the offset and the sign.
    rng = R("s05_k3")
    shape = [7, 2, 1, 4, 2, -4]
    sg = int(rng.choice([-1, 1]))
    off = int(rng.integers(-2, 3))
    k3 = [sg * int(q) + off for q in np.roll(shape, int(rng.integers(6)))]
    files["s05_e8_circularity_two_methods.csv"] = to_csv(
        ["part", "angle_deg", "radial_dev_mm", "instrument"],
        [("K3", 60 * i, smm(int(q)), "dial indicator on a rotary table, resolution 0.001") for i, q in enumerate(k3)])

    # Median line from raw centres (measuring machine): the v0.5.2 M1, M2 offsets from the
    # end-centre line, plus the two end sections (0 and pin length, zero by definition), with
    # a seeded tilt and displacement added; M3 is a straight pin set tilted (form 0).
    rng = R("s05_m")
    Lp = S["pin_length"]
    old = groups_rows(files["s05_e3_straightness_median_line.csv"], "pin")
    rows = []
    for pin in ("M1", "M2", "M3"):
        if pin == "M3":
            cen = [(x, 0, 0) for x in (10, 20, 30)]
        else:
            cen = [(int(r["station_x_mm"]), round(float(r["centre_y_mm"]) * 10000), round(float(r["centre_z_mm"]) * 10000))
                   for r in old[pin]]
        cen = [(0, 0, 0)] + cen + [(int(Lp), 0, 0)]
        dy, dz = int(rng.integers(-40, 41)), int(rng.integers(-40, 41))
        ty, tz = int(rng.integers(-3, 4)), int(rng.integers(-3, 4))
        if pin == "M3":
            dy, ty = 0, 15         # straight, tilted: 0.0015 per 10 mm along y (raw offset up to 0.006)
        for x, y, z in cen:
            rows.append((pin, x, f"{(y + dy + ty * x // 10) / 10000:+.4f}", f"{(z + dz + tz * x // 10) / 10000:+.4f}",
                         "measuring machine (centre of each cross-section), resolution 0.0001"))
    hdr = ["pin", "station_x_mm", "centre_y_mm", "centre_z_mm", "instrument"]
    files["s05_e9_median_line_raw.csv"] = to_csv(hdr, [r_ for r_ in rows if r_[0] != "M3"])
    files["s05_e10_median_line_tilted.csv"] = to_csv(hdr, [r_ for r_ in rows if r_[0] == "M3"])

    # F6 hands-on set H1 to H4, one per control.
    files["s05_e11_h1_flatness.csv"] = to_csv(
        ["case", "point", "x_mm", "y_mm", "reading_mm", "instrument"],
        [("H1", i + 1, fpts[i][0], fpts[i][1], smm(q), "dial indicator, resolution 0.001") for i, q in enumerate(v_h1)])
    tc = S["pilot_circularity"]
    rng = R("s05_h2")
    for _ in range(5000):
        v = [int(q) for q in rng.integers(-7, 8, 6)]
        up, low = form_fit.hand_circ([q / 1000 for q in v])
        if low >= tc + 0.2 * tc + 0.0004 and low >= tc + 0.002:
            break
    else:
        need(False, "H2")
    files["s05_e12_h2_circularity.csv"] = to_csv(
        ["case", "angle_deg", "radial_dev_mm", "instrument"],
        [("H2", 60 * i, smm(q), "dial indicator on a rotary table, resolution 0.001") for i, q in enumerate(v)])
    # H3: hand bounds straddle the limit. With 6 stations read to 0.001 the best case found
    # (200000 seeded sets) is 0.001 on each side, under 20 % of 0.006, so H3 is flagged
    # borderline; the minimum-zone value is reported with its own margin and flag.
    raw_h3 = line_case("s05_h3", "H3", lambda up, low, m, l: up >= ts + 0.001 - 1e-9 and low <= ts - 0.001 + 1e-9)
    files["s05_e13_h3_line_element.csv"] = to_csv(
        ["case", "station_x_mm", "reading_mm", "instrument"],
        [("H3", x, smm(round(v * 1000)), "dial indicator, resolution 0.001") for x, v in zip(xs6, raw_h3)])
    tcy = S["bore_cylindricity"]
    rng = R("s05_h4")
    for _ in range(5000):
        lift = [0, int(rng.integers(0, 3)), int(rng.integers(0, 4))]
        secs = [[int(q) + lift[k] - 3 for q in rng.integers(0, 5, 4)] for k in range(3)]
        up, low = form_fit.hand_cyl([[q / 1000 for q in s_] for s_ in secs])
        if up <= tcy - 0.2 * tcy + 1e-9:
            break
    else:
        need(False, "H4")
    files["s05_e14_h4_cylindricity.csv"] = to_csv(
        ["case", "section_depth_mm", "angle_deg", "radial_dev_mm", "instrument"],
        [("H4", z, 90 * i, smm(q), "dial indicator, resolution 0.001")
         for z, s_ in zip((8, 25, 42), secs) for i, q in enumerate(s_)])
    # Instrument and resolution for the v0.2 S05 data files (seat 18 item 4).
    files["s05_instruments.csv"] = to_csv(
        ["data_file", "instrument", "resolution_mm"],
        [("s05_e1_flatness.csv", "dial indicator", "0.001"), ("s05_e2_straightness_surface.csv", "dial indicator", "0.001"),
         ("s05_e3_straightness_median_line.csv", "measuring machine (centre of each cross-section)", "0.0001"),
         ("s05_e4_circularity.csv", "dial indicator on a rotary table", "0.001"),
         ("s05_e5_cylindricity.csv", "dial indicator", "0.001")])

    # ---- S06 design: tolerance the housing mounting face (no random values) ---
    g0 = lambda v: f"{v:g}"
    rows = [
        (1, "mounting face", "A", "flatness", g0(S["housing_flatness_A"]), "no", "", "surface",
         "the housing sits on this face; it must seat without rocking, so it is made the primary datum feature and kept flat"),
        (2, "side face", "C", "perpendicularity", g0(S["housing_side_perp"]), "no", "A", "surface",
         "clocks the housing; it only has to stop the turn, so a loose value is enough"),
        (3, "top face", "", "parallelism", g0(S["housing_top_parallelism"]), "no", "A", "surface",
         "the flange face seats here; it must not tilt the flange, and the height size alone allows more tilt"),
        (4, "bore diameter 40 H7", "B", "perpendicularity", g0(S["housing_bore_perp"]), "yes", "A", "axis",   # v0.7 F6-1: datum B as S04-E1
         "the flange pilot runs in the bore; its axis must be square to the machine face"),
    ]
    files["s06_e1_design_mounting_face.csv"] = to_csv(
        ["item", "feature", "datum_feature", "control", "tolerance_mm", "diameter_symbol", "datum_refs",
         "controlled_element", "reason"], rows)
    rng = R("s06_axis")
    rows = []
    for part, (dx, dy) in zip(("V1", "V2", "V3"), flips(rng, [(6, 8), (12, 16), (9, 12)])):
        x1, y1 = (int(q) for q in rng.integers(-15, 16, 2))
        rows.append((part, g0(S["bore_station_1"]), mm(x1), mm(y1)))
        rows.append((part, g0(S["bore_station_2"]), mm(x1 + dx), mm(y1 + dy)))
    files["s06_e2_bore_axis_perp.csv"] = to_csv(["part", "depth_mm", "centre_x_mm", "centre_y_mm"], rows)

    # ---- S06 E3: parallelism (heights above the surface plate) ---------------
    rng = R("s06_e1")
    rows = []
    for part, span in (("H1", 31), ("H2", 84)):
        v = spread(rng, 6, span, zero_first=False) + int(S["housing_height"] * 1000) + int(rng.integers(-20, 21))
        rows += [(part, i + 1, mm(int(x))) for i, x in enumerate(v)]
    files["s06_e3_parallelism.csv"] = to_csv(["part", "point", "height_mm"], rows)

    # ---- S06 E4: perpendicularity --------------------------------------------
    rng = R("s06_e2")
    rows = []
    for part, span in (("B1", 62), ("B2", 97)):
        rows += [(part, i + 1, smm(int(x))) for i, x in enumerate(spread(rng, 6, span))]
    files["s06_e4_perpendicularity.csv"] = to_csv(["part", "point", "reading_mm"], rows)

    # ---- S06 E5: angularity --------------------------------------------------
    rng = R("s06_e3")
    rows = []
    for part, span in (("G1", 45), ("G2", 130)):
        rows += [(part, i + 1, smm(int(x))) for i, x in enumerate(spread(rng, 6, span))]
    files["s06_e5_angularity.csv"] = to_csv(["part", "point", "reading_mm"], rows)

    # ---- v0.7: S06 requests F6-2, F6-3, F6-5 (a), F6-6 -------------------------
    # F6-6: the assumed angled face of the housing (S03 frame 8): a bevel along the top edge
    # of the short side opposite datum C (x = length), at the basic angle to A, running the
    # full width; its lower edge on that end face is a symmetric toleranced height from A.
    Lh, Wh, Hh, gt = S["housing_length"], S["housing_width"], S["housing_height"], S["general_tol"]
    drop = 5.0                                           # assumed: bevel drop from the top face
    ang_ = math.radians(S["housing_angle_basic"])
    files["s06_angled_face.csv"] = to_csv(
        ["item", "value", "unit", "tolerance", "value_source"],
        [("face position", f"top edge of the short end face at x = {Lh:g} (opposite datum C), full width", "", "", "assumed"),
         ("basic angle to datum A", g0(S["housing_angle_basic"]), "deg", "basic (angularity frame)", "assumed (S03 frame 8)"),
         ("face length along y (parallel to A)", g0(Wh), "mm", f"±{g0(gt)} (general)", "housing width"),
         ("height of the lower edge from A, on the end face", g0(Hh - drop), "mm", f"±{g0(gt)}", "assumed"),
         ("drop from the top face", g0(drop), "mm", "derived", "height - lower edge"),
         ("slope length of the face", f"{drop / math.sin(ang_):g}", "mm", "derived", "drop / sin(angle)"),
         ("run on the top face", f"{drop / math.tan(ang_):.2f}", "mm", "derived", "drop / tan(angle)")])
    # F6-2: x, y (or u, v) of the six reading points; S05-E1 roles: points 1-4 corners,
    # 5 centre of the four corners, 6 middle of the edge from point 1 to point 2.
    def six(u0, u1, v0, v1):
        um, vm = (u0 + u1) / 2, (v0 + v1) / 2
        return [(u0, v0), (u1, v0), (u1, v1), (u0, v1), (um, vm), (um, v0)]
    slope = drop / math.sin(ang_)
    pts = [("S06-E3", "housing top face (x, y)", six(10, Lh - 10, 10, Wh - 10)),
           ("S06-E4", "bracket long edge (x along the edge, z up from A)", six(10, S["bracket_length"] - 10, 3, S["bracket_thickness"] - 3)),
           ("S06-E5", "housing angled face (u along the face parallel to A, v up the slope)", six(10, Wh - 10, 2, slope - 2))]
    files["s06_reading_points.csv"] = to_csv(
        ["example", "face", "point", "u_mm", "v_mm"],
        [(e, f, i + 1, g0(u), g0(v)) for e, f, pp in pts for i, (u, v) in enumerate(pp)])
    # F6-3: bracket slot centre plane, perpendicularity to A (tol assumed 0.05). The walls are
    # read through the plate thickness (z = 2 and 8 above A) at two places along the slot
    # (one place along the slot, y = 7.5 from the open end); the centre-plane tilt is carried
    # over the full thickness. Part S1 passes clearly, part S2 fails clearly. (The blueprint's
    # "depths 2 and 13, full depth 15" run along the slot: a turn about the A normal, which
    # perpendicularity to A alone does not control; the thickness direction is used instead.)
    rng = R("s06_slot")
    t_slot = 0.05
    zs, ys = (2, 8), (7.5,)
    T = S["bracket_thickness"]
    rows = []
    for part, target in (("S1", 0.020), ("S2", 0.080)):
        lean = target * (zs[1] - zs[0]) / T                 # centre shift between z = 2 and 8
        turn = int(rng.integers(-15, 16)) / 1000            # rotation about the A normal (free)
        for y in ys:
            for z in zs:
                c = 60 + (lean if z == zs[1] else 0) + turn + int(rng.integers(-1, 2)) / 1000
                w = 12 + int(rng.integers(5, 31)) / 1000
                rows.append((part, "left", g0(y), g0(z), f"{c - w / 2:.3f}"))
                rows.append((part, "right", g0(y), g0(z), f"{c + w / 2:.3f}"))
    files["s06_e6_slot_walls.csv"] = to_csv(["part", "wall", "y_mm", "z_mm", "x_mm"], rows)
    # F6-5 option (a): V2 with a third centre at depth 25 (seeded, within 0.001 of the line
    # through the other two, which are the v0.2 V2 centres).
    rng = R("s06_v2c")
    v2 = [r_ for r_ in csv.DictReader(io.StringIO(files["s06_e2_bore_axis_perp.csv"])) if r_["part"] == "V2"]
    (za, xa, ya), (zb, xb, yb) = [(float(r_["depth_mm"]), round(float(r_["centre_x_mm"]) * 1000), round(float(r_["centre_y_mm"]) * 1000)) for r_ in v2]
    zm = 25.0
    xm = round(xa + (xb - xa) * (zm - za) / (zb - za)) + int(rng.integers(-1, 2))
    ym = round(ya + (yb - ya) * (zm - za) / (zb - za)) + int(rng.integers(-1, 2))
    files["s06_e7_bore_axis_three_centres.csv"] = to_csv(
        ["part", "depth_mm", "centre_x_mm", "centre_y_mm", "source"],
        [("V2", g0(za), mm(xa), mm(ya), "S06-E2"), ("V2", g0(zm), mm(xm), mm(ym), "v0.7 option (a), seeded"),
         ("V2", g0(zb), mm(xb), mm(yb), "S06-E2")])

    # ---- S07 E1: position on the 4-hole flange -------------------------------
    rng = R("s07_e1")
    r = S["flange_pcd"] / 2
    rows = []
    for n, (dx, dy) in enumerate(flips(rng, [(30, 40), (70, 69), (90, 60), (20, 10)])):
        ang = math.radians(S["flange_hole_start_angle"] + 90 * n)
        bx, by = int(round(r * math.cos(ang) * 1000)), int(round(r * math.sin(ang) * 1000))
        rows.append((n + 1, mm(bx), mm(by), mm(bx + dx), mm(by + dy)))
    files["s07_e1_flange_position.csv"] = to_csv(["hole", "basic_x_mm", "basic_y_mm", "measured_x_mm", "measured_y_mm"], rows)

    # ---- S07 E2: position on the bracket -------------------------------------
    rng = R("s07_e2")
    rows = []
    for n, (dx, dy) in enumerate(flips(rng, [(50, 30), (90, 90), (110, 40), (10, 120)])):
        bx = int(round((edge + (S["pattern_x"] if n % 2 else 0)) * 1000))
        by = int(round((edge_y + (S["pattern_y"] if n > 1 else 0)) * 1000))
        rows.append((n + 1, mm(bx), mm(by), mm(bx + dx), mm(by + dy)))
    files["s07_e2_bracket_position.csv"] = to_csv(["hole", "basic_x_mm", "basic_y_mm", "measured_x_mm", "measured_y_mm"], rows)

    # ---- S07 E3: coordinate zone against position zone -----------------------
    rng = R("s07_e3")
    cases = flips(rng, [(90, 90), (120, 20), (30, 50), (130, 80), (98, 98), (60, 135)])
    rows = [(n + 1, smm(dx), smm(dy)) for n, (dx, dy) in enumerate(cases)]
    files["s07_e3_coordinate_vs_position.csv"] = to_csv(["hole", "dx_mm", "dy_mm"], rows)

    # ---- v0.8: S07 requests F8-1, F8-2, F8-4, F8-5, F8-6 -----------------------
    # F8-1: acceptance simulation. (a) The C1 audit file, brought in verbatim (its run id is
    # kept; the file does not record its seed). (b) Our own seeded re-run with the seed
    # recorded: 1,000,000 hole centres per case, normal in x and y, zones +/-0.1 square and
    # the corner circle (diameter 2 x sqrt(2) x 0.1); centred spreads as the C1 file, plus the
    # D-C1-01 offset case (0.05 in x, sigma 0.04). (c) A 1,000-centre sample at sigma 0.06
    # for the dot picture; its counts are recomputed from the file by the selfcheck.
    with open(os.path.join(INPUTS, "position_zone_acceptance_sim_v1.csv"), encoding="utf-8") as fh:
        c1 = fh.read()
    files["s07_e4_sim_source_c1.csv"] = ("# synthetic, fictional\n# source: review/position_zone_acceptance_sim_v1.csv, "
                                         "run_jjzp5h9hxhr7c2d76ec96pnnd8 (C1 audit); 1,000,000 centred centres per spread; "
                                         "seed not recorded in the file\n" + c1)
    tsq = S["coord_tol_demo"]
    rc = math.sqrt(2) * tsq
    nsim = 1_000_000
    seed_sim = int(base + OFFSET["s07_sim"])
    rng = np.random.default_rng(seed_sim)
    rows = []
    for case, sg, mx in [("centred", 0.03, 0.0), ("centred", 0.04, 0.0), ("centred", 0.05, 0.0), ("centred", 0.06, 0.0),
                         ("centred", 0.08, 0.0), ("offset", 0.04, 0.05)]:
        x = rng.normal(mx, sg, nsim)
        y = rng.normal(0.0, sg, nsim)
        sq = (np.abs(x) <= tsq) & (np.abs(y) <= tsq)
        rd = x * x + y * y <= rc * rc
        rows.append((case, g0(sg), g0(mx), nsim, int(sq.sum()), int(rd.sum()), int((rd & ~sq).sum()), int((sq & ~rd).sum()),
                     seed_sim))
    files["s07_e4_acceptance_sim.csv"] = "# synthetic, fictional\n" + to_csv(
        ["case", "sigma_mm", "offset_x_mm", "n", "square_accept_n", "round_accept_n", "rescued_n", "lost_n", "seed"], rows)
    seed_smp = int(base + OFFSET["s07_sample"])
    rng = np.random.default_rng(seed_smp)
    xs_, ys_ = rng.normal(0, 0.06, 1000), rng.normal(0, 0.06, 1000)
    files["s07_e4_sim_sample.csv"] = (f"# synthetic, fictional\n# seed {seed_smp}, n 1000, sigma 0.06, centred\n"
                                      + to_csv(["centre", "dx_mm", "dy_mm"],
                                               [(i + 1, smm(int(round(a * 1000))), smm(int(round(c * 1000)))) for i, (a, c) in enumerate(zip(xs_, ys_))]))
    # F8-2: two-depth centres for bracket hole 2 (a clear pass in S07-E2), so the one-centre
    # assumption can be tested: centres at z = 2 and 8 above A, mean equal to the S07-E2 centre.
    rng = R("s07_twodepth")
    e2 = {r_["hole"]: r_ for r_ in csv.DictReader(io.StringIO(files["s07_e2_bracket_position.csv"]))}["2"]
    mx2, my2 = round(float(e2["measured_x_mm"]) * 1000), round(float(e2["measured_y_mm"]) * 1000)
    tx, ty = int(rng.integers(1, 4)) * int(rng.choice([-1, 1])), int(rng.integers(1, 4)) * int(rng.choice([-1, 1]))
    files["s07_e6_hole_two_depths.csv"] = "# synthetic, fictional\n" + to_csv(
        ["hole", "z_mm", "basic_x_mm", "basic_y_mm", "measured_x_mm", "measured_y_mm"],
        [("2", 2, e2["basic_x_mm"], e2["basic_y_mm"], mm(mx2 - tx), mm(my2 - ty)),
         ("2", 8, e2["basic_x_mm"], e2["basic_y_mm"], mm(mx2 + tx), mm(my2 + ty))])
    # F8-4: flange datum C, the clocking flat on the rim (assumed geometry).
    od = fam["flange"]["od"]
    flat_d = 47.0
    files["s07_flange_datum_c.csv"] = "# synthetic, fictional\n" + to_csv(
        ["item", "value", "unit", "tolerance", "value_source"],
        [("datum feature C", "flat on the rim, square to the face (A), normal pointing to -y", "", "", "assumed"),
         ("distance from the flange axis (B) to the flat", g0(flat_d), "mm", f"±{g0(S['general_tol'])}", "assumed"),
         ("flat width (chord)", f"{2 * math.sqrt((od / 2) ** 2 - flat_d ** 2):.2f}", "mm", "derived", "2 x sqrt(r^2 - d^2)"),
         ("flange outside diameter", g0(od), "mm", f"±{g0(S['general_tol'])}", "family"),
         ("hole 1 angle from the x axis (C clocks it)", g0(S["flange_hole_start_angle"]), "deg", "basic", "assumed (S07-E1)"),
         ("position tolerance at RFS (key flange_pos_rfs)", g0(S["flange_pos_rfs"]), "mm", "frame value", "assumed, used at RFS")])
    # F8-5 / F8-6: names and the symmetric hole size.
    nm = ([("S07-E2 hole " + str(k), "hole " + w) for k, w in enumerate(["one", "two", "three", "four"], 1)]
          + [("S07-E1 hole " + str(k), "flange hole " + w) for k, w in enumerate(["one", "two", "three", "four"], 1)]
          + [("S07-E3 hole " + str(k), "test hole " + w) for k, w in enumerate(["one", "two", "three", "four", "five", "six"], 1)])
    nm += [("S07-E5 S1", "bracket R1"), ("S07-E5 S2", "bracket R2")]   # v0.8.1 F9-3 (as the S06 map)
    files["s07_name_map.csv"] = "# synthetic, fictional\n" + to_csv(["facts_id", "spoken_name"], nm)
    # v0.8.1 F9-1: S07.1 practice centre (designed; a 3-4-5 triangle so the distance is exact).
    files["s07_e8_practice_centre.csv"] = "# synthetic, fictional\n" + to_csv(
        ["case", "dx_mm", "dy_mm", "note"], [("practice", smm(-90), smm(120), "0.09 left and 0.12 high of true position")])
    hmid, hhalf = (S["mount_dia_min"] + S["mount_dia_max"]) / 2, (S["mount_dia_max"] - S["mount_dia_min"]) / 2
    files["s07_hole_size.csv"] = "# synthetic, fictional\n" + to_csv(
        ["feature", "specified_mm", "plus_minus_mm", "lower_limit_mm", "upper_limit_mm", "source"],
        [("bracket mount hole", f"{hmid:g}", f"{hhalf:g}", f"{S['mount_dia_min']:.3f}", f"{S['mount_dia_max']:.3f}",
          "family 9.0 to 9.2, written symmetric")])

    # ---- S08 E1: CMM report on one bracket -----------------------------------
    rng = R("s08_e1")
    j = lambda a: int(rng.integers(-a, a + 1))
    dias = rng.permutation([9062 + j(5), 9118 + j(5), 9203, 9004])
    poss = flips(rng, [(40, 60), (100, 100), (70, 50), (20, 120)])
    g = lambda v: f"{v:g}"
    rows = [(1, "datum feature A, bottom face", "flatness", "", "", "", "", g(S["flatness_A"]), mm(38 + j(3)), "", ""),
            (2, "datum feature B, long edge", "perpendicularity", "A", "", "", "", g(S["bracket_perp_B"]), mm(104), "", "")]
    n = 3
    for h in range(4):
        # v0.5.1: the specified size is the middle of the limits, 9.100 (was a typed 9.000, the lower limit).
        rows.append((n, f"mount hole {h + 1}", "diameter", "", f"{(S['mount_dia_min'] + S['mount_dia_max']) / 2:.3f}",
                     f"{S['mount_dia_min']:.3f}",
                     f"{S['mount_dia_max']:.3f}", "", mm(int(dias[h])), "", "")); n += 1
    for h in range(4):
        rows.append((n, f"mount hole {h + 1}", "position (RFS)", "A B C", "", "", "", g(S["mount_pos_rfs"]), "",
                     smm(poss[h][0]), smm(poss[h][1]))); n += 1
    for h, v in enumerate((8006 + j(2), 8017)):
        rows.append((n, f"dowel hole {h + 1}", "diameter", "", "8.000", f"{S['dowel_dia_min']:.3f}",
                     f"{S['dowel_dia_max']:.3f}", "", mm(v), "", "")); n += 1
    files["s08_e1_cmm_report.csv"] = to_csv(
        ["line", "feature", "characteristic", "datum_refs", "specified_mm", "lower_limit_mm", "upper_limit_mm",
         "geo_tol_mm", "measured_mm", "dev_x_mm", "dev_y_mm"], rows)

    # ---- S09 E1: capstone callout set (no random values) ---------------------
    lim = lambda a, c: f"{a:.3f} to {c:.3f}"
    rows = [
        (1, "bottom mounting face", 1, "", "A", "flatness", g(S["flatness_A"]), "no", "", "", "family"),
        (2, "long edge", 1, "", "B", "perpendicularity", g(S["bracket_perp_B"]), "no", "A", "", "family"),
        (3, "short edge", 1, "", "C", "perpendicularity", g(S["bracket_perp_C"]), "no", "A B", "", "assumed"),
        (4, "mount holes", S["mount_n"], lim(S["mount_dia_min"], S["mount_dia_max"]), "", "position",
         g(S["mount_pos_rfs"]), "yes", "A B C",
         f"X {edge:g} and {edge + S['pattern_x']:g} from C; Y {edge_y:g} and {edge_y + S['pattern_y']:g} from B", "family"),
        (5, "dowel holes", S["dowel_n"], lim(S["dowel_dia_min"], S["dowel_dia_max"]), "", "position",
         g(S["dowel_pos"]), "yes", "A B C",
         f"X {S['dowel_x1']:g} and {S['dowel_x2']:g} from C; Y {S['dowel_y']:g} from B", "assumed"),
    ]
    files["s09_e1_capstone_callouts.csv"] = to_csv(
        ["item", "feature", "count", "size_limits_mm", "datum_feature", "control", "tolerance_mm",
         "diameter_symbol", "datum_refs", "basic_dimensions_mm", "value_source"], rows)
    # ---- v0.10: S09 requests F12-1 to F12-5 (no random draw; built from S09-E1) ---
    m_rows = rows_of(files["s09_e1_capstone_callouts.csv"])
    bk = fam["bracket"]
    # F12-4: the brief (our design example).
    files["s09_brief.csv"] = "# synthetic, fictional\n" + to_csv(["key", "value"], [
        ("part", f"bracket EXT-GDT-1001, {bk['material']} {g0(S['bracket_length'])} x {g0(S['bracket_width'])} x {g0(S['bracket_thickness'])}, fictional"),
        ("sits on", bk["datum_A"]), ("against the fence", bk["datum_B"]), ("meets the stop", bk["datum_C"]),
        ("order of use", f"{bk['datum_A']}, then {bk['datum_B']}, then {bk['datum_C']}"),
        ("screws", f"{S['mount_n']} through the mount holes"), ("dowel pins", f"{S['dowel_n']}, locating the part on top"),
        ("material condition", "every frame at RFS (course 1)")])
    # F12-2: the first draft = the model answer plus ten planted slips (one per check).
    # Each slip: (slip, check, item, field, draft value, what the draft shows, the fix).
    by_item = {r_["item"]: dict(r_) for r_ in m_rows}
    mpos = by_item["4"]["tolerance_mm"]
    dlo, dhi = by_item["5"]["size_limits_mm"].split(" to ")
    slips = [
        (1, 1, "1", "feature", "top face", "Datum A on the top face", "A goes on the bottom face, where the part sits"),
        (2, 2, "3", "control", "", "Datum feature C has no frame", "C gets its own control, like B"),
        (3, 3, "5", "datum_refs", "A C B", "The dowel frame reads A, C, B", "A, then B, then C: the order of use"),
        (4, 4, "5", "size_limits_mm", f"{dhi} only", "Dowel size with only the upper limit", f"add the lower limit: limits {dlo} to {dhi}"),
        (5, 5, "4", "diameter_symbol", "no", "The mount hole position frame has no diameter sign", "add the sign before the tolerance"),
        (6, 6, "5", "unboxed", "Y " + g0(S["dowel_y"]), "A dowel basic dimension is not in a box", "put it in a box"),
        (7, 7, "4", "count_shown", "no", "The mount hole callout has no count", "add the count"),
        (8, 8, "1", "tolerance_mm", mpos, "Datum A flatness equal to the mount hole position value",
         "the values step up: flatness, then perpendicularity, then position"),
        (9, 9, "5", "modifier", "M", "A circled M in the dowel frame", "the brief asks for RFS: remove it"),
    ]
    hdr = ["item", "feature", "count", "count_shown", "size_limits_mm", "datum_feature", "control", "tolerance_mm",
           "diameter_symbol", "modifier", "datum_refs", "basic_dimensions_mm", "unboxed", "slip"]
    draft = {k: {**v, "count_shown": "yes", "modifier": "none", "unboxed": "", "slip": []} for k, v in by_item.items()}
    for sl, ck, it, fld, val, shows, fix in slips:
        draft[it][fld] = val
        if fld == "control":                       # no frame at all: no tolerance and no datum references either
            draft[it]["tolerance_mm"], draft[it]["datum_refs"] = "", ""
        draft[it]["slip"].append(str(sl))
    files["s09_e2_draft_callouts.csv"] = "# synthetic, fictional\n" + to_csv(
        hdr, [[draft[k][h] if h != "slip" else ", ".join(sorted(draft[k]["slip"], key=int)) for h in hdr] for k in sorted(draft, key=int)])
    tb = [("model answer", "mm", "yes", g0(S["general_tol"]), "yes"), ("first draft", "mm", "yes", g0(S["general_tol"]), "no")]
    files["s09_e2_title_block_notes.csv"] = "# synthetic, fictional\n" + to_csv(
        ["sheet", "units", "standard_note", "general_tolerance_mm", "projection_symbol"], tb)
    slips.append((10, 10, "title block", "projection_symbol", "no", "No projection symbol in the title block", "add it"))
    files["s09_e2_slips.csv"] = "# synthetic, fictional\n" + to_csv(
        ["slip", "check", "item", "field", "draft_value", "what_the_draft_shows", "fix"], slips)
    # F12-3 and F12-5: title block field set ("SIGNED OFF" replaces "APPROVED") and the S01 sheet's angle note.
    # v0.10.1 F12-6 (PMO ruling 7): start page date blank, REV "–"; solution page REV A, dated as the signed
    # S01 sheet, signed off by the course owner; revision block with the column SIGNED OFF.
    issue_date = "2026-09-12"
    # v0.10.2 F12-7: solution DRAWN / CHECKED copied from the signed S01 sheet; F12-8: a "draft" page as "start".
    pages = {"start": ("BRACKET (CAPSTONE START)", "–", "", "", "", ""),
             "solution": ("BRACKET (MODEL ANSWER)", "A", issue_date, "COURSE OWNER", "COURSE TEAM", "REVIEW SEATS"),
             "draft": ("BRACKET (FIRST DRAFT)", "–", "", "", "", "")}
    files["s09_title_block.csv"] = "# synthetic, fictional\n" + to_csv(["page", "field", "value"], [
        (pg, f, v) for pg, (title, rev, date_, signed, drawn, checked) in pages.items()
        for f, v in (("TITLE", title), ("DWG NO", "EXT-GDT-1001"), ("REV", rev), ("MATERIAL", bk["material"].upper()),
                     ("SCALE", "1:1"), ("SIZE", "A4"), ("DRAWN", drawn), ("CHECKED", checked), ("SIGNED OFF", signed),
                     ("DATE", date_), ("PART LINE", "ENGXTECH - FICTIONAL PART / FOR LEARNING ONLY"))])
    files["s09_revision_block.csv"] = "# synthetic, fictional\n# start page: no revision rows\n" + to_csv(
        ["page", "REV", "DESCRIPTION", "DATE", "SIGNED OFF"], [("solution", "A", "INITIAL ISSUE", issue_date, "COURSE OWNER")])
    files["s09_notes.csv"] = "# synthetic, fictional\n" + to_csv(["key", "value", "source"], [
        ("general_tol", g0(S["general_tol"]), "spec.csv (linear)"),
        ("angle_tol_deg", g0(ASSUMED_V10["angle_tol_deg"]), "assumed: S01 sheet note 3, 'ANGLES ±0.5°'"),
        ("dowel callout", f"Ø{g0(S['dowel_dia_min'])} +{g0(S['dowel_dia_max'] - S['dowel_dia_min'])}/0", "S01 sheet; a fit, exempt from the symmetric rule (PMO)"),
        ("mount hole callout", f"Ø{g0((S['mount_dia_min'] + S['mount_dia_max']) / 2)} ±{g0((S['mount_dia_max'] - S['mount_dia_min']) / 2)}", "S01 sheet; S07-E7"),
        ("slot", "the S04-E4 slot (S06-E6, S07-E5, S08-E2) was added for those examples; it is not in the capstone callout set or on the S01 solution sheet", "F12-1")])
    # v0.7.1 F7-2: spoken and card names for S06 parts (PMO ruling 2); Facts ids are kept.
    files["s06_name_map.csv"] = to_csv(["facts_id", "card_name", "source"],
                                       [("B1", "bracket P1", "PMO ruling 2"), ("B2", "bracket P2", "PMO ruling 2")]
                                       # v0.7.2: names the S06 script speaks (content_s06.py); V2 is HELD, not spoken
                                       + [(k, "bracket R" + k[1], "content_s06.py (S06-E6 slot parts)") for k in ("S1", "S2")]
                                       + [(k, "housing " + k, "content_s06.py") for k in ("H1", "H2", "V1", "V3", "G1", "G2")])
    # ---- v0.9: S08 requests F10-1, F10-4, F10-5 ---------------------------------
    # F10-1: the end-to-end bracket report, in our own layout. Every value is taken by code
    # from the earlier data files (single source): the S07-E2 hole errors, S06-E4 part B1 (bracket
    # P1, its range), the S06-E6 part S1 walls (bracket R1: widths, and the centre-plane offset
    # carried over the thickness, as S07-E5). Hole sizes are seeded inside 9.1 +/- 0.1.
    rng = R("s08_e2")
    e2 = rows_of(files["s07_e2_bracket_position.csv"])
    b1 = [float(r_["reading_mm"]) for r_ in rows_of(files["s06_e4_perpendicularity.csv"]) if r_["part"] == "B1"]
    walls = [r_ for r_ in rows_of(files["s06_e6_slot_walls.csv"]) if r_["part"] == "S1"]
    wz = {}
    for r_ in walls:
        wz.setdefault(float(r_["z_mm"]), {})[r_["wall"]] = float(r_["x_mm"])
    zz = sorted(wz)
    mids = {z: (wz[z]["left"] + wz[z]["right"]) / 2 for z in zz}
    Tb = S["bracket_thickness"]
    slope_ = (mids[zz[1]] - mids[zz[0]]) / (zz[1] - zz[0])
    offs = [abs(m - S["bracket_length"] / 2) for m in list(mids.values()) + [mids[zz[0]] + slope_ * (z - zz[0]) for z in (0.0, Tb)]]
    lo_h, hi_h = S["mount_dia_min"], S["mount_dia_max"]
    mid_h = (lo_h + hi_h) / 2
    rows, n = [], 1
    for r_ in e2:
        d_ = int(rng.integers(round(lo_h * 1000) + 20, round(hi_h * 1000) - 19))
        rows.append((n, f"mount hole {r_['hole']}", "diameter", "", f"{mid_h:.3f}", f"{lo_h:.3f}", f"{hi_h:.3f}", "", mm(d_), "", "",
                     "seeded inside 9.1 +/- 0.1")); n += 1
    for r_ in e2:
        dx_ = round((float(r_["measured_x_mm"]) - float(r_["basic_x_mm"])) * 1000)
        dy_ = round((float(r_["measured_y_mm"]) - float(r_["basic_y_mm"])) * 1000)
        rows.append((n, f"mount hole {r_['hole']}", "position (RFS)", "A B C", "", "", "", g0(S["mount_pos_rfs"]), "", smm(dx_), smm(dy_),
                     "S07-E2")); n += 1
    rows.append((n, "datum feature B, long edge", "perpendicularity", "A", "", "", "", g0(S["bracket_perp_B"]), mm(round((max(b1) - min(b1)) * 1000)),
                 "", "", "S06-E4 bracket P1 (range)")); n += 1
    for z in zz:
        rows.append((n, f"slot width at z = {z:g}", "width", "", "12.000", "11.950", "12.050", "", f"{wz[z]['right'] - wz[z]['left']:.3f}", "", "",
                     "S06-E6 bracket R1")); n += 1
    rows.append((n, "slot centre plane", "position (RFS)", "A B C", "", "", "", "0.08", "", f"{math.ceil(max(offs) * 10000 - 1e-9) / 10000:+.4f}", "",
                 "S07-E5 bracket R1 (largest offset over the thickness, rounded up to 0.0001)")); n += 1
    files["s08_e2_end_to_end_report.csv"] = "# synthetic, fictional\n# our example report layout (end-to-end bracket)\n" + to_csv(
        ["line", "feature", "characteristic", "datum_refs", "specified_mm", "lower_limit_mm", "upper_limit_mm", "geo_tol_mm",
         "measured_mm", "dev_x_mm", "dev_y_mm", "source"], rows)
    # F10-4: the U row and the decision rule text (D-C1-06; no standard named).
    files["s08_u_rule.csv"] = "# synthetic, fictional\n" + to_csv(["key", "value"], [
        ("U", "0.005"),
        ("U text", "assumed measurement uncertainty for this example: ±0.005"),
        ("rule", "The band is the result ± U. A band entirely inside the limits passes. A band entirely outside fails. "
                 "A band that overlaps a limit: cannot decide from this result: remeasure with a suitable method, or use "
                 "an agreed decision rule."),
        ("note", "Uncertainty is not the drawing tolerance."),
        ("position option a", "± U on the actual position (the diameter)"),
        ("position option b", "± U on each measured coordinate (dx and dy), carried to the actual position as the worst case"),
        ("ruling", "seat 16 rules which position option is used (F10-2)")])
    # F10-5: names.
    words12 = "one two three four five six seven eight nine ten eleven twelve".split()
    files["s08_name_map.csv"] = "# synthetic, fictional\n" + to_csv(["facts_id", "spoken_name"],
        [("S08-E1", "our example report")] + [(f"S08-E1 line {k}", f"line {w}") for k, w in enumerate(words12, 1)]
        + [(f"S08-E2 line {k}", f"line {w}") for k, w in enumerate(words12, 1)])
    # v0.7.1 F7-3: header comment on every S06 data file (seat 20 item 8).
    for name in [k for k in files if k.startswith("s06_")]:
        files[name] = "# synthetic, fictional\n" + files[name]
    # v0.10.3 F12-9: the same header on the S09-E1 callout file (the only S09 file without it).
    files["s09_e1_capstone_callouts.csv"] = "# synthetic, fictional\n" + files["s09_e1_capstone_callouts.csv"]
    return files


def main():
    os.makedirs(DATA, exist_ok=True)
    files = build()
    for name, text in files.items():
        with open(os.path.join(DATA, name), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    print(f"wrote {len(files)} synthetic CSV files")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Writes Facts_GDT1.md and EXAMPLES.md from data/*.csv (GD&T course 1, v0.10.3).

Every number in the two output files is computed here from the generated
CSV files. Nothing is typed by hand. Run gen_examples.py first, then:
    python3 make_facts.py
The last printed line is the selfcheck line. The selfcheck only shows that
the files are consistent and repeatable; it is not an independent check.
"""
import csv
import hashlib
import io
import math
import os
import re

import form_fit
import gen_examples

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
MIN_MARGIN = 0.002      # no result may sit closer to its limit than this
BORDER_ABS, BORDER_REL = 0.002, 0.06   # borderline: margin <= max(0.002 mm, 6 % of the tolerance)
EPS = 1e-9
# v0.3: cases designed to sit in the grey zone (the bounds cannot decide). Any other
# undecided verdict is still a selfcheck problem.
DESIGNED_GREY = {("S02-E4", "Q5 envelope"), ("S02-E4", "F1 envelope"),
                 ("S06-E7", "V2 bore perpendicularity (three centres)"),
                 ("S05-E8", "K3 circularity"), ("S05-E13", "H3 surface straightness")}
# The five borderline checks of the v0.2 S02 data (engineering ruling, 10 Dec 2026).
V02_BORDERLINE = {"P1 smallest", "P3 largest", "Q1 smallest", "Q4 envelope", "R3 envelope"}

SECTIONS = {
    "S01": ("Reading a drawing and why GD&T", "Read the Engxtech bracket sheet"),
    "S02": ("Size, Rule #1 (envelope), limits and fits", "Size checks on a pin and bore"),
    "S03": ("The feature control frame, symbols and basic dimensions", "Read ten frames"),
    "S04": ("Datums and the datum reference frame", "Build a datum reference frame on the housing"),
    "S05": ("Form: flatness, straightness, circularity, cylindricity", "Seeded readings: pass or fail"),
    "S06": ("Orientation: perpendicularity, parallelism, angularity", "Tolerance a mounting face"),
    "S07": ("Position at RFS: zones, hole patterns, coordinate-to-position conversion", "Position on a 4-hole flange"),
    "S08": ("Checking what you specified: simple inspection and a CMM report (RFS)", "Seeded CMM report"),
    "S09": ("Capstone 1: tolerance the bracket, then a checker review", "Learner drawing and solution"),
}


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


class Book:
    """Collects the numbered facts, the verdicts and the example text."""

    def __init__(self, files):
        self.files = files
        self.facts, self.verdicts, self.examples, self.out = [], [], [], []
        self.undecided = []
        self.raw = {}
        self.spec = {r["key"]: float(r["value"]) for r in self.read("spec.csv")}
        self.spec_src = {r["key"]: r["source"] for r in self.read("spec.csv")}
        self.code = None

    def read(self, name):
        text = "".join(l for l in self.files[name].splitlines(True) if not l.startswith("#"))   # v0.7.1: header comments
        return list(csv.DictReader(io.StringIO(text)))

    def begin(self, code, title, fname, readings, seeded=True):
        self.code, self.n = code, 0
        self.examples.append((code, title, fname, readings))
        self.out.append(f"\n### {code}: {title}\n")
        kind = (", seeded" if readings else "") if seeded else ", designed values, no random draw"
        self.out.append(f"Data file: `{fname}` (synthetic{kind}).\n")

    def show(self, fname):
        rows = self.read(fname)
        self.out.append(table(list(rows[0].keys()), [list(r.values()) for r in rows]) + "\n")

    def p(self, text):
        self.out.append(text + "\n")

    def num(self, desc, value, formula, unit="mm", nd=3, shown=None):
        """Register one computed number; return it formatted with its id.
        shown (v0.3): a display string written by disp() or pair()."""
        self.n += 1
        fid = f"{self.code}-N{self.n:02d}"
        if shown is None:
            shown = f"{value:.{nd}f}" if nd else f"{int(round(value))}"
        self.facts.append((fid, desc, shown, unit, formula))
        self.raw[fid] = value                      # v0.7: unrounded value for the N1 display rows
        return f"{shown} [{fid}]"

    def judge(self, label, value, limit, kind, scale):
        """kind 'max': value must not exceed limit; 'min': must not be below.
        scale is the tolerance (or size band) used to decide what is borderline."""
        ok = value <= limit if kind == "max" else value >= limit
        margin = abs(value - limit)
        near = margin <= max(BORDER_ABS, BORDER_REL * scale) + EPS
        self.verdicts.append((self.code, label, ok, margin, near))
        return ok, margin, near

    def bound_verdict(self, label, low, high, limit, kind, scale):
        """Decide from bounds low <= true value <= high. kind 'max': PASS if high <= limit,
        FAIL if low > limit. kind 'min': PASS if low >= limit, FAIL if high < limit."""
        if kind == "max":
            passed, failed = high <= limit, low > limit
            value, which = (high, "upper") if passed else (low, "lower")
        else:
            passed, failed = low >= limit, high < limit
            value, which = (low, "lower") if passed else (high, "upper")
        if not (passed or failed):
            if (self.code, label) in DESIGNED_GREY:
                self.verdicts.append((self.code, label, None, None, None))
                return (f"CANNOT DECIDE (grey zone: lower value {sz(low)} <= {limit:.3f} < upper value {sz(high)})"
                        if kind == "max" else
                        f"CANNOT DECIDE (grey zone: lower value {sz(low)} < {limit:.3f} <= upper value {sz(high)})")
            self.undecided.append((self.code, label))
        ok, margin, near = self.judge(label, value, limit, kind, scale)
        side = "inside" if ok else "outside"
        note = f" (borderline: {margin:.4f} mm {side} the limit)" if near else ""
        return f"{word(ok)}, proven by the {which} value{note}"

    def verdict(self, label, value, limit, kind, scale):
        ok, margin, near = self.judge(label, value, limit, kind, scale)
        side = "inside" if ok else "outside"
        note = f" (borderline: {margin:.4f} mm {side} the limit)" if near else ""
        return ("PASS" if ok else "FAIL") + note


def word(ok):
    return "PASS" if ok else "FAIL"


def disp(v, nd=3):
    """v0.3 display rule for one value: at most nd decimals, no trailing zeros."""
    t = f"{v:.{nd}f}"
    t = t.rstrip("0").rstrip(".") if "." in t else t
    return "0" if t in ("-0", "") else t


def sz(v):
    """v0.3.1 display rule for a pin, bore or pilot size, reading, limit or envelope
    bound: always 3 decimals, matching its limit pair (11.980, 12.000)."""
    return f"{v:.3f}"


def is_size(desc):
    """True for a fact that is a size, a reading or an envelope bound (3 decimals);
    bends, safe bends, size room, clearances and margins use disp()."""
    return any(k in desc for k in ("local size,", "local size", "reading", "envelope, upper", "envelope, lower")) \
        and "safe bend" not in desc and "bow allowed" not in desc


def pair(a, b, nd=3):
    """v0.3 display rule for a limit pair: both values with the same decimals,
    trailing zeros dropped only where both values allow it."""
    x, y = f"{a:.{nd}f}", f"{b:.{nd}f}"
    while nd > 0 and x.endswith("0") and y.endswith("0"):
        nd -= 1
        x, y = f"{a:.{nd}f}", f"{b:.{nd}f}"
    return x, y


def groups(rows, key):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r)
    return out


# ----------------------------------------------------------------------------
def s01(b):
    S = b.spec
    b.begin("S01-E1", "Read the bracket sheet", "s01_e1_bracket_sheet.csv", 0)
    b.p("The table is the content of the synthetic Engxtech bracket sheet. Answer the reading questions from it.")
    b.show("s01_e1_bracket_sheet.csv")
    sheet = {r["item"]: r["value"] for r in b.read("s01_e1_bracket_sheet.csv")}
    L, W, T = (float(sheet[k]) for k in ("plate length", "plate width", "plate thickness"))
    g = float(sheet["general tolerance (plus/minus)"])
    n1, n2 = int(sheet["mount holes: count"]), int(sheet["dowel holes: count"])
    d1, d2 = float(sheet["mount holes: smallest diameter"]), float(sheet["mount holes: largest diameter"])
    e1, e2 = float(sheet["dowel holes: smallest diameter"]), float(sheet["dowel holes: largest diameter"])
    px, py = float(sheet["mount hole pattern: spacing along length"]), float(sheet["mount hole pattern: spacing along width"])
    qa = [
        ("How many holes does the bracket have in total?",
         f"count = mount + dowel = {n1} + {n2} = " + b.num("total holes", n1 + n2, "mount count + dowel count", "count", 0)),
        ("What is the size tolerance band of a mount hole?",
         f"band = largest - smallest = {d2:.1f} - {d1:.1f} = " + b.num("mount hole size band", d2 - d1, "largest - smallest")),
        ("What is the size tolerance band of a dowel hole?",
         f"band = {e2:.3f} - {e1:.3f} = " + b.num("dowel hole size band", e2 - e1, "largest - smallest")),
        ("How far is the first mount hole from the short edge, if the pattern is centred on the plate?",
         f"distance = (length - spacing) / 2 = ({L:g} - {px:g}) / 2 = "
         + b.num("mount hole to short edge", (L - px) / 2, "(plate length - pattern spacing along length) / 2")),
        ("How far is it from the long edge?",
         f"distance = (width - spacing) / 2 = ({W:g} - {py:g}) / 2 = "
         + b.num("mount hole to long edge", (W - py) / 2, "(plate width - pattern spacing along width) / 2")),
        ("What are the limits of the plate length under the general tolerance?",
         f"limits = {L:g} - {g:g} and {L:g} + {g:g} = " + b.num("plate length lower limit", L - g, "length - general tolerance")
         + " to " + b.num("plate length upper limit", L + g, "length + general tolerance")),
        ("What are the limits of the plate thickness under the general tolerance?",
         f"limits = {T:g} - {g:g} and {T:g} + {g:g} = " + b.num("plate thickness lower limit", T - g, "thickness - general tolerance")
         + " to " + b.num("plate thickness upper limit", T + g, "thickness + general tolerance")),
        ("Which surfaces are the datum features A, B and C?",
         f"A = {sheet['datum feature A']}, B = {sheet['datum feature B']}, C = {sheet['datum feature C']}."),
    ]
    b.p(table(["#", "Question", "Worked answer"], [(i + 1, q, a) for i, (q, a) in enumerate(qa)]))

    b.begin("S01-E2", "One bracket, two set-ups: what plus/minus leaves unclear", "s01_e2_two_setups.csv", 8)
    sq = S["edge_squareness_demo"]
    b.p("One synthetic bracket is measured twice. The distance of each mount hole from the short edge is toleranced "
        f"plus/minus {g:g} mm (the general tolerance). In set-up 1 the long edge sits against the fence. In set-up 2 the "
        f"short edge sits against the fence. The two edges are out of square by {sq:g} mm over the {W:g} mm width, so the "
        "two set-ups give different readings. The plus/minus dimension does not say which set-up is right.")
    b.show("s01_e2_two_setups.csv")
    b.p("Formula: deviation = reading - nominal. The hole is accepted when the deviation is between "
        f"-{g:g} and +{g:g} mm. Shift between set-ups = set-up 2 reading - set-up 1 reading.")
    rows, res = [], []
    for r in b.read("s01_e2_two_setups.csv"):
        nom, a, c = float(r["nominal_x_mm"]), float(r["setup1_x_mm"]), float(r["setup2_x_mm"])
        h = r["hole"]
        d1_, d2_ = a - nom, c - nom
        ok1, *_ = b.judge(f"hole {h} set-up 1", abs(d1_), g, "max", g)
        ok2, *_ = b.judge(f"hole {h} set-up 2", abs(d2_), g, "max", g)
        res.append((ok1, ok2))
        rows.append((h, f"{a:.3f} - {nom:.1f} = " + b.num(f"hole {h} deviation, set-up 1", d1_, "reading - nominal"), word(ok1),
                     f"{c:.3f} - {nom:.1f} = " + b.num(f"hole {h} deviation, set-up 2", d2_, "reading - nominal"), word(ok2),
                     b.num(f"hole {h} shift between set-ups", c - a, "set-up 2 reading - set-up 1 reading")))
    b.p(table(["Hole", "Deviation, set-up 1", "Set-up 1", "Deviation, set-up 2", "Set-up 2", "Shift"], rows))
    changed = sum(1 for a, c in res if a != c)
    b.p("Result: " + b.num("holes whose verdict changes with the set-up", changed, "count of holes with different verdicts", "count", 0)
        + " hole changes from accepted to rejected only because the set-up changed. A datum reference frame removes this choice.")


def s02(b):
    S = b.spec
    lmc, mmc = S["pin_min"], S["pin_max"]
    b.begin("S02-E1", "Pin: local size checks", "s02_e1_pin_local_size.csv", 12)
    b.p(f"Pin diameter 12 g6, limits {lmc:.3f} to {mmc:.3f} mm (family file). Each reading is a two-point local size "
        "(micrometer). Rule for size: every local size must be between the two limits.")
    b.show("s02_e1_pin_local_size.csv")
    b.p(f"Formula: smallest reading >= {lmc:.3f} (least material size) and largest reading <= {mmc:.3f} (maximum material size).")
    rows = []
    for pin, rs in groups(b.read("s02_e1_pin_local_size.csv"), "pin").items():
        v = [float(r["local_dia_mm"]) for r in rs]
        lo, hi = min(v), max(v)
        t1 = b.verdict(f"{pin} smallest", lo, lmc, "min", mmc - lmc)
        t2 = b.verdict(f"{pin} largest", hi, mmc, "max", mmc - lmc)
        rows.append((pin, b.num(f"pin {pin} smallest local size", lo, "min of the readings"), t1,
                     b.num(f"pin {pin} largest local size", hi, "max of the readings"), t2,
                     "PASS" if t1.startswith("PASS") and t2.startswith("PASS") else "FAIL"))
    b.p(table(["Pin", "Smallest", f">= {lmc:.3f}?", "Largest", f"<= {mmc:.3f}?", "Size verdict"], rows))
    b.p("Note: local sizes alone do not prove the envelope requirement. That is the next example.")

    b.begin("S02-E2", "Pin: Rule #1 envelope check", "s02_e2_pin_envelope.csv", 12)
    b.p(f"Rule #1 in our own words: the surface of a regular feature of size must not go outside a perfect-form boundary at "
        f"maximum material size. For the pin this boundary is a perfect cylinder of diameter {mmc:.3f} mm over the full "
        f"{S['pin_length']:g} mm length. A bent pin needs a larger cylinder than its local size. The data give the smallest "
        "and largest local size and the bow of the axis (the diameter of the zone that holds the axis). From these the "
        "learner can bound the envelope size (the smallest perfect cylinder that holds the pin) without knowing where "
        "along the pin the large and small sections are:")
    b.p("- upper value (worst case) = D_max + bow;\n- lower value (best case) = the larger of D_max and D_min + bow.\n\n"
        f"Decision: PASS is proven when the upper value <= {mmc:.3f}; FAIL is proven when the lower value > {mmc:.3f}; "
        "between the two, the readings cannot decide and a full-form GO ring gauge (or a CMM fit) is needed. "
        f"Size: D_min must be >= {lmc:.3f}. Bow that Rule #1 still allows at the largest size = {mmc:.3f} - D_max.")
    b.show("s02_e2_pin_envelope.csv")
    rows = []
    for r in b.read("s02_e2_pin_envelope.csv"):
        pin, lo, hi, bow = r["pin"], float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["axis_bow_dia_mm"])
        oks, *_ = b.judge(f"{pin} smallest", lo, lmc, "min", mmc - lmc)
        b.judge(f"{pin} largest", hi, mmc, "max", mmc - lmc)
        up, low = hi + bow, max(hi, lo + bow)
        tv = b.bound_verdict(f"{pin} envelope", low, up, mmc, "max", mmc - lmc)
        rows.append((pin, word(oks and hi <= mmc),
                     f"{mmc:.3f} - {hi:.3f} = " + b.num(f"pin {pin} bow allowed by Rule #1", mmc - hi, "maximum material size - largest local size"),
                     f"{hi:.3f} + {bow:.3f} = " + b.num(f"pin {pin} envelope, upper value", up, "D_max + bow"),
                     f"max({hi:.3f}, {lo:.3f} + {bow:.3f}) = " + b.num(f"pin {pin} envelope, lower value", low, "max(D_max, D_min + bow)"),
                     tv))
    b.p(table(["Pin", "Local sizes in limits?", "Bow allowed", "Envelope, upper value", "Envelope, lower value", f"Envelope <= {mmc:.3f}?"], rows))
    b.p("Reading the table: a pin can have every local size in limits and still fail Rule #1. The closer the pin is to "
        "maximum material size, the less bow it may have; at maximum material size it must be perfectly straight.")

    blo, bhi = S["pinbore_min"], S["pinbore_max"]
    b.begin("S02-E3", "Mating bore: Rule #1 envelope check and the fit", "s02_e3_bore_envelope.csv", 12)
    b.p(f"Mating bore diameter 12 H7, limits {blo:.3f} to {bhi:.3f} mm (family file). For a hole, maximum material size is "
        f"the smallest size, {blo:.3f} mm. The perfect-form boundary is a perfect pin of diameter {blo:.3f} mm that must enter "
        "the full depth. The envelope size of the bore is the largest perfect pin that enters. Bounds, as for the pin:")
    b.p("- lower value (worst case) = D_min - bow;\n- upper value (best case) = the smaller of D_min and D_max - bow.\n\n"
        f"Decision: PASS is proven when the lower value >= {blo:.3f}; FAIL is proven when the upper value < {blo:.3f}. "
        f"Size: D_max must be <= {bhi:.3f} (least material size).")
    b.show("s02_e3_bore_envelope.csv")
    rows = []
    for r in b.read("s02_e3_bore_envelope.csv"):
        bo, lo, hi, bow = r["bore"], float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["axis_bow_dia_mm"])
        ts = b.verdict(f"{bo} largest", hi, bhi, "max", bhi - blo)
        low, up = lo - bow, min(lo, hi - bow)
        tv = b.bound_verdict(f"{bo} envelope", low, up, blo, "min", bhi - blo)
        rows.append((bo, f"{hi:.3f}", ts,
                     f"{lo:.3f} - {bow:.3f} = " + b.num(f"bore {bo} envelope, lower value", low, "D_min - bow"),
                     f"min({lo:.3f}, {hi:.3f} - {bow:.3f}) = " + b.num(f"bore {bo} envelope, upper value", up, "min(D_min, D_max - bow)"),
                     tv, "PASS" if ts.startswith("PASS") and tv.startswith("PASS") else "FAIL"))
    b.p(table(["Bore", "Largest local size", f"<= {bhi:.3f}?", "Envelope, lower value", "Envelope, upper value",
               f"Envelope >= {blo:.3f}?", "Verdict"], rows))
    b.p("The fit that Rule #1 protects: smallest clearance = bore at maximum material - pin at maximum material = "
        f"{blo:.3f} - {mmc:.3f} = " + b.num("smallest clearance of the pin fit", blo - mmc, "bore smallest limit - pin largest limit")
        + f" mm. Largest clearance = {bhi:.3f} - {lmc:.3f} = "
        + b.num("largest clearance of the pin fit", bhi - lmc, "bore largest limit - pin smallest limit")
        + " mm. Because both envelopes are perfect at maximum material size, a pin and a bore that both pass always assemble.")
    s02_v03(b)


# ----------------------------------------------------------------------------
# v0.3: new S02 lesson cases. Written in the course words: "bend" (the diameter
# of the thinnest straight tube that holds the centre line) and "size at MMC".
def limits_for(S, kind):
    """(size at LMC, size at MMC, external?) for each kind of feature of size."""
    if kind == "pin":
        return S["pin_min"], S["pin_max"], True
    if kind == "pilot":
        return S["pilot_min"], S["pilot_max"], True
    return S["pinbore_max"], S["pinbore_min"], False


def lim(lmc, mmc, v):
    """Display a limit as a member of its limit pair (matching decimals)."""
    a, b_ = sz(min(lmc, mmc)), sz(max(lmc, mmc))
    return a if abs(v - min(lmc, mmc)) < 1e-9 else b_


def envelope(external, lo, hi, bend):
    """(lower value, upper value) of the envelope size from D_min, D_max and bend."""
    if external:
        return max(hi, lo + bend), hi + bend
    return lo - bend, min(lo, hi - bend)


def s02_v03(b):
    S = b.spec
    lab = {r["case"]: r for r in b.read("s02_case_labels.csv")}
    b.begin("S02-E4", "New S02 lesson cases: grey zone, safe bend, a bore and a flange pilot",
            "s02_e4_new_envelope_cases.csv", 12, seeded=False)
    b.p("New in v0.3. Bend is the diameter of the thinnest straight tube that holds the whole centre line (a zone width, "
        "not a deflection). For a pin or the flange pilot (external): lower value = the larger of D_max and D_min + bend; "
        "upper value = D_max + bend. For a bore (internal, the mirror): lower value = D_min - bend; upper value = the "
        "smaller of D_min and D_max - bend. Pass is proven when the bound on the safe side clears the size at MMC; fail is "
        "proven when the other bound is beyond it; otherwise the readings cannot decide (grey zone). A grey-zone case is "
        "not a fail: it needs a better check (a full-form gauge or a CMM fit). Safe bend = how much bend the size at MMC "
        "still allows at the largest local size of a pin (smallest of a bore). Displayed values follow the course number "
        "rule: no trailing zeros, except that a limit pair keeps matching decimals.")
    b.show("s02_e4_new_envelope_cases.csv")
    rows = []
    for r in b.read("s02_e4_new_envelope_cases.csv"):
        c, kind = r["case"], r["kind"]
        lo, hi, bend = float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["bend_dia_mm"])
        lmc, mmc, ext = limits_for(S, kind)
        band = abs(mmc - lmc)
        pa, pb = sz(min(lmc, mmc)), sz(max(lmc, mmc))
        if ext:
            t1 = b.verdict(f"{c} smallest", lo, lmc, "min", band)
            t2 = b.verdict(f"{c} largest", hi, mmc, "max", band)
            safe = b.num(f"{c} safe bend at the largest local size", mmc - hi, "size at MMC - D_max", shown=disp(mmc - hi))
            safe = f"{lim(lmc, mmc, mmc)} - {sz(hi)} = " + safe
        else:
            t1 = b.verdict(f"{c} largest", hi, lmc, "max", band)
            t2 = b.verdict(f"{c} smallest", lo, mmc, "min", band)
            safe = b.num(f"{c} safe bend at the smallest local size", lo - mmc, "D_min - size at MMC", shown=disp(lo - mmc))
            safe = f"{sz(lo)} - {lim(lmc, mmc, mmc)} = " + safe
        low, up = envelope(ext, lo, hi, bend)
        if ext:
            fl = f"max({sz(hi)}, {sz(lo)} + {disp(bend)}) = "
            fu = f"{sz(hi)} + {disp(bend)} = "
        else:
            fl = f"{sz(lo)} - {disp(bend)} = "
            fu = f"min({sz(lo)}, {sz(hi)} - {disp(bend)}) = "
        nl = b.num(f"{c} envelope, lower value", low, "max(D_max, D_min + bend)" if ext else "D_min - bend", shown=sz(low))
        nu = b.num(f"{c} envelope, upper value", up, "D_max + bend" if ext else "min(D_min, D_max - bend)", shown=sz(up))
        tv = b.bound_verdict(f"{c} envelope", low, up, mmc, "max" if ext else "min", band)
        rows.append((c, lab[c]["spoken"], f"{pa} / {pb}", t1 + "; " + t2, safe, fl + nl, fu + nu, tv))
    b.p(table(["Case", "Spoken", "Limits", "Local sizes", "Safe bend", "Envelope, lower value", "Envelope, upper value",
               "Envelope verdict"], rows))
    b.p("Grey zone in words: for the grey-zone cases the size at MMC lies between the lower and the upper value, so the "
        "readings can neither prove a pass nor a fail.")

    lmc, mmc = S["pin_min"], S["pin_max"]
    b.begin("S02-E5", "S02 quiz values and case counts", "s02_e5_quiz_values.csv", 1, seeded=False)
    b.p("New in v0.3. Quiz values that the S02 lessons speak, and the counts for the S02.4 answer table (twelve cases: "
        "pins P1 to P3 from S02-E1, pins Q1 to Q4 from S02-E2, Q5 from S02-E4, bores R1 to R4 from S02-E3).")
    b.show("s02_e5_quiz_values.csv")
    q = {r["case"]: r for r in b.read("s02_e5_quiz_values.csv")}
    v = float(q["P4"]["value_mm"])
    pa, pb = sz(lmc), sz(mmc)
    t1 = b.verdict("P4 smallest", v, lmc, "min", mmc - lmc)
    t2 = b.verdict("P4 largest", v, mmc, "max", mmc - lmc)
    b.p(f"P4 (one reading): " + b.num("P4 quiz reading", v, "reading from the data file", shown=sz(v))
        + f" against {pa} / {pb}: >= {pa}? {t1}; <= {pb}? {t2}.")
    b.p("Pin size room = size at MMC - other limit = " + f"{pb} - {pa} = "
        + b.num("pin size room", mmc - lmc, "pin_max - pin_min", shown=disp(mmc - lmc))
        + ". Safe bend of a pin at the size at MMC = " + f"{pb} - {pb} = "
        + b.num("pin safe bend at the size at MMC", mmc - mmc, "pin_max - pin_max", shown=disp(mmc - mmc)) + ".")
    x1, x2 = float(q["H1"]["value_mm"]), float(q["H2"]["value_mm"])
    g = float(q["H1"]["tol_plus_minus_mm"])
    assert g == float(q["H2"]["tol_plus_minus_mm"])
    smin, smax = (x2 - g) - (x1 + g), (x2 + g) - (x1 - g)
    sa, sb = pair(smin, smax, 2)
    b.p(f"Hole spacing (each hole positioned plus/minus {disp(g, 2)} from the same edge; Rule #1 does not control "
        "spacing): holes at " + b.num("mount hole 1 distance from the short edge", x1, "from the data file", shown=disp(x1, 2))
        + " and " + b.num("mount hole 2 distance from the short edge", x2, "from the data file", shown=disp(x2, 2))
        + f", each ±{disp(g, 2)}. Smallest spacing = ({disp(x2, 2)} - {disp(g, 2)}) - ({disp(x1, 2)} + {disp(g, 2)}) = "
        + b.num("smallest hole spacing", smin, "(x2 - tol) - (x1 + tol)", shown=sa)
        + f"; largest spacing = ({disp(x2, 2)} + {disp(g, 2)}) - ({disp(x1, 2)} - {disp(g, 2)}) = "
        + b.num("largest hole spacing", smax, "(x2 + tol) - (x1 - tol)", shown=sb) + ".")
    reg = {(r["case"], r["check"]): r for r in s02_register(b)}
    set12 = ["P1", "P2", "P3", "Q1", "Q2", "Q3", "Q4", "Q5", "R1", "R2", "R3", "R4"]
    size_ok = [c for c in set12 if all(r["verdict"] == "PASS" for (cc, ch), r in reg.items()
                                       if cc == c and ch in ("smallest", "largest"))]
    env = lambda cs, w: sum(1 for c in cs if reg[(c, "envelope")]["verdict"] == w)
    pins, bores = ["Q1", "Q2", "Q3", "Q4", "Q5"], ["R1", "R2", "R3", "R4"]
    b.p("Counts for the S02.4 answer table: cases = " + b.num("S02.4 answer table: cases", len(set12), "count", "count", 0)
        + "; size verdict PASS = " + b.num("S02.4: cases whose local sizes all pass", len(size_ok), "count", "count", 0)
        + "; pin envelope (Q1 to Q5) PASS = " + b.num("pins Q1 to Q5: envelope PASS", env(pins, "PASS"), "count", "count", 0)
        + ", FAIL = " + b.num("pins Q1 to Q5: envelope FAIL", env(pins, "FAIL"), "count", "count", 0)
        + ", cannot decide = " + b.num("pins Q1 to Q5: envelope cannot decide", env(pins, "CANNOT DECIDE"), "count", "count", 0)
        + "; bore envelope (R1 to R4) PASS = " + b.num("bores R1 to R4: envelope PASS", env(bores, "PASS"), "count", "count", 0)
        + ", FAIL = " + b.num("bores R1 to R4: envelope FAIL", env(bores, "FAIL"), "count", "count", 0)
        + ", cannot decide = " + b.num("bores R1 to R4: envelope cannot decide", env(bores, "CANNOT DECIDE"), "count", "count", 0)
        + ". Borderline checks among the twelve cases = "
        + b.num("S02.4 answer table: borderline checks", sum(1 for (c, ch), r in reg.items() if c in set12 and r["borderline"] == "yes"),
                "count of checks with margin <= max(0.002, 6 % of the size band)", "count", 0) + ".")


def s02_register(b):
    """Every S02 size and envelope check, recomputed from the CSV files (v0.3).
    Bore smallest-local-size checks are included (not in the v0.2 verdict table)."""
    S = b.spec
    lab = {r["case"]: r for r in b.read("s02_case_labels.csv")}
    cases = []
    for pin, rs in groups(b.read("s02_e1_pin_local_size.csv"), "pin").items():
        v = [float(r["local_dia_mm"]) for r in rs]
        cases.append((pin, "pin", min(v), max(v), None))
    for r in b.read("s02_e2_pin_envelope.csv"):
        cases.append((r["pin"], "pin", float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["axis_bow_dia_mm"])))
    for r in b.read("s02_e3_bore_envelope.csv"):
        cases.append((r["bore"], "bore", float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["axis_bow_dia_mm"])))
    for r in b.read("s02_e4_new_envelope_cases.csv"):
        cases.append((r["case"], r["kind"], float(r["min_local_dia_mm"]), float(r["max_local_dia_mm"]), float(r["bend_dia_mm"])))
    p4 = float({r["case"]: r for r in b.read("s02_e5_quiz_values.csv")}["P4"]["value_mm"])
    cases.append(("P4", "pin", p4, p4, None))
    out = []
    for c, kind, lo, hi, bend in cases:
        lmc, mmc, ext = limits_for(S, kind)
        band = abs(mmc - lmc)
        thr = max(BORDER_ABS, BORDER_REL * band) + EPS

        def add(check, limit, value, ok, margin, extra=""):
            out.append({"case": c, "spoken": lab[c]["spoken"], "kind": kind, "check": check,
                        "limit": lim(lmc, mmc, limit), "value": value, "verdict": ok, "margin": margin,
                        "borderline": "n/a" if margin is None else ("yes" if margin <= thr else "no"), "bounds": extra})
        if ext:
            add("smallest", lmc, sz(lo), "PASS" if lo >= lmc else "FAIL", abs(lo - lmc))
            add("largest", mmc, sz(hi), "PASS" if hi <= mmc else "FAIL", abs(hi - mmc))
        else:
            add("largest", lmc, sz(hi), "PASS" if hi <= lmc else "FAIL", abs(hi - lmc))
            add("smallest", mmc, sz(lo), "PASS" if lo >= mmc else "FAIL", abs(lo - mmc))
        if bend is None:
            continue
        low, up = envelope(ext, lo, hi, bend)
        bounds = f"{sz(low)} to {sz(up)}"
        if ext:
            if up <= mmc:
                add("envelope", mmc, f"upper {sz(up)}", "PASS", mmc - up, bounds)
            elif low > mmc:
                add("envelope", mmc, f"lower {sz(low)}", "FAIL", low - mmc, bounds)
            else:
                add("envelope", mmc, bounds, "CANNOT DECIDE", None, bounds)
        else:
            if low >= mmc:
                add("envelope", mmc, f"lower {sz(low)}", "PASS", low - mmc, bounds)
            elif up < mmc:
                add("envelope", mmc, f"upper {sz(up)}", "FAIL", mmc - up, bounds)
            else:
                add("envelope", mmc, bounds, "CANNOT DECIDE", None, bounds)
    return out


def s03(b):
    b.begin("S03-E1", "Read ten feature control frames", "s03_e1_ten_frames.csv", 0)
    b.p("Each frame is given as structured text: characteristic, diameter symbol (yes or no), tolerance, modifier, datum "
        "references in order. Read each one aloud from left to right, then say what it means in plain words. "
        "Tolerances are in mm. Values marked assumed are not in the family file (see the notes).")
    rows_in = b.read("s03_e1_ten_frames.csv")
    b.p(table(["Frame", "Part and feature", "Characteristic", "Dia. symbol", "Tolerance", "Modifier", "Datums", "Value source"],
              [(r["frame"], f"{r['part']}: {r['feature']}", r["characteristic"], r["diameter_symbol"], r["tolerance_mm"],
                r["modifier"], r["datum_refs"], r["value_source"]) for r in rows_in]))
    b.p("Worked answers:")
    order = ["primary", "secondary", "tertiary"]
    rows = []
    for r in rows_in:
        tol = float(r["tolerance_mm"])
        nd = len(r["tolerance_mm"].split(".")[-1])
        t = b.num(f"frame {r['frame']} tolerance ({r['characteristic']}, {r['part']})", tol, "read from the frame", "mm", nd)
        dia = "diameter " if r["diameter_symbol"] == "yes" else ""
        mod = ""
        ds = [d.strip() for d in r["datum_refs"].split(",")] if r["datum_refs"] != "none" else []
        dat = (", to " + ", ".join(f"{order[i]} datum {d}" for i, d in enumerate(ds))) if ds else ", no datum reference"
        aloud = f"{r['characteristic'].capitalize()}, {dia}{t} mm{mod}{dat}."
        mean = (f"{r['controlled_element'].capitalize()} must stay inside {r['zone_shape']}; {r['zone_relation']}. "
                f"Family of the characteristic: {r['family']}.")
        rows.append((r["frame"], aloud, mean))
    b.p(table(["Frame", "Read aloud", "Plain-words meaning"], rows))
    fam = {}
    for r in rows_in:
        fam[r["family"]] = fam.get(r["family"], 0) + 1
    b.p("Count by family: " + "; ".join(
        f"{k} " + b.num(f"frames in the {k} family", v, "count of frames", "count", 0) for k, v in fam.items())
        + ". The profile family has no frame in this set. " + rfs_sentence(rows_in))
    s03_v04(b)


# ----------------------------------------------------------------------------
# v0.4: S03 additions. Read-aloud, zone-kind and text-notation columns are
# derived here from the frame CSVs; nothing is typed per frame.
# v0.4.3: zone kind "two parallel planes" (was "two planes"; S03 blueprint v2, agreed by seat 16).
ZONE_KIND = [("two parallel planes", "two parallel planes"), ("a cylinder", "cylinder"),
             ("two concentric circles", "two circles"), ("two coaxial cylinders", "two cylinders"),
             ("a full indicator movement", "name only")]
MOD = {"MMC": ("Ⓜ", "maximum material condition"), "LMC": ("Ⓛ", "least material condition")}
NOTATION = re.compile(r"^\[[A-Z][a-z ]+( \| Ø?\d+(\.\d+)?( [ⓂⓁ])?)( \| [A-Z])*\]$")


def zone_kind(shape):
    for start, kind in ZONE_KIND:
        if shape.startswith(start):
            return kind
    raise ValueError(f"no zone kind for: {shape}")


def frame_display(r):
    """(read aloud, text notation) for one frame row; tolerance exactly as on the frame."""
    ch, tol = r["characteristic"].capitalize(), r["tolerance_mm"]
    dia = r["diameter_symbol"] == "yes"
    mod = r["modifier"] if r["modifier"] in MOD else None
    ds = [d.strip() for d in r["datum_refs"].split(",")] if r["datum_refs"] != "none" else []
    if not ds:
        dat = "no datum"
    elif len(ds) == 1:
        dat = f"to datum {ds[0]}"
    else:
        dat = "to datum " + ", ".join(ds[:-1]) + " and " + ds[-1]
    aloud = f"{ch}, {'diameter ' if dia else ''}{tol}{', ' + MOD[mod][1] if mod else ''}, {dat}"
    box = ("Ø" if dia else "") + tol + (" " + MOD[mod][0] if mod else "")
    return aloud, "[" + " | ".join([ch, box] + ds) + "]"


def s03_frames_all(b):
    return b.read("s03_e1_ten_frames.csv") + b.read("s03_e3_reading_frames.csv")


def s03_display_rows(b):
    """Table rows; the bar inside the text notation is escaped as \\| for the Markdown table only."""
    return [(r["frame"], r["characteristic"], r["family"] + (" (course 2)" if r["family"] in ("runout", "profile") else ""),
             zone_kind(r["zone_shape"]), frame_display(r)[0], frame_display(r)[1].replace("|", "\\|"),
             "reading only (course 2)" if r["modifier"] in MOD
             else ("RFS" if r["diameter_symbol"] == "yes" else "no modifier")) for r in s03_frames_all(b)]
# v0.4.1 (seat 16 P-1): RFS only for frames on a feature of size (diameter sign: frames 3, 4);
# frames on surfaces, edges or runout read "no modifier".


def s03_v04(b):
    b.begin("S03-E2", "Basic coordinates of the bracket mount holes", "s07_e2_bracket_position.csv", 0)
    b.p("New in v0.4. The true position of each mount hole is set by basic dimensions: exact values in a box, with no "
        "tolerance of their own; the allowed variation is in the position frame. x is from datum C, y is from datum B. "
        "Values are copied from the S07-E2 data file (one source), shown as on the drawing.")
    rows = []
    for r in b.read("s07_e2_bracket_position.csv"):
        x, y = float(r["basic_x_mm"]), float(r["basic_y_mm"])
        rows.append((r["hole"], b.num(f"mount hole {r['hole']} basic x from datum C", x, "S07-E2 basic_x_mm", shown=disp(x, 2)),
                     b.num(f"mount hole {r['hole']} basic y from datum B", y, "S07-E2 basic_y_mm", shown=disp(y, 2))))
    b.p(table(["Hole", "Basic x", "Basic y"], rows))

    b.begin("S03-E3", "Two reading-only modifier frames (course 2 badge)", "s03_e3_reading_frames.csv", 0)
    b.p("New in v0.4. Reading only: name the modifier, do not use it (course 2 teaches its use). The modifier sits only "
        "in the tolerance box, after the value; no frame here puts a modifier after a datum letter. Values marked "
        "assumed are not in the family file.")
    rows_in = b.read("s03_e3_reading_frames.csv")
    b.p(table(["Frame", "Part and feature", "Characteristic", "Dia. symbol", "Tolerance", "Modifier", "Datums", "Value source"],
              [(r["frame"], f"{r['part']}: {r['feature']}", r["characteristic"], r["diameter_symbol"], r["tolerance_mm"],
                r["modifier"], r["datum_refs"], r["value_source"]) for r in rows_in]))
    for r in rows_in:
        b.p(f"Frame {r['frame']} tolerance: " + b.num(f"frame {r['frame']} tolerance ({r['characteristic']}, {r['part']}, "
            f"{r['modifier']} modifier)", float(r["tolerance_mm"]), "read from the frame", shown=r["tolerance_mm"]) + " mm.")
    b.p("Display columns for all twelve frames (zone kind from the zone shape; read aloud in the spoken form; text "
        "notation for the portal):")
    b.p(table(["Frame", "Characteristic", "Group", "Zone kind", "Read aloud", "Text notation", "Material condition"],
              s03_display_rows(b)) + "\n\nIn the table the bar inside the text notation is escaped; the plain notation is "
        "listed in the Facts file.")


def s03_text_facts(b):
    """v0.4 Facts section: text rows (S03-T1) and the S03 frame display table."""
    ch = b.read("s03_t1_characteristics.csv")
    groups_ = {}
    for r in ch:
        groups_.setdefault(r["group"], []).append(r["characteristic"])
    c1 = sum(1 for r in ch if r["taught_in"] == "course 1")
    status = sorted({r["status"] for r in ch})
    t1 = (f"There are {len(ch)} geometric characteristics in {len(groups_)} groups: "
          + ", ".join(f"{g} ({len(v)})" for g, v in groups_.items())
          + f". Course 1 teaches {c1} of them (" + ", ".join(g for g in groups_ if all(
              r["taught_in"] == "course 1" for r in ch if r["group"] == g)) + "); course 2 teaches "
          + f"{len(ch) - c1} (" + ", ".join(g for g in groups_ if all(
              r["taught_in"] == "course 2" for r in ch if r["group"] == g)) + ").")
    return ("\n## Text facts (v0.4)\n\nText rows are not computed numbers; counts in them are computed from the data "
            "file. Use only with the status label.\n\n"
            + table(["Id", "Fact", "Status", "Source"],
                    [("S03-T1", t1, "; ".join(status), "s03_t1_characteristics.csv (seat 20 source check S3-1a, S3-1b)")])
            + "\n\n## S03 frame display (v0.4)\n\nFrames 1 to 10 from s03_e1_ten_frames.csv, frames 11 and 12 from "
            "s03_e3_reading_frames.csv. Tolerances exactly as on the frames. Frames 11 and 12 are reading only; the "
            "modifier sits only in the tolerance box.\n\n"
            + table(["Frame", "Characteristic", "Group", "Zone kind", "Read aloud", "Text notation", "Material condition"],
                    s03_display_rows(b))
            + "\n\nText notation, plain (copy from here; the table above escapes the bar):\n\n"
            + "\n".join(f"- Frame {r['frame']}: `{frame_display(r)[1]}`" for r in s03_frames_all(b)) + "\n")


def s03_v04_checks(b):
    problems = []
    for r in s03_frames_all(b):
        aloud, note = frame_display(r)
        if not NOTATION.match(note):
            problems.append(f"frame {r['frame']}: text notation {note} does not match the pattern")
        if any(m in r["datum_refs"] for m in ("MMC", "LMC", "Ⓜ", "Ⓛ")):
            problems.append(f"frame {r['frame']}: modifier after a datum letter (HELD)")
        if r["tolerance_mm"] != disp(float(r["tolerance_mm"]), 3):
            problems.append(f"frame {r['frame']}: tolerance {r['tolerance_mm']} has trailing zeros")
    rf = b.read("s03_e3_reading_frames.csv")
    if [r["frame"] for r in rf] != ["11", "12"] or sorted(r["modifier"] for r in rf) != ["LMC", "MMC"]:
        problems.append("reading frames are not 11 (MMC) and 12 (LMC)")
    ch = b.read("s03_t1_characteristics.csv")
    cnt = {}
    for r in ch:
        cnt[r["group"]] = cnt.get(r["group"], 0) + 1
    if len(ch) != 12 or cnt != {"form": 4, "profile": 2, "orientation": 3, "location": 1, "runout": 2}:
        problems.append(f"characteristics are not 12 in 5 groups: {cnt}")
    if len([f for f in b.facts if f[0].startswith("S03-E2-")]) != 8:
        problems.append("S03-E2 does not have 8 basic-coordinate rows")
    return problems


def rfs_sentence(rows_in):
    """v0.4.2 (seat 16 P-1, PMO ruling): RFS only for frames on a feature of size,
    found from the diameter_symbol column; numbers are counted, not typed."""
    words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
    fos = [r["frame"] for r in rows_in if r["diameter_symbol"] == "yes"]
    rest = len(rows_in) - len(fos)
    names = " and ".join([", ".join(fos[:-1]), fos[-1]]) if len(fos) > 1 else fos[0]
    return (f"Frames {names} control features of size and apply regardless of feature size (RFS); "
            f"the other {words[rest]} control surfaces and carry no modifier.")


def s04(b):
    S = b.spec
    b.begin("S04-E1", "A datum reference frame on the housing", "s04_e1_housing_drf.csv", 0)
    b.p(f"Housing block {S['housing_length']:g} x {S['housing_width']:g} x {S['housing_height']:g} mm (synthetic). A free part has "
        "6 degrees of freedom: 3 translations (x, y, z) and 3 rotations (u about x, v about y, w about z). Here z is "
        "normal to the mounting face, x runs along the length and y along the width. The table gives two possible "
        "schemes. Count what each datum stops, in order of precedence.")
    b.show("s04_e1_housing_drf.csv")
    b.p("Formula: degrees stopped by a datum = translations stopped + rotations stopped. "
        "Degrees left = degrees left before - degrees stopped. A complete frame leaves 0.")
    for scheme, rs in groups(b.read("s04_e1_housing_drf.csv"), "scheme").items():
        left, rows = 6, []
        for r in rs:
            nt, nr = len(r["translations_stopped"].split()), len(r["rotations_stopped"].split())
            before, left = left, left - nt - nr
            rows.append((r["datum"], r["datum_feature"], r["precedence"], r["translations_stopped"] or "none",
                         r["rotations_stopped"] or "none",
                         f"{nt} + {nr} = " + b.num(f"{scheme} scheme: degrees stopped by datum {r['datum']}", nt + nr,
                                                   "translations stopped + rotations stopped", "count", 0),
                         f"{before} - {nt + nr} = " + b.num(f"{scheme} scheme: degrees left after datum {r['datum']}", left,
                                                            "degrees left before - degrees stopped", "count", 0)))
        b.p(f"Scheme: {scheme}.")
        b.p(table(["Datum", "Datum feature", "Precedence", "Translations stopped", "Rotations stopped", "Stopped", "Left"], rows))
    b.p("Why the functional scheme: the housing sits on its mounting face (A, the largest stable contact, 3 points at least), "
        "the flange pilot centres in the bore (B, an axis square to A stops the two sliding directions), and a side face "
        "(C) only has to stop the turn about the bore axis. The three-plane scheme is the one already known from the "
        "bracket; there the secondary plane needs 2 contact points and the tertiary plane 1.")
    s04_v05(b)


# ----------------------------------------------------------------------------
# v0.5: S04 requests F1-F5, F7. Freedoms are counted by a rigid-body contact model
# (exact fractions): a contact at p with normal n is the row [n, p x n]; a datum stops
# the rank it adds to the rows of the earlier datums (same method as seat 16's test).
from fractions import Fraction as Fr

FREE_NAMES = {"t": "xyz", "r": "uvw"}   # translations x, y, z; rotations u (about x), v (about y), w (about z)


def _cross(a, c):
    return (a[1] * c[2] - a[2] * c[1], a[2] * c[0] - a[0] * c[2], a[0] * c[1] - a[1] * c[0])


def _row(p, n):
    p, n = tuple(Fr(str(v)) for v in p), tuple(Fr(str(v)) for v in n)
    return list(n) + list(_cross(p, n))


def _rref(rows, order=range(6)):
    M, piv, r = [x[:] for x in rows], [], 0
    for c in order:
        k = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                M[i] = [a - M[i][c] * q for a, q in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    return M[:r], piv


def _rank(rows):
    return len(_rref(rows)[1]) if rows else 0


def _free_names(rows):
    """Names of the freedoms still free: nullspace basis reduced with rotations first,
    a rotation named by its axis direction (u, v, w), a translation by its direction (x, y, z)."""
    if rows:
        M, piv = _rref(rows)
        free = [c for c in range(6) if c not in piv]
        null = []
        for f in free:
            v = [Fr(0)] * 6
            v[f] = Fr(1)
            for i, c in enumerate(piv):
                v[c] = -M[i][f]
            null.append(v)
    else:
        null = [[Fr(int(i == j)) for i in range(6)] for j in range(6)]
    if not null:
        return []
    N, piv = _rref(null, order=[3, 4, 5, 0, 1, 2])
    out = []
    for vec, c in zip(N, piv):
        if c >= 3:
            out.append(FREE_NAMES["r"][c - 3])
        else:
            out.append(FREE_NAMES["t"][c])
    return out


def _escapes(normals):
    """One-sided contacts in the plane: can the part slide out in some direction?"""
    cands = []
    for n in normals:
        cands += [(n[0], n[1]), (-n[0], -n[1]), (-n[1], n[0]), (n[1], -n[0])]
    cands += [(math.cos(2 * math.pi * k / 3600), math.sin(2 * math.pi * k / 3600)) for k in range(3600)]
    return any(all(n[0] * u[0] + n[1] * u[1] >= -1e-12 for n in normals) for u in cands
               if abs(u[0]) + abs(u[1]) > 0)


def dof_scheme(rs):
    """rs: contact rows of one scheme and frame order. Returns per datum (in order):
    datum, rows, stopped count, stopped names, left count, minimal (bool)."""
    out, cum, prev_names = [], [], _free_names([])
    for d in dict.fromkeys(r["datum"] for r in rs):
        cr = [r for r in rs if r["datum"] == d]
        pts = [((float(r["x_mm"]), float(r["y_mm"]), float(r["z_mm"])), (float(r["nx"]), float(r["ny"]), float(r["nz"])))
               for r in cr]
        new = [_row(p, n) for p, n in pts]
        before = _rank(cum)
        after = _rank(cum + new)
        names = _free_names(cum + new)
        stopped = sorted((x for x in prev_names if x not in names), key="xyzuvw".index) if after > before else []
        if cr[0]["simulator"] == "plane":
            minimal = all(_rank(cum + new[:i] + new[i + 1:]) < after for i in range(len(new))) if len(new) > 1 else after > before
        else:   # self-sizing simulator in the bore: one-sided wall contacts; every smaller set lets the part slide out
            nrm = [(n[0], n[1]) for _, n in pts]
            minimal = (not _escapes(nrm)) and all(_escapes(nrm[:i] + nrm[i + 1:]) for i in range(len(nrm)))
        out.append((d, cr, after - before, stopped, 6 - after, minimal))
        cum += new
        prev_names = names
    return out


def s04_v05(b):
    S = b.spec
    model = b.read("s04_e2_contact_model.csv")
    b.begin("S04-E2", "Contacts and freedoms: both housing schemes, frame order A, C, B, and a counter-example",
            "s04_e2_contact_model.csv", 0, seeded=False)
    b.p("New in v0.5. Freedoms are counted by a contact model: each contact point stops motion along its normal; a datum "
        "stops what it adds to the earlier datums, in precedence order. Minimum contact points = the least number of "
        "separate contacts between the datum feature and its simulator that stops the freedoms in that row, given the "
        "earlier datums (checked: with one contact fewer the row stops less, or, for the self-sizing simulator in the bore, the part can slide "
        "out). Names: x, y, z slides; u, v, w turns about x, y, z. The contact points are model positions, not "
        "drawing values.")
    for key, rs in groups(model, "scheme").items():
        for order, ro in groups(rs, "frame_order").items():
            res = dof_scheme(ro)
            rows = []
            for d, cr, st, names, left, minimal in res:
                tag = f"{key}, order {order}: datum {d}"
                rows.append((d, cr[0]["precedence"], cr[0]["datum_feature"], cr[0]["simulator"],
                             b.num(f"{tag}, minimum contact points", len(cr), "count of contacts in the model", "count", 0),
                             cr[0]["contact_condition"], " ".join(names) or "none",
                             b.num(f"{tag}, freedoms stopped", st, "rank added by the datum", "count", 0),
                             b.num(f"{tag}, freedoms left", left, "6 - total rank", "count", 0)))
            b.p(f"Scheme: {key}; frame order {order}.")
            b.p(table(["Datum", "Precedence", "Datum feature", "Simulator", "Min. contact points", "Contact condition",
                       "Stops", "Stopped", "Left"], rows))

    # F1
    sheet = {r["item"]: r["value"] for r in b.read("s01_e1_bracket_sheet.csv")}
    edge_datum = {sheet[f"datum feature {d}"]: d for d in "ABC"}
    b.begin("S04-E3", "The S01 two-set-up story under the datum reference frame A, B, C", "s04_e3_setup_edges.csv", 0,
            seeded=False)
    b.p("New in v0.5. The bracket frames read datum A, then B, then C (B the long edge, C the short edge, from the S01 "
        "sheet). The set-up that follows the frame order puts the secondary datum feature, B, against the fence and "
        "lets the tertiary, C, touch the stop. No verdict here: position is taught in S07.")
    setups = {r["setup"]: r for r in b.read("s04_e3_setup_edges.csv")}
    h3 = {r["hole"]: r for r in b.read("s01_e2_two_setups.csv")}["3"]
    rows = []
    for k, r in setups.items():
        order = "A, " + edge_datum[r["edge_against_fence"]] + ", " + edge_datum[r["edge_touching_stop"]]
        follows = order == "A, B, C"
        rows.append((k, r["edge_against_fence"], order, "yes" if follows else "no",
                     b.num(f"S01-E2 set-up {k}: hole 3 reading", float(h3[f"setup{k}_x_mm"]), "S01-E2 data", shown=sz(float(h3[f"setup{k}_x_mm"])))))
    b.p(table(["Set-up", "Edge against the fence", "Order used", "Follows A, B, C?", "Hole 3 reading"], rows))
    fol = [k for k, r in setups.items() if edge_datum[r["edge_against_fence"]] == "B"]
    b.p("The set-up that follows the frame: set-up " + b.num("S01-E2 set-up that follows A, B, C", int(fol[0]), "set-up with B against the fence", "count", 0) + ".")

    # F4
    w = b.read("s04_e4_width_feature.csv")[0]
    nom, tol = float(w["nominal_width_mm"]), float(w["plus_minus_mm"])
    b.begin("S04-E4", "A width feature of size: the bracket slot and its centre plane", "s04_e4_width_feature.csv", 0, seeded=False)
    b.p("New in v0.5 (assumed feature). A width gives a centre plane: the plane halfway between its two faces. "
        "Symmetric tolerance.")
    b.show("s04_e4_width_feature.csv")
    b.p(f"Width {disp(nom, 2)} ± {disp(tol, 2)}: limits " + b.num("slot width lower limit", nom - tol, "nominal - tolerance", shown=sz(nom - tol))
        + " to " + b.num("slot width upper limit", nom + tol, "nominal + tolerance", shown=sz(nom + tol))
        + "; centre plane at basic x = " + b.num("slot centre plane, basic x from datum C", float(w["centre_plane_basic_x_mm"]),
                                                "bracket length / 2", shown=disp(float(w["centre_plane_basic_x_mm"]), 2))
        + ", open at the " + w["open_at"] + ", depth " + b.num("slot depth", float(w["depth_mm"]), "from the data file", shown=disp(float(w["depth_mm"]), 2)) + ".")

    # F5
    tg = b.read("s04_e5_datum_targets.csv")
    b.begin("S04-E5", "Datum targets on the housing as cast", "s04_e5_datum_targets.csv", 0, seeded=False)
    b.p("New in v0.5 (assumed layout). Point targets, located by basic dimensions from the housing corner: A1 to A3 on "
        "the bottom face, B1 and B2 on the long side, C1 on the short side. The layout is checked with the contact model.")
    rows = []
    for r in tg:
        rows.append((r["target"], r["datum"], r["face"], r["kind"],
                     f"{r['basic_1_axis']} = " + b.num(f"target {r['target']} basic {r['basic_1_axis']}", float(r["basic_1_mm"]), "from the data file", shown=disp(float(r["basic_1_mm"]), 2)),
                     f"{r['basic_2_axis']} = " + b.num(f"target {r['target']} basic {r['basic_2_axis']}", float(r["basic_2_mm"]), "from the data file", shown=disp(float(r["basic_2_mm"]), 2))))
    b.p(table(["Target", "Datum", "Face", "Kind", "Basic 1", "Basic 2"], rows))
    normal = {"A": (0, 0, 1), "B": (0, 1, 0), "C": (1, 0, 0)}
    trs = []
    for r in tg:
        c = {"x_mm": 0.0, "y_mm": 0.0, "z_mm": 0.0}
        c[r["basic_1_axis"] + "_mm"], c[r["basic_2_axis"] + "_mm"] = float(r["basic_1_mm"]), float(r["basic_2_mm"])
        n = normal[r["datum"]]
        trs.append({"datum": r["datum"], "simulator": "plane", "x_mm": c["x_mm"], "y_mm": c["y_mm"], "z_mm": c["z_mm"],
                    "nx": n[0], "ny": n[1], "nz": n[2]})
    res = dof_scheme(trs)
    b.p("Targets per datum and freedoms stopped (contact model): " + "; ".join(
        f"{d}: " + b.num(f"datum {d} targets", len(cr), "count of targets", "count", 0) + (" target stops " if len(cr) == 1 else " targets stop ")
        + b.num(f"datum {d} targets: freedoms stopped", st, "rank added", "count", 0) + f" ({' '.join(nm)})"
        for d, cr, st, nm, left, mn in res) + ".")

    # F7
    th = b.read("s04_e6_tapped_hole_face.csv")[0]
    b.begin("S04-E6", "The face of the housing tapped holes", "s04_e6_tapped_hole_face.csv", 0, seeded=False)
    b.p("New in v0.5. " + b.num("housing tapped holes", int(th["holes"]), "family housing_tapped_n", "count", 0)
        + f" tapped holes {th['thread']} on PCD " + b.num("housing tapped-hole PCD", float(th["pcd_mm"]), "family housing_pcd", shown=disp(float(th["pcd_mm"]), 2))
        + f", on the {th['face']}, PCD centred on the {th['pcd_centre']}. Source: {th['value_source']}.")


def s04_v05_checks(b):
    problems = []
    model = b.read("s04_e2_contact_model.csv")
    res = {(k, o): dof_scheme(ro) for k, rs in groups(model, "scheme").items() for o, ro in groups(rs, "frame_order").items()}
    # the model agrees with the v0.2 S04-E1 rows (stopped freedoms per datum)
    e1 = groups(b.read("s04_e1_housing_drf.csv"), "scheme")
    for scheme in ("functional", "three planes"):
        got = {d: sorted(nm) for d, cr, st, nm, left, mn in res[(scheme, "A B C")]}
        for r in e1[scheme]:
            want = sorted((r["translations_stopped"] + " " + r["rotations_stopped"]).split())
            if got[r["datum"]] != want:
                problems.append(f"S04 model {scheme} datum {r['datum']}: {got[r['datum']]} differs from S04-E1 {want}")
    want = {("functional", "A B C"): [3, 2, 1], ("three planes", "A B C"): [3, 2, 1], ("three planes", "A C B"): [3, 2, 1],
            ("functional, C on the bore-axis line (counter-example)", "A B C"): [3, 2, 0]}
    for k, v in want.items():
        if [st for _, _, st, _, _, _ in res[k]] != v:
            problems.append(f"S04 model {k}: stops {[st for _, _, st, _, _, _ in res[k]]}, expected {v}")
    acb = {d: sorted(nm) for d, cr, st, nm, left, mn in res[("three planes", "A C B")]}
    if acb != {"A": ["u", "v", "z"], "C": ["w", "x"], "B": ["y"]}:
        problems.append(f"F2 frame order A, C, B: {acb}")
    for k, rr in res.items():
        if "counter-example" in k[0]:
            continue
        for d, cr, st, nm, left, mn in rr:
            if not mn:
                problems.append(f"S04 model {k} datum {d}: contact count is not minimal")
    mins = {(k[0], d): len(cr) for k, rr in res.items() for d, cr, *_ in rr if k[1] == "A B C"}
    if [mins[("functional", d)] for d in "ABC"] != [3, 3, 1] or [mins[("three planes", d)] for d in "ABC"] != [3, 2, 1]:
        problems.append("F3 minimum contact points are not 3, 3, 1 (functional) and 3, 2, 1 (three planes)")
    w = b.read("s04_e4_width_feature.csv")[0]
    if not w["plus_minus_mm"] or float(w["plus_minus_mm"]) <= 0:
        problems.append("F4 width tolerance is not symmetric plus/minus")
    tg = b.read("s04_e5_datum_targets.csv")
    if [sum(1 for r in tg if r["datum"] == d) for d in "ABC"] != [3, 2, 1]:
        problems.append("F5 targets are not 3, 2, 1")
    return problems


def weekend_dates(outs):
    """Any date written in the outputs must fall on a Saturday or a Sunday."""
    import datetime
    mon = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
    bad = []
    for txt in outs.values():
        for d, m, y in re.findall(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (20\d\d)\b", txt):
            if datetime.date(int(y), mon[m], int(d)).weekday() < 5:
                bad.append(f"date {d} {m} {y} is not on a weekend")
    return bad


CAVEAT = ("Hand methods give bounds, not the exact form value: the upper value can only overstate (for the points "
          "measured), the lower value can only understate. PASS is proven when the upper value is within the tolerance; "
          "FAIL is proven when the lower value is outside it; in between, the part needs a full evaluation (for example by software). "
          "A few points can also miss the highest or lowest spot of the real surface.")


def s05(b):
    S = b.spec
    tol = S["flatness_A"]
    b.begin("S05-E1", "Flatness of the bracket mounting face", "s05_e1_flatness.csv", 12)
    b.p(f"Flatness tolerance {tol:g} mm on datum feature A of the bracket (family file). Zone: two parallel planes {tol:g} mm "
        "apart, free to tilt; the whole surface must lie between them. Set-up: the bracket rests on three adjustable "
        "supports and is roughly levelled, then a dial indicator, zeroed on point 1, is read at 6 points (x, y in mm). "
        "Point 5 is the centre of the four corners; point 6 is the middle of the edge from point 1 to point 2. Two synthetic parts.")
    b.p(CAVEAT)
    b.show("s05_e1_flatness.csv")
    b.p(f"Upper value = highest reading - lowest reading (the levelled plane is one allowed orientation of the zone). "
        "Lower value = the largest of: |r5 - (r1 + r3)/2|, |r5 - (r2 + r4)/2|, |(r1 + r3)/2 - (r2 + r4)/2|, |r6 - (r1 + r2)/2|. "
        "Why: a tilt of the plane changes a midpoint reading by exactly the mean of the two end readings, so these "
        f"differences do not depend on the levelling and cannot exceed the true flatness. Tolerance {tol:g}.")
    rows = []
    for part, rs in groups(b.read("s05_e1_flatness.csv"), "part").items():
        r = {int(q["point"]): float(q["reading_mm"]) for q in rs}
        v = list(r.values())
        up = max(v) - min(v)
        cands = [abs(r[5] - (r[1] + r[3]) / 2), abs(r[5] - (r[2] + r[4]) / 2),
                 abs((r[1] + r[3]) / 2 - (r[2] + r[4]) / 2), abs(r[6] - (r[1] + r[2]) / 2)]
        low = max(cands)
        rows.append((part, f"{max(v):+.3f} - ({min(v):+.3f}) = " + b.num(f"part {part} flatness, upper value", up, "highest - lowest reading"),
                     ", ".join(f"{c:.4f}" for c in cands) + " -> " + b.num(f"part {part} flatness, lower value", low,
                                                                             "largest of the four midpoint differences", "mm", 4),
                     b.bound_verdict(f"{part} flatness", low, up, tol, "max", tol)))
    b.p(table(["Part", "Upper value", "Four midpoint differences -> lower value", "Verdict"], rows))

    tol = S["pin_straightness_surface"]
    b.begin("S05-E2", "Straightness of a surface line element on the pin", "s05_e2_straightness_surface.csv", 12)
    b.p(f"Straightness tolerance {tol:g} mm on the pin surface (assumed value; S05-E2 and S05-E3 are two alternative drawings "
        f"of the pin, not one drawing). Zone: for each line element along the pin, two parallel straight lines {tol:g} mm apart. "
        "Set-up: the pin is held still and an indicator travels along one line element, parallel to the pin. Two line "
        "elements (0 and 90 degrees), 6 stations each. The readings include a tilt of the set-up, which is removed with a "
        "line through the first and last reading.")
    b.p(CAVEAT)
    b.show("s05_e2_straightness_surface.csv")
    b.p("Formulas: line value at a station = r_first + (r_last - r_first) x (x - x_first) / (x_last - x_first). "
        "Corrected value = reading - line value. Upper value = highest corrected - lowest corrected. "
        "Lower value: take any three stations a < m < b; the height of station m above (or below) the straight line through "
        "stations a and b cannot exceed the true straightness; use the three stations that give the largest height. "
        f"Tolerance {tol:g}. The feature passes only if every line element passes.")
    allok = True
    for line, rs in groups(b.read("s05_e2_straightness_surface.csv"), "line_element").items():
        x = [float(r["station_x_mm"]) for r in rs]
        v = [float(r["reading_mm"]) for r in rs]
        rows, corr = [], []
        for xi, vi in zip(x, v):
            lv = v[0] + (v[-1] - v[0]) * (xi - x[0]) / (x[-1] - x[0])
            corr.append(vi - lv)
            rows.append((f"{xi:g}", f"{vi:+.3f}", f"{lv:+.4f}", f"{vi - lv:+.4f}"))
        up = max(corr) - min(corr)
        best = (0.0, 0, 1, 2)
        n = len(x)
        for a in range(n):
            for m in range(a + 1, n):
                for c in range(m + 1, n):
                    h = abs(v[m] - (v[a] + (v[c] - v[a]) * (x[m] - x[a]) / (x[c] - x[a])))
                    if h > best[0] + EPS:
                        best = (h, a, m, c)
        h, a, m, c = best
        b.p(f"Line element {line}: slope of the end-point line = ({v[-1]:+.3f} - ({v[0]:+.3f})) / ({x[-1]:g} - {x[0]:g}) = "
            + b.num(f"line element {line}: slope of end-point line", (v[-1] - v[0]) / (x[-1] - x[0]),
                    "(last reading - first reading) / (last station - first station)", "mm per mm", 5))
        b.p(table(["Station x", "Reading", "Line value", "Corrected"], rows))
        tv = b.bound_verdict(f"line {line}", h, up, tol, "max", tol)
        allok = allok and tv.startswith("PASS")
        b.p(f"Upper value = {max(corr):+.4f} - ({min(corr):+.4f}) = "
            + b.num(f"line element {line}: straightness, upper value", up, "highest corrected - lowest corrected", "mm", 4)
            + f". Lower value: station {x[m]:g} against the line through stations {x[a]:g} and {x[c]:g}: "
            f"{v[m]:+.3f} - ({v[a]:+.3f} + ({v[c]:+.3f} - ({v[a]:+.3f})) x ({x[m]:g} - {x[a]:g}) / ({x[c]:g} - {x[a]:g})) = "
            + b.num(f"line element {line}: straightness, lower value", h, "largest height of a station above the line through two outer stations", "mm", 4)
            + f". Verdict: {tv}.")
    b.p(f"Feature verdict (both line elements): {word(allok)}.")

    tol = S["pin_straightness_dml"]
    b.begin("S05-E3", "Straightness of the derived median line of the pin", "s05_e3_straightness_median_line.csv", 12)
    b.p(f"Straightness tolerance diameter {tol:g} mm, attached to the size dimension of the pin (assumed value). Zone: a "
        f"cylinder of diameter {tol:g} mm, free in location and direction, that must contain the derived median line (the "
        "line through the centres of the cross-sections). Data: centre of the cross-section at 3 stations, in y and z, "
        f"measured from the straight line that joins the centres of the two end sections (stations 0 and {S['pin_length']:g} mm, "
        "both zero by definition). Two synthetic pins.")
    b.p(CAVEAT)
    b.show("s05_e3_straightness_median_line.csv")
    b.p("Formulas: radial offset r = sqrt(y^2 + z^2) at each station. Upper value = 2 x largest r (a cylinder centred on the "
        "end-to-end line, of that diameter, holds every centre). Lower value = largest r (the two end centres and that "
        "station lie in one plane; no cylinder narrower than the height of that triangle can hold all three). "
        f"Tolerance {tol:g}.")
    for pin, rs in groups(b.read("s05_e3_straightness_median_line.csv"), "pin").items():
        rows, rr = [], []
        for r in rs:
            y, z = float(r["centre_y_mm"]), float(r["centre_z_mm"])
            rad = math.hypot(y, z)
            rr.append(rad)
            rows.append((r["station_x_mm"], f"{y:+.4f}", f"{z:+.4f}", f"sqrt({y * y:.8f} + {z * z:.8f}) = "
                         + b.num(f"pin {pin} station {r['station_x_mm']}: radial offset", rad, "sqrt(y^2 + z^2)", "mm", 5)))
        b.p(f"Pin {pin}:")
        b.p(table(["Station x", "y", "z", "Radial offset r"], rows))
        up, low = 2 * max(rr), max(rr)
        b.p(f"Upper value = 2 x {max(rr):.5f} = " + b.num(f"pin {pin}: median line straightness, upper value", up, "2 x largest radial offset", "mm", 5)
            + f"; lower value = " + b.num(f"pin {pin}: median line straightness, lower value", low, "largest radial offset", "mm", 5)
            + ". Verdict: " + b.bound_verdict(f"{pin} median line", low, up, tol, "max", tol) + ".")
    mmc = S["pin_max"]
    b.p("What this control changes: with straightness on the derived median line, perfect form at maximum material size "
        f"is no longer required. The pin may then need a boundary of {mmc:.3f} + {tol:.3f} = "
        + b.num("pin boundary with median line straightness (not used: D-C1-05 / S5-4b HELD)", mmc + tol,
                "largest pin limit + straightness tolerance")
        + f" mm, which is still smaller than the smallest bore, {S['pinbore_min']:.3f} mm. [Not used in the course: "
        "D-C1-05 / S5-4b HELD.]")

    tol = S["pilot_circularity"]
    b.begin("S05-E4", "Circularity of the flange pilot", "s05_e4_circularity.csv", 12)
    b.p(f"Circularity tolerance {tol:g} mm on the flange pilot, diameter 40 g6 (assumed value). Zone: in each cross-section, "
        f"two concentric circles {tol:g} mm apart in radius, centre free. Data: radial deviation from a reference circle at 6 "
        "angles, one cross-section per part, on a rotary table. Two synthetic parts.")
    b.p(CAVEAT)
    b.show("s05_e4_circularity.csv")
    b.p("Formulas: upper value = largest - smallest radial deviation (the table centre is one allowed centre). "
        "Two-point diameter change at angle a = r(a) + r(a + 180); a shift of the centre does not change it. "
        "Lower value = (largest - smallest of the three two-point diameter changes) / 2. "
        f"Tolerance {tol:g}.")
    rows = []
    for part, rs in groups(b.read("s05_e4_circularity.csv"), "part").items():
        d = {int(r["angle_deg"]): float(r["radial_dev_mm"]) for r in rs}
        v = list(d.values())
        up = max(v) - min(v)
        dd = [d[a] + d[a + 180] for a in (0, 60, 120)]
        low = (max(dd) - min(dd)) / 2
        rows.append((part, f"{max(v):+.3f} - ({min(v):+.3f}) = " + b.num(f"part {part} circularity, upper value", up, "largest - smallest radial deviation"),
                     ", ".join(f"{q:+.3f}" for q in dd),
                     f"({max(dd):+.3f} - ({min(dd):+.3f})) / 2 = " + b.num(f"part {part} circularity, lower value", low,
                                                                         "(largest - smallest two-point diameter change) / 2", "mm", 4),
                     b.bound_verdict(f"{part} circularity", low, up, tol, "max", tol)))
    b.p(table(["Part", "Upper value", "Diameter changes at 0, 60, 120 deg", "Lower value", "Verdict"], rows))

    tol = S["bore_cylindricity"]
    b.begin("S05-E5", "Cylindricity of the housing bore", "s05_e5_cylindricity.csv", 12)
    b.p(f"Cylindricity tolerance {tol:g} mm on the housing bore, diameter 40 H7 (assumed value). Zone: two coaxial cylinders "
        f"{tol:g} mm apart in radius, axis free; the whole bore surface must lie between them. Data: radial deviation from one "
        "common reference axis at 3 depths and 4 angles. One synthetic bore.")
    b.p(CAVEAT)
    b.show("s05_e5_cylindricity.csv")
    b.p("Formulas: range in one section = largest - smallest radial deviation in that section. Upper value = largest - smallest "
        "of all readings together. Two-point diameter change = r(a) + r(a + 180) in one section; it does not depend on where "
        "the axis is. Lower value = (largest - smallest of all six diameter changes) / 2, because both zone cylinders have "
        f"the same diameter at every depth. Tolerance {tol:g}.")
    rows, allv, dd = [], [], []
    for z, rs in groups(b.read("s05_e5_cylindricity.csv"), "section_depth_mm").items():
        d = {int(r["angle_deg"]): float(r["radial_dev_mm"]) for r in rs}
        v = list(d.values())
        allv += v
        pair = [d[0] + d[180], d[90] + d[270]]
        dd += pair
        rows.append((z, f"{max(v):+.3f} - ({min(v):+.3f}) = "
                     + b.num(f"section at depth {z}: range", max(v) - min(v), "largest - smallest in the section"),
                     f"{pair[0]:+.3f}, {pair[1]:+.3f}"))
    b.p(table(["Depth", "Range in the section", "Diameter changes at 0 and 90 deg"], rows))
    up, low = max(allv) - min(allv), (max(dd) - min(dd)) / 2
    b.p(f"Upper value = {max(allv):+.3f} - ({min(allv):+.3f}) = " + b.num("bore cylindricity, upper value", up, "largest - smallest of all readings")
        + f"; lower value = ({max(dd):+.3f} - ({min(dd):+.3f})) / 2 = "
        + b.num("bore cylindricity, lower value", low, "(largest - smallest two-point diameter change) / 2", "mm", 4)
        + ". Verdict: " + b.bound_verdict("bore cylindricity", low, up, tol, "max", tol)
        + ". Each section on its own is round enough, but the bore gets wider with depth (taper), and cylindricity sees that.")
    s05_v06(b)


# ----------------------------------------------------------------------------
# v0.6: S05 new cases and the form values by code (form_fit.py: minimum zone by linear
# programming, least squares by fit). Hand values use the course formulas.
BORDER20 = 0.2   # seat 18: a form case within 20 % of its tolerance is flagged borderline


def fv(v):
    """Display of a computed form value: at most 4 decimals, no trailing zeros."""
    return disp(v, 4)


def s05_sets(b):
    """Every S05 data set as (id, control, tol, kind, payload, instrument). payload is what
    form_values() needs. v0.2 data and v0.6 data alike."""
    S = b.spec
    ins = {r["data_file"]: f"{r['instrument']}, resolution {r['resolution_mm']}" for r in b.read("s05_instruments.csv")}
    fpts = [(10, 10), (110, 10), (110, 70), (10, 70), (60, 40), (60, 10)]
    out = []
    for fname, key in (("s05_e1_flatness.csv", "part"), ("s05_e6_flatness_practice.csv", "part"), ("s05_e11_h1_flatness.csv", "case")):
        for part, rs in groups(b.read(fname), key).items():
            r = [float(q["reading_mm"]) for q in sorted(rs, key=lambda q: int(q["point"]))]
            out.append((part, "flatness", S["flatness_A"], "plane", (fpts, r), rs[0].get("instrument") or ins[fname], fname))
    for fname, key in (("s05_e2_straightness_surface.csv", "line_element"), ("s05_e7_line_element_practice.csv", "line_element"),
                       ("s05_e13_h3_line_element.csv", "case")):
        for line, rs in groups(b.read(fname), key).items():
            x = [float(q["station_x_mm"]) for q in rs]
            r = [float(q["reading_mm"]) for q in rs]
            out.append((("line " + line) if key == "line_element" else line, "surface straightness", S["pin_straightness_surface"],
                        "line", (x, r), rs[0].get("instrument") or ins[fname], fname))
    L = S["pin_length"]
    for pin, rs in groups(b.read("s05_e3_straightness_median_line.csv"), "pin").items():
        x = [0.0] + [float(q["station_x_mm"]) for q in rs] + [L]
        y = [0.0] + [float(q["centre_y_mm"]) for q in rs] + [0.0]
        z = [0.0] + [float(q["centre_z_mm"]) for q in rs] + [0.0]
        out.append((pin + " (S05-E3, end centres 0 by definition)", "median-line straightness", S["pin_straightness_dml"],
                    "tube", (x, y, z), ins["s05_e3_straightness_median_line.csv"], "s05_e3_straightness_median_line.csv"))
    for fname in ("s05_e9_median_line_raw.csv", "s05_e10_median_line_tilted.csv"):
        for pin, rs in groups(b.read(fname), "pin").items():
            x = [float(q["station_x_mm"]) for q in rs]
            y = [float(q["centre_y_mm"]) for q in rs]
            z = [float(q["centre_z_mm"]) for q in rs]
            out.append((pin + " (raw centres)", "median-line straightness", S["pin_straightness_dml"], "tube", (x, y, z),
                        rs[0]["instrument"], fname))
    for fname, key in (("s05_e4_circularity.csv", "part"), ("s05_e8_circularity_two_methods.csv", "part"),
                       ("s05_e12_h2_circularity.csv", "case")):
        for part, rs in groups(b.read(fname), key).items():
            a = [(float(q["angle_deg"]),) for q in rs]
            r = [float(q["radial_dev_mm"]) for q in rs]
            out.append((part, "circularity", S["pilot_circularity"], "circle", (a, r), rs[0].get("instrument") or ins[fname], fname))
    for fname, key in (("s05_e5_cylindricity.csv", None), ("s05_e14_h4_cylindricity.csv", "case")):
        rs = b.read(fname)
        pts = [(float(q["section_depth_mm"]), float(q["angle_deg"])) for q in rs]
        r = [float(q["radial_dev_mm"]) for q in rs]
        out.append(("bore" if key is None else rs[0]["case"], "cylindricity", S["bore_cylindricity"], "cylinder", (pts, r),
                    rs[0].get("instrument") or ins[fname], fname))
    return out


def form_values(kind, payload):
    """(hand upper, hand lower, minimum zone, least squares, raw largest offset or None)."""
    if kind == "plane":
        pts, r = payload
        up, low = form_fit.hand_flat(r)
        return up, low, form_fit.mz("plane", pts, r), form_fit.lsq("plane", pts, r), None
    if kind == "line":
        x, r = payload
        up, low, _ = form_fit.hand_line(x, r)
        return up, low, form_fit.mz("line", [(q,) for q in x], r), form_fit.lsq("line", [(q,) for q in x], r), None
    if kind == "tube":
        x, y, z = payload
        ch = form_fit.chord_tube(x, y, z)
        raw = max(math.hypot(p, q) for p, q in zip(y, z))
        return 2 * max(ch), max(ch), form_fit.mz_tube(x, y, z), form_fit.lsq_tube(x, y, z), raw
    if kind == "circle":
        a, r = payload
        up, low = form_fit.hand_circ(r)
        return up, low, form_fit.mz("circle", a, r), form_fit.lsq("circle", a, r), None
    pts, r = payload
    secs = [[rr for (zz, aa), rr in zip(pts, r) if zz == z0] for z0 in dict.fromkeys(p[0] for p in pts)]
    up, low = form_fit.hand_cyl(secs)
    return up, low, form_fit.mz("cylinder", pts, r), form_fit.lsq("cylinder", pts, r), None


def disturb(kind, payload, rng):
    """The same data set with a random tilt and displacement added (the zone is free to move)."""
    if kind == "plane":
        pts, r = payload
        a, bx, by = rng.uniform(-0.05, 0.05), rng.uniform(-3e-4, 3e-4), rng.uniform(-3e-4, 3e-4)
        return pts, [ri + a + bx * x + by * y for (x, y), ri in zip(pts, r)]
    if kind == "line":
        x, r = payload
        a, t = rng.uniform(-0.05, 0.05), rng.uniform(-1e-3, 1e-3)
        return x, [ri + a + t * xi for xi, ri in zip(x, r)]
    if kind == "tube":
        x, y, z = payload
        a, t, c, u = (rng.uniform(-0.01, 0.01), rng.uniform(-3e-4, 3e-4), rng.uniform(-0.01, 0.01), rng.uniform(-3e-4, 3e-4))
        return x, [yi + a + t * xi for xi, yi in zip(x, y)], [zi + c + u * xi for xi, zi in zip(x, z)]
    if kind == "circle":
        a, r = payload
        c0, ex, ey = rng.uniform(-0.05, 0.05), rng.uniform(-0.01, 0.01), rng.uniform(-0.01, 0.01)
        return a, [ri + c0 + ex * math.cos(math.radians(q[0])) + ey * math.sin(math.radians(q[0])) for q, ri in zip(a, r)]
    pts, r = payload
    c0, ex, ey, tx, ty = (rng.uniform(-0.05, 0.05), rng.uniform(-0.01, 0.01), rng.uniform(-0.01, 0.01),
                          rng.uniform(-2e-4, 2e-4), rng.uniform(-2e-4, 2e-4))
    out = []
    for (z, ang), ri in zip(pts, r):
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        out.append(ri + c0 + (ex + tx * z) * ca + (ey + ty * z) * sa)
    return pts, out


def invariant(kind, payload, seed):
    """True when minimum zone, least squares and the tilt-free hand values do not change
    under 5 random tilts and displacements. (Hand upper values of flatness, circularity and
    cylindricity are ranges about the set-up and are expected to change: not tested.)"""
    import numpy as _np
    rng = _np.random.default_rng(seed)
    base = form_values(kind, payload)
    for _ in range(5):
        new = form_values(kind, disturb(kind, payload, rng))
        idx = [1, 2, 3] + ([0] if kind in ("line", "tube") else [])
        if any(abs(new[i] - base[i]) > 2e-7 for i in idx):
            return False
    return True


def s05_v06(b):
    sets = {s[0]: s for s in s05_sets(b)}

    def card(code, title, fname, readings, names, intro):
        b.begin(code, title, fname, readings, seeded=True)
        b.p("New in v0.6. " + intro)
        b.show(fname)
        rows = []
        for n in names:
            sid, ctrl, tol, kind, payload, inst, _ = sets[n]
            up, low, m, l, raw = form_values(kind, payload)
            tag = n.split(" (")[0]
            hv = b.bound_verdict(f"{tag} {ctrl}", low, up, tol, "max", tol)
            row = [tag, inst, disp(tol, 3),
                   b.num(f"{tag} {ctrl}, upper value", up, "course hand method (upper)", "mm", shown=fv(up)),
                   b.num(f"{tag} {ctrl}, lower value", low, "course hand method (lower)", "mm", shown=fv(low)), hv,
                   b.num(f"{tag} {ctrl}, minimum zone", m, "linear programme over the free zone parameters", "mm", shown=fv(m)),
                   b.num(f"{tag} {ctrl}, least squares", l, "least-squares fit; spread of residuals", "mm", shown=fv(l))]
            if raw is not None:
                row.append(b.num(f"{tag}: raw largest centre offset (teaching contrast only, NOT a form value)", raw,
                                 "largest distance of a raw centre from the measuring machine's axis", "mm", shown=fv(raw)))
            rows.append(row)
        hdr = ["Case", "Instrument", "Tolerance", "Upper value", "Lower value", "Hand verdict", "Minimum zone", "Least squares"]
        if any(len(r) > len(hdr) for r in rows):
            hdr.append("Raw largest offset (contrast only)")
        b.p(table(hdr, rows))

    card("S05-E6", "Flatness practice part F3 (bracket face)", "s05_e6_flatness_practice.csv", 6, ["F3"],
         "Same six-point layout and formulas as S05-E1. Request F3: PASS proven by the upper value.")
    xs = sets["line 180 deg"][4]
    up, low, corr = form_fit.hand_line(*xs)
    card("S05-E7", "One more surface line element (180 deg)", "s05_e7_line_element_practice.csv", 6, ["line 180 deg"],
         "S05-E2 layout and method: the tilt is removed with the line through the first and last reading. Corrected "
         "readings: " + ", ".join(f"{c:+.3f}" for c in corr) + ". Request F4: PASS proven by the upper value.")
    card("S05-E8", "Circularity part K3: two software methods, two verdicts", "s05_e8_circularity_two_methods.csv", 6, ["K3"],
         "Request F5. Minimum zone and least squares are two methods of evaluating the same readings; least squares never "
         "gives a smaller value (S5-3a). Here the minimum zone is inside 0.008 and least squares is over it, so a report "
         "must name its method. No method is stated as the standard's default (S5-3b HELD). The hand bounds cannot decide.")
    card("S05-E9", "Median-line straightness from raw centres (tilt removed)", "s05_e9_median_line_raw.csv", 10,
         ["M1 (raw centres)", "M2 (raw centres)"],
         "Seat 18 Must and seat 16 P5-3. The measuring machine gives the centre of each cross-section, including the two "
         "end sections (stations 0 and 40). First remove the tilt and displacement with the line through the first and "
         "last centre (the end-centre reference); then upper value = 2 x largest offset from that line, lower value = the "
         "largest offset. These are the S05-E3 pins with a set-up tilt and displacement added: the tilt-free values equal "
         "the S05-E3 values, and M2 fails by the minimum zone as well. The raw largest offset is shown only as a teaching "
         "contrast: it is not a form value.")
    card("S05-E10", "A straight pin set tilted: the raw offset trap", "s05_e10_median_line_tilted.csv", 5, ["M3 (raw centres)"],
         "Teaching contrast. Pin M3 is straight but sits tilted and displaced on the machine. Its raw largest offset is over "
         "0.005, yet every tilt-free value is 0: the pin passes. Never judge from raw offsets.")
    card("S05-E11", "Hands-on H1: flatness", "s05_e11_h1_flatness.csv", 6, ["H1"], "Request F6: PASS proven by the upper value.")
    card("S05-E12", "Hands-on H2: circularity", "s05_e12_h2_circularity.csv", 6, ["H2"], "Request F6: FAIL proven by the lower value.")
    card("S05-E13", "Hands-on H3: surface straightness", "s05_e13_h3_line_element.csv", 6, ["H3"],
         "Request F6: cannot decide by hand (upper value over, lower value inside). The minimum zone is given for the "
         "full evaluation (for example by software).")
    card("S05-E14", "Hands-on H4: cylindricity of a bore", "s05_e14_h4_cylindricity.csv", 12, ["H4"],
         "Request F6: PASS proven by the upper value.")


def s05_facts_section(b):
    rows = []
    for sid, ctrl, tol, kind, payload, inst, fname in s05_sets(b):
        up, low, m, l, raw = form_values(kind, payload)
        hand = ("PASS (upper)" if up <= tol + EPS else "FAIL (lower)" if low > tol + EPS else "cannot decide by hand")
        mzv = "PASS" if m <= tol + EPS else "FAIL"
        mg = abs(m - tol)
        rows.append((sid, ctrl, disp(tol, 3), inst, fv(up), fv(low), hand, fv(m), fv(l), "yes" if abs(m - l) > 1e-6 else "no",
                     mzv, fv(mg), "yes" if mg <= BORDER20 * tol + EPS else "no",
                     "-" if raw is None else fv(raw) + " (contrast only)",
                     "yes" if invariant(kind, payload, 7) else "NO"))
    x = [0.0, 10.0, 20.0, 30.0, 40.0]
    m2 = {r["station_x_mm"]: r for r in b.read("s05_e3_straightness_median_line.csv") if r["pin"] == "M2"}
    inner = form_fit.mz_tube(x[1:4], [float(m2[k]["centre_y_mm"]) for k in ("10", "20", "30")],
                             [float(m2[k]["centre_z_mm"]) for k in ("10", "20", "30")])
    return ("\n## S05 form values by code (v0.6)\n\nEvery S05 data set, v0.2 and v0.6. Minimum zone by linear programming "
            "over the free zone parameters (tilt and offset of a plane or line, centre of a circle, axis of a cylinder, "
            "position and direction of the median-line tube); least squares by fit. Hand values are the course formulas. "
            "Margin is the minimum-zone distance from the tolerance; borderline (20 %) when it is at most 20 percent of the "
            "tolerance (seat 18). Invariance: minimum zone, least squares and the tilt-free hand values are unchanged when "
            "a random tilt and displacement are added (5 trials each). The S05-E3 pins are evaluated with the two end "
            "centres at 0, as the S05-E3 text defines; on the three inner stations alone M2 would give "
            f"{fv(inner)}, which is not valid because it drops the end-centre reference.\n\n"
            + table(["Data set", "Control", "Tol.", "Instrument", "Upper", "Lower", "Hand verdict", "Min. zone",
                     "Least squares", "Methods differ", "Min. zone verdict", "Margin", "Borderline (20 %)",
                     "Raw largest offset", "Tilt/displacement invariant"], rows) + "\n")


def s05_v06_checks(b):
    problems = []
    vals = {}
    for sid, ctrl, tol, kind, payload, inst, fname in s05_sets(b):
        up, low, m, l, raw = form_values(kind, payload)
        vals[sid] = (up, low, m, l, raw, tol)
        if not (low <= m + 2e-7 and m <= up + 2e-7):
            problems.append(f"S05 {sid}: lower <= minimum zone <= upper fails ({low}, {m}, {up})")
        if m > l + 2e-7:
            problems.append(f"S05 {sid}: least squares smaller than minimum zone")
        if not invariant(kind, payload, 7):
            problems.append(f"S05 {sid}: value changes under tilt or displacement")
        if not inst:
            problems.append(f"S05 {sid}: no instrument and resolution")
    up, low, m, l, raw, tol = vals["K3"]
    if not (m < tol < l):
        problems.append("K3: minimum zone must pass and least squares must fail")
    if not (vals["M2 (raw centres)"][2] > vals["M2 (raw centres)"][5] and vals["M1 (raw centres)"][2] < vals["M1 (raw centres)"][5]):
        problems.append("M1 must pass and M2 must fail by the minimum zone")
    for p in ("M1", "M2"):
        a, c = vals[f"{p} (raw centres)"], vals[f"{p} (S05-E3, end centres 0 by definition)"]
        if any(abs(a[i] - c[i]) > 2e-7 for i in range(4)):
            problems.append(f"{p}: raw-centre values differ from S05-E3")
    a = vals["M3 (raw centres)"]
    if not (a[2] < 1e-6 and a[4] > a[5]):
        problems.append("M3 must be straight (minimum zone 0) with a raw offset over the tolerance")
    for sid, hand in (("F3", "PASS"), ("line 180 deg", "PASS"), ("H1", "PASS"), ("H4", "PASS")):
        up, low, m, l, raw, tol = vals[sid]
        if not up <= tol - BORDER20 * tol + EPS:
            problems.append(f"{sid}: upper value not clear of the limit by 20 %")
    up, low, m, l, raw, tol = vals["H2"]
    if not low >= tol + BORDER20 * tol - EPS:
        problems.append("H2: lower value not clear of the limit by 20 %")
    up, low, m, l, raw, tol = vals["H3"]
    if not (up > tol and low < tol):
        problems.append("H3: hand bounds do not straddle the limit")
    for txt in (b.out,):
        pass
    return problems


def fim(b, fname, key, label, tol, fmt, vname):
    rows = []
    for part, rs in groups(b.read(fname), "part").items():
        v = [float(r[key]) for r in rs]
        val = max(v) - min(v)
        rows.append((part, format(max(v), fmt), format(min(v), fmt),
                     f"{format(max(v), fmt)} - ({format(min(v), fmt)}) = " + b.num(f"part {part} {label}", val, "highest reading - lowest reading"),
                     b.verdict(f"{part} {label}", val, tol, "max", tol)))
    b.p(table(["Part", "Highest", "Lowest", vname, "Verdict"], rows))


def s06(b):
    S = b.spec
    H, hs = S["housing_height"], 2 * S["general_tol"]
    b.begin("S06-E1", "Hands-on: tolerance the housing mounting face", "s06_e1_design_mounting_face.csv", 0)
    b.p(f"The task: the housing ({S['housing_length']:g} x {S['housing_width']:g} x {H:g} mm, synthetic) is bolted to a machine "
        "by its mounting face. A flange sits on the top face, with its pilot in the 40 H7 bore, which runs through the "
        "housing square to the mounting face. Choose the orientation and form controls that make it work, and describe each zone. "
        "Model answer (values are assumptions of this example):")
    b.show("s06_e1_design_mounting_face.csv")
    zones = []
    for r in b.read("s06_e1_design_mounting_face.csv"):
        t = r["tolerance_mm"]
        if r["control"] == "flatness":
            z = f"two parallel planes {t} mm apart, free to tilt; no datum"
        elif r["controlled_element"] == "axis":
            z = (f"a cylinder of diameter {t} mm, exactly 90 degrees to datum plane A, free to move sideways; the bore axis "
                 "must lie inside it over the full depth")
        elif r["control"] == "parallelism":
            z = f"two parallel planes {t} mm apart, exactly parallel to datum plane A, free to move up and down"
        else:
            z = f"two parallel planes {t} mm apart, exactly 90 degrees to datum plane A, free to move sideways"
        zones.append((r["item"], f"{r['feature']}: {r['control']} {'diameter ' if r['diameter_symbol'] == 'yes' else ''}{t}"
                      + (f" to {r['datum_refs']}" if r["datum_refs"] else ""), z))
    b.p(table(["Item", "Callout", "Zone"], zones))
    par, perp = S["housing_top_parallelism"], S["housing_bore_perp"]
    ang = perp / H
    b.p("Checks a learner can do by hand:")
    b.p(table(["Check", "Working"], [
        ("Height size band under the general tolerance", f"2 x {S['general_tol']:g} = " + b.num("housing height size band", hs, "2 x general tolerance")),
        ("Parallelism refines the height (it must be smaller to add anything)",
         f"{par:g} < " + f"{hs:g}" + ": " + ("true" if par < hs else "NOT true") + "; margin "
         + b.num("height band minus parallelism tolerance", hs - par, "height size band - parallelism tolerance")),
        ("Largest tilt of the bore axis the perpendicularity zone allows",
         f"{perp:g} / {H:g} = " + b.num("largest bore axis tilt", ang, "zone diameter / bore depth", "rad", 5)
         + " rad = " + b.num("largest bore axis tilt in degrees", math.degrees(ang), "tilt in rad x 180 / pi", "deg", 4) + " deg"),
    ]))
    b.p("Orientation refines; it does not locate: none of these controls says where the bore is from the side faces. "
        "That needs position (S07). Flatness of A is needed because A is the face the housing really sits on.")

    tol, z1, z2 = perp, S["bore_station_1"], S["bore_station_2"]
    b.begin("S06-E2", "Check the bore axis perpendicularity from two centre points", "s06_e2_bore_axis_perp.csv", 12)
    b.p(f"Perpendicularity of the bore axis, diameter {tol:g} mm to A (from S06-E1). Set-up: CMM aligned to datum A (z normal "
        f"to A). The bore centre is measured at depths {z1:g} and {z2:g} mm. Assumption: the bore axis is straight between the "
        f"two sections, so the line through the two centres is the axis, extended to the full {H:g} mm depth. Three synthetic housings.")
    b.show("s06_e2_bore_axis_perp.csv")
    b.p(f"Formulas: offset between the centres s = sqrt((x2 - x1)^2 + (y2 - y1)^2). Over the full depth the axis moves "
        f"sideways by s x {H:g} / ({z2:g} - {z1:g}); that is the diameter of the smallest zone square to A that holds it. "
        f"Pass when <= {tol:g}.")
    rows = []
    for part, rs in groups(b.read("s06_e2_bore_axis_perp.csv"), "part").items():
        (x1, y1), (x2, y2) = [(float(r["centre_x_mm"]), float(r["centre_y_mm"])) for r in rs]
        sv = math.hypot(x2 - x1, y2 - y1)
        full = sv * H / (z2 - z1)
        rows.append((part, f"sqrt(({x2:.3f} - ({x1:.3f}))^2 + ({y2:.3f} - ({y1:.3f}))^2) = "
                     + b.num(f"housing {part} centre offset", sv, "sqrt(dx^2 + dy^2)", "mm", 4),
                     f"{sv:.4f} x {H:g} / {z2 - z1:g} = " + b.num(f"housing {part} bore perpendicularity", full,
                                                                  "centre offset x depth / station spacing", "mm", 4),
                     b.verdict(f"{part} bore perpendicularity", full, tol, "max", tol)))
    b.p(table(["Housing", "Centre offset s", "Zone diameter needed", "Verdict"], rows))

    b.p("\n#### Inspection practice (second part)\n\nThe three short exercises below read surface orientation with simple "
        "set-ups. Each assumes the datum feature seats fully on the plate (angle plate, sine plate) and, where only datum A "
        "is named, that the part is aligned along the measured face; the range of readings can then only overstate.")
    tol = S["housing_top_parallelism"]
    b.begin("S06-E3", "Parallelism of the housing top face to the mounting face", "s06_e3_parallelism.csv", 12)
    b.p(f"Parallelism tolerance {tol:g} mm to datum A (from S06-E1). Zone: two parallel planes {tol:g} mm apart, exactly "
        "parallel to datum plane A; the top face must lie between them. Set-up: the housing stands with its mounting face "
        "(datum feature A) on the surface plate; a height gauge reads the top face at 6 points. Two synthetic parts.")
    b.show("s06_e3_parallelism.csv")
    b.p(f"Formula: parallelism = highest reading - lowest reading. Pass when <= {tol:g}. "
        "This says nothing about the height itself; the height is a size and is checked against its own limits.")
    fim(b, "s06_e3_parallelism.csv", "height_mm", "parallelism", tol, ".3f", "Parallelism")

    tol = S["bracket_perp_B"]
    b.begin("S06-E4", "Perpendicularity of the bracket long edge to the mounting face", "s06_e4_perpendicularity.csv", 12)
    b.p(f"Perpendicularity tolerance {tol:g} mm to datum A (family file). Zone: two parallel planes {tol:g} mm apart, exactly "
        "90 degrees to datum plane A; the edge surface must lie between them. Set-up: the mounting face is clamped against "
        "an angle plate, so the long edge faces up and should be parallel to the surface plate; an indicator, zeroed on "
        "point 1, is read at 6 points. Two synthetic parts.")
    b.show("s06_e4_perpendicularity.csv")
    b.p(f"Formula: perpendicularity = highest reading - lowest reading. Pass when <= {tol:g}.")
    fim(b, "s06_e4_perpendicularity.csv", "reading_mm", "perpendicularity", tol, "+.3f", "Perpendicularity")

    tol, ang, L = S["housing_angularity"], S["housing_angle_basic"], S["sine_length"]
    b.begin("S06-E5", "Angularity of an angled face to the mounting face", "s06_e5_angularity.csv", 12)
    b.p(f"Angularity tolerance {tol:g} mm to datum A on a face at a basic angle of {ang:g} degrees (assumed feature and "
        f"values). Zone: two parallel planes {tol:g} mm apart at exactly {ang:g} degrees to datum plane A. The tolerance is a "
        f"distance in mm, not an angle in degrees. Set-up: the mounting face sits on a sine plate of {L:g} mm set to the "
        "basic angle, so the angled face should be parallel to the surface plate; an indicator, zeroed on point 1, is read "
        "at 6 points. Two synthetic parts.")
    h = L * math.sin(math.radians(ang))
    b.p(f"Gauge block height for the sine plate: h = L x sin(angle) = {L:g} x sin({ang:g} deg) = {L:g} x {math.sin(math.radians(ang)):.4f} = "
        + b.num("gauge block height for the sine plate", h, "sine plate length x sin(basic angle)") + " mm.")
    b.show("s06_e5_angularity.csv")
    b.p(f"Formula: angularity = highest reading - lowest reading. Pass when <= {tol:g}.")
    fim(b, "s06_e5_angularity.csv", "reading_mm", "angularity", tol, "+.3f", "Angularity")
    s06_v07(b)



# ----------------------------------------------------------------------------
# v0.7: S06 requests F6-0 to F6-6. Orientation zones by linear programming (form_fit.mz)
# with only the freedom the control allows (parallelism to A: move only; perpendicularity
# and angularity to A only: move plus turn about the A normal).
def border(margin, tol):
    """The S05 / S06 borderline rule: margin at most the larger of 0.002 and 6 % of the tolerance."""
    return margin <= max(BORDER_ABS, BORDER_REL * tol) + EPS


def mec3(p):
    """Diameter of the smallest circle that holds the given 2-D points (2 or 3 points)."""
    d = lambda a, c: math.hypot(a[0] - c[0], a[1] - c[1])
    if len(p) == 2:
        return d(*p)
    a, b_, c = p
    sides = sorted([(d(b_, c), a), (d(a, c), b_), (d(a, b_), c)])
    big, opp = sides[-1]
    s1, s2 = sides[0][0], sides[1][0]
    if big * big >= s1 * s1 + s2 * s2 - 1e-18:      # right or obtuse: the longest side is the diameter
        return big
    area = abs((b_[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b_[1] - a[1])) / 2
    return d(b_, c) * d(a, c) * d(a, b_) / (2 * area)


def orient_sets(b):
    """(example, part, control, tol, kind of freedom, u, v, readings) for S06-E3, E4, E5."""
    S = b.spec
    pts = groups(b.read("s06_reading_points.csv"), "example")
    out = []
    for ex, fname, key, ctrl, tol, free in (
            ("S06-E3", "s06_e3_parallelism.csv", "height_mm", "parallelism", S["housing_top_parallelism"], "move"),
            ("S06-E4", "s06_e4_perpendicularity.csv", "reading_mm", "perpendicularity", S["bracket_perp_B"], "move+turn"),
            ("S06-E5", "s06_e5_angularity.csv", "reading_mm", "angularity", S["housing_angularity"], "move+turn")):
        uv = {int(r["point"]): (float(r["u_mm"]), float(r["v_mm"])) for r in pts[ex]}
        for part, rs in groups(b.read(fname), "part").items():
            rd = {int(r["point"]): float(r[key]) for r in rs}
            k = sorted(rd)
            out.append((ex, part, ctrl, tol, free, [uv[i][0] for i in k], [uv[i][1] for i in k], [rd[i] for i in k]))
    return out


def orient_values(free, u, v, r):
    """(LP orientation value, range, hand lower, flatness LP)."""
    if free == "move":
        val = max(r) - min(r)
        lp = form_fit.mz("line", [(0.0,) for _ in u], r)       # offset only (the u column is all zero)
        low = val                                              # exact: nothing else may move
    else:
        lp = form_fit.mz("line", [(q,) for q in u], r)         # offset + turn about the A normal
        low = 0.0
        for i in range(len(u)):                                # points with the same u: a turn about the
            for j in range(i + 1, len(u)):                     # A normal moves them equally
                if abs(u[i] - u[j]) < 1e-9:
                    low = max(low, abs(r[i] - r[j]))
    flat = form_fit.mz("plane", list(zip(u, v)), r)
    up_flat, low_flat = form_fit.hand_flat(r)
    return lp, max(r) - min(r), max(low, low_flat), flat


def s06_v07(b):
    S = b.spec
    # F6-3
    tol = 0.05
    T = S["bracket_thickness"]
    b.begin("S06-E6", "Perpendicularity of the bracket slot centre plane to A", "s06_e6_slot_walls.csv", 8)
    b.p(f"New in v0.7 (request F6-3; tolerance {tol:g} assumed). The slot of S04-E4 (width 12 ± 0.05) has a centre plane, "
        f"the plane halfway between its walls. Frame: perpendicularity {tol:g} of the centre plane to A. Zone: two parallel "
        f"planes {tol:g} apart, exactly 90 degrees to A, free to move sideways and to turn about the A normal. Set-up: the "
        "bracket lies on A; both walls are read at heights z = 2 and 8 above A, at one place along the slot. The centre "
        f"points are the midpoints; the lean between them is carried over the full thickness {T:g} (the walls are taken "
        "as flat). Two synthetic parts.")
    b.show("s06_e6_slot_walls.csv")
    rows = []
    for part, rs in groups(b.read("s06_e6_slot_walls.csv"), "part").items():
        w = {(r["z_mm"], r["wall"]): float(r["x_mm"]) for r in rs}
        zs = sorted({float(r["z_mm"]) for r in rs})
        mid = {z: (w[(f"{z:g}", "left")] + w[(f"{z:g}", "right")]) / 2 for z in zs}
        wid = {z: w[(f"{z:g}", "right")] - w[(f"{z:g}", "left")] for z in zs}
        lean = mid[zs[1]] - mid[zs[0]]
        val = abs(lean) * T / (zs[1] - zs[0])
        row = [part]
        for z in zs:
            row.append(f"({w[(f'{z:g}', 'left')]:.3f} + {w[(f'{z:g}', 'right')]:.3f}) / 2 = "
                       + b.num(f"slot {part}: centre point at z = {z:g}", mid[z], "(left wall + right wall) / 2", shown=fv(mid[z])))
        row.append(", ".join(b.num(f"slot {part}: width at z = {z:g}", wid[z], "right wall - left wall", shown=sz(wid[z])) for z in zs))
        row.append(f"\\|{lean:+.4f}\\| x {T:g} / {zs[1] - zs[0]:g} = " + b.num(f"slot {part}: centre-plane perpendicularity", val,
                                                                        "centre lean x thickness / height between readings", shown=fv(val)))
        row.append(b.verdict(f"{part} slot centre-plane perpendicularity", val, tol, "max", tol))
        rows.append(row)
    b.p(table(["Part", "Centre z = 2", "Centre z = 8", "Widths (12 ± 0.05)", "Zone needed", "Verdict"], rows))

    # F6-5 option (a)
    tol = S["housing_bore_perp"]
    b.begin("S06-E7", "Bore V2 with a third centre (option (a) for the F6-5 ruling)", "s06_e7_bore_axis_three_centres.csv", 6)
    b.p("New in v0.7. Housing V2 of S06-E2 with a third centre measured at depth 25, so the straightness of the axis is "
        "judged instead of assumed. Without the straight-axis assumption, the measured centres prove only this: the "
        "zone square to A must hold every measured centre, so its diameter is at least the smallest circle (seen along "
        "the A normal) that holds them. Between and beyond the sections nothing is measured.")
    b.show("s06_e7_bore_axis_three_centres.csv")
    rs = b.read("s06_e7_bore_axis_three_centres.csv")
    c = [(float(r["depth_mm"]), float(r["centre_x_mm"]), float(r["centre_y_mm"])) for r in rs]
    (z1, x1, y1), (zm, xm, ym), (z2, x2, y2) = c
    t = (zm - z1) / (z2 - z1)
    sdev = math.hypot(xm - (x1 + (x2 - x1) * t), ym - (y1 + (y2 - y1) * t))
    low = mec3([(x1, y1), (xm, ym), (x2, y2)])
    ext = math.hypot(x2 - x1, y2 - y1) * S["housing_height"] / (z2 - z1)
    b.p("Straightness of the measured centres: distance of the middle centre from the line through the end centres = "
        + b.num("V2: middle centre off the end-centre line", sdev, "distance of the depth-25 centre from the line", shown=fv(sdev))
        + ". Smallest zone that holds the three measured centres (no assumption) = "
        + b.num("V2: zone needed for the measured centres (lower value)", low, "smallest circle holding the centres", shown=fv(low))
        + ". With the straight-axis assumption, extended over the full depth (S06-E2) = "
        + b.num("V2: zone needed if the axis is straight to the ends (upper value)", ext, "offset x 50 / 44", shown=fv(ext))
        + ". Verdict without the assumption: " + b.bound_verdict("V2 bore perpendicularity (three centres)", low, ext, tol, "max", tol)
        + f". The third centre shows how far the axis bends between depths {z1:g} and {z2:g} (the middle centre is "
        f"{fv(sdev)} off the end-centre line); the {z1:g} mm at each end is not measured, so a FAIL needs either the "
        "straight extension (a ruling) or centres nearer the ends.")

    # F6-2
    b.begin("S06-E8", "Orientation zones by linear programming (S06-E3, E4, E5 with reading points)", "s06_reading_points.csv", 0,
            seeded=False)
    b.p("New in v0.7 (request F6-2). The six reading points of S06-E3, E4 and E5 now have coordinates on the face (S05-E1 "
        "point roles). The zone is computed with only the freedom the control allows: parallelism to A, move only (the "
        "value is the range); perpendicularity or angularity to A only, move plus turn about the A normal (a reading "
        "changes linearly along the face direction parallel to A). Hand lower value: the largest difference between two "
        "points at the same place along that direction (a turn about the A normal moves both equally), or the S05 "
        "midpoint differences, whichever is larger. Flatness (free tilt) of the same points is never larger than the "
        "orientation value.")
    b.show("s06_reading_points.csv")
    rows = []
    for ex, part, ctrl, tol, free, u, v, r in orient_sets(b):
        lp, rng_, low, flat = orient_values(free, u, v, r)
        rows.append((ex, part, ctrl, free, b.num(f"{part} {ctrl}: range (S06 hand value)", rng_, "highest - lowest reading", shown=fv(rng_)),
                     b.num(f"{part} {ctrl}: zone by LP (allowed freedom)", lp, "linear programme", shown=fv(lp)),
                     b.num(f"{part} {ctrl}: hand lower value", low, "same-place difference or S05 midpoint difference", shown=fv(low)),
                     b.num(f"{part}: flatness of the same points (LP)", flat, "linear programme, free tilt", shown=fv(flat)),
                     b.verdict(f"{part} {ctrl} (LP)", lp, tol, "max", tol)))
    b.p(table(["Example", "Part", "Control", "Freedom", "Range", "Zone (LP)", "Hand lower", "Flatness", "Verdict (LP)"], rows))

    # F6-6
    b.begin("S06-E9", "The angled face of the housing", "s06_angled_face.csv", 0, seeded=False)
    b.p("New in v0.7 (request F6-6; assumed geometry). Used by S03 frame 8 and S06-E5.")
    b.show("s06_angled_face.csv")
    af = {r["item"]: r for r in b.read("s06_angled_face.csv")}
    drop = float(af["drop from the top face"]["value"])
    ang = math.radians(S["housing_angle_basic"])
    b.p("Checks: slope length = drop / sin(angle) = "
        + b.num("angled face slope length", drop / math.sin(ang), "drop / sin(basic angle)", shown=disp(drop / math.sin(ang), 2))
        + "; run on the top face = drop / tan(angle) = "
        + b.num("angled face run on the top face", drop / math.tan(ang), "drop / tan(basic angle)", shown=disp(drop / math.tan(ang), 2))
        + "; lower edge height = " + b.num("angled face lower edge height from A", float(af["height of the lower edge from A, on the end face"]["value"]),
                                           "housing height - drop", shown=disp(S["housing_height"] - drop, 2))
        + " ± " + disp(S["general_tol"], 2) + ".")


def n1_display(value, role):
    """3-decimal display (rule N1 request F6-0): an upper value that proves a PASS is rounded up,
    a lower value that proves a FAIL is rounded down; an exact value is shown as it is."""
    q = round(value * 1000, 9)
    if abs(q - round(q)) < 1e-6:
        return disp(round(q) / 1000, 3), "exact"
    if role == "up":
        return disp(math.ceil(q) / 1000, 3), "rounded up"
    return disp(math.floor(q) / 1000, 3), "rounded down"


def s06_facts_section(b):
    rows = []
    for c, l, ok, m, nr in b.verdicts:
        pass
    disp_rows = []
    facts = {f[0]: f for f in b.facts}
    vt = {(c, l): ok for c, l, ok, m, nr in b.verdicts}
    S = b.spec
    items = [("S06-E2-N02", "V1 bore perpendicularity", S["housing_bore_perp"], ("S06-E2", "V1 bore perpendicularity")),
             ("S06-E2-N04", "V2 bore perpendicularity", S["housing_bore_perp"], ("S06-E2", "V2 bore perpendicularity")),
             ("S06-E2-N06", "V3 bore perpendicularity", S["housing_bore_perp"], ("S06-E2", "V3 bore perpendicularity"))]
    for f in b.facts:
        if f[0].startswith("S06-E3-") or f[0].startswith("S06-E4-") or f[0].startswith("S06-E5-N02") or f[0].startswith("S06-E5-N03"):
            part = f[1].split()[1]
            ctrl = f[1].split()[2]
            items.append((f[0], f"{part} {ctrl} (range)", None, (f[0][:6], f"{part} {ctrl}")))
    for f in b.facts:
        if f[0].startswith("S06-E8-") and "zone by LP" in f[1]:
            part, ctrl = f[1].split()[0], f[1].split()[1].rstrip(":")
            items.append((f[0], f"{part} {ctrl} (LP)", None, ("S06-E8", f"{part} {ctrl} (LP)")))
        if f[0].startswith("S06-E6-") and "perpendicularity" in f[1]:
            part = f[1].split()[1].rstrip(":")
            items.append((f[0], f"slot {part} centre-plane perpendicularity", None, ("S06-E6", f"{part} slot centre-plane perpendicularity")))
        if f[0].startswith("S06-E7-") and ("lower value" in f[1] or "upper value" in f[1]):
            items.append((f[0], f[1], None, ("S06-E7", "V2 bore perpendicularity (three centres)")))
    tolmap = {"S06-E2": S["housing_bore_perp"], "S06-E3": S["housing_top_parallelism"], "S06-E4": S["bracket_perp_B"],
              "S06-E5": S["housing_angularity"], "S06-E6": 0.05, "S06-E7": S["housing_bore_perp"]}
    tol_e8 = {"parallelism": S["housing_top_parallelism"], "perpendicularity": S["bracket_perp_B"], "angularity": S["housing_angularity"]}
    problems = []
    for fid, what, tol, key in items:
        f = facts[fid]
        unr = b.raw[fid]
        tol = tol if tol is not None else (tol_e8[key[1].split()[1]] if key[0] == "S06-E8" else tolmap[key[0]])
        ok = vt.get(key)
        if "lower value" in what:
            role = "down"
        elif "upper value" in what:
            role = "up"
        else:
            role = "up" if (unr <= tol) else "down"
        shown, how = n1_display(unr, role)
        same = (float(shown) <= tol) == (unr <= tol)
        if not same:
            problems.append(fid)
        if role == "down" and "lower value" in what:
            verdict = "FAIL proven" if unr > tol else "FAIL not proven"
        elif role == "up" and "upper value" in what:
            verdict = "PASS proven" if unr <= tol else "PASS not proven"
        else:
            verdict = "PASS" if unr <= tol else "FAIL"
        disp_rows.append((fid, what, f[2], f"{unr:.6f}".rstrip("0").rstrip("."), shown, how, verdict, "yes" if same else "NO"))
    b.n1_problems = problems
    return ("\n## S06 rules and display (v0.7)\n\n"
            + table(["Rule id", "Rule", "Value", "Source"],
                    [("S06-R1", "borderline_rule", f"margin at most the larger of {BORDER_ABS:g} mm and {BORDER_REL * 100:g} % of the "
                      "tolerance (the S05 rule)", "request F6-4; applied by code in every S06 verdict")])
            + "\n\nN1 display rows (request F6-0): 3 decimals. A value that proves a PASS is rounded up and a value that "
            "proves a FAIL is rounded down, so the display can only make the verdict harder; the verdict on the display is "
            "checked equal to the verdict on the unrounded value.\n\n"
            + table(["Id", "What", "Facts value", "Unrounded", "Display (3 decimals)", "Rounding", "Verdict", "Verdict unchanged"],
                    disp_rows) + "\n")


def s06_v071_section(b):
    """v0.7.1: F7-1 display row (H2 flatness) and F7-2 name map, in their own tables so that
    every v0.7 row stays byte-identical."""
    S = b.spec
    fid = next(f[0] for f in b.facts if f[0].startswith("S06-E8-") and f[1].startswith("H2: flatness"))
    unr = b.raw[fid]
    shown, how = n1_display(unr, "up")
    tol = S["housing_top_parallelism"]
    same = (float(shown) <= tol) == (unr <= tol) and float(shown) >= unr
    b.f71 = (fid, unr, shown, how, same)
    nm = b.read("s06_name_map.csv")
    parts = {part for ex, part, *_ in orient_sets(b)}
    parts |= {r["part"] for r in b.read("s06_e6_slot_walls.csv")} | {r["part"] for r in b.read("s06_e2_bore_axis_perp.csv")}
    b.f72 = [r for r in nm if r["facts_id"] not in parts]
    return ("\n## S06 additions (v0.7.1)\n\nF7-1 display row (S06.3 beat 7, flat but tilted). An upper display: rounded up, "
            "so it can only overstate. Verdict check against the parallelism tolerance of the same face (flatness is never "
            "larger than the orientation value).\n\n"
            + table(["Id", "What", "Unrounded", "Display (3 decimals)", "Rounding", "Spoken form", "Compared with", "Verdict unchanged"],
                    [(fid, "H2 flatness of the top-face points (LP, free tilt)", f"{unr:.6f}".rstrip("0").rstrip("."), shown, how,
                      f"at most {shown}", f"{tol:g} (parallelism)", "yes" if same else "NO")])
            + "\n\nF7-2 name map (PMO ruling 2): the Facts ids stay; cards and speech use the names below.\n\n"
            + table(["Facts id", "Card and spoken name", "Source"], [(r["facts_id"], r["card_name"], r["source"]) for r in nm])
            + "\n")


def s06_v07_checks(b, outs):
    problems = [f"N1 display changes the verdict of {f}" for f in getattr(b, "n1_problems", [])]
    fid, unr, shown, how, same = b.f71
    if not same or shown != "0.013" or how != "rounded up":
        problems.append(f"F7-1: H2 flatness display {shown} ({how}) is not 'at most 0.013' with the verdict unchanged")
    if b.f72:
        problems.append(f"F7-2: name map has ids that are not S06 parts: {b.f72}")
    for name, text in b.files.items():
        if name.startswith("s06_") and not text.startswith("# synthetic, fictional\n"):
            problems.append(f"F7-3: {name} has no 'synthetic, fictional' header")
    e1 = {r["item"]: r for r in b.read("s06_e1_design_mounting_face.csv")}
    if e1["4"]["datum_feature"] != "B" or e1["2"]["datum_feature"] != "C":
        problems.append("S06-E1: bore must be datum feature B and the side face C (as S04-E1)")
    for ex, part, ctrl, tol, free, u, v, r in orient_sets(b):
        lp, rng_, low, flat = orient_values(free, u, v, r)
        if not (flat <= lp + 2e-7 and low <= lp + 2e-7 and lp <= rng_ + 2e-7):
            problems.append(f"{part}: flatness <= hand lower... order fails ({flat}, {low}, {lp}, {rng_})")
        if free == "move" and abs(lp - rng_) > 2e-7:
            problems.append(f"{part}: parallelism LP differs from the range")
    vt = {(c, l): (ok, m, nr) for c, l, ok, m, nr in b.verdicts}
    for part, want in (("S1", True), ("S2", False)):
        ok, m, nr = vt[("S06-E6", f"{part} slot centre-plane perpendicularity")]
        if ok is not want or nr:
            problems.append(f"S06-E6 {part}: must be a clear {'PASS' if want else 'FAIL'}")
    if "Version 0.10.3." not in outs["Facts_GDT1.md"]:
        problems.append("version line")
    return problems


def position_rows(b, fname, tol):
    rows = []
    for r in b.read(fname):
        h = r["hole"]
        dx = float(r["measured_x_mm"]) - float(r["basic_x_mm"])
        dy = float(r["measured_y_mm"]) - float(r["basic_y_mm"])
        pos = 2 * math.hypot(dx, dy)
        rows.append((h, f"{float(r['measured_x_mm']):.3f} - ({float(r['basic_x_mm']):.3f}) = "
                     + b.num(f"hole {h} dx", dx, "measured x - basic x"),
                     f"{float(r['measured_y_mm']):.3f} - ({float(r['basic_y_mm']):.3f}) = "
                     + b.num(f"hole {h} dy", dy, "measured y - basic y"),
                     f"2 x sqrt({dx * dx:.6f} + {dy * dy:.6f}) = "
                     + b.num(f"hole {h} actual position (diameter)", pos, "2 x sqrt(dx^2 + dy^2)", "mm", 4),
                     b.verdict(f"hole {h} position", pos, tol, "max", tol)))
    b.p(table(["Hole", "dx", "dy", "Actual position (diameter)", "Verdict"], rows))


def s07(b):
    S = b.spec
    tol, r = S["flange_pos_rfs"], S["flange_pcd"] / 2
    b.begin("S07-E1", "Position of the 4 holes on the flange (RFS)", "s07_e1_flange_position.csv", 8)
    b.p(f"Flange bolt holes: {S['flange_hole_n']:g} holes on a basic circle of diameter {S['flange_pcd']:g} mm. Position tolerance "
        f"diameter {tol:g} mm at RFS to A, B, C (value taken from the family file, used here without a modifier; see the notes). "
        "A is the flange face, B the pilot axis, and C an assumed clocking feature (a flat on the rim) that stops the turn "
        "about B, so the pattern cannot be rotated for best fit. Zone: "
        f"for each hole a cylinder of diameter {tol:g} mm centred on the true position; the hole axis must lie inside it. "
        f"Hole 1 is at {S['flange_hole_start_angle']:g} degrees from C, so the basic coordinates are exactly "
        f"plus or minus the circle radius, {S['flange_pcd']:g} / 2 = " + b.num("flange hole circle radius", r, "basic circle diameter / 2")
        + " mm, or 0. The measured x and y are in the A, B, C frame. One synthetic flange.")
    b.show("s07_e1_flange_position.csv")
    b.p("Formulas: dx = measured x - basic x; dy = measured y - basic y; actual position (diameter) = 2 x sqrt(dx^2 + dy^2). "
        f"Pass when <= {tol:g}.")
    position_rows(b, "s07_e1_flange_position.csv", tol)

    tol = S["mount_pos_rfs"]
    b.begin("S07-E2", "Position of the 4 mount holes on the bracket (RFS)", "s07_e2_bracket_position.csv", 8)
    b.p(f"Bracket mount holes: position tolerance diameter {tol:g} mm at RFS to datums A, B, C (family file). x is measured "
        "from datum C (short edge), y from datum B (long edge). One synthetic bracket.")
    b.show("s07_e2_bracket_position.csv")
    b.p(f"Formulas: as in the flange example. Pass when the actual position is <= {tol:g}.")
    position_rows(b, "s07_e2_bracket_position.csv", tol)

    t = S["coord_tol_demo"]
    b.begin("S07-E3", "From a plus/minus coordinate tolerance to a position tolerance", "s07_e3_coordinate_vs_position.csv", 12)
    conv = 2 * math.sqrt(2) * t
    b.p(f"A hole located with plus/minus {t:g} mm in x and in y has a square zone {2 * t:g} x {2 * t:g} mm. The round zone that "
        "passes through the corners of this square has the diameter:")
    b.p(f"position tolerance = 2 x sqrt(t^2 + t^2) = 2 x sqrt(2) x t = 2 x {math.sqrt(2):.4f} x {t:g} = "
        + b.num("position tolerance equal to the coordinate tolerance", conv, "2 x sqrt(2) x coordinate tolerance", "mm", 4) + " mm.")
    b.p(f"Area of the round zone over area of the square zone = pi / 2 = "
        + b.num("zone area ratio, round over square", math.pi / 2, "pi / 2", "ratio", 4)
        + ", so the round zone is " + b.num("extra zone area of the round zone", (math.pi / 2 - 1) * 100, "(pi / 2 - 1) x 100", "percent", 1)
        + " percent larger while the worst-case distance from true position is the same.")
    p = S["mount_pos_rfs"]
    b.p(f"The other way round, for the bracket: diameter {p:g} mm corresponds to plus/minus {p:g} / (2 x sqrt(2)) = "
        + b.num("coordinate tolerance inside the bracket position zone", p / (2 * math.sqrt(2)), "position tolerance / (2 x sqrt(2))", "mm", 4) + " mm.")
    b.p("Six synthetic holes, judged both ways:")
    b.show("s07_e3_coordinate_vs_position.csv")
    b.p(f"Formulas: coordinate check passes when |dx| <= {t:g} and |dy| <= {t:g}. Position check passes when "
        f"2 x sqrt(dx^2 + dy^2) <= {conv:.4f}.")
    rows, gain = [], 0
    for r in b.read("s07_e3_coordinate_vs_position.csv"):
        h, dx, dy = r["hole"], float(r["dx_mm"]), float(r["dy_mm"])
        okx, mx, nx = b.judge(f"hole {h} dx", abs(dx), t, "max", t)
        oky, my, ny = b.judge(f"hole {h} dy", abs(dy), t, "max", t)
        pos = 2 * math.hypot(dx, dy)
        okp, mp, nps = b.judge(f"hole {h} position", pos, conv, "max", conv)
        bl = lambda near, ok, m: f" (borderline: {m:.4f} mm {'inside' if ok else 'outside'} the limit)" if near else ""
        okc = okx and oky
        cn = [m for ok, m, nr in ((okx, mx, nx), (oky, my, ny)) if nr and ok == okc]
        gain += (okp and not (okx and oky))
        rows.append((h, f"{dx:+.3f}", f"{dy:+.3f}", word(okc) + (bl(True, okc, min(cn)) if cn else ""),
                     f"2 x sqrt({dx * dx:.6f} + {dy * dy:.6f}) = "
                     + b.num(f"hole {h} actual position (diameter)", pos, "2 x sqrt(dx^2 + dy^2)", "mm", 4), word(okp) + bl(nps, okp, mp)))
    b.p(table(["Hole", "dx", "dy", "Coordinate check", "Actual position (diameter)", "Position check"], rows))
    b.p("Result: " + b.num("holes rejected by the square zone but accepted by the round zone", gain,
                           "count of holes that fail the coordinate check and pass the position check", "count", 0)
        + " hole is rejected by the square zone and accepted by the round zone, although it is no further from true "
          "position than a corner of the square.")
    s07_v08(b)


# ----------------------------------------------------------------------------
# v0.8: S07 requests F8-0 to F8-6.
def s07_v08(b):
    S = b.spec
    tsq = S["coord_tol_demo"]
    # F8-1
    b.begin("S07-E4", "Acceptance simulation: the plus/minus square against the corner circle", "s07_e4_acceptance_sim.csv", 0)
    b.p("New in v0.8 (request F8-1; D-C1-01). Our simulated example; real processes differ. Hole centres are drawn normal "
        f"in x and y. A centre is accepted by the square when |dx| <= {tsq:g} and |dy| <= {tsq:g}, and by the round zone when "
        f"it lies inside the circle through the square's corners (diameter 2 x sqrt(2) x {tsq:g}). Two sources: the C1 audit "
        "file (spoken counts; seat 20) and our own seeded re-run (seed recorded in the file), which also gives the offset "
        "case. Lost = accepted by the square but rejected by the circle; it must be 0.")
    b.p("C1 audit file, as brought in:")
    b.show("s07_e4_sim_source_c1.csv")
    b.p("Our seeded re-run:")
    b.show("s07_e4_acceptance_sim.csv")
    c1 = {float(r["sigma"]): r for r in b.read("s07_e4_sim_source_c1.csv")}
    rr = b.read("s07_e4_acceptance_sim.csv")
    rows = []
    for r in rr:
        n = int(r["n"])
        sq, rd, rs = int(r["square_accept_n"]) / n, int(r["round_accept_n"]) / n, int(r["rescued_n"]) / n
        tag = f"{r['case']} sigma {r['sigma_mm']}" + (f" offset {r['offset_x_mm']}" if r["case"] == "offset" else "")
        src = c1.get(float(r["sigma_mm"])) if r["case"] == "centred" else None
        row = [tag, b.num(f"sim {tag}: square accept (re-run)", sq, "square_accept_n / n", "fraction", 4),
               b.num(f"sim {tag}: round accept (re-run)", rd, "round_accept_n / n", "fraction", 4),
               b.num(f"sim {tag}: rescued (re-run)", rs, "rescued_n / n", "fraction", 4), r["lost_n"]]
        row.append(" / ".join((src["square_accept"], src["round_accept"], src["rescued"])) if src else "-")
        rows.append(row)
    b.p(table(["Case", "Square accept", "Round accept", "Rescued", "Lost (must be 0)", "C1 file: square / round / rescued"], rows))
    src = c1[0.06]
    off = next(r for r in rr if r["case"] == "offset")
    cen04 = c1[0.04]
    b.p("Spoken counts (from the C1 file for the centred cases, seat 20; from the re-run for the offset case): sigma 0.06, "
        "per 1000: square " + b.num("sim sigma 0.06: square accept per 1000 (C1 file)", round(float(src["square_accept"]) * 1000), "C1 square_accept x 1000", "count", 0)
        + ", round " + b.num("sim sigma 0.06: round accept per 1000 (C1 file)", round(float(src["round_accept"]) * 1000), "C1 round_accept x 1000", "count", 0)
        + ", rescued " + b.num("sim sigma 0.06: rescued per 1000 (C1 file)", round(float(src["rescued"]) * 1000), "C1 rescued x 1000", "count", 0)
        + "; per 100: about " + b.num("sim sigma 0.06: square accept per 100 (C1 file)", round(float(src["square_accept"]) * 100), "C1 square_accept x 100", "count", 0)
        + ", " + b.num("sim sigma 0.06: round accept per 100 (C1 file)", round(float(src["round_accept"]) * 100), "C1 round_accept x 100", "count", 0)
        + " and " + b.num("sim sigma 0.06: rescued per 100 (C1 file)", round(float(src["rescued"]) * 100), "C1 rescued x 100", "count", 0)
        + ". Sigma 0.04 centred, percent: " + b.num("sim sigma 0.04 centred: square accept percent (C1 file)", float(cen04["square_accept"]) * 100, "C1 x 100", "percent", 1)
        + " -> " + b.num("sim sigma 0.04 centred: round accept percent (C1 file)", float(cen04["round_accept"]) * 100, "C1 x 100", "percent", 1)
        + "; offset 0.05 in x: " + b.num("sim sigma 0.04 offset 0.05: square accept percent (re-run)", int(off["square_accept_n"]) / int(off["n"]) * 100, "re-run x 100", "percent", 1)
        + " -> " + b.num("sim sigma 0.04 offset 0.05: round accept percent (re-run)", int(off["round_accept_n"]) / int(off["n"]) * 100, "re-run x 100", "percent", 1)
        + "; per 1000: " + b.num("sim sigma 0.04 offset 0.05: square accept per 1000 (re-run)", round(int(off["square_accept_n"]) / int(off["n"]) * 1000), "re-run x 1000", "count", 0)
        + ", " + b.num("sim sigma 0.04 offset 0.05: round accept per 1000 (re-run)", round(int(off["round_accept_n"]) / int(off["n"]) * 1000), "re-run x 1000", "count", 0)
        + ", rescued " + b.num("sim sigma 0.04 offset 0.05: rescued per 1000 (re-run)", round(int(off["rescued_n"]) / int(off["n"]) * 1000), "re-run x 1000", "count", 0) + ".")
    sm = b.read("s07_e4_sim_sample.csv")
    sq = sum(1 for r in sm if abs(float(r["dx_mm"])) <= tsq + EPS and abs(float(r["dy_mm"])) <= tsq + EPS)
    rd = sum(1 for r in sm if float(r["dx_mm"]) ** 2 + float(r["dy_mm"]) ** 2 <= 2 * tsq * tsq + EPS)
    b.p("Dot-picture sample (s07_e4_sim_sample.csv, 1000 centres, sigma 0.06; counts recomputed from the file): square "
        + b.num("sample: square accept", sq, "count from the sample file", "count", 0) + ", round "
        + b.num("sample: round accept", rd, "count from the sample file", "count", 0) + ". These are a picture, not the spoken counts.")

    # F8-3
    tol = 0.08
    b.begin("S07-E5", "Position of the bracket slot centre plane (RFS)", "s06_e6_slot_walls.csv", 8)
    nm6 = {r["facts_id"]: r["card_name"] for r in b.read("s06_name_map.csv")}
    T = S["bracket_thickness"]
    b.p(f"New in v0.8 (request F8-3; tolerance {tol:g} assumed). Position of the slot centre plane, {tol:g} to A, B, C, "
        f"basic 60 from C (the slot centre plane of S04-E4). Zone: two parallel planes {tol:g} apart, centred on the "
        "true position. The walls are the S06-E6 readings (bracket R1 and R2). Actual position = 2 x the largest distance "
        "of the centre plane from 60. Lower value: the measured centre points only (no assumption). Upper value: the "
        f"centre plane carried over the full thickness {T:g}, the walls taken as flat (as S06-E6).")
    rows = []
    for part, rs in groups(b.read("s06_e6_slot_walls.csv"), "part").items():
        w = {(float(r["z_mm"]), r["wall"]): float(r["x_mm"]) for r in rs}
        zs = sorted({z for z, _ in w})
        mid = {z: (w[(z, "left")] + w[(z, "right")]) / 2 for z in zs}
        slope = (mid[zs[1]] - mid[zs[0]]) / (zs[1] - zs[0])
        ends = [mid[zs[0]] + slope * (z - zs[0]) for z in (0.0, T)]
        low = 2 * max(abs(m - 60) for m in mid.values())
        up = 2 * max(abs(m - 60) for m in ends + list(mid.values()))
        label = f"{part} ({nm6.get(part, part)})"
        rows.append((label, ", ".join(fv(m) for m in mid.values()),
                     b.num(f"slot {part}: largest measured offset from 60", low / 2, "max \\|centre point - 60\\|", shown=fv(low / 2)),
                     b.num(f"slot {part}: actual position, measured points (lower value)", low, "2 x largest measured offset", shown=fv(low)),
                     b.num(f"slot {part}: actual position over the full thickness (upper value)", up, "2 x largest offset, walls flat", shown=fv(up)),
                     b.bound_verdict(f"{part} slot centre-plane position", low, up, tol, "max", tol)))
    b.p(table(["Part", "Centre points", "Largest offset", "Lower value", "Upper value", "Verdict"], rows))

    # F8-2
    tol = S["mount_pos_rfs"]
    b.begin("S07-E6", "Bracket hole 2 measured at two depths (the one-centre assumption)", "s07_e6_hole_two_depths.csv", 4)
    b.p("New in v0.8 (request F8-2). The machine usually reports one centre per hole, at the top face; a pass from one "
        "centre holds only if the hole axis stands square to A. Here hole 2 of S07-E2 is measured at two depths, so the "
        "assumption is tested: the zone (a cylinder square to A) must hold the axis over the full thickness. Lower value: "
        "the measured centres only. Upper value: the axis carried to z = 0 and the full thickness (straight between and "
        "beyond the two depths).")
    b.show("s07_e6_hole_two_depths.csv")
    rs = b.read("s07_e6_hole_two_depths.csv")
    pts = [(float(r["z_mm"]), float(r["measured_x_mm"]) - float(r["basic_x_mm"]), float(r["measured_y_mm"]) - float(r["basic_y_mm"])) for r in rs]
    (z1, x1, y1), (z2, x2, y2) = pts
    ext = [(x1 + (x2 - x1) * (z - z1) / (z2 - z1), y1 + (y2 - y1) * (z - z1) / (z2 - z1)) for z in (0.0, T)]
    low = 2 * max(math.hypot(x1, y1), math.hypot(x2, y2))
    up = 2 * max([math.hypot(a, c) for a, c in ext] + [low / 2])
    b.p("Lower value = " + b.num("hole 2 two depths: actual position, measured centres (lower value)", low, "2 x largest centre distance", shown=fv(low))
        + "; upper value = " + b.num("hole 2 two depths: actual position over the full thickness (upper value)", up, "2 x largest distance at z = 0 or T", shown=fv(up))
        + ". Verdict: " + b.bound_verdict("hole 2 position (two depths)", low, up, tol, "max", tol)
        + ". Assumption row for the other holes: one centre per hole, at the top face; a pass holds if the hole axis is square to A.")

    # F8-4, F8-5, F8-6, and the S07.1 distances
    b.begin("S07-E7", "Card values: hole size, flange datum C, names and distances", "s07_hole_size.csv", 0, seeded=False)
    hs = b.read("s07_hole_size.csv")[0]
    b.p("New in v0.8. Hole size (request F8-6): " + b.num("bracket mount hole specified size", float(hs["specified_mm"]), "middle of the family limits", shown=hs["specified_mm"])
        + " ± " + b.num("bracket mount hole plus/minus", float(hs["plus_minus_mm"]), "half the family band", shown=hs["plus_minus_mm"])
        + f" (limits {hs['lower_limit_mm']} to {hs['upper_limit_mm']}).")
    b.p("Flange datum C and the RFS key (request F8-4): the frame value is the key flange_pos_rfs (an assumption of this "
        "builder: the family gives 0.2 at MMC; course 1 uses it at RFS). Scripts cite flange_pos_rfs only.")
    b.show("s07_flange_datum_c.csv")
    b.p("Spoken names (request F8-5):")
    b.show("s07_name_map.csv")
    rows = []
    for r in b.read("s07_e2_bracket_position.csv"):
        d = math.hypot(float(r["measured_x_mm"]) - float(r["basic_x_mm"]), float(r["measured_y_mm"]) - float(r["basic_y_mm"]))
        rows.append((r["hole"], b.num(f"bracket hole {r['hole']}: distance from true position", d, "sqrt(dx^2 + dy^2)", shown=fv(d)),
                     f"{S['mount_pos_rfs'] / 2:g}", "inside" if d <= S["mount_pos_rfs"] / 2 + EPS else "outside"))
    b.p("Distances from true position (S07.1; half the zone is " + f"{S['mount_pos_rfs'] / 2:g}" + "):")
    b.p(table(["Hole", "Distance", "Half the zone", "Inside?"], rows))

    # v0.8.1 F9-1: a clear practice case for S07.1
    tol = S["mount_pos_rfs"]
    b.begin("S07-E8", "S07.1 practice: one centre against the 0.25 zone", "s07_e8_practice_centre.csv", 2, seeded=False)
    r = b.read("s07_e8_practice_centre.csv")[0]
    dx, dy = float(r["dx_mm"]), float(r["dy_mm"])
    d = math.hypot(dx, dy)
    b.p(f"New in v0.8.1 (request F9-1). A centre {abs(dx):g} left and {abs(dy):g} high of true position (bracket zone "
        f"diameter {tol:g}, half {tol / 2:g}). Distance = sqrt({abs(dx):g}^2 + {abs(dy):g}^2) = "
        + b.num("S07.1 practice: distance from true position", d, "sqrt(dx^2 + dy^2)", shown=disp(d, 3))
        + "; actual position = 2 x distance = " + b.num("S07.1 practice: actual position (diameter)", 2 * d, "2 x sqrt(dx^2 + dy^2)", shown=disp(2 * d, 3))
        + ". Verdict: " + b.verdict("S07.1 practice position", 2 * d, tol, "max", tol) + ".")
    ok, m, near = b.verdicts[-1][2], b.verdicts[-1][3], b.verdicts[-1][4]
    b.f91 = ("S07-E8", d, 2 * d, ok, near)


def s07_display_section(b):
    S = b.spec
    f = {x[0]: x for x in b.facts}
    vt = {(c, l): (ok, m, nr) for c, l, ok, m, nr in b.verdicts}
    rows, b.n1_s07 = [], []
    def add(fid, what, tol, role):
        unr = b.raw[fid]
        if role == "about":
            shown, how = disp(round(unr, 3), 3), "nearest (D-C1-02: 'about')"
            same = True
            verdict = "-"
        elif role == "fit":
            shown, how = n1_display(unr, "down")
            same = float(shown) <= unr + 1e-12
            verdict = "-"
        else:
            if role == "auto":
                role = "up" if unr <= tol + EPS else "down"
            shown, how = n1_display(unr, role)
            same = (float(shown) <= tol + EPS) == (unr <= tol + EPS)
            verdict = ("PASS" if unr <= tol + EPS else "FAIL")
            if "lower value" in what or "largest measured offset" in what:
                verdict = "FAIL proven" if unr > tol + EPS else "FAIL not proven (lower value)"
            elif "upper value" in what:
                verdict = "PASS proven" if unr <= tol + EPS else "PASS not proven (upper value)"
        spoken = {"rounded up": "at most ", "rounded down": "at least "}.get(how, "about " if role == "about" else "") + shown
        if role == "fit":
            spoken = "about plus or minus " + shown
        rows.append((fid, what, f"{unr:.6f}".rstrip("0").rstrip("."), shown, how, spoken, "-" if tol is None else f"{tol:g}", verdict, "yes" if same else "NO"))
        if not same:
            b.n1_s07.append(fid)
    for ex, tol in (("S07-E1", S["flange_pos_rfs"]), ("S07-E2", S["mount_pos_rfs"])):
        for x in b.facts:
            if x[0].startswith(ex + "-") and "actual position" in x[1]:
                add(x[0], ("flange " if ex == "S07-E1" else "bracket ") + x[1], tol, "auto")
    conv = 2 * math.sqrt(2) * S["coord_tol_demo"]
    add("S07-E3-N01", "corner circle diameter", None, "about")
    add("S07-E3-N04", "plus/minus that fits inside the 0.25 circle", None, "fit")
    for x in b.facts:
        if x[0].startswith("S07-E3-") and "actual position" in x[1]:
            add(x[0], "test " + x[1], conv, "auto")
        if x[0].startswith("S07-E7-") and "distance from true position" in x[1]:
            add(x[0], x[1], S["mount_pos_rfs"] / 2, "auto")
        if x[0].startswith(("S07-E5-", "S07-E6-")) and ("lower value" in x[1] or "upper value" in x[1] or "largest measured offset" in x[1]):
            tol = 0.08 if x[0].startswith("S07-E5") else S["mount_pos_rfs"]
            if "largest measured offset" in x[1]:
                tol = tol / 2
            role = "down" if "lower value" in x[1] or "largest measured offset" in x[1] else "up"
            add(x[0], x[1], tol, role)
    return ("\n## S07 display rows (v0.8)\n\nRequest F8-0, rule N1 (as S06): a value that proves a PASS is rounded up "
            "(\"at most\"), one that proves a FAIL is rounded down (\"at least\"); exact values are shown as they are. "
            "The corner circle is \"about 0.283\" (D-C1-02, nearest); the plus/minus that fits inside the 0.25 circle is "
            "rounded down so that the square really fits. Borderline is judged on the unrounded value (S06-R1). The verdict "
            "on every display equals the verdict on the unrounded value (selfcheck).\n\n"
            + table(["Id", "What", "Unrounded", "Display", "Rounding", "Spoken", "Limit", "Verdict", "Verdict unchanged"], rows) + "\n")


def s07_v081_section(b):
    """v0.8.1: F9-1 display rows in their own table (v0.8 rows stay byte-identical); F9-3 is in the name map."""
    S = b.spec
    rows = []
    for x in b.facts:
        if x[0].startswith("S07-E8-"):
            tol = S["mount_pos_rfs"] / 2 if "distance" in x[1] else S["mount_pos_rfs"]
            unr = b.raw[x[0]]
            shown, how = n1_display(unr, "up" if unr <= tol else "down")
            same = (float(shown) <= tol) == (unr <= tol)
            rows.append((x[0], x[1], f"{unr:.6f}".rstrip("0").rstrip("."), shown, how, shown if how == "exact" else
                         ("at most " if how == "rounded up" else "at least ") + shown, f"{tol:g}",
                         "PASS" if unr <= tol else "FAIL", "yes" if same else "NO"))
            if not same:
                b.n1_s07 = getattr(b, "n1_s07", []) + [x[0]]
    return ("\n## S07 additions (v0.8.1)\n\nF9-1 display rows (S07.1 practice), rule N1 as above. F9-3: the S07 name "
            "map now also maps the S07-E5 slot parts S1 and S2 to bracket R1 and R2 (data/s07_name_map.csv).\n\n"
            + table(["Id", "What", "Unrounded", "Display", "Rounding", "Spoken", "Limit", "Verdict", "Verdict unchanged"], rows) + "\n")


def s07_v08_checks(b):
    problems = [f"S07 N1 display changes the verdict of {x}" for x in getattr(b, "n1_s07", [])]
    tsq = b.spec["coord_tol_demo"]
    for r in b.read("s07_e4_acceptance_sim.csv"):
        n, sq, rd, rs, lo = (int(r[k]) for k in ("n", "square_accept_n", "round_accept_n", "rescued_n", "lost_n"))
        if lo != 0 or rd - sq != rs:
            problems.append(f"sim {r['case']} {r['sigma_mm']}: lost must be 0 and rescued = round - square")
    c1 = {float(r["sigma"]): r for r in b.read("s07_e4_sim_source_c1.csv")}
    for r in b.read("s07_e4_acceptance_sim.csv"):
        if r["case"] != "centred":
            continue
        n = int(r["n"])
        src = c1[float(r["sigma_mm"])]
        if float(src["lost"]) != 0:
            problems.append("C1 file: lost is not 0")
        for k_ours, k_c1 in (("square_accept_n", "square_accept"), ("round_accept_n", "round_accept")):
            p = int(r[k_ours]) / n
            se = math.sqrt(max(p * (1 - p), 1e-12) / n)
            if abs(p - float(src[k_c1])) > 4 * se + 1e-4:
                problems.append(f"sim sigma {r['sigma_mm']}: re-run {k_ours} {p:.4f} differs from the C1 file {src[k_c1]}")
    off = next(r for r in b.read("s07_e4_acceptance_sim.csv") if r["case"] == "offset")
    if (round(int(off["square_accept_n"]) / 1e4, 1), round(int(off["round_accept_n"]) / 1e4, 1)) != (88.3, 98.0):
        problems.append("offset case does not give D-C1-01's 88.3 -> 98.0")
    sm = b.read("s07_e4_sim_sample.csv")
    if len(sm) != 1000:
        problems.append("sample file is not 1000 centres")
    if any(abs(float(r["dx_mm"])) <= tsq and abs(float(r["dy_mm"])) <= tsq and float(r["dx_mm"]) ** 2 + float(r["dy_mm"]) ** 2 > 2 * tsq * tsq + EPS
           for r in sm):
        problems.append("sample: a centre accepted by the square is rejected by the circle")
    vt = {(c, l): (ok, m, nr) for c, l, ok, m, nr in b.verdicts}
    if vt[("S07-E5", "S1 slot centre-plane position")][0] is not True or vt[("S07-E5", "S2 slot centre-plane position")][0] is not False:
        problems.append("S07-E5: R1 must pass and R2 must fail")
    hs = b.read("s07_hole_size.csv")[0]
    if (float(hs["specified_mm"]) - float(hs["plus_minus_mm"]), float(hs["specified_mm"]) + float(hs["plus_minus_mm"])) != \
            (b.spec["mount_dia_min"], b.spec["mount_dia_max"]):
        problems.append("hole size 9.1 +/- 0.1 does not give the family limits")
    names = b.read("s07_name_map.csv")
    if len(names) != 16 or {r["spoken_name"] for r in names[14:]} != {"bracket R1", "bracket R2"}:
        problems.append("S07 name map is not 4 + 4 + 6 rows plus the two slot parts")
    fid, d, pos, ok, near = b.f91
    if abs(d - 0.15) > 1e-12 or ok or near:
        problems.append("F9-1: practice centre must be exactly 0.15 from true position, a FAIL and not borderline")
    for name, text in b.files.items():
        if name.startswith("s07_") and name not in ("s07_e1_flange_position.csv", "s07_e2_bracket_position.csv",
                                                     "s07_e3_coordinate_vs_position.csv") and not text.startswith("# synthetic, fictional\n"):
            problems.append(f"{name}: no 'synthetic, fictional' header")
    return problems


def s08(b):
    b.begin("S08-E1", "A CMM report on one bracket (RFS)", "s08_e1_cmm_report.csv", 12)
    b.p("A synthetic CMM report with 12 lines for one bracket. Size lines give the measured diameter and its limits. Form "
        "and orientation lines give the measured zone width. Position lines give the deviations of the hole axis in x and "
        "y from true position; the reader works out the actual position. All position tolerances are RFS: the hole size "
        "does not change the position tolerance.")
    b.show("s08_e1_cmm_report.csv")
    b.p("Formulas: size passes when lower limit <= measured <= upper limit. Flatness and perpendicularity pass when "
        "measured <= tolerance. Position: actual position (diameter) = 2 x sqrt(dx^2 + dy^2), passes when <= tolerance.")
    rows, npass, trap = [], 0, 0
    for r in b.read("s08_e1_cmm_report.csv"):
        ln, ch = r["line"], r["characteristic"]
        if ch == "diameter":
            m, lo, hi = float(r["measured_mm"]), float(r["lower_limit_mm"]), float(r["upper_limit_mm"])
            ok1, m1, n1 = b.judge(f"line {ln} lower", m, lo, "min", hi - lo)
            ok2, m2, n2 = b.judge(f"line {ln} upper", m, hi, "max", hi - lo)
            ok, mg, near = ok1 and ok2, min(m1, m2), n1 or n2
            work = f"{lo:.3f} <= {m:.3f} <= {hi:.3f}? distance to nearest limit " + b.num(f"line {ln} distance to nearest limit", mg, "smallest of \\|measured - limit\\|")
        elif ch.startswith("position"):
            dx, dy, tol = float(r["dev_x_mm"]), float(r["dev_y_mm"]), float(r["geo_tol_mm"])
            pos = 2 * math.hypot(dx, dy)
            ok, mg, near = b.judge(f"line {ln} position", pos, tol, "max", tol)
            trap += (pos / 2 <= tol and not ok)
            work = (f"2 x sqrt({dx * dx:.6f} + {dy * dy:.6f}) = "
                    + b.num(f"line {ln} actual position (diameter)", pos, "2 x sqrt(dx^2 + dy^2)", "mm", 4) + f" against {tol:g}")
        else:
            m, tol = float(r["measured_mm"]), float(r["geo_tol_mm"])
            ok, mg, near = b.judge(f"line {ln} {ch}", m, tol, "max", tol)
            work = f"{m:.3f} against {tol:g}: difference " + b.num(f"line {ln} distance to the tolerance", mg, "\\|measured - tolerance\\|")
        npass += ok
        side = "inside" if ok else "outside"
        rows.append((ln, r["feature"], ch, work, word(ok) + (f" (borderline, {mg:.4f} mm {side})" if near else "")))
    b.p(table(["Line", "Feature", "Characteristic", "Working", "Verdict"], rows))
    b.p("Summary: " + b.num("report lines that pass", npass, "count of PASS lines", "count", 0) + " lines pass and "
        + b.num("report lines that fail", len(rows) - npass, "count of FAIL lines", "count", 0)
        + " lines fail, so the part is rejected. Reading trap: on "
        + b.num("position lines where the radial deviation alone looks acceptable", trap,
                "count of lines where sqrt(dx^2 + dy^2) <= tolerance but 2 x sqrt(dx^2 + dy^2) > tolerance", "count", 0)
        + " position line the radial distance sqrt(dx^2 + dy^2) is smaller than the tolerance number, yet the hole fails, "
          "because the tolerance is a diameter and the distance must be doubled first.")
    s08_v09(b)


# ----------------------------------------------------------------------------
# v0.9: S08 requests F10-1 to F10-5. The D-C1-06 decision rule: band = result +/- U.
def u_rule(b):
    return {r["key"]: r["value"] for r in b.read("s08_u_rule.csv")}


def band_verdict(lo, hi, lim_lo, lim_hi):
    if lim_lo - EPS <= lo and hi <= lim_hi + EPS:
        return "PASS"
    if hi < lim_lo - EPS or lo > lim_hi + EPS:
        return "FAIL"
    return "CANNOT DECIDE"


def box_dist(dx, dy, U):
    """Smallest and largest distance from true position when dx and dy are each uncertain by +/- U."""
    nx = 0.0 if abs(dx) <= U else abs(dx) - U
    ny = 0.0 if abs(dy) <= U else abs(dy) - U
    return math.hypot(nx, ny), math.hypot(abs(dx) + U, abs(dy) + U)


def line_bands(r, U):
    """For one report line: (value, kind, (lo_a, hi_a), (lo_b, hi_b), lim_lo, lim_hi)."""
    ch = r["characteristic"]
    if ch in ("diameter", "width"):
        m = float(r["measured_mm"])
        lo, hi = float(r["lower_limit_mm"]), float(r["upper_limit_mm"])
        return m, "size", (m - U, m + U), (m - U, m + U), lo, hi
    tol = float(r["geo_tol_mm"])
    if ch.startswith("position"):
        dx = float(r["dev_x_mm"])
        if r["dev_y_mm"]:
            dy = float(r["dev_y_mm"])
            v = 2 * math.hypot(dx, dy)
            dmin, dmax = box_dist(dx, dy, U)
            return v, "position", (v - U, v + U), (2 * dmin, 2 * dmax), -1e9, tol
        v = 2 * abs(dx)                                   # centre plane: one offset
        return v, "position (centre plane)", (v - U, v + U), (2 * max(abs(dx) - U, 0.0), 2 * (abs(dx) + U)), -1e9, tol
    w = float(r["measured_mm"])
    return w, "zone", (w - U, w + U), (w - U, w + U), -1e9, tol


def out3(lo, hi):
    """Band ends rounded outward to 3 decimals: lower end down, upper end up."""
    return (disp(math.floor(round(lo * 1000, 9)) / 1000, 3), disp(math.ceil(round(hi * 1000, 9)) / 1000, 3))


def s08_v09(b):
    S = b.spec
    U = float(u_rule(b)["U"])
    # F10-1
    b.begin("S08-E2", "The end-to-end bracket: our example report", "s08_e2_end_to_end_report.csv", 12, seeded=False)
    b.p("New in v0.9 (request F10-1). The bracket from drawing to report, in our own report layout: the S07-E2 hole errors, "
        "hole sizes inside 9.1 ± 0.1 (seeded), line 9 the perpendicularity of bracket P1 (S06-E4 B1, its range), the slot "
        "widths of bracket R1 (S06-E6) and the slot centre-plane position of bracket R1 (S07-E5: the largest offset over "
        "the thickness, rounded up to 0.0001). Every value is copied by the generator from those files.")
    b.show("s08_e2_end_to_end_report.csv")
    rows = []
    for r in b.read("s08_e2_end_to_end_report.csv"):
        v, kind, ba, bb, llo, lhi = line_bands(r, U)
        if kind.startswith("position"):
            rows.append((r["line"], r["feature"], (f"2 x sqrt({float(r['dev_x_mm']) ** 2:.6f} + {float(r['dev_y_mm']) ** 2:.6f}) = "
                                                    if kind == "position" else f"2 x {abs(float(r['dev_x_mm'])):g} = ")
                         + b.num(f"S08-E2 line {r['line']} actual position (diameter)", v,
                                 "2 x sqrt(dx^2 + dy^2)" if kind == "position" else "2 x offset", shown=fv(v)), r["geo_tol_mm"]))
    b.p(table(["Line", "Feature", "Actual position", "Tolerance"], rows))
    b.p("Every line is judged in S08-E3 under the rule with both position options.")

    # F10-3, F10-2, F10-4
    b.begin("S08-E3", "The uncertainty rule on both reports (position options a and b)", "s08_u_rule.csv", 0, seeded=False)
    ur = u_rule(b)
    b.p("New in v0.9 (requests F10-2 to F10-4). " + ur["U text"] + ". " + ur["rule"] + " " + ur["note"] + " Position lines: "
        "option (a) " + ur["position option a"] + "; option (b) " + ur["position option b"] + ". " + ur["ruling"] + ". Band "
        "ends are shown rounded outward (lower end down, upper end up); the verdict comes from the unrounded band.")
    for code, fname in (("S08-E1", "s08_e1_cmm_report.csv"), ("S08-E2", "s08_e2_end_to_end_report.csv")):
        rows, cnt = [], {"a": {}, "b": {}}
        for r in b.read(fname):
            v, kind, ba, bb, llo, lhi = line_bands(r, U)
            va, vb = band_verdict(*ba, llo, lhi), band_verdict(*bb, llo, lhi)
            cnt["a"][va] = cnt["a"].get(va, 0) + 1
            cnt["b"][vb] = cnt["b"].get(vb, 0) + 1
            nou = band_verdict(v, v, llo, lhi)
            lim = (f"{r['lower_limit_mm']} to {r['upper_limit_mm']}" if kind == "size" else f"<= {lhi:g}")
            shown = f"{v:.3f}" if kind == "size" else fv(v)
            rows.append((r["line"], r["feature"], kind, shown, "{} to {}".format(*out3(*ba)), va,
                         "{} to {}".format(*out3(*bb)) if bb != ba else "same as (a)", vb, lim, nou))
            b.band_rows = getattr(b, "band_rows", []) + [(code, r["line"], kind, v, ba, bb, va, vb, nou)]
        b.p(f"{code}:")
        b.p(table(["Line", "Feature", "Kind", "Value", "Band (a)", "Verdict (a)", "Band (b)", "Verdict (b)", "Limit", "Verdict without U"], rows))
        for opt in ("a", "b"):
            b.p(f"{code}, option ({opt}): " + ", ".join(
                f"{k} " + b.num(f"{code} option ({opt}): lines {k}", cnt[opt].get(k, 0), "count of lines", "count", 0)
                for k in ("PASS", "FAIL", "CANNOT DECIDE")) + ". The part fails if any line fails.")
    r10 = {r["line"]: r for r in b.read("s08_e1_cmm_report.csv")}["10"]
    d10 = math.hypot(float(r10["dev_x_mm"]), float(r10["dev_y_mm"]))
    b.p("Line 10 of S08-E1: distance from true position " + b.num("S08-E1 line 10 distance from true position", d10, "sqrt(dx^2 + dy^2)", shown=fv(d10))
        + " (about " + disp(round(d10, 3), 3) + "), smaller than 0.25, yet the actual position (twice the distance) fails.")
    s08_v091(b)


def s08_v091(b):
    """v0.9.1 F11-1: the slot band from the wall readings (seat 16 model, PMO ruling 1): each of the four wall
    readings may be off by U; the centre plane is carried over the full thickness; worst case over every
    combination (the actual position is piecewise linear in the readings, so the corners give the extremes)."""
    import itertools
    S = b.spec
    U = float(u_rule(b)["U"])
    tol, T = 0.08, S["bracket_thickness"]
    rs = [r for r in b.read("s06_e6_slot_walls.csv") if r["part"] == "S1"]
    base = [(float(r["z_mm"]), r["wall"], float(r["x_mm"])) for r in rs]
    def actual(vals):
        w = {(z, wl): v for (z, wl, _), v in zip(base, vals)}
        zs = sorted({z for z, _ in w})
        mid = {z: (w[(z, "left")] + w[(z, "right")]) / 2 for z in zs}
        sl = (mid[zs[1]] - mid[zs[0]]) / (zs[1] - zs[0])
        pts = list(mid.values()) + [mid[zs[0]] + sl * (z - zs[0]) for z in (0.0, T)]
        return 2 * max(abs(m - S["bracket_length"] / 2) for m in pts)
    nominal = actual([v for _, _, v in base])
    corners = [actual([v + sgn * U for (_, _, v), sgn in zip(base, signs)]) for signs in itertools.product((-1, 1), repeat=len(base))]
    up, low = max(corners), min(corners)
    b.begin("S08-E4", "The slot band from the wall readings (bracket R1)", "s06_e6_slot_walls.csv", 4)
    b.p(f"New in v0.9.1 (request F11-1; seat 16 model, PMO ruling 1). The measured values on S08-E2 line 12 are the four "
        f"wall readings of bracket R1. Each may be off by {U:g}. The centre plane is carried over the full thickness {T:g}, "
        f"so an error at the readings grows to {T:g} / {(sorted({z for z, _, _ in base})[1] - sorted({z for z, _, _ in base})[0]) / 2:g} x "
        "the reading error on the actual position at the far face. "
        "Worst case over every combination of the four readings. This adds to the v0.9 S08-E3 row, which puts the "
        "band on the printed offset.")
    b.p("Actual position from the readings = " + b.num("S08-E4 slot R1: actual position from the wall readings", nominal, "2 x largest centre-plane offset over the thickness", shown=fv(nominal))
        + "; band " + b.num("S08-E4 slot R1: band lower end (wall readings off by U)", low, "worst case, lowest", shown=fv(low))
        + " to " + b.num("S08-E4 slot R1: band upper end (wall readings off by U)", up, "worst case, highest", shown=fv(up))
        + f", against {tol:g}: " + band_verdict(low, up, -1e9, tol) + ".")
    b.f111 = (nominal, low, up, tol)


def s08_v091_section(b):
    nominal, low, up, tol = b.f111
    fid = next(x[0] for x in b.facts if x[0].startswith("S08-E4-") and "upper end" in x[1])
    shown, how = n1_display(up, "up")
    same = (float(shown) <= tol) == (up <= tol)
    b.f111_ok = same and shown == "0.054" and how == "rounded up"
    s07v = b.raw["S07-E2-N12"]
    s07s, s07h = n1_display(s07v, "down" if s07v > b.spec["mount_pos_rfs"] else "up")
    c, ln, kind, v8, ba, bb, va, vb, nou = next(x for x in b.band_rows if x[0] == "S08-E2" and x[1] == "8")
    ba_s = out3(*ba)
    return ("\n## S08 additions (v0.9.1)\n\n"
            + table(["Id", "Key", "Value"], [
                ("S08-U8", "scope", "The U row and the decision rule apply to the S08 examples only (S08-E1 to S08-E4). In S05 "
                                    "to S07 the readings are taken as exact (PMO ruling). The S05 to S07 change table above "
                                    "is kept as information only."),
                ("S08-N1", "display-rule note", f"S07 shows a bound by rule N1 (bracket hole 4, S07-E2-N12: \"at least {s07s}\", "
                                                f"{s07h}, readings taken as exact). S08 shows a value with a band (the same hole, "
                                                f"S08-E2 line 8: \"about {disp(round(v8, 3), 3)}\", band {ba_s[0]} to {ba_s[1]} by "
                                                "option a). They are different things under different rules; scripts state them "
                                                "as different things and never as two values of one quantity.")])
            + "\n\nF11-1 display row:\n\n"
            + table(["Id", "What", "Unrounded", "Display", "Rounding", "Spoken", "Limit", "Verdict", "Verdict unchanged"],
                    [(fid, "slot R1 band upper end, wall readings off by U", f"{up:.6f}".rstrip("0").rstrip("."), shown, how,
                      "at most " + shown, f"{tol:g}", band_verdict(low, up, -1e9, tol), "yes" if same else "NO")]) + "\n")


def s08_v09_section(b):
    S = b.spec
    U = float(u_rule(b)["U"])
    # display rows (F10-3)
    disp_rows = []
    for x in b.facts:
        if (x[0].startswith("S08-E1-") and "actual position" in x[1]) or (x[0].startswith("S08-E2-")) or \
                (x[0].startswith("S08-E3-") and "distance" in x[1]):
            unr = b.raw[x[0]]
            disp_rows.append((x[0], x[1], f"{unr:.6f}".rstrip("0").rstrip("."), disp(round(unr, 3), 3),
                              "about " + disp(round(unr, 3), 3) if abs(unr - round(unr, 3)) > 1e-9 else disp(unr, 3)))
    band = [(c, ln, kind, "{} to {}".format(*out3(*ba)), va, "{} to {}".format(*out3(*bb)), vb, nou)
            for c, ln, kind, v, ba, bb, va, vb, nou in b.band_rows]
    # S05-S07 verdicts under the rule (seat 20 note)
    ch = s08_changes(b, U)
    changed_a = [r for r in ch if r[3] != r[2]]
    changed_b = [r for r in ch if r[4] != r[2]]
    b.u_changes = (changed_a, changed_b)
    return ("\n## S08 decision rule (v0.9)\n\n"
            + table(["Id", "Key", "Value"], [(f"S08-U{i + 1}", k, v) for i, (k, v) in enumerate(u_rule(b).items())])
            + "\n\nDisplay rows (request F10-3): computed values shown to 3 decimals, \"about\" when rounded; with a band "
            "no bound direction is needed.\n\n"
            + table(["Id", "What", "Unrounded", "Display", "Spoken"], disp_rows)
            + "\n\nBands (both reports; ends rounded outward):\n\n"
            + table(["Report", "Line", "Kind", "Band (a)", "Verdict (a)", "Band (b)", "Verdict (b)", "Verdict without U"], band)
            + f"\n\nS05 to S07 verdicts under the rule (seat 20 note; U = {U:g} on the deciding value; position lines by "
            "option (a) on the actual position, or option (b) on each coordinate with the worst case carried to the actual "
            "position; designed grey cases stay cannot decide and are not listed). Verdicts that change:\n\n"
            + table(["Example", "Check", "Verdict without U", "Option (a)", "Option (b)"],
                    [r[:5] for r in ch if r[3] != r[2] or r[4] != r[2]])
            + f"\n\nCount of S05 to S07 verdicts that change: option (a) {len(changed_a)}, option (b) {len(changed_b)}, of "
            f"{len(ch)} decided verdicts.\n")


def s08_changes(b, U):
    """(code, label, old, new a, new b) for every decided S05-S07 verdict."""
    S = b.spec
    pos = {}
    for code, fname, tol in (("S07-E1", "s07_e1_flange_position.csv", S["flange_pos_rfs"]),
                             ("S07-E2", "s07_e2_bracket_position.csv", S["mount_pos_rfs"])):
        for r in b.read(fname):
            pos[(code, f"hole {r['hole']} position")] = (float(r["measured_x_mm"]) - float(r["basic_x_mm"]),
                                                          float(r["measured_y_mm"]) - float(r["basic_y_mm"]), tol)
    conv = 2 * math.sqrt(2) * S["coord_tol_demo"]
    for r in b.read("s07_e3_coordinate_vs_position.csv"):
        pos[("S07-E3", f"hole {r['hole']} position")] = (float(r["dx_mm"]), float(r["dy_mm"]), conv)
    r8 = b.read("s07_e8_practice_centre.csv")[0]
    pos[("S07-E8", "S07.1 practice position")] = (float(r8["dx_mm"]), float(r8["dy_mm"]), S["mount_pos_rfs"])
    rs = b.read("s07_e6_hole_two_depths.csv")
    p6 = [(float(r["z_mm"]), float(r["measured_x_mm"]) - float(r["basic_x_mm"]), float(r["measured_y_mm"]) - float(r["basic_y_mm"])) for r in rs]
    (z1, x1, y1), (z2, x2, y2) = p6
    ends = [(x1 + (x2 - x1) * (z - z1) / (z2 - z1), y1 + (y2 - y1) * (z - z1) / (z2 - z1)) for z in (0.0, S["bracket_thickness"])]
    far = max(ends + [(x1, y1), (x2, y2)], key=lambda q: math.hypot(*q))
    pos[("S07-E6", "hole 2 position (two depths)")] = (far[0], far[1], S["mount_pos_rfs"])
    slot = {}
    for part, rs in groups(b.read("s06_e6_slot_walls.csv"), "part").items():
        w = {(float(r["z_mm"]), r["wall"]): float(r["x_mm"]) for r in rs}
        zs = sorted({z for z, _ in w})
        mid = {z: (w[(z, "left")] + w[(z, "right")]) / 2 for z in zs}
        sl = (mid[zs[1]] - mid[zs[0]]) / (zs[1] - zs[0])
        allm = list(mid.values()) + [mid[zs[0]] + sl * (z - zs[0]) for z in (0.0, S["bracket_thickness"])]
        slot[part] = (max(abs(m - 60) for m in mid.values()), max(abs(m - 60) for m in allm))
    out = []
    for c, l, ok, m, nr in b.verdicts:
        if ok is None or not c[:3] in ("S05", "S06", "S07"):
            continue
        old = word(ok)
        gen = "PASS" if ok and m >= U - EPS else "FAIL" if (not ok) and m > U + EPS else "CANNOT DECIDE"
        new_a, new_b = gen, gen
        if (c, l) in pos:
            dx, dy, tol = pos[(c, l)]
            dmin, dmax = box_dist(dx, dy, U)
            new_b = band_verdict(2 * dmin, 2 * dmax, -1e9, tol)
        elif c == "S07-E5":
            part = l.split()[0]
            low_off, up_off = slot[part]
            off = up_off if ok else low_off
            new_b = band_verdict(2 * max(off - U, 0.0), 2 * (off + U), -1e9, 0.08)
        out.append((c, l, old, new_a, new_b))
    return out


def s08_v09_checks(b):
    problems = []
    U = float(u_rule(b)["U"])
    if U != 0.005:
        problems.append("U row is not 0.005")
    rows = {(c, ln): (va, vb, nou) for c, ln, kind, v, ba, bb, va, vb, nou in b.band_rows}
    for (c, ln), (va, vb, nou) in rows.items():
        if nou == "PASS" and "FAIL" in (va, vb) or nou == "FAIL" and "PASS" in (va, vb):
            problems.append(f"{c} line {ln}: the band flips a verdict (must only add cannot decide)")
    ca, cb = b.u_changes
    keys_a = {(r[0], r[1]) for r in ca}
    for need in (("S07-E2", "hole 4 position"), ("S07-E1", "hole 2 position")):
        if need not in keys_a:
            problems.append(f"seat 20 note: {need} should become cannot decide under option (a)")
    if any(r[3] not in ("CANNOT DECIDE",) for r in ca) or any(r[4] not in ("CANNOT DECIDE",) for r in cb):
        problems.append("a verdict under the rule changes to something other than cannot decide")
    for name, text in b.files.items():
        if name.startswith("s08_") and name != "s08_e1_cmm_report.csv" and not text.startswith("# synthetic, fictional\n"):
            problems.append(f"{name}: no 'synthetic, fictional' header")
    nm = b.read("s08_name_map.csv")
    if len(nm) != 25 or nm[0]["spoken_name"] != "our example report":
        problems.append("S08 name map rows")
    return problems


# ----------------------------------------------------------------------------
# v0.10: S09 requests F12-1 to F12-5. The ten checks of our checker's list, as functions
# over a callout table (rows), a title block row and the brief.
def s09_model_rows(b):
    return [{**r, "count_shown": "yes", "modifier": "none", "unboxed": ""} for r in b.read("s09_e1_capstone_callouts.csv")]


def s09_checks(rows, tb, brief, spec):
    """Returns {check number: list of (item, finding)}."""
    out = {k: [] for k in range(1, 11)}
    order = ["A", "B", "C"]
    want = {"A": brief["sits on"], "B": brief["against the fence"], "C": brief["meets the stop"]}
    fam_limits = {"mount holes": (spec["mount_dia_min"], spec["mount_dia_max"]),
                  "dowel holes": (spec["dowel_dia_min"], spec["dowel_dia_max"])}
    dat = {r["datum_feature"]: r for r in rows if r["datum_feature"]}
    for d in order:                                                     # 1
        if d not in dat or dat[d]["feature"] != want[d]:
            out[1].append((dat.get(d, {}).get("item", "-"), f"datum {d} is not on the {want[d]}"))
    for r in rows:
        if r["datum_feature"] and not (r["control"] and r["tolerance_mm"]):          # 2
            out[2].append((r["item"], f"datum feature {r['datum_feature']} has no control"))
        if r["control"]:
            refs = r["datum_refs"].split()
            if refs != order[:len(refs)] or (r["control"] != "flatness" and not refs):  # 3
                out[3].append((r["item"], f"datum order {' '.join(refs) or 'none'}"))
        if r["feature"] in fam_limits:                                               # 4
            lim = r["size_limits_mm"].split(" to ")
            ok = len(lim) == 2 and all(q.replace(".", "", 1).isdigit() for q in lim) and \
                (float(lim[0]), float(lim[1])) == fam_limits[r["feature"]]
            if not ok:
                out[4].append((r["item"], f"size '{r['size_limits_mm']}' is not two limits equal to the family limits"))
        if r["control"] == "position" and (not r["size_limits_mm"] or r["diameter_symbol"] != "yes"):   # 5
            out[5].append((r["item"], "position without a feature of size or without the diameter sign"))
        if r["control"] == "position" and (not r["basic_dimensions_mm"] or r["unboxed"]):               # 6
            out[6].append((r["item"], f"basic dimension not boxed: {r['unboxed'] or 'none given'}"))
        if int(r["count"]) > 1 and r["count_shown"] != "yes":                                           # 7
            out[7].append((r["item"], "the count is not shown"))
        if r["modifier"] not in ("", "none") or r["control"] in ("concentricity", "symmetry"):          # 9
            out[9].append((r["item"], f"modifier {r['modifier']} or a removed symbol"))
    t = {r["feature"]: r for r in rows}
    try:                                                                                                # 8
        fa = float(dat["A"]["tolerance_mm"]); pb = float(dat["B"]["tolerance_mm"])
        pm = float(t["mount holes"]["tolerance_mm"]); pd = float(t["dowel holes"]["tolerance_mm"])
        if not (fa < pb < pm and pd <= pm):
            out[8].append((dat["A"]["item"], f"values do not step up ({fa:g}, {pb:g}, {pm:g}; dowel {pd:g})"))
    except (KeyError, ValueError):
        out[8].append(("-", "a value is missing"))
    if not (tb["units"] and tb["standard_note"] == "yes" and tb["general_tolerance_mm"] and tb["projection_symbol"] == "yes"):   # 10
        out[10].append(("title block", "units, standard note, general tolerance or projection symbol missing"))
    return out


def s09_v010(b):
    S = b.spec
    notes = {r["key"]: r for r in b.read("s09_notes.csv")}
    b.p("Note (v0.10, request F12-1): " + notes["slot"]["value"] + ". No new numbers.")
    brief = {r["key"]: r["value"] for r in b.read("s09_brief.csv")}
    tbs = {r["sheet"]: r for r in b.read("s09_e2_title_block_notes.csv")}
    b.begin("S09-E2", "The first draft: one slip for each check", "s09_e2_draft_callouts.csv", 0, seeded=False)
    b.p("New in v0.10 (request F12-2). The first draft is the model answer (S09-E1) with ten planted slips, one for each "
        "check of our checker's list. Every value is from S09-E1, except that the datum A flatness takes the mount hole "
        "position value (slip 8). The checks run as code on the model answer (no finding) and on the draft (one finding "
        "each). The brief (request F12-4):")
    b.show("s09_brief.csv")
    b.show("s09_e2_draft_callouts.csv")
    b.show("s09_e2_title_block_notes.csv")
    slips = b.read("s09_e2_slips.csv")
    draft = b.read("s09_e2_draft_callouts.csv")
    res_d = s09_checks(draft, tbs["first draft"], brief, S)
    res_m = s09_checks(s09_model_rows(b), tbs["model answer"], brief, S)
    rows = []
    for sl in slips:
        k = int(sl["check"])
        f = res_d[k]
        rows.append((sl["slip"], k, sl["item"], sl["what_the_draft_shows"], "; ".join(x[1] for x in f) or "NONE", sl["fix"]))
    b.p(table(["Slip", "Check", "Item", "What the draft shows", "Checker finding (by code)", "The fix"], rows))
    b.p("Findings by code: model answer " + b.num("S09 checks: findings on the model answer", sum(len(v) for v in res_m.values()), "count", "count", 0)
        + "; first draft " + b.num("S09 checks: findings on the first draft", sum(len(v) for v in res_d.values()), "count", "count", 0)
        + " (one per check).")
    b.s09 = (res_m, res_d, slips, draft, tbs, brief)


def s09_facts_section(b):
    S = b.spec
    notes = b.read("s09_notes.csv")
    tb = b.read("s09_title_block.csv")
    return ("\n## S09 additions (v0.10)\n\n"
            + table(["Id", "Key", "Value", "Source"],
                    [(f"S09-T{i + 1}", r["key"], r["value"], r["source"]) for i, r in enumerate(notes)]
                    + [("S09-T6", "brief", "; ".join(f"{r['key']}: {r['value']}" for r in b.read("s09_brief.csv")), "F12-4")])
            + "\n\nTitle block field set (request F12-3; \"SIGNED OFF\" replaces \"APPROVED\"). Note for the coordinator and "
            "seat 20: the signed S01 sheet still shows \"APPROVED\" in its title block and revision table; that sheet is not "
            "changed here.\n\n"
            + table(["Page", "Field", "Value"], [(r["page"], r["field"], r["value"] or "(blank)") for r in tb])
            + "\n\nRevision block (v0.10.1, request F12-6; the start page has no revision rows):\n\n"
            + table(list(b.read("s09_revision_block.csv")[0].keys()), [list(r.values()) for r in b.read("s09_revision_block.csv")]) + "\n")


def s09_v010_checks(b):
    import datetime
    problems = []
    S = b.spec
    res_m, res_d, slips, draft, tbs, brief = b.s09
    if any(res_m.values()):
        problems.append(f"S09: the model answer has findings: {res_m}")
    for k in range(1, 11):
        if len(res_d[k]) != 1:
            problems.append(f"S09 draft: check {k} finds {len(res_d[k])}, not 1")
    for sl in slips:
        f = res_d[int(sl["check"])]
        if len(f) == 1 and f[0][0] != sl["item"]:
            problems.append(f"S09 draft: check {sl['check']} finds item {f[0][0]}, not the planted slip at item {sl['item']}")
    # mutation: undo each slip alone; only its own check clears
    model = {r["item"]: r for r in s09_model_rows(b)}
    for sl in slips:
        k = int(sl["check"])
        rows = [dict(r) for r in draft]
        tb = dict(tbs["first draft"])
        if sl["item"] == "title block":
            tb[sl["field"]] = tbs["model answer"][sl["field"]]
        else:
            r = next(x for x in rows if x["item"] == sl["item"])
            r[sl["field"]] = model[sl["item"]][sl["field"]]
            if sl["field"] == "control":
                r["tolerance_mm"], r["datum_refs"] = model[sl["item"]]["tolerance_mm"], model[sl["item"]]["datum_refs"]
        res = s09_checks(rows, tb, brief, S)
        for j in range(1, 11):
            if (j == k and res[j]) or (j != k and len(res[j]) != len(res_d[j])):
                problems.append(f"S09 mutation: undoing slip {sl['slip']} changes check {j} wrongly")
    # the model answer equals the S01 sheet values (family and spec rows the S01 sheet was drawn from)
    m = {r["feature"]: r for r in b.read("s09_e1_capstone_callouts.csv")}
    sheet = {r["item"]: r["value"] for r in b.read("s01_e1_bracket_sheet.csv")}
    want = [(m["bottom mounting face"]["tolerance_mm"], S["flatness_A"]), (m["long edge"]["tolerance_mm"], S["bracket_perp_B"]),
            (m["short edge"]["tolerance_mm"], S["bracket_perp_C"]), (m["mount holes"]["tolerance_mm"], S["mount_pos_rfs"]),
            (m["dowel holes"]["tolerance_mm"], S["dowel_pos"]),
            (m["mount holes"]["size_limits_mm"].split(" to ")[0], float(sheet["mount holes: smallest diameter"])),
            (m["mount holes"]["size_limits_mm"].split(" to ")[1], float(sheet["mount holes: largest diameter"])),
            (m["dowel holes"]["size_limits_mm"].split(" to ")[0], float(sheet["dowel holes: smallest diameter"])),
            (m["dowel holes"]["size_limits_mm"].split(" to ")[1], float(sheet["dowel holes: largest diameter"]))]
    for got, exp in want:
        if abs(float(got) - float(exp)) > 1e-9:
            problems.append(f"S09-E1 value {got} differs from the S01 sheet value {exp}")
    for r in b.read("s09_revision_block.csv"):
        y, mo, d = (int(q) for q in r["DATE"].split("-"))
        if datetime.date(y, mo, d).weekday() < 5:
            problems.append(f"revision block date {r['DATE']} is not on a weekend")
    if any("APPROVED" in k.upper() for k in b.read("s09_revision_block.csv")[0]):
        problems.append("revision block has a column named APPROVED")
    tbd = {(r["page"], r["field"]): r["value"] for r in b.read("s09_title_block.csv")}
    if not (tbd[("start", "DATE")] == "" and tbd[("start", "REV")] == "–" and tbd[("solution", "REV")] == "A"
            and tbd[("solution", "DATE")] == "2026-09-12" and tbd[("solution", "SIGNED OFF")] == "COURSE OWNER"):
        problems.append("F12-6: title block fields do not follow PMO ruling 7")
    if not (tbd[("solution", "DRAWN")] == "COURSE TEAM" and tbd[("solution", "CHECKED")] == "REVIEW SEATS"):
        problems.append("F12-7: solution DRAWN / CHECKED are not as on the S01 sheet")
    st = {f: v for (pg, f), v in tbd.items() if pg == "start"}
    dr = {f: v for (pg, f), v in tbd.items() if pg == "draft"}
    if dr.get("TITLE") != "BRACKET (FIRST DRAFT)" or {k: v for k, v in dr.items() if k != "TITLE"} != {k: v for k, v in st.items() if k != "TITLE"}:
        problems.append("F12-8: the draft page is not the start page with TITLE BRACKET (FIRST DRAFT)")
    if any(r["page"] == "draft" for r in b.read("s09_revision_block.csv")):
        problems.append("F12-8: the draft page must have no revision rows (as start)")
    for r in b.read("s09_title_block.csv"):
        if r["field"] == "DATE" and r["value"]:
            y, mo, d = (int(q) for q in r["value"].split("-"))
            if datetime.date(y, mo, d).weekday() < 5:
                problems.append(f"title block date {r['value']} is not on a weekend")
        if r["field"].upper() == "APPROVED":
            problems.append("title block uses APPROVED")
    for name, text in b.files.items():
        if name.startswith("s09_") and not text.startswith("# synthetic, fictional\n"):   # v0.10.3: every S09 file
            problems.append(f"{name}: no 'synthetic, fictional' header")
    return problems


def s09(b):
    S = b.spec
    b.begin("S09-E1", "Capstone: the bracket callout set and a ten-item checker list", "s09_e1_capstone_callouts.csv", 0)
    b.p("The solution callout set for the bracket, as structured text. All position tolerances are RFS (no modifier). "
        "Rows marked assumed use values that are not in the family file (see the notes).")
    b.show("s09_e1_capstone_callouts.csv")
    rows = b.read("s09_e1_capstone_callouts.csv")
    tol = {r["feature"]: float(r["tolerance_mm"]) for r in rows}
    ndat = sum(1 for r in rows if r["datum_feature"])
    nfr = len(rows)
    nfos = sum(1 for r in rows if r["size_limits_mm"])
    holes = sum(int(r["count"]) for r in rows if r["size_limits_mm"])
    L, W, px, py = S["bracket_length"], S["bracket_width"], S["pattern_x"], S["pattern_y"]
    ex, ey, dmax, pt = (L - px) / 2, (W - py) / 2, S["mount_dia_max"], S["mount_pos_rfs"]
    wall = ex - dmax / 2 - pt / 2
    b.p("Numbers a checker recomputes:")
    b.p(table(["Check", "Working"], [
        ("Basic distance of the first mount hole from datum C", f"({L:g} - {px:g}) / 2 = " + b.num("basic x of first mount hole", ex, "(plate length - pattern spacing) / 2")),
        ("Basic distance of the first mount hole from datum B", f"({W:g} - {py:g}) / 2 = " + b.num("basic y of first mount hole", ey, "(plate width - pattern spacing) / 2")),
        ("Basic x of the far mount holes from datum C", f"{ex:g} + {px:g} = " + b.num("basic x of far mount holes", ex + px, "first hole x + pattern spacing along length")),
        ("Basic y of the far mount holes from datum B", f"{ey:g} + {py:g} = " + b.num("basic y of far mount holes", ey + py, "first hole y + pattern spacing along width")),
        ("Spacing of the two dowel holes", f"{S['dowel_x2']:g} - {S['dowel_x1']:g} = " + b.num("dowel hole spacing", S["dowel_x2"] - S["dowel_x1"], "dowel x2 - dowel x1")),
        ("Smallest wall between a mount hole and datum edge B or C (the far edges also depend on the plate size, not included)",
         f"{ex:g} - {dmax:g} / 2 - {pt:g} / 2 = " + b.num("smallest wall, mount hole to datum edge", wall,
                                                        "basic edge distance - largest hole diameter / 2 - position tolerance / 2")),
        ("Largest offset of a mount hole axis from true position", f"{pt:g} / 2 = " + b.num("largest radial offset of a mount hole axis", pt / 2, "position tolerance / 2")),
    ]))
    b.p("Ten-item checker list, with the finding on the solution set:")
    fa, pb, pc, pm, pd = tol["bottom mounting face"], tol["long edge"], tol["short edge"], tol["mount holes"], tol["dowel holes"]
    items = [
        ("Datum features are chosen from how the part mounts and are marked on real surfaces.",
         "A is the mounting face, B the long edge, C the short edge: " + b.num("datum features marked", ndat, "count of rows with a datum feature letter", "count", 0) + " datum features."),
        ("Each datum feature is itself controlled.",
         f"A has flatness {fa:g}; B has perpendicularity {pb:g} to A; C has perpendicularity {pc:g} to A and B."),
        ("Datum references in each frame are in the order the part is located in use (primary, secondary, tertiary).",
         "Every frame locates the bracket on its mounting face first, then the long edge, then the short edge. The letters are only labels; their order in the alphabet does not matter."),
        ("Every feature of size has complete size limits.",
         b.num("features of size with limits", nfos, "count of rows with size limits", "count", 0) + " hole groups, "
         + b.num("holes covered by size limits", holes, "sum of the hole counts", "count", 0) + " holes, all with two limits."),
        ("Position is applied to features of size, with the diameter symbol for a cylindrical zone.",
         "Position appears only on the two hole groups, both with the diameter symbol."),
        ("Holes are located with basic dimensions from the datums; no plus/minus on a located dimension.",
         f"Mount holes: basic {ex:g}, {ex + px:g} from C and {ey:g}, {ey + py:g} from B. Dowel holes: basic {S['dowel_x1']:g}, {S['dowel_x2']:g} from C and {S['dowel_y']:g} from B."),
        ("Each pattern states its count.",
         f"{S['mount_n']:g} x for the mount holes and {S['dowel_n']:g} x for the dowel holes."),
        ("Good practice (not a rule of the standard): a refinement is smaller than what it refines; here flatness of A, orientation of B and the mount hole position step up.",
         f"{fa:g} < {pb:g} < {pm:g}: " + ("true" if fa < pb < pm else "NOT true") + f". Dowel position {pd:g} is not larger than the mount hole position {pm:g}: "
         + ("true" if pd <= pm else "NOT true") + "."),
        ("Material condition is intended: no modifier means RFS; no concentricity or symmetry symbols (removed in 2018).",
         "None of the " + b.num("feature control frames in the solution set", nfr, "count of rows", "count", 0) + " frames carries a modifier, so both position frames apply RFS; no removed symbol is used."),
        ("Title block and notes are complete: units, the standard used, general tolerance, projection method.",
         f"Units mm; ASME Y14.5-2018 named; general tolerance plus/minus {S['general_tol']:g} mm; projection method shown."),
    ]
    b.p(table(["#", "Check", "Finding on the solution set"], [(i + 1, a, c) for i, (a, c) in enumerate(items)]))
    b.items = len(items)
    s09_v010(b)


# ----------------------------------------------------------------------------
HEAD = ("Version 0.10.3. All data are synthetic and seeded (fictional Engxtech part family). Units: mm. "
        "Status: built, NOT verified. An independent checker must recompute the numbers by hand before use. "
        "Written by make_facts.py from the CSV files in the data folder; do not edit by hand.")


def render(files):
    b = Book(files)
    for fn in (s01, s02, s03, s04, s05, s06, s07, s08, s09):
        mark = len(b.out)
        fn(b)
        sec = fn.__name__.upper()
        b.out.insert(mark, f"\n## {sec}: {SECTIONS[sec][0]}\n\nHands-on in the curriculum: {SECTIONS[sec][1]}.\n")
    ex = ("# GD&T for Design and Inspection 1: hands-on examples\n\n" + HEAD + "\n\n"
          "Numbers followed by a code in square brackets are listed under that code in the Facts file. Displayed values are "
          "rounded; pass or fail is decided on the unrounded values. No result is closer than "
          f"{MIN_MARGIN:g} mm to its limit. A result is called borderline when its distance to the limit is at most "
          f"{BORDER_ABS:g} mm or {BORDER_REL * 100:g} percent of the tolerance, whichever is larger.\n"
          + "\n".join(b.out) + "\n")
    spec_rows = [(r["key"], f"{float(r['value']):g}", r["unit"], r["source"]) for r in b.read("spec.csv")]
    fa = ("# Facts: GD&T for Design and Inspection 1 (examples)\n\n" + HEAD + "\n\n"
          f"Examples: {len(b.examples)}. Computed numbers: {len(b.facts)}.\n\n## Examples\n\n"
          + table(["Example", "Title", "Data file", "Measured readings"], b.examples)
          + "\n\n## Specification values used\n\nSource is the family file, or an assumption of this builder (see the notes).\n\n"
          + table(["Key", "Value", "Unit", "Source"], spec_rows)
          + "\n\n## Computed numbers\n\n"
          + table(["Id", "What", "Value", "Unit", "Formula"], b.facts)
          + "\n\n## Verdicts\n\nMargin is the distance of the unrounded result from its limit, in mm.\n\n"
          + table(["Example", "Check", "Verdict", "Margin", "Borderline"],
                  [(c, l, word(ok), f"{m:.4f}", "yes" if nr else "no") if ok is not None
                   else (c, l, "CANNOT DECIDE", "n/a", "n/a") for c, l, ok, m, nr in b.verdicts]) + "\n")
    fa += s02_facts_sections(b)
    fa += s03_text_facts(b)
    fa += s05_facts_section(b)
    fa += s06_facts_section(b)
    fa += s06_v071_section(b)
    fa += s07_display_section(b)
    fa += s07_v081_section(b)
    fa += s08_v09_section(b)
    fa += s08_v091_section(b)
    fa += s09_facts_section(b)
    return b, {"Facts_GDT1.md": fa, "EXAMPLES.md": ex}


def s02_facts_sections(b):
    """v0.3 sections of the Facts file: S02 check register, borderline list, display values."""
    reg = s02_register(b)
    since = {r["case"]: r["since"] for r in b.read("s02_case_labels.csv")}
    rows = [(r["case"], r["spoken"], r["check"], r["limit"], r["value"],
             "n/a" if r["margin"] is None else disp(r["margin"]), r["verdict"], r["borderline"], r["bounds"] or "-")
            for r in reg]
    bl = [r for r in reg if r["borderline"] == "yes"]
    old = [r for r in bl if since[r["case"]] == "v0.2"]
    new = [r for r in bl if since[r["case"]] != "v0.2"]
    grey = [r for r in reg if r["verdict"] == "CANNOT DECIDE"]
    line = lambda r: (f"- {r['case']} ({r['spoken']}) {r['check']}: value {r['value']}, limit {r['limit']}, "
                      f"margin {disp(r['margin'])}, {r['verdict']}")
    s02f = [f for f in b.facts if f[0].startswith("S02-")]
    out = ("\n## S02 check register (v0.3)\n\nEvery S02 size and envelope check, recomputed by code from the CSV files. "
           "Pins and the flange pilot: smallest against the size at LMC, largest and envelope against the size at MMC. "
           "Bores: largest against the size at LMC, smallest and envelope against the size at MMC (bore smallest checks "
           "are new in this table). Envelope margin is measured with the bound that proves the verdict; a grey-zone "
           "check has no margin (n/a). Borderline: margin at most "
           f"{BORDER_ABS:g} mm or {BORDER_REL * 100:g} percent of the size band, whichever is larger.\n\n"
           + table(["Case", "Spoken", "Check", "Limit", "Value", "Margin", "Verdict", "Borderline", "Envelope bounds"], rows)
           + f"\n\n## S02 borderline checks (v0.3)\n\nv0.2 case data: {len(old)} borderline checks.\n\n"
           + "\n".join(line(r) for r in old)
           + f"\n\nNew v0.3 cases: {len(new)} borderline checks.\n\n" + ("\n".join(line(r) for r in new) or "- none")
           + f"\n\nGrey zone (cannot decide, margin n/a): {len(grey)} checks.\n\n"
           + "\n".join(f"- {r['case']} ({r['spoken']}) envelope: {r['bounds']} against {r['limit']}" for r in grey)
           + "\n\n## S02 display values (v0.3.1)\n\nDisplay rule (v0.3.1): mm; pin, bore and pilot sizes, readings, "
           "limits and envelope bounds always show 3 decimals, matching their limit pair (11.980; 11.983 / 11.994; "
           "12.000 / 12.018; 39.975 / 39.991); bends, safe bends, size room, clearances and margins at most 3 decimals "
           "with no trailing zeros (2 decimals would change their values); other mm values at most 2 decimals with no "
           "trailing zeros; plus/minus tolerances symmetric. Scripts copy the display column, never the value column.\n\n"
           + table(["Id", "Value", "Display"], [(f[0], f[2], f[2] if f[3] == "count" or "." not in f[2]
                                                  else (sz(float(f[2])) if is_size(f[1]) else disp(float(f[2])))) for f in s02f]) + "\n")
    return out


def digest(d):
    h = hashlib.sha256()
    for k in sorted(d):
        h.update(k.encode() + b"\0" + d[k].encode() + b"\0")
    return h.hexdigest()


def selfcheck(b, outs, disk, fresh):
    problems = []
    if digest(disk) != digest(fresh) or digest(gen_examples.build()) != digest(fresh):
        problems.append("data files differ from a fresh seeded run")
    again = render(disk)[1]
    rerun = digest(again) == digest(outs) and not problems
    if not rerun:
        problems.append("rerun hash differs")
    secs = {c[:3] for c, *_ in b.examples}
    problems += [f"no example for {s}" for s in SECTIONS if s not in secs]
    for c, l, ok, m, nr in b.verdicts:
        if ok is None:
            continue
        if m < MIN_MARGIN - EPS:
            problems.append(f"{c} {l}: margin {m:.5f} below {MIN_MARGIN}")
    for s in ("S02", "S05", "S06", "S07", "S08"):
        v = [(ok, nr) for c, l, ok, m, nr in b.verdicts if c.startswith(s)]
        if not (any(ok is True for ok, _ in v) and any(ok is False for ok, _ in v) and any(nr for _, nr in v)):
            problems.append(f"{s}: needs a pass, a fail and a borderline case")
    for c, t, f, n in b.examples:
        if n > 12:
            problems.append(f"{c}: more than 12 readings")
    problems += [f"{c} {l}: not decided by the bounds" for c, l in b.undecided]
    problems += s02_v03_checks(b, outs)
    problems += s03_v04_checks(b)
    problems += s04_v05_checks(b)
    problems += s05_v06_checks(b)
    problems += s06_v07_checks(b, outs)
    problems += s07_v08_checks(b)
    problems += s08_v09_checks(b)
    problems += s09_v010_checks(b)
    nominal, low, up, tol = b.f111
    if abs(up - (nominal + 2 * 0.005 * 10 / 6)) > 1e-9 or not b.f111_ok:
        problems.append("F11-1: slot band upper end must be nominal + 2 x U x 10/6, shown 'at most 0.054', verdict unchanged")
    problems += weekend_dates(outs)
    if b.items != 10:
        problems.append("checker list is not ten items")
    if len(b.read("s03_e1_ten_frames.csv")) != 10:
        problems.append("not ten frames")
    text = "\n".join(outs.values()) + "\n".join(disk.values())
    for pat in (r"\bC3\b", r"\bC12\b", r"\bC13\b", r"master", r"job-ready", r"certified", r"/home/", r"[A-Za-z]:\\"):   # legal_scan: allowed (the selfcheck list of words and paths that must NOT appear)
        if re.search(pat, text, re.I if pat[0] != "\\" else 0):
            problems.append(f"forbidden text: {pat}")
    if "synthetic" not in outs["EXAMPLES.md"] or "synthetic" not in outs["Facts_GDT1.md"]:
        problems.append("synthetic label missing")
    ids = [f[0] for f in b.facts]
    if len(ids) != len(set(ids)) or any(f"[{i}]" not in outs["EXAMPLES.md"] for i in ids):
        problems.append("fact ids not unique or not all used in EXAMPLES.md")
    return problems, rerun


def s02_v03_checks(b, outs):
    """v0.3 checks: designed grey zones really are grey; the register agrees with the
    verdict table; the v0.2 borderline set is the ruled set of five; display rules hold."""
    problems = []
    grey = {(c, l) for c, l, ok, m, nr in b.verdicts if ok is None}
    if grey != DESIGNED_GREY:
        problems.append(f"grey-zone verdicts {sorted(grey)} differ from the designed set")
    reg = {(r["case"] + " " + r["check"]): r for r in s02_register(b)}
    for c, l, ok, m, nr in b.verdicts:
        if not c.startswith("S02") or l not in reg:
            continue
        r = reg[l]
        want = "CANNOT DECIDE" if ok is None else word(ok)
        same = r["verdict"] == want and (ok is None or (abs(r["margin"] - m) < 1e-9 and (r["borderline"] == "yes") == nr))
        if not same:
            problems.append(f"S02 register disagrees with the verdict table on {l}")
    since = {r["case"]: r["since"] for r in b.read("s02_case_labels.csv")}
    old = {k for k, r in reg.items() if r["borderline"] == "yes" and since[r["case"]] == "v0.2"}
    if old != V02_BORDERLINE:
        problems.append(f"v0.2 borderline set is {sorted(old)}, not the ruled five")
    for k, r in reg.items():
        if r["margin"] is not None and r["margin"] < MIN_MARGIN - EPS:
            problems.append(f"{k}: margin below {MIN_MARGIN}")
    for f in b.facts:
        if f[0][:6] in ("S02-E4", "S02-E5") and f[3] == "mm":
            t = f[2]
            dec = len(t.split(".")[1]) if "." in t else 0
            if is_size(f[1]) and dec != 3:
                problems.append(f"{f[0]}: size {t} must show 3 decimals")
            if not is_size(f[1]) and (dec > 3 or (dec and t.endswith("0"))):
                problems.append(f"{f[0]}: display {t} breaks the number rule")
            if any(w in f[1] for w in ("spacing", "distance")) and dec > 2:
                problems.append(f"{f[0]}: non-fit value {t} has more than 2 decimals")
    s4 = outs["EXAMPLES.md"].split("### S02-E4")[1].split("\n## S03")[0]
    for bad in ("bow", "maximum material size", "least material size"):
        if bad in s4:
            problems.append(f"S02 v0.3 text uses the retired wording '{bad}'")
    return problems


def main():
    fresh = gen_examples.build()
    disk = {}
    for name in fresh:
        with open(os.path.join(DATA, name), encoding="utf-8", newline="") as fh:
            disk[name] = fh.read()
    b, outs = render(disk)
    for name, text in outs.items():
        with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    problems, rerun = selfcheck(b, outs, disk, fresh)
    for p in problems:
        print("  problem:", p)
    print(f"{'FAIL' if problems else 'PASS'} selfcheck: {len(b.examples)} examples, {len(b.facts)} numbers, "
          f"rerun hash match {'yes' if rerun else 'no'}")


if __name__ == "__main__":
    main()

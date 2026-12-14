#!/usr/bin/env python3
"""Form evaluation by code for GD&T course 1 (v0.6). Used by gen_examples.py (to design
cases) and by make_facts.py (to compute every value from the CSV files).

minimum zone : linear programme (scipy HiGHS) over the free parameters of the zone
               (tilt and offset of a plane or line; centre of a circle; axis of a cylinder).
               The median-line tube is a cone constraint; it is solved as an LP over a
               polygon of K directions, and the reported diameter is 2 t / cos(pi / K),
               an upper bound that is at most 1e-5 relative above the true value (K = 720).
least squares: numpy least-squares fit of the same parameters; the value is the spread of
               the residuals (or twice the largest radial residual for the tube).
Small-deviation (linear) models, as used by the hand methods of the course.
"""
import math

import numpy as np
from scipy.optimize import linprog

K_TUBE = 720


def basis(kind, pts):
    """Design matrix of the free zone parameters. pts: list of tuples per reading."""
    p = np.asarray(pts, float)
    one = np.ones(len(p))
    if kind == "plane":          # pts (x, y): offset, tilt about two axes
        return np.c_[one, p[:, 0], p[:, 1]]
    if kind == "line":           # pts (x,): offset and tilt of a straight line
        return np.c_[one, p[:, 0]]
    if kind == "circle":         # pts (angle_deg,): radius change and centre shift
        a = np.radians(p[:, 0])
        return np.c_[one, np.cos(a), np.sin(a)]
    if kind == "cylinder":       # pts (z, angle_deg): radius change, axis shift and tilt
        z, a = p[:, 0], np.radians(p[:, 1])
        return np.c_[one, np.cos(a), np.sin(a), z * np.cos(a), z * np.sin(a)]
    raise ValueError(kind)


def mz(kind, pts, r):
    """Minimum-zone width: min over the free parameters of (max - min) of the residuals."""
    A, r = basis(kind, pts), np.asarray(r, float)
    n, k = A.shape
    c = np.r_[np.zeros(k), 1.0]
    G = np.vstack([np.c_[-A, -np.ones(n)], np.c_[A, -np.ones(n)]])
    h = np.r_[-r, r]
    res = linprog(c, A_ub=G, b_ub=h, bounds=[(None, None)] * k + [(0, None)], method="highs")
    assert res.status == 0, res.message
    return 2 * res.x[-1]


def lsq(kind, pts, r):
    A, r = basis(kind, pts), np.asarray(r, float)
    co, *_ = np.linalg.lstsq(A, r, rcond=None)
    e = r - A @ co
    return e.max() - e.min()


def mz_tube(x, y, z):
    """Minimum diameter of a straight tube (free position and direction) holding the centres."""
    x, y, z = (np.asarray(v, float) for v in (x, y, z))
    n = len(x)
    rows, rhs = [], []
    for k in range(K_TUBE):
        c, s = math.cos(2 * math.pi * k / K_TUBE), math.sin(2 * math.pi * k / K_TUBE)
        # c (y - a - b x) + s (z - d - e x) <= t
        for i in range(n):
            rows.append([-c, -c * x[i], -s, -s * x[i], -1.0])
            rhs.append(-(c * y[i] + s * z[i]))
    res = linprog([0, 0, 0, 0, 1.0], A_ub=np.array(rows), b_ub=np.array(rhs),
                  bounds=[(None, None)] * 4 + [(0, None)], method="highs")
    assert res.status == 0, res.message
    return 2 * res.x[-1] / math.cos(math.pi / K_TUBE)


def lsq_tube(x, y, z):
    x, y, z = (np.asarray(v, float) for v in (x, y, z))
    A = np.c_[np.ones(len(x)), x]
    ey = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    ez = z - A @ np.linalg.lstsq(A, z, rcond=None)[0]
    return 2 * float(np.max(np.hypot(ey, ez)))


def chord_tube(x, y, z):
    """Offsets of each centre from the line through the first and last centre (end-centre
    reference). Returns the list of radial offsets; tilt and displacement drop out."""
    x, y, z = (np.asarray(v, float) for v in (x, y, z))
    t = (x - x[0]) / (x[-1] - x[0])
    cy, cz = y - (y[0] + (y[-1] - y[0]) * t), z - (z[0] + (z[-1] - z[0]) * t)
    return [float(v) for v in np.hypot(cy, cz)]


# ---- hand methods of the course (same formulas as make_facts.py v0.2 S05) ------------
def hand_flat(r):
    """r: readings at points 1..6 of the S05-E1 layout. Returns (upper, lower)."""
    v = list(r)
    up = max(v) - min(v)
    r1, r2, r3, r4, r5, r6 = v
    low = max(abs(r5 - (r1 + r3) / 2), abs(r5 - (r2 + r4) / 2), abs((r1 + r3) / 2 - (r2 + r4) / 2), abs(r6 - (r1 + r2) / 2))
    return up, low


def hand_line(x, r):
    """Surface line element: tilt removed by the end-point line. Returns (upper, lower, corrected)."""
    corr = [ri - (r[0] + (r[-1] - r[0]) * (xi - x[0]) / (x[-1] - x[0])) for xi, ri in zip(x, r)]
    low = 0.0
    n = len(x)
    for a in range(n):
        for m in range(a + 1, n):
            for c in range(m + 1, n):
                low = max(low, abs(r[m] - (r[a] + (r[c] - r[a]) * (x[m] - x[a]) / (x[c] - x[a]))))
    return max(corr) - min(corr), low, corr


def hand_circ(r):
    """Six radial readings at 0, 60, ..., 300 deg. Returns (upper, lower)."""
    dd = [r[i] + r[i + 3] for i in range(3)]
    return max(r) - min(r), (max(dd) - min(dd)) / 2


def hand_cyl(sections):
    """sections: list of 4 readings at 0, 90, 180, 270 deg per depth. Returns (upper, lower)."""
    allv = [v for s in sections for v in s]
    dd = [d for s in sections for d in (s[0] + s[2], s[1] + s[3])]
    return max(allv) - min(allv), (max(dd) - min(dd)) / 2

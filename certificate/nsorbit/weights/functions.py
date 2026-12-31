








import numpy as np

from nsorbit.arith.checks import require
from nsorbit.bounds.bernstein import MidRad, bernstein_hull, differenced_coefficients

STEP_EXPONENT = {"th1": 0, "rho": 0, "lb": -1, "DD": 1}

POSITIVE_NUMBERS = ("t0", "t1", "t2", "t3", "t4", "th2", "w0", "c_mu", "c", "L0", "thR", "vpR", "tstar")

ULP = 2.0 ** -52


def real_upper(v):

    if isinstance(v, MidRad):
        return ((v.mid.real + v.rad) + np.abs(v.mid.imag)) * (1 + 1e-15) + 1e-300
    return v


def real_lower(v):

    if isinstance(v, MidRad):
        return ((v.mid.real - v.rad) - np.abs(v.mid.imag)) - 1e-15 * np.abs(v.mid.real)
    return v


def _unit_mesh(p, left, label):

    require(p[0] == left and p[-1] == 1 and np.all(np.diff(p) > 0),
            f"{label} is not a strictly increasing mesh from {left} to 1")


def _check_spline(wf, g, e1, smooth, label, signed):

    C, d, KT, KX = g["C"], g["d"], g["KT"], g["KX"]
    n_t, n_x = len(KT) - d - 1, len(KX) - d - 1
    require(g["e1"] == e1, f"{label}: the power of (1 - t) is not {e1}")
    require(C.dtype == np.float64 and C.shape == (n_t, n_x) and np.all(np.isfinite(C)),
            f"{label}: the coefficients are not a finite double array of shape ({n_t}, {n_x})")
    for knots, left in ((KT, 0.0), (KX, -1.0)):
        require(np.all(np.diff(knots) >= 0), f"{label}: the knots decrease")
        require(np.all(knots[:d + 1] == left) and np.all(knots[-d - 1:] == 1),
                f"{label}: the knots are not clamped at {left} and 1")
        require(knots[d + 1] > left and knots[-d - 2] < 1, f"{label}: an end knot has multiplicity above d + 1")
        interior = knots[d + 1:-d - 1]
        largest = np.unique(interior, return_counts=True)[1].max() if len(interior) else 0
        require(largest <= d - smooth, f"{label}: an interior knot has multiplicity above d - {smooth}")
    require((KX == -KX[::-1]).all(), f"{label}: the x knots are not symmetric about 0")
    if not signed:
        require(np.all(C >= 0), f"{label}: a coefficient is negative")
    if smooth == 0:
        require(np.all(C[0] == C[0, 0]), f"{label}: the coefficients at t = 0 are not constant in x")
    else:
        t_star = wf["tstar"]
        require(np.any(KT == t_star), f"{label}: t_* is not a knot")
        flat = np.count_nonzero(KT[:n_t] < t_star)
        require(np.all(C[:flat] == C[0, 0]), f"{label}: the function is not constant for t <= t_*")


def check_weight_functions(wf):

    levels = wf["lev"]
    J = len(levels)
    require(J == 1, "there is not exactly one tail level")
    require(all(float(l).is_integer() for l in levels) and levels[0] >= 0 and np.all(np.diff(levels) > 0)
            and len(wf["pieces"]) == J, "the levels are not increasing integers >= 0, one per piece")
    for name in POSITIVE_NUMBERS:
        require(np.isfinite(wf[name]) and wf[name] > 0, f"{name} is not a finite positive number")
    require(wf["c"] < 1 and wf["c_mu"] < 1, "c or c_mu is not below 1")
    require(wf["thR"] >= wf["c"], "theta_R is below c")
    ZT, ZX = wf["ZT"], wf["ZX"]
    _unit_mesh(ZT, 0.0, "ZT")
    _unit_mesh(ZX, -1.0, "ZX")
    require((ZX == -ZX[::-1]).all() and np.any(ZX == 0.0), "ZX is not symmetric about 0 or misses 0")
    for j, piece in enumerate(wf["pieces"]):
        require(piece["ls"] == levels[j], f"piece {j} is not at its level")
        require(np.isfinite(piece["eta"]) and piece["eta"] > 0, f"eta of piece {j} is not finite and positive")
        _check_spline(wf, piece["eps"], 1, 0, f"epsilon_{j}", False)
        _check_spline(wf, piece["mu"], 2, 0, f"mu_{j}", False)
        for key, e in STEP_EXPONENT.items():
            step = piece[key]
            require(step["e"] == e, f"{key} of piece {j}: the power of (1 - t) is not {e}")
            c = step["c"]
            require(c.shape == (len(ZT) - 1, len(ZX) - 1) and np.all(np.isfinite(c)) and np.all(c > 0),
                    f"{key} of piece {j}: the values are not finite, positive, one per rectangle of ZT x ZX")
    theta, varpi = wf["th"], wf["vp"]
    for a in range(J + 1):
        for b in range(J + 1):
            _check_spline(wf, theta[a, b], 0, 2, f"theta_{a}{b}", False)
            _check_spline(wf, varpi[a, b], 0, 2, f"varpi_{a}{b}", True)
            require(np.all(theta[a, b]["C"] >= wf["c"]), f"theta_{a}{b} falls below c")
            require(theta[a, b]["C"].shape == theta[b, a]["C"].shape
                    and (theta[a, b]["C"] == theta[b, a]["C"][:, ::-1]).all(),
                    f"theta_{a}{b}(t, x) is not theta_{b}{a}(t, -x)")
            require(varpi[a, b]["C"].shape == varpi[b, a]["C"].shape
                    and (varpi[a, b]["C"] == varpi[b, a]["C"][:, ::-1]).all(),
                    f"varpi_{a}{b}(t, x) is not varpi_{b}{a}(t, -x)")
    require(np.all(theta[0, 0]["C"] == wf["thR"]), "theta_00 is not the constant theta_R")
    require(np.all(varpi[0, 0]["C"] == wf["vpR"]), "varpi_00 is not the constant varpi_R")


def spline_breaks(wf):

    scalars = [g for piece in wf["pieces"] for g in (piece["eps"], piece["mu"])]
    scalars += list(wf["th"].values()) + list(wf["vp"].values())
    return (np.unique(np.concatenate([wf["ZT"]] + [g["KT"] for g in scalars])),
            np.unique(np.concatenate([wf["ZX"]] + [g["KX"] for g in scalars])))


def _derivative_hulls(cells, g, side, order):

    d, KT, KX = g["d"], g["KT"], g["KX"]
    a_t, err_t, knots_t = g["C"][:, ::side].astype(np.longdouble), 0 * g["C"], KT
    hulls = {}
    for i in range(order + 1):
        a_x, err_x, knots_x = a_t, err_t, KX
        for j in range(order - i + 1):
            h = bernstein_hull(cells, a_x.astype(complex), err_x + ULP * np.abs(a_x).astype(np.float64),
                               knots_t, d - i, knots_x, d - j)
            hulls[i, j] = MidRad(h.mid.real, h.rad)
            if j < order - i:
                a_x, err_x = differenced_coefficients(a_x, err_x, knots_x, d - j, 1)
                knots_x = knots_x[1:-1]
        if i < order:
            a_t, err_t = differenced_coefficients(a_t, err_t, knots_t, d - i, 0)
            knots_t = knots_t[1:-1]
    return hulls


def _inverse_t(cells):

    left = cells.breaks_t[:-1][:, None]
    first = left == 0
    return first, np.where(first, 0, 1 / np.where(first, 1, left)) * (1 + 1e-15)


def _mixed_bound(cells, g, side):

    d, KT, KX = g["d"], g["KT"], g["KX"]
    a1, err1 = differenced_coefficients(g["C"][:, ::side].astype(np.longdouble), 0 * g["C"], KT, d, 0)
    a2, err2 = differenced_coefficients(a1, err1, KX, d, 1)
    h = bernstein_hull(cells, a2.astype(complex), err2 + ULP * np.abs(a2).astype(np.float64),
                       KT[1:-1], d - 1, KX[1:-1], d - 1)
    return h.upper()


def decaying_enclosure(cells, g, side):


    e1 = g["e1"]
    D = _derivative_hulls(cells, g, side, 1)
    s, Q = cells.s[:, None], cells.Q[None, :]
    first, inv = _inverse_t(cells)
    g_x = np.where(first, _mixed_bound(cells, g, side), D[0, 1].upper() * inv)
    radial = (s * D[1, 0] - e1 * D[0, 0]).upper()
    return D[0, 0], np.hypot(radial, Q.upper() * g_x) * (1 + 1e-14)


def angular_enclosure(cells, g, t_star):


    D = _derivative_hulls(cells, g, 1, 2)
    t, s = cells.t[:, None], cells.s[:, None]
    x, q, Q = cells.x[None, :], cells.q[None, :], cells.Q[None, :]
    _, inv = _inverse_t(cells)
    radial_first = t * s * D[1, 0]
    h_rr = t * s * ((1 - 2 * t) * D[1, 0] + t * s * D[2, 0]) - radial_first
    h_rtheta = Q * (t * s * D[1, 1] - D[0, 1])
    h_thetatheta = q * D[0, 2] - x * D[0, 1] + radial_first
    h_phiphi = radial_first - x * D[0, 1]
    mean = (h_rr + h_thetatheta) * .5
    spread = np.sqrt(((h_rr - h_thetatheta) * .5).upper() ** 2 + h_rtheta.upper() ** 2) * (1 + 1e-14)
    flat = cells.breaks_t[1:][:, None] <= t_star
    top = np.maximum(mean.upper() + spread, h_phiphi.upper())
    return D[0, 0], np.where(flat, 0, top * inv ** 2 * (1 + 1e-14))


def step_on_cells(wf, datum, BT, BX, side):

    ZT, ZX = wf["ZT"], wf["ZX"]
    i = np.searchsorted(ZT, (BT[1:] + BT[:-1]) / 2) - 1
    j = np.searchsorted(ZX, (BX[1:] + BX[:-1]) / 2) - 1
    require(np.all(ZT[i] <= BT[:-1]) and np.all(BT[1:] <= ZT[i + 1])
            and np.all(ZX[j] <= BX[:-1]) and np.all(BX[1:] <= ZX[j + 1]),
            "a cell does not lie inside one rectangle of the step mesh")
    return datum["c"][:, ::side][i][:, j]


def support_indicator(g, side, BT, BX):

    d, KT, KX = g["d"], g["KT"], g["KX"]
    nonzero = g["C"][:, ::side] != 0
    it = np.searchsorted(KT, (BT[1:] + BT[:-1]) / 2, side="right") - 1
    ix = np.searchsorted(KX, (BX[1:] + BX[:-1]) / 2, side="right") - 1
    active = np.zeros((len(it), len(ix)), dtype=bool)
    for a in range(d + 1):
        for b in range(d + 1):
            active |= nonzero[it - a][:, ix - b]
    return active

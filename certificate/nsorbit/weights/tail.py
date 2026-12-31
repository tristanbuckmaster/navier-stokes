







from fractions import Fraction

import numpy as np

from nsorbit.arith.checks import require
from nsorbit.bounds.bernstein import SplineCells, bernstein_hull
from nsorbit.cells.mode_weights import ModeWeights
from nsorbit.weights.class_certificates import certified, tail_classes
from nsorbit.weights.functions import (STEP_EXPONENT, angular_enclosure, check_weight_functions, decaying_enclosure,
                                       real_lower, real_upper, spline_breaks, step_on_cells, support_indicator)

MARGIN = 1 + 1e-11
SQRT_7_2 = 3.5 ** .5 * (1 + 1e-15)
GRADED = {"W": "Xbar_W", "G": "Xbar_gradW", "Om": "Xbar_omega", "GO": "Xbar_gradomega"}
POTENTIAL_KINDS = tuple(GRADED)
NONNEGATIVE_POTENTIALS = tuple(GRADED.values()) + ("gradomega_unscaled", "g0", "gradomega_nonmean_sup", "V_minus",
                                                   "V_plus", "gradomega_sup", "omega_sup", "lam")
DEPTH_CAP = 46
SHARES = (0., .125, .25, .5, .75)


def _finite(*arrays):
    for a in arrays:
        require(np.isfinite(a).all(), "every bound is a finite number")


class TailEnclosures:








    def __init__(self, **fields):
        self.__dict__.update(fields)

    def area(self, h):

        return self.s_up ** 2 * h / self.L0

    def velocity(self, h):

        return self.t_up * self.s_up * h

    def gradient(self, h):

        return np.where(self.first, self.gradomega_first, self.s_up ** 3 * h * self.inv_t / self.L0sq)

    def scaled_gradient(self, h):

        return np.where(self.first, self.gradomega_first * self.L0sq / np.where(self.first, self.s_lo, 1) ** 2,
                        self.s_up * h * self.inv_t)

    def level(self, v):
        return sum(v > L for L in self.levels)


def _away_from_pole(x_grid):



    near = [float(x) for x in x_grid if float(x) < 1 and 1 - Fraction(float(x)) < Fraction(1, 10 ** 4)]
    require(not near, "every knot x < 1 of the mesh in x has 1 - x >= 1e-4%s"
            % ("" if not near else "; not x = %r" % near[0]))


def _check_potentials(pot, wf, breaks):
    t_grid, x_grid = pot["t_grid"], pot["x_grid"]
    bt, bx = breaks
    require(float(pot["L0"]) == wf["L0"], "the potentials and the weights use the same L0")
    require(set(bt) <= set(t_grid) and set(bx[bx >= 0]) <= set(x_grid), "the break points of the weights are points of the mesh")
    require(all(p[0] == 0 and p[-1] == 1 and (np.diff(p) > 0).all() for p in (t_grid, x_grid)),
            "the mesh covers [0, 1] x [0, 1] in increasing order")
    _away_from_pole(x_grid)
    require(bool(pot["finite"].all()), "every cell of the potentials passed")
    harmonics = [tuple(int(v) for v in h) for h in pot["modes"]]
    require(len(set(harmonics)) == len(harmonics) and (0, 0) in harmonics
            and all((-n, -l) not in harmonics or (n, l) == (0, 0) for n, l in harmonics),
            "the harmonics of W: distinct, with (0,0), one of each conjugate pair")
    closure = set(harmonics) | {(-n, -l) for n, l in harmonics}
    require(all((-n, l - n) in closure for n, l in closure), "the set of harmonics of W is flip symmetric")
    for key in NONNEGATIVE_POTENTIALS:
        _finite(pot[key])
        require((pot[key] >= 0).all(), f"{key}: non-negative upper bounds")
    return harmonics, closure


def tail_enclosures(weights, potentials, *, forcing_modes, a_lo, a_hi=None, c0=None):

    wf, pot = weights, potentials
    check_weight_functions(wf)
    levels = [int(v) for v in wf["lev"]]
    J = len(levels)
    L0, c_mu = wf["L0"], wf["c_mu"]
    c = float(wf["c"] if c0 is None else c0) * (1 + 1e-15)
    require(0 < c <= wf["c"] * (1 + 1e-15), "the constant of the tests lies in (0, c of the weight functions]")
    BT, BX = pot["t_grid"], pot["x_grid"]
    harmonics, closure = _check_potentials(pot, wf, spline_breaks(wf))
    for n, l in forcing_modes:
        require(abs(l) <= levels[0] and abs(l - n) <= levels[0], "no mode of a forcing field lies in a piece")
    m = int(pot["m"])
    a_pot = float(pot["a_frame"])
    a_hi = a_pot if a_hi is None else float(a_hi)
    a_up = a_hi * MARGIN
    Omega1 = m * float(a_lo) / MARGIN
    require(0 < float(a_lo) <= a_pot <= a_hi, "a_lo <= a of the potentials <= a_hi")
    grid = SplineCells(L0, float(pot["r_c"]), BT, BX)
    nt, nx = len(BT) - 1, len(BX) - 1
    linear_t = np.repeat(np.array([[0.], [1.]]), 2, axis=1)
    clamped_t, clamped_x = np.array([0., 0., 1., 1.]), np.array([-1., -1., 1., 1.])
    probe = bernstein_hull(grid, linear_t, 0 * linear_t, clamped_t, 1, clamped_x, 1)
    require((real_lower(probe) <= BT[:-1, None] + 1e-12).all() and (real_upper(probe) >= BT[1:, None] - 1e-12).all(),
            "the Bernstein hull of the function t on each cell reaches both radial ends of the cell")
    t_lo, t_up = BT[:-1, None], BT[1:, None]
    s_up, s_lo = 1 - t_lo, 1 - t_up
    first = (t_lo == 0) + np.zeros((nt, nx), bool)
    inv_t = np.where(t_lo == 0, 0, 1 / np.where(t_lo == 0, 1, t_lo))
    L0sq = L0 ** 2
    enc = TailEnclosures(
        weights=wf, potentials=pot, grid=grid, BT=BT, BX=BX, L0=L0, c=c, c_mu=c_mu, a_lo=float(a_lo), a_hi=a_hi, a_up=a_up,
        Omega1=Omega1, m=m, levels=levels, n_classes=levels[-1] + 2, harmonics=harmonics, contributions={},
        class_functions={}, s_up=s_up, s_lo=s_lo, t_up=t_up, inv_t=inv_t, first=first, L0sq=L0sq,
        Q_up=grid.Q.upper()[None, :], gradomega_first=pot["gradomega_unscaled"], eps={}, mu={}, eps_support={}, mu_support={})
    enc.lam, omega_sup, gradomega_sup, enc.gp, enc.g0 = (
        enc.area(pot["lam"]), enc.area(pot["omega_sup"]), enc.gradient(pot["gradomega_sup"]),
        enc.gradient(pot["gradomega_nonmean_sup"]), enc.gradient(pot["g0"]))
    graded = {k: pot[GRADED[k]].reshape(len(harmonics), -1).astype(np.float64) for k in POTENTIAL_KINDS}
    sums = {}

    def graded_sum(kind, counts):
        key = (kind, counts.tobytes())
        if key not in sums:
            sums[key] = (counts @ graded[kind]).reshape(nt, nx) * MARGIN
        return sums[key]

    conj = np.array([1. if h == (0, 0) else 2. for h in harmonics])
    gradW_all = graded_sum("G", conj)
    frame_shift = max(a_hi - a_pot, a_pot - float(a_lo)) * L0 * MARGIN
    frame = {1: pot["V_plus"] + frame_shift, -1: pot["V_minus"] + frame_shift}
    steps = {}
    for j in range(J):
        piece = wf["pieces"][j]
        for side in (1, -1):
            enc.eps[j, side] = decaying_enclosure(grid, piece["eps"], side)
            enc.eps_support[j, side] = support_indicator(piece["eps"], side, BT, BX) * 1.
            enc.mu[j, side] = decaying_enclosure(grid, piece["mu"], side)
            enc.mu_support[j, side] = support_indicator(piece["mu"], side, BT, BX) * 1.
            for key in STEP_EXPONENT:
                steps[key, j, side] = step_on_cells(wf, piece[key], BT, BX, side)
    zero = 0 * enc.lam
    use = np.zeros(3)
    th2, t0, t1c, t2, t3, t4 = (wf[k] for k in ("th2", "t0", "t1", "t2", "t3", "t4"))
    for side, form in ((1, (0, 1)), (-1, (-1, 1))):
        classes, value = tail_classes(levels, form, closure)
        keys = np.array([value(h) for h in harmonics])
        table = np.zeros((len(classes), 4, nt, nx))
        for v, per_level in enumerate(classes):
            theta_hat, A_flat, A_flatflat, B_flat = 0., 0., 0., 0.
            total_A, total_AA, total_B = 0., 0., 0.
            for j, cls in enumerate(per_level):
                eta = wf["pieces"][j]["eta"]
                (eps, grad_eps), (mu, grad_mu) = enc.eps[j, side], enc.mu[j, side]
                eps_on, mu_on = enc.eps_support[j, side], enc.mu_support[j, side]
                eps_up, eps_lo = real_upper(eps) * eps_on, np.maximum(real_lower(eps), 0)
                mu_up, mu_lo = real_upper(mu) * mu_on, np.maximum(real_lower(mu), 0)
                grad_eps, grad_mu = grad_eps * eps_on, grad_mu * mu_on
                theta1, rho, ell, W_partial = (steps[k, j, side] for k in ("th1", "rho", "lb", "DD"))
                s_eps = s_up * eps_up
                forward = np.array([cls["forward"][k] + (cls["forward"][-k] if h != (0, 0) else 0) for k, h in zip(keys, harmonics)], float)
                W_fwd, gradW_fwd, omega_fwd, gradomega_fwd = (graded_sum(kind, forward) for kind in POTENTIAL_KINDS)
                any_forward = forward.sum() > 0
                theta_hat = theta_hat + th2 * eps_on * t_up * W_fwd / W_partial
                a1 = s_eps * enc.area(gradW_fwd) / (2 * t1c)
                a2 = s_eps * enc.area(omega_fwd) / (2 * t3)
                a3 = s_up ** 2 * mu_up * enc.velocity(W_fwd) / (2 * t4)
                b1 = s_eps * enc.scaled_gradient(gradomega_fwd) * any_forward / (2 * t2)
                b2 = s_up ** 2 * gradW_all * gradW_fwd / (2 * eta)
                A_flat = A_flat - a1
                A_flatflat = A_flatflat - a2 - a3
                B_flat = B_flat - b1 - b2
                total_A = total_A + a1
                total_AA = total_AA + a2 + a3
                total_B = total_B + b1 + b2
                if not cls["member"]:
                    continue
                backward = np.array([cls["backward"][k] + (cls["backward"][-k] if h != (0, 0) else 0) for k, h in zip(keys, harmonics)], float)
                W_back, gradW_back, omega_back, gradomega_back = (graded_sum(kind, backward) for kind in POTENTIAL_KINDS)
                Omega_N = cls["N"] * Omega1
                theta_hat = theta_hat + theta1 * eps_on
                inner = s_eps * (a_up + .5 * (1 + t0) * omega_sup + .5 * t1c * enc.area(gradW_back)
                                 + .5 * t2 * enc.gradient(gradomega_back) * (backward.sum() > 0) + .5 * t3 * enc.area(omega_back))
                c1 = s_lo * eps_lo * Omega_N
                c2 = (eps_up * frame[side] + s_up ** 2 * grad_eps / L0) ** 2 / (4 * theta1)
                c3 = s_eps ** 2 * W_partial * s_up * enc.velocity(W_back) / (4 * th2)
                c4 = .5 * eps_up * ell * gradomega_sup
                A_flat = A_flat + c1 - c2 - c3 - inner - c4
                total_A = total_A + c1 + c2 + c3 + inner + c4
                d1 = s_eps * omega_sup / (2 * t0)
                d2 = rho * mu_on
                A_flatflat = A_flatflat - d1 - d2
                total_AA = total_AA + d1 + d2
                f1 = s_eps * s_up * enc.scaled_gradient(pot["gradomega_sup"]) / (2 * ell)
                f2 = (1 - c_mu) * L0sq * mu_lo * Omega_N
                f3 = (L0 * mu_up * frame[side] + s_up ** 2 * grad_mu) ** 2 / (4 * rho)
                f4 = L0sq * mu_up * (a_up + .5 * t4 * enc.velocity(W_back))
                f5 = .5 * eta * L0sq * s_up ** 2 * mu_up ** 2
                f6 = s_up ** 2 * gradW_all ** 2 / (2 * eta)
                B_flat = B_flat - f1 + f2 - f3 - f4 - f5 - f6
                total_B = total_B + f1 + f2 + f3 + f4 + f5 + f6
            use[:3] = np.maximum(use[:3], [float(np.max(1e-14 * (total + zero) / (1e-11 * (abs(signed + zero) + floor))))
                                           for total, signed, floor in ((total_A, A_flat, 1.), (total_AA, A_flatflat, 1.), (total_B, B_flat, L0sq))])
            table[v] = np.stack([theta_hat * MARGIN + zero, A_flat - 1e-11 * (abs(A_flat) + 1) + zero,
                                 A_flatflat - 1e-11 * (abs(A_flatflat) + 1) + zero, B_flat - 1e-11 * (abs(B_flat) + L0sq) + zero])
        _finite(table)
        enc.contributions[side] = table
    require((use <= 1).all(), "rounding: 1e-14 times the total of the moduli of the terms is below the margin subtracted")
    enc.rounding_use = use
    for a in range(J + 1):
        for b in range(J + 1):
            th, th_d2 = angular_enclosure(grid, wf["th"][a, b], wf["tstar"])
            vp, vp_d2 = angular_enclosure(grid, wf["vp"][a, b], wf["tstar"])
            enc.class_functions[a, b] = (real_lower(th), real_upper(th), th_d2 * s_up ** 2 / L0sq,
                                         real_lower(vp), real_upper(vp), vp_d2)
            _finite(*enc.class_functions[a, b])
    return enc


class CertificateCells:





    def __init__(self, **fields):
        self.__dict__.update(fields)

    def cell_min(self, X):

        return np.minimum.reduceat(X.reshape(-1)[self.mesh_index], self.starts)

    def coefficient_bounds(self, v_l, v_shift):


        e = self.enc
        a, b = e.level(v_l), e.level(v_shift)
        U, M = e.contributions[1][v_l], e.contributions[-1][v_shift]
        th_lo, th_up, th_d2, vp_lo, vp_up, vp_d2 = e.class_functions[a, b]
        margin = 1 - (U[0] + M[0]) * MARGIN - th_up
        a_omega = .25 + U[1] + M[1] - vp_up
        a_s = vp_lo - th_d2 - e.c * e.weights["w0"] + U[2] + M[2]
        B = U[3] + M[3] - vp_d2
        return th_lo - e.c, margin, a_omega, a_s, B, np.where(B < 0, B * e.s_up ** 2 / e.L0sq, B * e.s_lo ** 2 / e.L0sq)


def certificate_cells(enc, tree, table, cells):

    box, ell, charge = tree["box"], tree["ell"], tree["charges"]
    _finite(box, ell, charge)
    require((ell > 0).all() and (charge >= 0).all() and box.min() >= 0, "lengths > 0, charges >= 0, cells in the quadrant")
    H = box[:, 1].max()
    require(H == box[:, 3].max(), "the certificate cells fill a square [0, H]^2")
    modes = ModeWeights(table)
    levels = enc.levels
    require(list(modes.levels) == levels, "the tables and the weight functions have the same levels")
    require(int(cells["m"]) == enc.m and enc.a_lo <= float(cells["a"]) <= enc.a_hi,
            "the cells were made for the same m and for a in [a_lo, a_hi]")
    by_box = {tuple(cells["cells"][k]["box"]): modes.cell_column[k] for k in cells["cells"]}
    require(all(tuple(b) in by_box for b in box), "every certificate cell of the tree is a cell of the tables")
    column = np.array([by_box[tuple(b)] for b in box])
    require(sorted(column) == list(range(len(box))) == sorted(modes.cell_column.values()),
            "one column of the tables for each certificate cell")
    zone = np.asarray(table["zone"])[column]
    require(((zone >= 1) & (zone <= len(levels))).all()
            and (np.asarray(table["top_block"]) == np.array(levels)[np.asarray(table["zone"]) - 1]).all(),
            "the modes are deactivated by levels: the last resolved block of a cell is l_zone")
    BT, BX, L0 = enc.BT, enc.BX, enc.L0
    nt, nx = len(BT) - 1, len(BX) - 1
    r_lo = L0 * BT[:-1] / (1 - BT[:-1])
    r_hi = np.r_[L0 * BT[1:-1] / (1 - BT[1:-1]), np.inf]
    x_lo, x_hi = BX[:-1], BX[1:]
    rel = 1e-12
    rho_low = np.outer(r_lo, np.sqrt(1 - x_hi * x_hi)) * (1 - rel)
    rho_high = np.nan_to_num(np.outer(r_hi, np.sqrt(1 - x_lo * x_lo)), nan=np.inf, posinf=np.inf) * (1 + rel)
    z_low = np.outer(r_lo, x_lo) * (1 - rel)
    z_high = np.nan_to_num(np.outer(r_hi, x_hi), nan=0., posinf=np.inf) * (1 + rel)
    outside = (rho_high >= H) | (z_high >= H)
    meets = [np.nonzero((box[:, 0][None] <= rho_high[i][:, None]) & (box[:, 1][None] >= rho_low[i][:, None])
                        & (box[:, 2][None] <= z_high[i][:, None]) & (box[:, 3][None] >= z_low[i][:, None])) for i in range(nt)]
    mesh_index = np.concatenate([i * nx + q[0] for i, q in enumerate(meets)])
    cert_index = np.concatenate([q[1] for q in meets])
    order = np.argsort(cert_index, kind="stable")
    mesh_index, cert_index = mesh_index[order], cert_index[order]
    starts = np.searchsorted(cert_index, np.arange(len(box)))
    require((np.diff(np.r_[starts, len(cert_index)]) > 0).all()
            and (np.bincount(mesh_index, minlength=nt * nx).reshape(nt, nx)[~outside] > 0).all(),
            "every certificate cell meets the mesh and every mesh cell inside [0, H]^2 meets a certificate cell")

    def spread(values, op, start):
        out = np.full(nt * nx, start)
        op.at(out, mesh_index, values[cert_index])
        return out.reshape(nt, nx)

    zone_min = np.where(outside, 1., spread(zone.astype(float), np.minimum, 99.))
    ell_exterior = float(enc.weights["cex"])
    require(np.isfinite(ell_exterior) and ell_exterior > 0, "the exterior length constant is positive")
    ell_hi = spread(ell, np.maximum, 0.) * enc.s_up * MARGIN
    ell_lo = spread(ell, np.minimum, np.inf) * np.maximum(enc.s_lo, L0 / (1.5 * H + L0)) / MARGIN
    ell_hi = np.where(outside, np.maximum(ell_hi, ell_exterior), ell_hi)
    ell_lo = np.where(outside, np.minimum(ell_lo, ell_exterior), ell_lo)
    charges = [spread(charge[:, q], np.maximum, 0.) * MARGIN for q in range(3)]
    _finite(ell_hi, ell_lo)
    keys = [None] * len(box)
    for k, i in modes.cell_column.items():
        keys[i] = k
    return CertificateCells(enc=enc, box=box, column=column, zone=zone, cell_keys=keys, rho_low=rho_low, rho_high=rho_high,
                            z_low=z_low, z_high=z_high, outside=outside, H=H, mesh_index=mesh_index, cert_index=cert_index,
                            starts=starts, zone_min=zone_min, charges=charges, ell_hi=ell_hi, ell_lo=ell_lo, r_lo=r_lo,
                            table=modes, table_constants={k: table[k] for k in ("c", "w0", "theta")})


def _pair_test(cc, a_omega, a_s, row):

    return np.minimum.reduceat(a_s.reshape(-1)[cc.mesh_index]
                               + 2 * np.minimum(a_omega.reshape(-1)[cc.mesh_index] - row[2][cc.cert_index], 0), cc.starts) - row[3]


def _decimal(x):
    return str(Fraction(repr(x)))


def tail_tests(enc, cc, *, low_table=None, c_theorem=None):


    e, wf = enc, enc.weights
    levels, J, nv = e.levels, len(enc.levels), enc.n_classes
    pot, L0, L0sq, c = e.potentials, e.L0, e.L0sq, e.c
    s_up, s_lo, t_up, first = e.s_up, e.s_lo, e.t_up, e.first
    modes = cc.table
    require(abs(float(cc.table_constants["c"]) - c) <= 1e-14 and float(cc.table_constants["w0"]) == wf["w0"]
            and float(cc.table_constants["theta"]) == wf["thR"], "the tables were made for c, w_0 and thR of the weights")
    _finite(modes.base, modes.grade_l, modes.grade_shift)
    if low_table is not None:
        low_col = np.array([low_table["cell_column"].get(cc.cell_keys[p], -1) for p in cc.column])
        low_ok = low_col >= 0
        require(low_ok.all() and low_table["values"].shape[:2] == (DEPTH_CAP + 1, 5), "the low table covers every cell")
        _finite(low_table["values"])
    tests = dict(thetahat_margin=9., pointwise_margin=9., table_margin=9., low_table_margin=9., pointwise_failures=0, table_failures=0,
                 low_table_failures=0)
    worst = {}
    grad_p = np.where(first, e.gradomega_first / np.where(first, s_lo, 1), s_up ** 2 * pot["gradomega_nonmean_sup"] * e.inv_t / L0sq)
    gp_scaled = e.scaled_gradient(pot["gradomega_nonmean_sup"])
    far = np.maximum(s_lo, L0 / (1.5 * cc.H + L0))
    penalty = cc.charges
    cross_sq = SQRT_7_2 ** 2 * np.where(first, e.gradomega_first ** 2 * L0sq / np.where(first, s_lo, 1) ** 2,
                                        (s_up ** 2 * pot["g0"] * e.inv_t / L0) ** 2)
    for v_l in range(nv):
        a = e.level(v_l)
        for v_shift in range(nv):
            th_c, margin, a_omega, a_s, B, B_scaled = cc.coefficient_bounds(v_l, v_shift)
            _finite(margin)
            tests["thetahat_margin"] = min(tests["thetahat_margin"], float(margin.min()))
            if a >= 1:
                mask = cc.zone_min <= a
                tail_l, tail_q = v_l > levels[-1], v_shift > levels[-1]
                k_min = 0 if (tail_l and tail_q) else abs(v_l - v_shift)
                cls = [(0, 1, v_l)] + ([] if tail_l else [(0, -1, -v_l)])
                for sq in (1, -1):
                    with_q = cls + [(-sq, sq, v_shift)] + ([] if tail_q else [(sq, -sq, -v_shift)])
                    require(k_min == 0 or certified(with_q, (1, 0), 0, k_min) or certified(with_q, (-1, 0), 0, k_min),
                            "|n| >= ||l| - |l - n|| on the class")
                k = k_min * e.m
                gain_omega = max(k - 1, 0) ** 2 * (k >= 2) / (t_up * e.Q_up) ** 2
                gain_theta = max(k - 2, 0) ** 2 / (t_up * e.Q_up) ** 2
                A_omega = a_omega - e.lam + np.maximum(margin, 0) * gain_omega * s_lo ** 2 / L0sq - penalty[0]
                theta_gain = np.maximum(th_c, 0) * gain_theta * s_lo ** 2 / L0sq
                inner = .5 * SQRT_7_2 * grad_p * cc.ell_hi
                outer = .5 * SQRT_7_2 * s_up * gp_scaled / cc.ell_lo
                charge_v = np.where(penalty[2] > 0, penalty[2] * L0sq / far ** 2, 0.)
                A_pt = a_s - inner - penalty[1] + 2 * np.minimum(A_omega, 0) + theta_gain
                B_pt = B - outer - charge_v
                best = np.full(margin.shape, -np.inf)
                for share in ((0.,) if k < 2 else SHARES):
                    beta0 = share * np.maximum(A_pt, 0)
                    total_A = (abs(a_s) + inner + penalty[1]
                               + 2 * (abs(a_omega) + e.lam + np.maximum(margin, 0) * gain_omega * s_lo ** 2 / L0sq + penalty[0])
                               + theta_gain + beta0)
                    total_B = abs(B) + outer + charge_v + beta0 * gain_omega
                    A_share = A_pt - beta0 - 1e-11 * (abs(a_s) + abs(a_omega) + 1) - 1e-13 * total_A
                    B_share = (B_pt + beta0 * gain_omega) - 1e-11 * (abs(B) + L0sq * v_l * e.Omega1) - 1e-13 * total_B
                    best = np.maximum(best, np.where((A_share >= 0) & (B_share >= 0),
                                                     np.minimum(4 * A_share * B_share / (cross_sq * MARGIN + 1e-300) - 1, 9),
                                                     np.minimum(A_share, B_share / L0sq) - 1))
                _finite(best[mask])
                outcome = np.where(mask, np.minimum(best, np.where(margin >= 0, 9, -1)), 9.)
                tests["pointwise_failures"] += int((outcome < 0).sum())
                if outcome.min() < tests["pointwise_margin"]:
                    i = np.unravel_index(outcome.argmin(), outcome.shape)
                    tests["pointwise_margin"] = float(outcome.min())
                    worst["pointwise"] = (v_l, v_shift, float(cc.r_lo[i[0]]), float(e.BX[i[1]]))
            active = cc.zone > a
            if not active.any():
                continue
            min_v = cc.cell_min(B_scaled)

            def against(row):
                return np.stack([cc.cell_min(th_c) - row[0], cc.cell_min(margin) - row[1], row[2],
                                 _pair_test(cc, a_omega, a_s, row), min_v - row[4]])

            gap = against(modes.all_cells(v_l, v_shift)[:, cc.column])
            _finite(gap)
            gap = gap[:, active]
            tests["table_failures"] += int((gap < 0).any(0).sum())
            if gap.min() < tests["table_margin"]:
                tests["table_margin"] = float(gap.min())
                worst["table"] = (v_l, v_shift, int(np.unravel_index(gap.argmin(), gap.shape)[0]))
            if low_table is not None and v_l <= low_table["top_block"]:
                row = np.full((5, len(cc.box)), -1e30)
                row[2] = 0
                row[:, low_ok] = low_table["values"][min(v_shift, DEPTH_CAP)][:, low_col[low_ok]]
                gap = against(row)[:, low_ok]
                _finite(gap)
                tests["low_table_failures"] += int((gap < 0).any(0).sum())
                if gap.min() < tests["low_table_margin"]:
                    tests["low_table_margin"] = float(gap.min())
                    worst["low_table"] = (v_l, v_shift, int(np.unravel_index(gap.argmin(), gap.shape)[0]))
    sides = [(j, side) for j in range(J) for side in (1, -1)]
    eps_total = sum(s_up * (real_upper(e.eps[js][0]) * e.eps_support[js]) for js in sides).max()
    grad_eps_total = sum(s_up ** 2 * (e.eps[js][1] * e.eps_support[js]) / L0 for js in sides).max()
    kappa = sum((s_up ** 2 * (real_upper(e.mu[js][0]) * e.mu_support[js])) / (2 * (levels[js[0]] + 1) * e.Omega1)
                for js in sides).max() * MARGIN
    c_a = min(c, float(c if c_theorem is None else c_theorem)) / MARGIN
    a_bound = np.sqrt((1 + eps_total + grad_eps_total / np.sqrt(wf["w0"])) ** 2 / c_a + kappa / e.c_mu) * MARGIN
    eps_total, grad_eps_total = eps_total * MARGIN, grad_eps_total * MARGIN
    passed = tests["thetahat_margin"] >= 0 and tests["pointwise_failures"] == 0 and tests["table_failures"] == 0 and tests["low_table_failures"] == 0
    pointwise_passed = bool(tests["thetahat_margin"] >= 0 and tests["pointwise_failures"] == 0)
    constants = dict(c_test=_decimal(c), c_mu=_decimal(e.c_mu), w0=_decimal(wf["w0"]), Omega1_low=_decimal(e.Omega1 * MARGIN),
                     Omega1_high=_decimal(e.m * e.a_hi))
    summary = dict(
        constants, levels=levels, c_of_a=_decimal(c_a), first_tail_level=int(levels[0]), last_level=int(levels[-1]),
        ell_exterior=_decimal(float(wf["cex"])), sup_epsilon=float(eps_total).hex(), sup_grad_epsilon=float(grad_eps_total).hex(),
        kappa_bound=float(kappa).hex(), a_bound=float(a_bound).hex(), rounding_use=[float(x).hex() for x in e.rounding_use],
        tests={k: (float(v).hex() if isinstance(v, float) else v) for k, v in tests.items()},
        worst_pairs={k: [float(x).hex() if isinstance(x, float) else x for x in v] for k, v in worst.items()},
        low_table_tested=low_table is not None, pointwise=dict(constants, passed=pointwise_passed), passed=bool(passed))
    entries = {",".join(str(x) for x in cc.cell_keys[p]): [[None, None, int(levels[z - 1]) + 1, None, "pt", None]]
               for p, z in zip(cc.column, cc.zone)}
    entries["exterior"] = [[None, None, int(levels[0]) + 1, None, "pt", None]]
    return summary, dict(constants, entries=entries, passed=pointwise_passed)

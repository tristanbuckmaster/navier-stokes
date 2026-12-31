










from fractions import Fraction
from math import comb

import numpy as np
import torch

from nsorbit.arith.balls import Ball, Exact, FusedKernel, band_apply, rational_to_ball
from nsorbit.data import require
from nsorbit.orbit import tables
from nsorbit.orbit.cell_grid import on_card, radial_node_values
from nsorbit.orbit.families import PRESSURE, sort_name
from nsorbit.orbit.polynomials import ZERO, BoxPolynomial, count_degree


SHAPES = {"J": (3, 5, 7), "k": (1, 1, 7), "x": (1, 5, 1), "t": (3, 1, 1)}

AXIS = {"x": "x", "q": "x", "r": "t", "K": "t", "K1": "t", "K2": "t", "Z0": "t",
        "kk": "k", "ki": "k", "w": "k", "bb": "k"}


def degree(nt=0, pt=0, ps=0, pd=0, nx=0, py=0, pv=0):



    return (nt, pt, ps, pd, nx, py, pv)


LEAF_DEGREE = {
    "x": degree(nx=1),
    "q": degree(py=1, pv=1),
    "r": degree(pt=1, ps=-1),
    "K": degree(pt=2, pd=1),
    "K1": degree(pt=2, ps=2, pd=2),
    "K2": degree(nt=2, pt=2, ps=2, pd=3),
    "Z0": degree(ps=2, pd=1),
    "w": degree(),
    "kk": degree(),
    "ki": degree(),
    "co": degree(),
    "bb": degree(),
}


PROGRAMS = {}


def symbol(name, axis=None):
    return Ball("symbol", ((name,),), False, SHAPES[axis or AXIS[name]])


def jet_symbol(n, a, b):
    return Ball("symbol", (("J", n, a, b),), True, SHAPES["J"])


class DefectFormulas:






    def __init__(self, with_k, signatures, mv, chi_class):
        self.with_k = with_k
        self.signatures = signatures
        self.x = symbol("x")
        self.q = symbol("q")
        self.r = symbol("r")
        self.q_inv = self.q.inv()
        self.r_inv = self.r.inv()
        self.ik = symbol("kk") * 1j if with_k else ZERO
        w = symbol("w")
        if mv == "ball":
            kappa = BoxPolynomial({(): symbol("bb")})
        elif mv:
            kappa = BoxPolynomial({(-1,): Exact(1, 0, True)})
        else:
            kappa = BoxPolynomial({})
        one = Exact(1, 0, True)

        chi = [
            [ZERO, ZERO, ZERO, one],
            [one, ZERO, ZERO, ZERO],
            [symbol("c0", "t"), symbol("c1", "t"), symbol("c2", "t"), symbol("c3", "t")],
        ][chi_class]

        self.iK, self.iK1, self.iK2, self.iZ = [
            ((BoxPolynomial.of(symbol(nm)) + kappa * chi[i]) * w) * 1j
            for i, nm in enumerate(("K", "K1", "K2", "Z0"))
        ]

    def jets(self, name):

        table = [[ZERO] * 4 for _ in range(7)]
        s0, s1, s2 = self.iK, self.iK1, self.iK2
        h = Fraction(1, 2)
        shift = -(self.iZ * h)
        members = [n for n, sig in enumerate(self.signatures) if sig[0] == name]
        for n in members:
            for b in range(4):
                S = [jet_symbol(n, a, b) for a in range(7)]
                DS = S[1] + s0 * S[0]

                phased = (
                    S[0],
                    DS,
                    S[2] + 2 * s0 * S[1] + (s1 + s0 * s0) * S[0],
                    S[3] + 3 * s0 * S[2] + 3 * (s1 + s0 * s0) * S[1]
                    + (s2 + 3 * s0 * s1 + s0 * s0 * s0) * S[0],
                    S[4] + shift * S[0],
                    S[5] + s0 * S[4] + shift * DS + s1 * h * S[0],
                    S[6] + shift * S[0],
                )
                for a, term in enumerate(phased):
                    table[a][b] = table[a][b] + term
        return table

    def dx_q(self, F, a, b):

        return (self.q * F[a][b]
                - (2 * b * self.x * F[a][b - 1] if b else ZERO)
                - (b * (b - 1) * F[a][b - 2] if b > 1 else ZERO))

    def spherical(self):


        orders = range(3)
        if self.with_k:
            rad, pol = self.jets("u_r"), self.jets("u_theta")
            ik_inv = symbol("ki", "k") * 1j

            def azim(a, b):

                return ik_inv * (rad[a + 1][b] + 2 * rad[a][b] - self.dx_q(pol, a, b + 1))

            return (rad, pol, [[azim(a, b) for b in orders] for a in orders],
                    [rad[4][0], pol[4][0], azim(4, 0)])
        psi, omega, swirl = self.jets("psi"), self.jets("omega"), self.jets("swirl")
        rad = [[-self.dx_q(psi, a, b + 1) for b in orders] for a in orders]
        pol = [[-(psi[a + 1][b] + 2 * psi[a][b]) for b in orders] for a in orders]
        azim = [[self.r * sum((comb(a, i) * omega[i][b] for i in range(a + 1)), ZERO) + swirl[a][b]
                 for b in orders] for a in orders]
        timed = [-self.dx_q(psi, 4, 1), -(psi[5][0] + 2 * psi[4][0]), self.r * omega[6][0] + swirl[4][0]]
        return (rad, pol, azim, timed)

    def slots(self, kind):







        table = {}
        ik, q, q_inv, x, r_inv = self.ik, self.q, self.q_inv, self.x, self.r_inv
        viscous = [ZERO] * 3
        if any(sig[0] != PRESSURE for sig in self.signatures):
            U, V, W, timed = self.spherical()
            curl = [-self.dx_q(W, 0, 1) - ik * V[0][0],
                    ik * (q_inv * U[0][0]) - W[1][0] - W[0][0],
                    V[1][0] + V[0][0] + U[0][1]]

            def first_order(f):
                return [f[0][0], f[1][0], f[0][1]]

            if "R" in kind or "v" in kind:
                values = [U[0][0], V[0][0], W[0][0]]
                if "R" in kind:
                    values = values + curl
                table.update(enumerate(values))
            if "C" in kind:
                values = first_order(U) + first_order(V) + first_order(W)
                table.update(enumerate(values + [ik * f[0][0] for f in (U, V, W)]))
            if "G" in kind:
                ur, ur_D, ur_x = first_order(U)
                th, th_D, th_x = first_order(V)
                sw, sw_D, sw_x = first_order(W)
                gradient = (ur_D, th_D, sw_D,
                            ur_x + th,
                            ik * (q_inv * ur) - sw,
                            x * th + ur - q * th_x,
                            x * sw - q * sw_x,
                            ik * th - x * sw,
                            ik * sw + ur + x * th)
                table.update({20 + i: g for i, g in enumerate(gradient)})
            if "L" in kind or "A" in kind:
                curl_r_x = -self.dx_q(W, 0, 2) - ik * V[0][1]
                curl_t_D = ik * (q_inv * U[1][0]) - W[2][0] - W[1][0]
                curl_p_D = V[2][0] + V[1][0] + U[1][1]
                curl_p_x = V[1][1] + V[0][1] + U[0][2]
                inner = (-(q * curl_p_x - 2 * x * curl[2]) - ik * curl[1],
                         ik * (q_inv * curl[0]) - curl_p_D,
                         curl_t_D + curl_r_x)

                curl2 = [(r_inv * r_inv) * g for g in inner]
                viscous = [s + g for s, g in zip(timed, curl2)]
                if "A" in kind:
                    table.update({15 + i: g for i, g in enumerate(curl2)})
        if "L" in kind:
            P = self.jets(PRESSURE)
            dP = (P[1][0], -P[0][1], ik * (q_inv * P[0][0]))
            table.update({12 + i: s + r_inv * g for i, (s, g) in enumerate(zip(viscous, dP))})
        return [(slot, power, coefficient)
                for slot, expr in table.items()
                for power, coefficient in BoxPolynomial.of(expr).terms.items()]


def slot_program(with_k, signatures, kind, mv, chi_class):

    names = tuple(sig[0] for sig in signatures)
    key = (with_k, names, kind, mv, chi_class)
    if key in PROGRAMS:
        return PROGRAMS[key]
    outputs = DefectFormulas(with_k, signatures, mv, chi_class).slots(kind)
    kernel = None
    if outputs:
        kernel = FusedKernel([Ball("to_complex", (g,), True, SHAPES["J"]) for _, _, g in outputs])
    require(all(g.complex_ for _, _, g in outputs), "defect slots are complex")
    need = {}
    for name in (kernel.symbols if kernel else []):
        if name[0] == "J":
            _, n, a, b = name[:4]
            need.setdefault(n, {}).setdefault(b, []).append(a)
    orders = {n: {b: tuple(sorted(rows)) for b, rows in sorted(per_b.items())} for n, per_b in need.items()}
    PROGRAMS[key] = (kernel, outputs, orders, {})
    return PROGRAMS[key]


def slot_degrees(grid, entry, signatures, fam_deg):

    key = (tuple((sig[3], sig[4]) for sig in signatures), fam_deg, grid.at_ends, grid.chi_degree)
    cache = entry[3]
    if key in cache:
        return cache[key]
    profile = ("c0", "c1", "c2", "c3")

    def leaf(name):
        if name[0] in profile:
            return (grid.chi_degree + (0, 1, 2, 0)[int(name[0][1])],) + (0,) * 6
        if name[0] != "J":
            return LEAF_DEGREE[name[0]]
        n, a, b = name[1], name[2], name[3]
        (e0, e1), (pow_x, pow_q) = signatures[n][3:5]
        deg_t, deg_x, vanish = fam_deg[n]
        vanish = min(vanish * grid.at_ends[0], deg_t)

        gain = int((a in (4, 5) and e1 == 1) or (a == 6 and e1 == 2))
        in_t = (deg_t + (0, 1, 2, 3, 1, 2, 1)[a] - gain - vanish, e0 + vanish, e1 + gain, 0)
        if pow_q < b:
            return in_t + (max(deg_x + pow_x + 2 * pow_q - b, 0), 0, 0)
        return in_t + (deg_x + pow_x + b, pow_q - b, pow_q - b)

    seen = {}
    cache[key] = [count_degree(g, leaf, seen) for _, _, g in entry[1]]
    return cache[key]


def number_keys(grid, fields):

    families = [f for F in fields for f in F["families"].values()]
    ordered = sorted({j for f in families for j in f.keys})
    grid.keys = np.array(ordered, int).reshape(-1, 2)
    grid.fams = {}
    where = {j: n for n, j in enumerate(ordered)}
    for f in families:
        f.key_ids = np.array([where[j] for j in f.keys], int)
    nought = torch.zeros(len(ordered), dtype=torch.float64, device="cuda")
    k = grid.keys.sum(1) * grid.m
    k_inv = np.array([rational_to_ball(Fraction(1, int(v)) if v else Fraction(0)) for v in k]).T
    grid.key_consts = dict(w=(on_card(1. * (grid.keys[:, 0] - grid.keys[:, 1])), nought, nought),
                           kk=(on_card(1. * k), nought, nought),
                           ki=tuple(on_card(k_inv)))


def families_of(grid, fields):


    key = ("fs",) + tuple(map(id, fields))
    if key in grid.fams:
        return grid.fams[key][0]
    merged = {}
    for fi, F in enumerate(fields):
        for sig, f in F["families"].items():
            if sig not in merged:
                merged[sig] = dict(members=[],
                                   active=np.zeros(f.active.shape[:2] + (len(grid.keys),), bool),
                                   degrees=0 * f.degrees,
                                   t_order=99)
            acc = merged[sig]
            acc["members"].append((fi, f, f.active.any(2)))
            acc["active"][:, :, f.key_ids] |= f.active
            acc["degrees"] = np.maximum(acc["degrees"], f.degrees)
            acc["t_order"] = min(acc["t_order"], f.t_order)

    def rank(item):
        sig = item[0]
        return (sort_name(sig[0]), sig[2][0], sig[3], sig[4])

    grid.fams[key] = (dict(sorted(merged.items(), key=rank)), list(fields))
    return grid.fams[key][0]


def cell_batches(grid, fields, kind):


    batches = []
    fams = families_of(grid, fields)
    for with_k in (1, 0):
        here = {}
        vel = np.zeros(len(grid.keys), bool)
        pres = vel.copy()
        for sig, acc in fams.items():
            if sig[5] != with_k:
                continue
            is_pressure = sig[0] == PRESSURE
            if is_pressure and "L" not in kind:
                continue
            mu = grid.locate(sig[1], "t")[0]
            nu = grid.locate(sig[2], "x")[0]
            on = acc["active"][mu, nu]
            if not on.any():
                continue
            here[sig] = (acc, mu, nu)
            if is_pressure:
                pres |= on
            else:
                vel |= on
        shared = (vel & pres).any()
        for is_vel, mask, chosen in (
                (True, vel, [s for s in here if s[0] != PRESSURE or shared]),
                (False, pres & ~vel, [s for s in here if s[0] == PRESSURE])):
            if not mask.any():
                continue
            placed = [here[s] for s in chosen]
            batches.append(dict(
                with_k=with_k,
                key_cols=np.nonzero(mask)[0],
                signatures=chosen,
                members=[[(fi, f, mu, nu) for fi, f, on_cells in acc["members"] if on_cells[mu, nu]]
                         for acc, mu, nu in placed],
                n_fields=len(fields),
                velocity=is_vel,
                fam_deg=tuple((int(acc["degrees"][0, mu, nu]), int(acc["degrees"][1, mu, nu]), acc["t_order"])
                              for acc, mu, nu in placed)))
    return batches


def evaluate_batch(grid, bt, entry):


    kernel, _, orders_of, _ = entry
    nt, nx = grid.nt, grid.N[1]
    n_fields = bt["n_fields"]
    n_keys = len(bt["key_cols"])
    cols = n_keys * n_fields
    bound = {}
    column = np.full(len(grid.keys), -1)
    column[bt["key_cols"]] = np.arange(n_keys)
    for n, orders in orders_of.items():
        _, st, sx, e, ph, _ = bt["signatures"][n]
        basis_x = grid.table("x", sx, ph, tuple(orders))
        basis_t = [grid.table("t", st, e, rows) for rows in orders.values()]
        if grid.dry:
            continue
        band_t, band_x = tables.band_width(st), tables.band_width(sx)
        first_t = grid.locate(st, "t")[1]
        first_x = grid.locate(sx, "x")[1]
        size = band_x * band_t * cols

        coef = torch.zeros(size + 1, dtype=torch.complex128, device="cuda")
        for fi, f, mu, nu in bt["members"][n]:
            kk, i, l, v = f.on_cell(mu, nu)
            p = on_card(column[f.key_ids])[kk.long()]
            require(f.sig[0] == PRESSURE or (column[f.key_ids[f.active[mu, nu]]] >= 0).all(),
                    "an active velocity key is outside its batch")
            entity = (l.long() - first_x) * band_t + i.long() - first_t
            coef[torch.where(p >= 0, entity * cols + fi * n_keys + p, size)] = v
        in_x = band_apply(basis_x, Ball.leaf(coef[:-1].view(band_x, band_t * cols)), 0)
        for (b, rows), y, tab in zip(orders.items(), in_x, basis_t):
            y_t = y.view(lambda u: u.view(nx, band_t, cols).permute(1, 0, 2).contiguous().view(band_t, nx * cols))
            for a, jet in zip(rows, band_apply(tab, y_t, 0)):
                bound[("J", n, a, b)] = jet.view(lambda u: u.view(nt, nx, cols))
    if grid.dry:
        grid.job(radial_node_values,
                 grid.t_cells[grid.i] + (grid.N[0], grid.par["L0"], grid.par["rc"], grid.par["beta"]))
        return None
    ix = on_card(np.tile(bt["key_cols"], n_fields))
    for name in kernel.symbols:
        if name[0] == "J":
            continue
        if name[0] in grid.key_consts:
            bound[name] = Ball.leaf(*[u[ix].view(1, 1, cols) for u in grid.key_consts[name[0]]])
        else:
            bound[name] = grid.node_ball(name[0])
    values = kernel.run((nt, nx, cols), bound)[0]
    return [[u.view(nt * nx, n_fields, n_keys) for u in parts] for parts in values]

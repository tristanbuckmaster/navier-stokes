










import functools

import numpy as np
import torch
from flint import arb

from nsorbit.arith.balls import Ball, FusedKernel, IntegerOperand, ball_product
from nsorbit.arith.residue_product import moduli_plan, raise_if_fault
from nsorbit.arith.precision import working_precision
from nsorbit.data import require
from nsorbit.orbit import tables
from nsorbit.orbit.box import (bytes_per_node, node_symbols, plan_families, rounded_rule,
                               slot_values, upper_end)
from nsorbit.orbit.cell_grid import on_card
from nsorbit.orbit.defect_program import LEAF_DEGREE
from nsorbit.orbit.polynomials import ZERO, count_degree
from nsorbit.orbit.torus import torus_matrix, up_double

__all__ = ["Q_WEIGHTED", "covering_radius", "plan_suprema", "cell_suprema", "lp_program",
           "plan_lp", "cell_lp", "l3_bounds"]


Q_WEIGHTED = frozenset((1, 2, 21, 22, 23, 24))


@functools.cache
def covering_radius(N):


    with working_precision(tables.PRECISION):
        theta = [(2 * x - 1).acos() for x in tables.gauss_legendre_01(N)[0]]
        theta = theta[::-1]
        half_gaps = [(right - left) / 2 for left, right in zip(theta, theta[1:])]
        delta = functools.reduce(arb.max, [theta[0], arb.pi() - theta[-1]] + half_gaps)
        return arb(delta.upper())


def plan_suprema(grid, fields, kind, mv, rp, ov):

    fam = plan_families(grid, fields, kind, mv)
    if not fam["slot_deg"]:
        return None
    pd = max(g[3] for g in fam["slot_deg"].values())
    slot_degrees = list(fam["slot_deg"].values())
    require(all(g[1] + rp >= 0 and g[2] - rp >= 0 and min(g[5:]) >= 0 for g in slot_degrees),
            "sup: no negative power of t, s, 1-x, 1+x")
    deg_t = max(g[0] + g[1] + g[2] + 2 * (pd - g[3]) for g in slot_degrees)
    deg_x = max(g[4] + g[5] + g[6] for g in slot_degrees)
    n = (deg_t, deg_x)

    N = tuple(-(-int(ov * v + 2) // 8) * 8 for v in n)
    return dict(fam=fam, d_power=pd, degree=n, r_power=rp, nodes=N, torus=(1, 1),
                cost=N[0] * N[1] * fam["n_fields"] * len(fam["vel_keys"]) + 3e6,
                row_bytes=bytes_per_node(fam))


def cell_suprema(grid, cplan, acc, kw):


    vals = slot_values(grid, cplan["fam"])
    if grid.dry:
        return None
    key = ("sf", grid.i, grid.N[0], cplan["d_power"], cplan["r_power"])
    with working_precision(tables.PRECISION):
        if key not in grid.cache:

            L0 = tables.exact_arb(grid.par["L0"])
            rc = tables.exact_arb(grid.par["rc"])

            def d(t):
                return L0**2 * t * t + rc**2 * (1 - t)**2

            a, b = (tables.exact_arb(v) for v in grid.t_cells[grid.i])
            t_min = rc**2 / (L0**2 + rc**2)
            d_min = d(a) if a > t_min else d(b) if b < t_min else d(t_min)
            grid.cache[key] = on_card([
                up_double((d(t) / d_min)**cplan["d_power"] * (L0 * t / (1 - t))**cplan["r_power"])
                for t in tables.gauss_nodes(*grid.t_cells[grid.i], grid.N[0])[0]])
        ndelta = [n * covering_radius(N) for n, N in zip(cplan["degree"], grid.N)]
        require(all(v < 1.5 for v in ndelta), "sup: the Gauss nodes are fine enough for the degrees")
        riesz = up_double(1 / (ndelta[0].cos() * ndelta[1].cos()))

        q_max = up_double(1 - tables.exact_arb(grid.x_cells[grid.j][0])**2)

    kcols = cplan["fam"]["vel_keys"]
    nf = cplan["fam"]["n_fields"]
    squares = {}
    for (i, e), chunk in vals.items():
        group = (i >= 20, e)
        if group not in squares:
            squares[group] = torch.zeros((grid.nt * grid.N[1], nf, len(kcols)),
                                         dtype=torch.float64, device="cuda")
        for c0, x in chunk:
            width = x[0].shape[2]

            bound = x[0].abs() + x[1].abs() + x[2]
            squares[group][:, :, c0:c0 + width] += bound**2 * (q_max if i in Q_WEIGHTED else 1.0)


    mult = 2. - (grid.keys[kcols] == 0).all(1)
    w_abs = abs(grid.keys[kcols, 0] - grid.keys[kcols, 1])
    rows = [(y + (n,), sq, on_card(mult * w_abs**n))
            for y, sq in squares.items() for n in np.atleast_1d(kw).tolist()]

    for y, sq, m in rows:
        v = ((sq.sqrt() @ m).view(grid.nt, grid.N[1], -1)
             * grid.cache[key][grid.slab[0]:grid.slab[1], None, None]).amax((0, 1)) \
            * (riesz * (1 + 1e-9)) + 1e-140
        if y not in acc:
            acc[y] = torch.zeros((len(grid.t_cells), len(grid.x_cells), len(v)),
                                 dtype=torch.float64, device="cuda")

        acc[y][grid.i, grid.j] = torch.maximum(acc[y][grid.i, grid.j], v) + 0 * v
    return []


@functools.cache
def lp_program(slots, two):



    def symbol(y, shape):
        return Ball("symbol", (y if isinstance(y, tuple) else (y,),), False, shape)

    q = symbol("q", (1, 3, 1))
    r_inv = symbol("r", (1, 3, 1)).inv()
    g2 = sum(((q if i in Q_WEIGHTED else 1)
              * (symbol(("V", i, c), (7, 3, 5)) * symbol(("V", i, c), (7, 3, 5)))
              for i in slots for c in range(two + 1)), ZERO)
    g2 = g2 * (r_inv * r_inv)

    def real(v):
        return Ball("real", (v,), False, (7, 3, 5))

    return g2, FusedKernel([real(g2 * symbol("w2", (1, 3, 1))),
                            real(g2 * g2 * symbol("w4", (1, 3, 1)))])


def plan_lp(grid, fields, mv):

    fam = plan_families(grid, fields, "G", mv)
    if not fam["slot_deg"]:
        return None
    require(all(e == () for _, e in fam["slot_deg"]), "L^p pass: no kappa exponents")
    slots = tuple(sorted(i for i, _ in fam["slot_deg"]))
    d = count_degree(lp_program(slots, 0)[0],
                     lambda y: fam["slot_deg"][(y[1], ())] if y[0] == "V" else LEAF_DEGREE[y[0]], {})
    d4 = tuple(2 * v for v in d)
    needs = [grid.weight_rule(v)[2] for v in (d, d4)]
    N = rounded_rule(grid, [max(need[axis] for need in needs) for axis in (0, 1)])
    return dict(fam=fam, slots=slots, deg=(d, d4), nodes=N, torus=(1, 1),
                cost=N[0] * N[1] * fam["n_fields"]
                * (len(fam["vel_keys"]) * 40 + 8 * fam["vel_jmax"][0] * fam["vel_jmax"][1] + 99) + 3e7,
                row_bytes=bytes_per_node(fam) * 3 // 2)


def cell_lp(grid, cplan, acc, bits, mem):


    w2, w4 = [grid.weights(d)[0] for d in cplan["deg"]]
    vals = slot_values(grid, cplan["fam"])
    if grid.dry:
        return None
    residues = moduli_plan(2 * bits, 0)
    n_nodes = grid.nt * grid.N[1]
    nf = cplan["fam"]["n_fields"]
    kcols = cplan["fam"]["vel_keys"]
    K = grid.keys[kcols]
    j1, j2 = K[:, 0], K[:, 1]

    family = np.where(j2 == 0, 0, np.where(j1 == 0, -1, abs(j2)))
    at_nodes = node_symbols(grid)

    def lift(v):
        return v.view(lambda u: u[None])

    slots = cplan["slots"]


    shape = (len(slots), nf, n_nodes, len(kcols))
    A = [torch.zeros(shape, dtype=torch.complex128, device="cuda"),
         torch.zeros(shape, dtype=torch.complex128, device="cuda"),
         torch.zeros(shape, dtype=torch.float64, device="cuda")]
    for n, i in enumerate(slots):
        for c0, x in vals.pop((i, ())):
            width = x[0].shape[2]
            for dst, u in zip(A, x):
                dst[n, :, :, c0:c0 + width] = u.permute(1, 0, 2)

    for l in np.unique(family).tolist():
        cols = np.nonzero(family == l)[0]
        kmax = abs(K[cols]).max(0)
        first = 4 * int(kmax[0]) + 1
        second = 4 * int(kmax[1]) + 1

        if l == 0:
            torus_n = (first, 1, 1)
        elif l < 0:
            torus_n = (1, second, second)
        else:
            torus_n = (first, 4 * l, 2)
        two = int(l > 0)
        n_samp = torus_n[0] * torus_n[2]
        tor = IntegerOperand(torus_matrix(K[cols], torus_n[0], torus_n[1], n2=torus_n[2]),
                             bits, residues, real=True)
        ci = on_card(cols)
        kernel = lp_program(slots, two)[1]
        sub = max(16, int(mem / (len(slots) * nf
                                 * (n_samp * 60 + len(cols) * 120 + 256 * residues.n_chan))))
        for y in (2, 4):
            if (y, l) not in acc:
                acc[(y, l)] = torch.zeros((len(grid.t_cells), len(grid.x_cells), nf),
                                          dtype=torch.float64, device="cuda")
        n_phi = n_samp // (1 + two)
        for a in range(0, n_nodes, sub):
            b = min(n_nodes, a + sub)
            rows = IntegerOperand(Ball.leaf(*[u[:, :, a:b][..., ci].reshape(-1, len(cols)) for u in A]),
                                  bits, residues, real=True)
            P = ball_product(rows, tor).evaluate().view(
                lambda u: u.view(len(slots), nf, b - a, n_phi, 1 + two))
            binds = {("V", i, c): P[n, :, :, :, c] for n, i in enumerate(slots) for c in range(two + 1)}
            binds[("w4",)] = lift(w4[a:b])
            binds[("w2",)] = lift(w2[a:b])
            binds[("r",)] = lift(at_nodes[("r",)][a:b])
            binds[("q",)] = lift(at_nodes[("q",)][a:b])
            out = kernel.run((nf, b - a, n_phi), {s: binds[s] for s in kernel.symbols})[0]
            for y, r_ in zip((2, 4), out):
                acc[(y, l)][grid.i, grid.j] += upper_end(r_).sum((1, 2)) / n_phi
    return []


def l3_bounds(acc):


    raise_if_fault()

    def root_sum(p):
        return sum(v**(1 / p) for (p_, _), v in acc.items() if p_ == p)

    a2 = root_sum(2)
    a4 = root_sum(4)
    o = a2 * a4 * a4 * (1 + 1e-8)
    require(bool(torch.isfinite(o).all()), "L^3 bounds finite")
    return o, a2







import functools
from fractions import Fraction

import numpy as np
import torch
from flint import arb

from nsorbit.arith.balls import Ball, FusedKernel, IntegerOperand, ball_product
from nsorbit.arith.residue_product import raise_if_fault
from nsorbit.arith.precision import working_precision
from nsorbit.data import require
from nsorbit.orbit import tables
from nsorbit.orbit.cell_grid import on_card
from nsorbit.orbit.defect_program import LEAF_DEGREE, PROGRAMS, cell_batches, slot_degrees, slot_program
from nsorbit.orbit.polynomials import ZERO, BoxPolynomial, count_degree, join_degrees

__all__ = ["roots_of_unity", "small_program", "torus_matrix", "shaped_symbol", "nonlinear_terms", "torus_samples",
           "add_sums", "up_double", "norm_from_square", "plan_centre_cell", "deal_cells"]


@functools.cache
def roots_of_unity(N):

    with working_precision(tables.PRECISION):
        z = np.array([tables.arb_to_ball((arb(2 * a) / N).cos_pi()) + tables.arb_to_ball((arb(2 * a) / N).sin_pi())
                      for a in range(N)])

    return (on_card(z[:, 0] + 1j * z[:, 3]), on_card(z[:, 1] + 1j * z[:, 4]),
            on_card((z[:, 2] + z[:, 5]) * (1 + 2.**-50)))


def _symbol(name, shape, complex_valued=False):
    return Ball("symbol", ((name,),), complex_valued, shape)


@functools.cache
def small_program(which):

    if which == 0:
        return FusedKernel([(_symbol("a", (3, 1, 7), True) * _symbol("c", (1, 5, 7), True)).conj()
                            * _symbol("m", (1, 1, 7))])
    return FusedKernel([], [(_symbol("a", (3, 5)) * _symbol("a", (3, 5))) * _symbol("c", (1, 5)) * _symbol("w", (3, 1))])


def torus_matrix(keys, N1, N2, mu=None, n2=None):



    j = on_card(keys)
    n2 = n2 or N2
    factors = []
    for axis, size in enumerate((N1, N2)):
        phase = (torch.arange((N1, n2)[axis], device="cuda")[:, None] * j[None, :, axis]) % size
        factors.append(Ball.leaf(*[u[phase].unsqueeze(1 - axis).contiguous() for u in roots_of_unity(size)]))
    if mu is None:
        m = 2. - (j == 0).all(1).double()
    else:
        m = torch.full((len(j),), mu, dtype=torch.float64, device="cuda")
    m = m.view(1, 1, -1)
    entries = small_program(0).run((N1, n2, len(j)), {("a",): factors[0], ("c",): factors[1],
                                                      ("m",): Ball.leaf(m, 0 * m, 0 * m)})[0][0]
    return Ball.leaf(*[u.view(N1 * n2, -1) for u in entries])


def shaped_symbol(name, shape=(3, 1)):
    return Ball("symbol", (name if isinstance(name, tuple) else (name,),), False, shape)


def nonlinear_terms(f, x, q, r_inv, rot):


    if rot:
        u_r, u_t, u_p = f(0), f(1), f(2)
        w_r, w_t, w_p = f(3), f(4), f(5)
        N = [q * (w_t * u_p - w_p * u_t), w_p * u_r - w_r * u_p, w_r * u_t - w_t * u_r]
    else:
        (u_r, u_r_D, u_r_x, u_t, u_t_D, u_t_x, u_p, u_p_D, u_p_x,
         u_r_phi, u_t_phi, u_p_phi) = [f(i) for i in range(12)]
        q_u_t = q * u_t

        def transport(d_D, d_x, d_phi):
            return u_r * d_D - q_u_t * d_x + u_p * d_phi

        N = [transport(u_r_D, u_r_x, u_r_phi) - q * (u_t * u_t + u_p * u_p),
             transport(u_t_D, u_t_x, u_t_phi) + x * (u_t * u_t - u_p * u_p) + u_r * u_t,
             transport(u_p_D, u_p_x, u_p_phi) + u_r * u_p + (2 * x) * (u_t * u_p)]
    return [f(12 + i) + r_inv * N[i] for i in range(3)]


def torus_samples(grid, names, pieces, kcols, torus_n, bits, residues):


    n_nodes = grid.nt * grid.N[1]
    amplitudes = [torch.zeros((len(names), n_nodes, len(kcols)), dtype=t, device="cuda")
                  for t in (torch.complex128, torch.complex128, torch.float64)]
    for row, y in enumerate(names):
        for c0, v in pieces[y]:
            for dst, src in zip(amplitudes, v):
                dst[row, :, c0:c0 + src.shape[1]] = src
    T = IntegerOperand(torus_matrix(grid.keys[kcols], torus_n[0], torus_n[1],
                                    n2=torus_n[2] if len(torus_n) > 2 else None),
                       bits, residues, real=True)

    def at(a, e):
        rows = IntegerOperand(Ball.leaf(*[u[:, a:e].reshape(-1, len(kcols)) for u in amplitudes]), bits, residues,
                              real=True)
        vals = ball_product(rows, T).evaluate()
        return {y: vals[row * (e - a):(row + 1) * (e - a)] for row, y in enumerate(names)}

    return at


def exact_sums(x):

    m, e = np.frexp(x)

    mant = (m * 2.0 ** 53).astype(np.int64)
    expo = e.astype(np.int64) - 53
    keep = mant != 0
    if not keep.any():
        return (0, 0, 0)
    mant, expo = mant[keep], expo[keep]
    low = int(expo.min())
    total = 0
    size = 0
    for x_e in np.unique(expo):
        sel = mant[expo == x_e]
        shift = int(x_e) - low
        total += sum(int(v) for v in sel) << shift
        size += sum(abs(int(v)) for v in sel) << shift
    return (total, size, low)


def add_sums(items, acc):




    raise_if_fault()
    by_count = {}
    for y in items:
        by_count.setdefault(len(y[1].partials), []).append(y)
    for count, group in by_count.items():
        parts = torch.stack([s.partials for _, s, _ in group])
        require(count < 1e6, "fewer than 10^6 partial sums")
        require(bool(torch.isfinite(parts).all()), "partial sums finite")
        hi_lo, r = parts[:, :, :2], parts[:, :, 2]
        mid = hi_lo.sum((1, 2))
        moduli = hi_lo.abs().sum((1, 2))
        rad = (r.sum(1) + moduli * ((2 * count + 2) * 2.**-53)) * (1 + (2 * count + 8) * 2.**-52) + 1e-300
        values = parts.cpu().numpy()
        mids = mid.tolist()
        rads = rad.tolist()
        for a, c, row in zip(mids, rads, values):
            total, _, low = exact_sums(row[:, :2].reshape(-1))
            radii, _, low_r = exact_sums(row[:, 2])
            exact_mid = Fraction(total) * Fraction(2) ** low
            exact_rad = Fraction(radii) * Fraction(2) ** low_r
            require(abs(exact_mid - Fraction(a)) + exact_rad <= Fraction(c),
                    "the radius added covers the exact sum of the partial sums and their radii")
        for (key, _, div), a, c in zip(group, mids, rads):
            old = acc.get(key, (0, 0))
            acc[key] = [old[0] + Fraction(a) / div, old[1] + Fraction(c) / div]


def up_double(v):

    return float(v.upper()) * (1 + 2.**-50)


def norm_from_square(v):

    with working_precision(tables.PRECISION):
        return (4 * arb.pi() * tables.exact_arb(max(v, Fraction(0)))).sqrt()


def plan_centre_cell(grid, F0, rot, mv):

    kind = "RL" if rot else "CL"
    cl = grid.chi_class[grid.i]
    ordered = cell_batches(grid, [F0], kind)
    progs = [slot_program(b["with_k"], b["signatures"], kind, mv, cl) for b in ordered]
    deg = {}
    for b, P in zip(ordered, progs):
        for (i, e, _), d in zip(P[1], slot_degrees(grid, P, b["signatures"], b["fam_deg"])):
            deg[(i, e)] = join_degrees(deg.get((i, e)), d)
    if not deg:
        return None

    key = ("nonlinear", rot, tuple(sorted(deg)))
    if key not in PROGRAMS:
        x, q, r = shaped_symbol("x"), shaped_symbol("q"), shaped_symbol("r")

        def slot(i):
            return BoxPolynomial({e: shaped_symbol(("V", i, e), (3, 5)) for (j, e) in deg if j == i})

        F = [BoxPolynomial.of(v) for v in nonlinear_terms(slot, x, q, r.inv(), rot)]
        exps = sorted({e for y in F for e in y.terms})

        sq = {e: sum((w * (y.terms[e] * y.terms[e]) for w, y in zip((1, q, q), F) if e in y.terms), ZERO)
              for e in exps}
        PROGRAMS[key] = ({e: (s,
                              FusedKernel([Ball("real", (y.terms[e],), False, (3, 5)) for y in F if e in y.terms]
                                          if e == () else [], [s * shaped_symbol("wt")]),
                              [i for i, y in enumerate(F) if e in y.terms])
                          for e, s in sq.items()}, {})

    integrands, by_degrees = PROGRAMS[key]
    degree_key = tuple(sorted(deg.items()))
    if degree_key not in by_degrees:
        known_degrees = {}
        by_degrees[degree_key] = {e: count_degree(s[0], lambda y: deg[y[1:]] if y[0] == "V" else LEAF_DEGREE[y[0]], known_degrees)
                          for e, s in integrands.items()}
    int_deg = by_degrees[degree_key]

    need = [max(grid.weight_rule(d)[2][axis] for d in int_deg.values()) for axis in (0, 1)]
    nodes_n = tuple(-(-(v // 2 + 1) // grid.nq) * grid.nq for v in need)

    def kmax(chunk):
        return np.abs(grid.keys[np.concatenate(chunk + [np.zeros(0, int)])]).max(0, initial=0)


    M = np.maximum(2 * kmax([b["key_cols"] for b in ordered if b["velocity"]]), kmax([b["key_cols"] for b in ordered]))
    torus_n = tuple(int(2 * v + 1) for v in M)
    n_keys = sum(len(b["key_cols"]) for b in ordered)
    cost = nodes_n[0] * nodes_n[1] * (torus_n[0] * torus_n[1] * (1 + n_keys / 300) + 40 * n_keys) + 3e6
    return dict(key_groups=ordered, programs=progs, slot_deg=deg, integrands=integrands, int_deg=int_deg, nodes=nodes_n,
                torus=torus_n, cost=cost)


def deal_cells(cost, n_parts):

    load = [0.] * n_parts
    owner = {}
    for k in sorted(cost, key=lambda c: (-cost[c], c)):
        i = min(range(n_parts), key=load.__getitem__)
        load[i] += cost[k]
        owner[k] = i
    return owner

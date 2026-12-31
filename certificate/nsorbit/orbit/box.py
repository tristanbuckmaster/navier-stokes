










import functools
import os
from fractions import Fraction

import numpy as np
import torch
from flint import arb

from nsorbit.arith.balls import (Ball, Exact, FusedKernel, IntegerOperand, ball_product, rational_to_ball,
                                 short_product)
from nsorbit.arith.residue_product import moduli_plan, raise_if_fault
from nsorbit.arith.precision import working_precision
from nsorbit.data import require
from nsorbit.orbit import tables
from nsorbit.orbit.cell_grid import CellGrid, ball_on_card, on_card
from nsorbit.orbit.defect_program import (LEAF_DEGREE, PROGRAMS, cell_batches, evaluate_batch, number_keys,
                                          slot_degrees, slot_program)
from nsorbit.orbit.polynomials import ZERO, BoxPolynomial, balls_of_arbs, count_degree, is_zero, join_degrees
from nsorbit.orbit.torus import (add_sums, deal_cells, nonlinear_terms, norm_from_square, small_program,
                                 shaped_symbol, torus_matrix, torus_samples)


def require_float64_products():




    switches = ("TORCH_ALLOW_TF32", "CUBLAS_FIXEDPOINT", "NVIDIA_TF32", "CUBLASLT_EMUL", "CUBLAS_EMUL")
    require(not any(name.startswith(switches) for name in os.environ)
            and not torch.backends.cuda.matmul.allow_tf32
            and torch.get_float32_matmul_precision() == "highest",
            "float64 products: no emulation or TF32 switch is set")

    gen = np.random.default_rng(1)
    A = gen.integers(-2**21, 2**21, (96, 2048))
    B = gen.integers(-2**21, 2**21, (2048, 80))
    AB = 1. * (A @ B)
    require(np.array_equal((on_card(1. * A) @ on_card(1. * B)).cpu().numpy(), AB),
            "float64 products: exact integer test")

    eps = 2.**-52
    u = on_card([[1 + eps, 2.**-200]])
    M = on_card([[1., 0], [0, 1 + eps]])
    uM = [[1 + eps, 2.**-200 * (1 + eps)]]
    require((u @ M).tolist() == uM, "float64 products: no flush of small products, no extra rounding")


def plan_families(grid, fields, kind, mv):

    key_group_list = sorted(cell_batches(grid, fields, kind), key=lambda b: not b["velocity"])
    programs = [slot_program(b["with_k"], b["signatures"], kind, mv, grid.chi_class[grid.i]) for b in key_group_list]
    degree = {}
    for b, P in zip(key_group_list, programs):
        for (i, a, _), d in zip(P[1], slot_degrees(grid, P, b["signatures"], b["fam_deg"])):
            degree[(i, a)] = join_degrees(degree.get((i, a)), d)

    def joined(cols):
        return np.concatenate(cols + [np.zeros(0, int)])

    def largest_mode(cols):
        return np.abs(grid.keys[cols]).max(0, initial=0)

    velocity_keys = joined([b["key_cols"] for b in key_group_list if b["velocity"]])
    keys = joined([b["key_cols"] for b in key_group_list])
    return dict(key_groups=key_group_list, programs=programs, slot_deg=degree, vel_keys=velocity_keys, all_keys=keys,
                vel_jmax=largest_mode(velocity_keys), all_jmax=largest_mode(keys), n_fields=len(fields))


def slot_values(grid, p):

    values = {}
    first = 0
    for batch, P in zip(p["key_groups"], p["programs"]):
        enclosures = evaluate_batch(grid, batch, P)
        for (i, a, _), x in zip(P[1], enclosures or []):
            values.setdefault((i, a), []).append((first, x))
        first += len(batch["key_cols"])
    return values


def select_field(values, names):

    return {(f, i, a): [(first, [u[:, f] for u in x]) for first, x in values[(i, a)]] for f, i, a in names}


def node_symbols(grid):

    nt, nx = grid.nt, grid.N[1]

    def flattened(t):
        return t.expand(nt, nx, 1).reshape(-1, 1).contiguous()

    return {(name,): grid.node_ball(name).view(flattened) for name in ("x", "q", "r")}


def row_operator(rows, torus_n, bits, residues):


    NS = torus_n[0] * torus_n[1]
    resolved = [h for h in rows if 2 * abs(h[0]) < torus_n[0] and 2 * abs(h[1]) < torus_n[1]]
    H = np.array(resolved).reshape(-1, 2)
    E = torus_matrix(H, torus_n[0], torus_n[1], mu=1.)

    def real_rows(z):
        return torch.view_as_real(z).reshape(NS, -1).t().contiguous()

    op = IntegerOperand(Ball.leaf(real_rows(E.args[0]), real_rows(E.args[1]),
                                  E.args[2].repeat_interleave(2, 1).t().contiguous()), bits, residues)
    with working_precision(tables.PRECISION):
        NS_squared = int(NS) * int(NS)
        w = []
        for h in H:
            c = arb(2 if any(h) else 1) / NS_squared
            w += [c, c]
        weights = balls_of_arbs(w)
    return op, weights[None, :]


def leaf_degree(D):

    def degree(symbol):
        head = symbol[0]
        return D[symbol[1:]] if head == "V" else LEAF_DEGREE[head]
    return degree


def weighted_square(a, q):

    total = ZERO
    for weight, comp in zip((1, q, q), a):
        if not is_zero(comp):
            total = total + weight * (comp * comp)
    return total


def tangent_program(d0, d1, db_, inner):



    key = ("tangent", tuple(sorted(d0)), tuple(sorted(d1)), tuple(sorted(db_)), inner)
    if key in PROGRAMS:
        return PROGRAMS[key]
    x, q, r = shaped_symbol("x"), shaped_symbol("q"), shaped_symbol("r")

    def V(*n):
        return shaped_symbol(("V",) + n, (3, 5))

    def centre_slot(i):
        return BoxPolynomial({a: V(0, i, a) for (j, a) in d0 if j == i})

    def slot(i):
        return centre_slot(i) + BoxPolynomial({a + (0,): V(1, i, a) for (j, a) in d1 if j == i and not (inner and a)})

    F = [BoxPolynomial.of(v) for v in nonlinear_terms(slot, x, q, r.inv(), True)]
    G10 = [f.terms.get((-1,), ZERO) for f in F]
    g10_slots = [i for i in range(3) if not is_zero(G10[i])]
    E = [F[i].terms.get((0,), ZERO)
         + (shaped_symbol("co", (1, 1)) * V(3, i, ()) if i in g10_slots else ZERO)
         + (V(2, i, ()) if (i, ()) in db_ else ZERO)
         for i in range(3)]
    e_slots = [i for i in range(3) if not is_zero(E[i])]
    higher = sorted({a for f in F for a in f.terms if a.count(0) == 1 and len(a) > 1})
    squares = {(0,): weighted_square(E, q)}
    for a in higher:
        squares[a] = weighted_square([f.terms.get(a, ZERO) for f in F], q)

    def real(v):
        return Ball("real", (v,), False, (3, 5))

    PROGRAMS[key] = dict(
        g10=[G10[i] for i in g10_slots],
        g10_slots=g10_slots,
        g10_kernel=FusedKernel([real(G10[i]) for i in g10_slots]) if g10_slots else None,
        e_rows=[E[i] for i in e_slots],
        e_slots=e_slots,
        integrands={a: s for a, s in squares.items() if not is_zero(s)},
        kernels={a: FusedKernel([real(E[i]) for i in e_slots] if a == (0,) else [], [s * shaped_symbol("wt")])
                 for a, s in squares.items() if not is_zero(s)},
        degree_cache={})
    return PROGRAMS[key]


def bytes_per_node(p):
    return 1300 * p["n_fields"] * len(p["all_keys"]) if p else 0


def rounded_rule(grid, need):

    nq = grid.nq
    return tuple((v // 2 + nq) // nq * nq for v in need)



TWO_IN_X = (0, 0, 0, 0, 2, 0, 0)

def square_degree(d, weight, shift=(0,) * 7):

    return tuple(2 * a + c - 2 * s for a, c, s in zip(d, weight, shift))


def tested_degree(test_deg, plan_z):

    tested = functools.reduce(join_degrees, plan_z["slot_deg"].values())
    return tuple(s + t + x for s, t, x in zip(test_deg, tested, TWO_IN_X))


def widen_torus(torus_n, field_jmax, test_jmax, times=1):

    return tuple(int(max(n, times * v + z + 1, 2 * z + 1)) for n, v, z in zip(torus_n, field_jmax, test_jmax))


def nodes_for(grid, int_deg):
    return rounded_rule(grid, [max(grid.weight_rule(d)[2][axis] for d in int_deg.values()) for axis in (0, 1)])


def forcing_mix(lam, parts, n_act, shape):

    forcing = Ball.leaf(*[part.permute(1, 0, 2).reshape(n_act, -1) for part in parts])
    combined = short_product(lam, forcing, summation="direct")
    return combined.view(lambda t: t.view(*shape)).args


def plan_tangent(grid, W0, Ts, bs, mv, zs=()):


    plan_c = plan_families(grid, [W0], "RL", mv)
    plan_t = plan_families(grid, Ts, "RL", mv)
    plan_b = plan_families(grid, bs, "v", False)
    inner = grid.chi_class[grid.i] == 0
    tp = tangent_program(plan_c["slot_deg"], plan_t["slot_deg"], plan_b["slot_deg"], inner)
    key = tuple(tuple(sorted(p["slot_deg"].items())) for p in (plan_c, plan_t, plan_b))
    if key not in tp["degree_cache"]:
        D = {(n,) + y: d for n, p in enumerate((plan_c, plan_t, plan_b)) for y, d in p["slot_deg"].items()}
        known_degrees = {}
        D.update({(3, i, ()): count_degree(v, leaf_degree(D), known_degrees) for i, v in zip(tp["g10_slots"], tp["g10"])})
        int_deg = {a: count_degree(s, leaf_degree(D), known_degrees) for a, s in tp["integrands"].items()}
        test_deg = functools.reduce(join_degrees, [count_degree(s, leaf_degree(D), known_degrees) for s in tp["e_rows"]], None)
        if inner:
            for (i, a), d in plan_t["slot_deg"].items():
                if a:
                    require(i >= 12 and a == (-1,), "kappa enters the tangent rows only linearly on r <= R_m")

                    int_deg["par"] = join_degrees(int_deg.get("par"),
                                                  square_degree(d, LEAF_DEGREE["q"] if i > 12 else (0,) * 7))
        tp["degree_cache"][key] = (int_deg, test_deg)
    int_deg, test_deg = tp["degree_cache"][key]
    if not int_deg:
        return None
    kmax_v = np.max([plan_c["vel_jmax"] + np.maximum(plan_t["vel_jmax"], 0 if inner else plan_c["vel_jmax"]),
                     plan_c["vel_jmax"], plan_t["all_jmax"], plan_b["all_jmax"]]
                    + ([] if inner else [plan_c["all_jmax"]]), 0)
    torus_n = tuple(int(2 * v + 1) for v in kmax_v)
    int_deg = dict(int_deg)
    plan_z = plan_families(grid, zs, "v", False) if zs and inner else None
    if plan_z and plan_z["slot_deg"] and test_deg:
        int_deg["z"] = tested_degree(test_deg, plan_z)
        torus_n = widen_torus(torus_n, kmax_v, plan_z["all_jmax"])
    N = nodes_for(grid, int_deg)
    return dict(base=plan_c, tangents=plan_t, forcing=plan_b, tests=plan_z, prog=tp, int_deg=int_deg, nodes=N,
                torus=torus_n,
                cost=N[0] * N[1] * (torus_n[0] * torus_n[1] + 40 * len(plan_t["all_keys"])) * len(Ts) + 3e7,
                row_bytes=(300 + 26 * len(Ts)) * torus_n[0] * torus_n[1]
                + bytes_per_node(plan_c) + bytes_per_node(plan_b) + bytes_per_node(plan_z))


@functools.cache
def constant_ball(v):

    entries = [np.full((1, 1), part) for part in rational_to_ball(v)]
    return ball_on_card(*entries)


@functools.cache
def parseval_program(n):

    a = Ball("symbol", (("a",),), True, (3, 5))
    c = Ball("symbol", (("c",),), False, (1, 5))
    w = Ball("symbol", (("w",),), False, (3, 1))
    return FusedKernel([], [(a.real * a.real + a.imag * a.imag) * c * w])


def row_square(rows):

    squares = rows * rows
    return squares.sum(-1)


ROUND_UP = 1 + 2.**-50


def upper_end(ball):

    high, low, rad = ball[0], ball[1], ball[2]
    return (high.clamp(min=0) + low.abs() + rad) * ROUND_UP


def pairing_buffers(n, m, tests):

    zeros = functools.partial(torch.zeros, dtype=torch.float64, device="cuda")
    return zeros((n, 3, m, tests[2].shape[1])), zeros((n, 3, m))


def node_chunks(n_nodes, mem, per_node):
    step = max(128, int(mem / per_node) // 128 * 128)
    return [(a, min(n_nodes, a + step)) for a in range(0, n_nodes, step)]


def cell_tangent(grid, cplan, W0, Ts, bs, lam, dbeta, mv, bits, mem, rows, zs=(), pairings=None, gram=False):






    tp = cplan["prog"]
    deg = cplan["int_deg"]
    quad = {d: grid.weights(d)[0] for (k, d) in deg.items() if k != "z"}
    wz, z_error = grid.weights(deg["z"], 1) if "z" in deg else (None, 0.0)
    residues = moduli_plan(2 * bits, 0)
    inner = grid.chi_class[grid.i] == 0

    if grid.dry:
        for part in ("base", "tangents", "forcing", "tests"):
            if cplan[part]:
                slot_values(grid, cplan[part])
        return None

    n_nodes = grid.nt * grid.N[1]
    torus_n = cplan["torus"]
    n_samp = torus_n[0] * torus_n[1]
    at_nodes = node_symbols(grid)
    terms = []
    symbols = set()
    for kernel in tp["kernels"].values():
        symbols.update(kernel.symbols)
    held = {}


    w0_values = slot_values(grid, cplan["base"])
    g10 = tp["g10_kernel"]
    g10_symbols = set(g10.symbols) if g10 else set()
    needed = symbols | g10_symbols
    n0 = [y for y in w0_values if ("V", 0) + y in needed]
    n0_vel = [y for y in n0 if y[0] < 12]
    n0_rest = [y for y in n0 if y[0] >= 12]
    keys_rest = cplan["base"]["vel_keys"] if inner else cplan["base"]["all_keys"]
    sample_fns = []
    for (slots, keys) in ((n0_vel, cplan["base"]["vel_keys"]), (n0_rest, keys_rest)):
        if slots:
            names = [(0,) + y for y in slots]
            sample_fns.append(torus_samples(grid, names, select_field(w0_values, names), keys, torus_n, bits, residues))
    del w0_values
    cost = len(n0) * (n_samp * 48 + len(cplan["base"]["all_keys"]) * 120) + 1
    for (a, e) in node_chunks(n_nodes, mem, cost):
        env = {k: v[a:e] for k, v in at_nodes.items()}
        for sample in sample_fns:
            env.update({("V",) + y: v for y, v in sample(a, e).items()})
        if g10:
            out = g10.run((e - a, n_samp), {y: env[y] for y in g10_symbols})[0]
            for (slot, val) in zip(tp["g10_slots"], out):
                env[("V", 3, slot, ())] = Ball.leaf(*val)
        for y in symbols:
            if y[0] != "V" or y[1] not in (0, 3):
                continue
            if y not in held:
                held[y] = [torch.empty((n_nodes, n_samp), dtype=torch.float64, device="cuda") for _ in range(3)]
            for (dst, src) in zip(held[y], env[y].args):
                dst[a:e].copy_(src)
    del sample_fns, env


    mixed = {}
    for ((i, _), chunk) in slot_values(grid, cplan["forcing"]).items():
        mixed[i] = [(c0, forcing_mix(lam, x, len(bs), (len(Ts), n_nodes, -1))) for (c0, x) in chunk]

    harmonics = row_operator(rows, torus_n, bits, residues) if rows is not None else None
    zt = test_field_analysis(grid, cplan["tests"], wz, at_nodes, torus_n) if "z" in deg else None

    n_keys = max(len(cplan["tangents"]["all_keys"]), 1)
    width = max(1, min(len(Ts), int(mem / (n_nodes * 1400 * n_keys))))
    want_gram = gram and (0,) in tp["kernels"]
    if want_gram:

        f_rows = torch.zeros((len(Ts), 3, n_nodes, n_samp), dtype=torch.float64, device="cuda")
        f_err2 = torch.zeros(len(Ts), dtype=torch.float64, device="cuda")
        w_e = quad[deg[(0,)]]
        root_w = [(upper_end(v.args) / n_samp).sqrt() * (1 + 2.**-50) for v in (w_e, (w_e * at_nodes[("q",)]).evaluate())]

    for start in range(0, len(Ts), width):
        group = range(start, min(len(Ts), start + width))
        group_tangents = dict(cplan["tangents"])
        group_tangents["key_groups"] = []
        for batch in cplan["tangents"]["key_groups"]:
            members = [[(m[0] - start,) + m[1:] for m in chunk if m[0] in group] for chunk in batch["members"]]
            group_tangents["key_groups"].append(dict(batch, n_fields=len(group), members=members))
        coeffs = slot_values(grid, group_tangents)

        mult = on_card(2. - (grid.keys[group_tangents["all_keys"]] == 0).all(1))[None]


        for y in [y for y in coeffs if inner and y[1]]:
            for (c0, x) in coeffs.pop(y):
                for (n, i) in enumerate(group):
                    mult_c = mult[:, c0:c0 + x[0].shape[2]]
                    w_par = quad[deg["par"]]
                    ball_a = Ball.leaf(*[u[:, n] for u in x])
                    ball_c = Ball.leaf(mult_c, 0 * mult_c, 0 * mult_c)
                    ball_w = (w_par * at_nodes[("q",)]).evaluate() if y[0] > 12 else w_par
                    total = parseval_program(0).run((n_nodes, mult_c.shape[1]),
                                                    {("a",): ball_a, ("c",): ball_c, ("w",): ball_w})[1][0]
                    terms.append((("sq", (-1, i)), total, 1))

        n_vel = [(n,) + y for y in coeffs if y[0] < 12 for n in range(len(group))]
        n_rest = [(n,) + y for y in coeffs if y[0] >= 12 for n in range(len(group))]
        sample_fns = []
        for (names, keys) in ((n_vel, group_tangents["vel_keys"]), (n_rest, group_tangents["all_keys"])):
            if names:
                sample_fns.append(torus_samples(grid, names, select_field(coeffs, names), keys, torus_n, bits, residues))
        del coeffs

        n_force = [(n, i, ()) for i in mixed for n in range(len(group))]
        force_fn = None
        if n_force:
            parts = {}
            for key in n_force:
                parts[key] = [(c0, [u[start + key[0]] for u in x]) for (c0, x) in mixed[key[1]]]
            force_fn = torus_samples(grid, n_force, parts, cplan["forcing"]["vel_keys"], torus_n, bits, residues)

        n_all = len(n_vel) + len(n_rest) + len(n_force)
        cost = n_all * (n_samp * 48 + len(group_tangents["all_keys"]) * 120) + 6 * n_samp * 50
        for (a, e) in node_chunks(n_nodes, mem, cost):
            tangent_at = {}
            for sample in sample_fns:
                tangent_at.update(sample(a, e))
            forcing_at = force_fn(a, e) if force_fn else {}
            env = {k: v[a:e] for k, v in at_nodes.items()}
            env.update({y: Ball.leaf(*[u[a:e] for u in v]) for y, v in held.items()})
            if zt:
                amp, amp_err2 = pairing_buffers(len(group), e - a, zt)
            for (n, i) in enumerate(group):
                env[("co",)] = constant_ball(dbeta.get(i, Fraction(0)))
                for (be, kernel) in tp["kernels"].items():
                    w = quad[deg[be]][a:e]
                    env[("wt",)] = w
                    args = {}
                    for s in kernel.symbols:
                        if s[:2] == ("V", 1):
                            args[s] = tangent_at[(n,) + s[2:]]
                        elif s[:2] == ("V", 2):
                            args[s] = forcing_at[(n,) + s[2:]]
                        else:
                            args[s] = env[s]
                    values, sums = kernel.run((e - a, n_samp), args)
                    terms.append((("sq", be[:-1] + (i,)), sums[0], n_samp))
                    if be != (0,):
                        continue

                    if want_gram:
                        for (c, y) in zip(tp["e_slots"], values):
                            s_c = root_w[c > 0][a:e]
                            torch.mul(y[0], s_c, out=f_rows[i, c, a:e])
                            f_err2[i] += row_square((y[1].abs() + y[2] + y[0].abs() * 2.**-52) * s_c).sum()
                    if zt:
                        for (c, y) in zip(tp["e_slots"], values):
                            analyse_samples(zt, y, amp[n, c], amp_err2[n, c])
                    if harmonics:
                        for (c, y) in zip(tp["e_slots"], values):
                            coef = ball_product(IntegerOperand(Ball.leaf(*y), bits, residues), harmonics[0]).evaluate()
                            w_c = (w * env[("q",)]).evaluate() if c else w
                            total = small_program(1).run(coef.shape, {("a",): coef, ("w",): w_c, ("c",): harmonics[1]})[1][0]
                            terms.append((("sq_rows", (i,)), total, 1))
            if zt:
                pair_with_tests(pairings, "tangent_tests", slice(group[0], group[-1] + 1), len(Ts),
                                amp, amp_err2, zt, a, e, z_error)

    if want_gram:
        f_rows = f_rows.view(len(Ts), -1)
        add_pairing(pairings, ("gram", grid.i), f_rows, f_err2.sqrt(), f_rows, f_err2.sqrt(), slice(None), len(Ts))
    return terms


def test_field_analysis(grid, plan_z, wz, at_nodes, torus_n):


    n_nodes = grid.nt * grid.N[1]
    cols = plan_z["vel_keys"]
    n_z = plan_z["n_fields"]
    mult = on_card(2. - (grid.keys[cols] == 0).all(1))[None, None]
    amp = torch.zeros((n_z, 3, n_nodes, len(cols)), dtype=torch.complex128, device="cuda")
    err2 = torch.zeros((n_z, 3, n_nodes), dtype=torch.float64, device="cuda")

    distinct = len(set(cols)) == len(cols) and all(n > 2 * j for n, j in zip(torus_n, plan_z["all_jmax"]))
    require(distinct, "test keys distinct modulo the torus size")
    for ((i, _), chunk) in slot_values(grid, plan_z).items():
        for (c0, x) in chunk:
            c1 = c0 + x[0].shape[2]
            w_i = (wz * at_nodes[("q",)]).evaluate() if i else wz
            w_i = w_i.view(lambda u: u[:, :, None])
            y = (Ball.leaf(*x) * Ball.leaf(mult[:, :, c0:c1].contiguous()) * w_i).evaluate().args
            amp[:, i, :, c0:c1] = y[0].permute(1, 0, 2)
            err2[:, i] += row_square(y[1].abs() + y[2]).t()
    dft = torus_matrix(grid.keys[cols], torus_n[0], torus_n[1], mu=1.).args
    exact = (dft[1].abs() + dft[2]).max() < 2.**-52
    err2 += torch.where(exact, 0., torch.nan)
    return (torch.view_as_real(amp).flatten(3), err2, torch.view_as_real(dft[0]).flatten(1))


def analyse_samples(zt, y, amp, err2):


    n_samp, n = zt[2].shape
    amp.copy_(y[0] @ zt[2] / n_samp)
    rms_r = (row_square(y[1].abs() + y[2]) / n_samp).sqrt()
    rms_h = (row_square(y[0]) / n_samp).sqrt()
    allowance = n**.5 * (1.01 * n_samp + 4) * 2.**-53
    err2.copy_((rms_r + rms_h * allowance)**2)


def pair_with_tests(pairings, key, rows, n_out, amp, err2, zt, a, e, z_error):

    on_cell = slice(a, e)
    z_mid = zt[0][:, :, on_cell].flatten(1)
    z_err = zt[1][:, :, on_cell].flatten(1).sum(1).sqrt()
    amp_err = err2.flatten(1).sum(1).sqrt()
    add_pairing(pairings, key, amp.flatten(1), amp_err, z_mid, z_err, rows, n_out)
    pairings["weight_error"] = max(pairings.get("weight_error", 0.), z_error)


def add_pairing(pairings, key, a, err_a, c, err_c, rows, n_out):




    n = a.shape[1]
    require(n < 2e8 and a.dtype == c.dtype == torch.float64, "pairing: float64 rows, length < 2e8")
    mid = a @ c.t()
    len_a = torch.linalg.vector_norm(a, dim=1)
    len_c = torch.linalg.vector_norm(c, dim=1)
    part_a = err_a[:, None] * (len_c + err_c)[None]
    part_c = len_a[:, None] * (err_c + 1.01 * n * 2.**-53 * len_c)[None]
    if key not in pairings:
        pairings[key] = [torch.zeros((n_out, len(c)), dtype=torch.float64, device="cuda") for _ in range(2)]
    rad = (part_a + part_c) * (1 + 1e-6) + 1e-290
    acc_mid, acc_rad = pairings[key]
    acc_mid[rows] += mid
    acc_rad[rows] = (acc_rad[rows] + rad + 2.**-52 * acc_mid[rows].abs()) * (1 + 2.**-50)


def quadratic_program(d):







    memo_key = ("quadratic", tuple(sorted(d)))
    if memo_key in PROGRAMS:
        return PROGRAMS[memo_key]
    q = shaped_symbol("q")
    R = shaped_symbol("r")
    inv_R = R.inv()

    def sym(n, slot):
        if (slot, ()) in d:
            return shaped_symbol(("V", n, slot, ()), (3, 5))
        return ZERO

    def as_real(expr):
        return Ball("real", (expr,), False, (3, 5))

    inv_R2 = inv_R * inv_R
    omega = [sym(0, 3), sym(0, 4), sym(0, 5)]
    curl_sq = inv_R2 * weighted_square(omega, q)
    vel_sq = weighted_square([sym(0, 0), sym(0, 1), sym(0, 2)], q)

    def rot_product(s, t):

        om_R, om_T, om_P = sym(s, 3), sym(s, 4), sym(s, 5)
        vR, vT, vP = sym(t, 0), sym(t, 1), sym(t, 2)
        parts = (q * (om_T * vP - om_P * vT), om_P * vR - om_R * vP, om_R * vT - om_T * vR)
        return [inv_R * comp for comp in parts]

    same = rot_product(0, 0)
    mixed = [f + g for f, g in zip(rot_product(0, 1), rot_product(1, 0))]
    prod = {0: same, 1: mixed}
    require(not any(is_zero(expr) for expr in same + [curl_sq, vel_sq]),
            "quadratic term: the tangents have velocity and vorticity")

    def product_kernel(comps):
        return FusedKernel([as_real(comp) for comp in comps], [weighted_square(comps, q) * shaped_symbol("wt")])

    PROGRAMS[memo_key] = dict(
        curl_sq=curl_sq,
        vel_sq=vel_sq,
        fields=prod,
        sq_kernel=FusedKernel([as_real(curl_sq), as_real(vel_sq)]),
        cross_kernels={n: product_kernel(comps) for n, comps in prod.items()},
        integrands=weighted_square(mixed, q),
        degree_cache={},
    )
    return PROGRAMS[memo_key]


@functools.lru_cache(maxsize=None)
def cross_program():


    def sym(n, slot):
        return shaped_symbol(("V", n, slot, ()), (3, 5))

    weight = shaped_symbol("q") * shaped_symbol("r").inv() * shaped_symbol("wt")
    comps = []
    for (s, t) in ((1, 2), (2, 0), (0, 1)):
        comps.append(Ball("real", (weight * (sym(0, s) * sym(1, t) - sym(0, t) * sym(1, s)),), False, (3, 5)))
    return FusedKernel(comps)


def plan_quadratic(grid, Ts, mv, zs=(), z3=()):


    fam = plan_families(grid, Ts, "R", "ball" if mv else False)
    if not fam["slot_deg"]:
        return None
    quadratic_expressions = quadratic_program(fam["slot_deg"])
    shape_key = tuple(sorted(fam["slot_deg"].items()))
    cache = quadratic_expressions["degree_cache"]
    if shape_key not in cache:
        per_symbol = {(n,) + slot: dg for n in (0, 1) for (slot, dg) in fam["slot_deg"].items()}
        seen = {}
        leaves = leaf_degree(per_symbol)

        def degree_of(expr):
            return count_degree(expr, leaves, seen)


        dc, dv = degree_of(quadratic_expressions["curl_sq"]), degree_of(quadratic_expressions["vel_sq"])
        both = tuple(s + t for s, t in zip(dc, dv))
        squares = degree_of(quadratic_expressions["integrands"])
        comp_degrees = [degree_of(comp) for comp in quadratic_expressions["fields"][1]]
        cache[shape_key] = (dict(ow=both, fields=squares), functools.reduce(join_degrees, comp_degrees))
    base, test_degree = cache[shape_key]
    degrees = dict(base)

    torus = tuple(int(4 * jm + 1) for jm in fam["vel_jmax"])
    fam_z = None
    if zs and grid.chi_class[grid.i] == 0:
        fam_z = plan_families(grid, zs, "v", False)
    if fam_z and fam_z["slot_deg"]:
        degrees["z"] = tested_degree(test_degree, fam_z)
        torus = widen_torus(torus, fam["vel_jmax"], fam_z["all_jmax"], 2)
    nodes = nodes_for(grid, degrees)
    n_samples = torus[0] * torus[1]
    tested = "z" in degrees
    return dict(
        fam=fam,
        tests=fam_z,
        prog=quadratic_expressions,
        int_deg=degrees,
        nodes=nodes,
        torus=torus,
        cost=nodes[0] * nodes[1] * (n_samples + 40 * len(fam["vel_keys"])) * len(Ts) + 3e7,
        row_bytes=bytes_per_node(fam) + bytes_per_node(fam_z if tested else 0),
        pairing_tests=plan_families(grid, z3, "v", False) if z3 and tested else None,
    )


def cell_quadratic(grid, cplan, Ts, pairs, bits, mem, zs=(), pairings=None):






    quadratic_expressions = cplan["prog"]
    degrees = cplan["int_deg"]
    weight = {name: grid.weights(dg)[0] for (name, dg) in degrees.items() if name != "z"}
    tested = "z" in degrees
    w_test, w_test_err = grid.weights(degrees["z"], 1) if tested else (None, 0.)
    moduli = moduli_plan(2 * bits, 0)
    values = slot_values(grid, cplan["fam"])
    second = cplan["pairing_tests"]
    if not (second and second["slot_deg"]):
        second = None
    if grid.dry:
        return [tested and slot_values(grid, cplan["tests"]), second and slot_values(grid, second)]

    n_pts = grid.nt * grid.N[1]
    torus = cplan["torus"]
    ns = torus[0] * torus[1]
    nodal = node_symbols(grid)
    k = len(Ts)
    labels = [(n,) + slot for slot in values for n in range(k)]
    sample = torus_samples(grid, labels, select_field(values, labels), cplan["fam"]["vel_keys"], torus, bits, moduli)
    del values
    terms = []
    bound = torch.zeros((k, k), dtype=torch.float64, device="cuda")
    tests = None
    if tested and pairs:
        tests = test_field_analysis(grid, cplan["tests"], w_test, nodal, torus)

    extra = 0
    if second:
        extra = second["n_fields"] * (k + 9) * ns * 26 + k * ns * 26
    bytes_each = len(labels) * (ns * 52 + len(cplan["fam"]["vel_keys"]) * 120) + extra
    step = max(128, int(mem / bytes_each) // 128 * 128)
    require(step * ns < 5e7, "quadratic term: chunk of samples too large")

    if second:
        Z = slot_values(grid, second)
        z_labels = [(j, slot, ()) for slot in range(3) for j in range(second["n_fields"])]
        sample_z = torus_samples(grid, z_labels, select_field(Z, z_labels), second["vel_keys"], torus, bits, moduli)
        del Z

        jm_u, jm_z = cplan["fam"]["vel_jmax"], second["all_jmax"]
        require(all(m > 2 * s + t for m, s, t in zip(torus, jm_u, jm_z)),
                "quadratic term: the samples resolve the second-order pairings")

    def new_buffer(*dims):
        return torch.zeros(dims, dtype=torch.float64, device="cuda")

    for lo in range(0, n_pts, step):
        hi = min(n_pts, lo + step)
        m = hi - lo
        at = sample(lo, hi)
        binds = {s: val[lo:hi] for s, val in nodal.items()}
        top_w = torch.empty((k, m, ns), dtype=torch.float64, device="cuda")
        top_u = torch.empty((k, m, ns), dtype=torch.float64, device="cuda")
        w_up = upper_end(weight["ow"][lo:hi].args)

        def bind_pair(kernel, i, l):

            out = {}
            for s in kernel.symbols:
                out[s] = at[((i, l)[s[1]],) + s[2:]] if s[0] == "V" else binds[s]
            return out


        sq = quadratic_expressions["sq_kernel"]
        for i in range(k):
            outs = sq.run((m, ns), bind_pair(sq, i, i))[0]
            curl_i, vel_i = outs[0], outs[1]
            top_w[i] = upper_end(curl_i) * w_up
            top_u[i] = upper_end(vel_i)
        bound += top_w.view(k, -1) @ top_u.view(k, -1).t() / ns
        del top_w, top_u

        binds[("wt",)] = weight["fields"][lo:hi]
        amp, amp_err = pairing_buffers(len(pairs), m, tests) if tests else (0, 0)
        for (n, (i, l)) in enumerate(pairs):
            kernel = quadratic_expressions["cross_kernels"][int(i < l)]
            comps, sums = kernel.run((m, ns), bind_pair(kernel, i, l))
            terms.append((("sq", (i, l)), sums[0], ns))
            if tests:
                for c, comp in enumerate(comps):
                    analyse_samples(tests, comp, amp[n, c], amp_err[n, c])
        if tests:
            pair_with_tests(pairings, "quadratic_tests", slice(None), len(pairs), amp, amp_err, tests, lo, hi,
                            w_test_err)

        if second:

            at_z = sample_z(lo, hi)
            nz = second["n_fields"]
            cross_mid = new_buffer(k * nz, 3, m, ns)
            curl_mid = new_buffer(k, 3, m, ns)
            cross_err = new_buffer(k * nz)
            curl_err = new_buffer(k)
            lo_part = new_buffer(3, m, ns)
            rad_part = new_buffer(3, m, ns)
            binds[("wt",)] = (w_test[lo:hi] * Fraction(1, ns)).evaluate()
            kernel = cross_program()
            for l in range(k):
                for c in range(3):
                    mid, low, rad = at[(l, 3 + c, ())].args
                    curl_mid[l, c] = mid
                    curl_err[l] += row_square(low.abs() + rad).sum()
                for j in range(nz):
                    src = {}
                    for s in kernel.symbols:
                        if s[0] != "V":
                            src[s] = binds[s]
                        elif s[1] == 0:
                            src[s] = at[(l,) + s[2:]]
                        else:
                            src[s] = at_z[(j,) + s[2:]]
                    row = l * nz + j
                    kernel.run((m, ns), src, [(cross_mid[row, c], lo_part[c], rad_part[c]) for c in range(3)])
                    cross_err[row] = row_square((lo_part.abs_() + rad_part).view(-1))
            add_pairing(pairings, "second_order_tests", curl_mid.view(k, -1), curl_err.sqrt(),
                        cross_mid.view(k * nz, -1), cross_err.sqrt(), slice(None), k)
            pairings["weight_error"] = max(pairings.get("weight_error", 0.), w_test_err)
            del cross_mid, curl_mid
    return (terms, bound)


def plan_linear(grid, A, zs):


    fam = plan_families(grid, A + zs, "v", False)
    if not fam["slot_deg"] or grid.chi_class[grid.i]:
        return None
    deg_all = functools.reduce(join_degrees, fam["slot_deg"].values())
    deg_z = functools.reduce(join_degrees, plan_families(grid, zs, "v", False)["slot_deg"].values(), None)
    degrees = {}
    if deg_z:

        x_two = (0, 0, 0, 0, 2, 0, 0)
        degrees = {"z": tuple(s + t + u for s, t, u in zip(deg_all, deg_z, x_two))}
    if not degrees:
        return degrees
    return dict(
        fam=fam,
        int_deg=degrees,
        nodes=rounded_rule(grid, grid.weight_rule(degrees["z"])[2]),
        torus=(1, 1),
        cost=len(fam["vel_keys"]) * fam["n_fields"] * 1e5 + 3e7,
        row_bytes=bytes_per_node(fam),
    )


def cell_linear(grid, cplan, nA, nT, bits, pairings):


    w_test, w_test_err = grid.weights(cplan["int_deg"]["z"], 1)
    values = slot_values(grid, cplan["fam"])
    if grid.dry:
        return []
    nodal = node_symbols(grid)
    cols = cplan["fam"]["vel_keys"]

    mult = on_card(2. - (grid.keys[cols] == 0).all(1))[None, None]
    freq = grid.key_consts["w"][0][on_card(cols)][None, None]

    def as_rows(blocks):
        mid, low, rad = [torch.cat(group, 1) for group in zip(*blocks)]
        return torch.view_as_real(mid).flatten(1), row_square(low.abs() + rad).sqrt()

    def flatten(ball):
        return [t.reshape(len(t), -1) for t in ball.evaluate().args]

    fields, tests_rows, kappa_rows = [], [], []
    for (slot, _), chunk in values.items():
        for c0, parts in chunk:
            X = Ball.leaf(*[t.permute(1, 0, 2).contiguous() for t in parts])
            c1 = c0 + X.shape[2]
            mult_c = Ball.leaf(mult[:, :, c0:c1].contiguous())

            ws = (w_test * nodal[("q",)]).evaluate() if slot else w_test
            ws = ws.view(lambda t: t[None])
            fields.append(flatten(X[:nA]))
            tests_rows.append(flatten(X[nA:] * mult_c * ws))
            kappa_rows.append(flatten(X[:nT] * Ball.leaf(freq[:, :, c0:c1].contiguous())
                                      * Exact(0, Fraction(-1, 2), True)))
    Z = as_rows(tests_rows)
    add_pairing(pairings, "linear_tests", *as_rows(fields), *Z, slice(None), nA)
    if nT:
        add_pairing(pairings, "kappa_tests", *as_rows(kappa_rows), *Z, slice(None), nT)
    pairings["weight_error"] = max(pairings.get("weight_error", 0.), w_test_err)
    return []


def sweep(par, fields, chi, plan_of_cell, run_cell, part, log, kappa_bound=0., ratio=1.5, nw=8, nq=4, extra=0,
          only=None, chk=0, pairings=None, slab_memory=3e10, covered=None):






    tables.table_pool()
    require_float64_products()
    grid = CellGrid(par, fields, chi, ratio, nw, nq)
    grid.kappa_bound = kappa_bound
    number_keys(grid, fields)

    plans = {(i, j): plan_of_cell(grid.at_cell(i, j))
             for i in range(len(grid.t_cells)) for j in range(len(grid.x_cells))}
    if covered is not None:
        covered(grid, {cell for cell, plan in plans.items() if plan})


    hb = 1 if 2 < part[1] <= len(grid.t_cells) / 8 else 4
    load = {}
    for (i, j), cell_setup in plans.items():
        group = (i, j % hb)
        load[group] = load.get(group, 0) + (cell_setup["cost"] if cell_setup else 0)
    owner = deal_cells(load, part[1])
    assigned_cells = [cell for cell in plans
            if owner[(cell[0], cell[1] % hb)] == part[0] and (only is None or only(cell))]
    active = [cell for cell in assigned_cells if plans[cell]]

    for cell in active:
        plans[cell]["nodes"] = tuple(n + extra for n in plans[cell]["nodes"])
        run_cell(grid.at_cell(*cell, plans[cell]["nodes"]), plans[cell])
    log(len(grid.t_cells), len(grid.x_cells), len(active),
        "%.3g" % sum(plans[cell]["nodes"][0] * plans[cell]["nodes"][1] for cell in active))
    grid.fill()

    totals, quad, ring, n_rechecked = {}, {}, -1, 0
    for cell in active:
        if cell[0] != ring:
            ring = cell[0]
            grid.cache = {k: v for k, v in grid.cache.items()
                          if not (isinstance(k[0], tuple) and k[0][0] == "t")}
        cell_setup = plans[cell]
        nt, nx = cell_setup["nodes"]

        step = max(1, min(nt, int(slab_memory / (cell_setup["row_bytes"] * nx))))
        for a in range(0, nt, step):
            out = run_cell(grid.at_cell(*cell, (nt, nx), (a, min(nt, a + step))), cell_setup)
            if isinstance(out, tuple):
                out, bound = out
                quad[cell[0]] = quad.get(cell[0], 0) + bound
            add_sums([(k + (cell[0],), y, n) for (k, y, n) in out], totals)

        flat = cell[0] * len(grid.x_cells) + cell[1]
        end_ring = cell[0] in (0, len(grid.t_cells) - 1)
        if chk and step == nt and (flat % chk == 0 or (end_ring and cell[1] % 9 == 0)):
            kept = dict(pairings)
            trials = []
            for dn in (0, 3):
                pairings.clear()
                wider = dict(cell_setup)
                wider["nodes"] = tuple(n + dn for n in cell_setup["nodes"])
                wider["torus"] = tuple(n + dn * (n > 1) for n in cell_setup["torus"])
                out = run_cell(grid.at_cell(*cell, wider["nodes"]), wider)
                s = {}
                add_sums(out[0] if isinstance(out, tuple) else out, s)
                trials.append((s, {k: v for (k, v) in pairings.items() if k != "weight_error"},
                               pairings.get("weight_error", 0.)))
            pairings.clear()
            pairings.update(kept)
            (s1, m1, _), (s2, m2, _) = trials

            sums_meet = s1.keys() == s2.keys() and all(
                abs(s1[k][0] - s2[k][0]) <= s1[k][1] + s2[k][1] for k in s1)
            pairings_meet = all(
                bool(((m1[k][0] - m2[k][0]).abs() <= m1[k][1] + m2[k][1]).all()) for k in m1)
            require(sums_meet and pairings_meet,
                    "degree test on cell %s: a longer rule and more samples change the sums" % (cell,))
            n_rechecked += 1
        plans[cell] = None

    return dict(sums=totals, quadratic_bound={i: v.cpu().numpy() for (i, v) in quad.items()}, cells=assigned_cells,
                n_cells=len(plans), t_breaks=grid.t_breaks, x_breaks=grid.x_breaks, chi_class=grid.chi_class,
                n_rechecked=n_rechecked)


def plan_centre(grid, W0, bs, mv, zs=()):

    fam_W = plan_families(grid, [W0], "RL", mv)
    fam_b = plan_families(grid, bs, "v", False)
    if not fam_W["slot_deg"] and not fam_b["slot_deg"]:
        return None
    key = ("centre", tuple(sorted(fam_W["slot_deg"])), tuple(sorted(fam_b["slot_deg"])))

    if key not in PROGRAMS:
        x, q, r = shaped_symbol("x"), shaped_symbol("q"), shaped_symbol("r")

        def V(*n):
            return shaped_symbol(("V",) + n, (3, 5))

        def W_slot(i):
            return BoxPolynomial({e: V(0, i, e) for (j, e) in fam_W["slot_deg"] if j == i})

        F = []
        for i, term in enumerate(nonlinear_terms(W_slot, x, q, r.inv(), True)):
            b_i = V(2, i, ()) if (i, ()) in fam_b["slot_deg"] else ZERO
            F.append(BoxPolynomial.of(term) + b_i)
        e_slots = [i for i in range(3) if () in F[i].terms]

        squares = {e: weighted_square([y.terms.get(e, ZERO) for y in F], q)
                   for e in sorted({e for y in F for e in y.terms})}
        PROGRAMS[key] = dict(
            e_rows=[F[i].terms[()] for i in e_slots],
            e_slots=e_slots,
            integrands=squares,
            kernels={e: FusedKernel([Ball("real", (F[i].terms[()],), False, (3, 5)) for i in e_slots] if e == () else [],
                                    [s * shaped_symbol("wt")])
                     for (e, s) in squares.items()},
            degree_cache={})

    centre_expressions = PROGRAMS[key]
    key_deg = tuple(tuple(sorted(f["slot_deg"].items())) for f in (fam_W, fam_b))
    if key_deg not in centre_expressions["degree_cache"]:
        D = {(n,) + y: d for (n, f) in ((0, fam_W), (2, fam_b)) for (y, d) in f["slot_deg"].items()}
        known_degrees = {}
        centre_expressions["degree_cache"][key_deg] = (
            {e: count_degree(s, leaf_degree(D), known_degrees) for (e, s) in centre_expressions["integrands"].items()},
            functools.reduce(join_degrees, [count_degree(s, leaf_degree(D), known_degrees) for s in centre_expressions["e_rows"]], None))

    deg, row_deg = centre_expressions["degree_cache"][key_deg]
    deg = dict(deg)

    jmax = np.max([2 * fam_W["vel_jmax"], fam_W["all_jmax"], fam_b["all_jmax"]], 0)
    torus_n = tuple(int(2 * v + 1) for v in jmax)
    fam_z = plan_families(grid, zs, "v", False) if zs and grid.chi_class[grid.i] == 0 else None
    if fam_z and fam_z["slot_deg"] and row_deg:
        deg["z"] = tested_degree(row_deg, fam_z)
        torus_n = widen_torus(torus_n, jmax, fam_z["all_jmax"])

    N = nodes_for(grid, deg)
    return dict(base=fam_W, forcing=fam_b, tests=fam_z, prog=centre_expressions, int_deg=deg, nodes=N, torus=torus_n,
                cost=N[0] * N[1] * (torus_n[0] * torus_n[1] * (1 + len(zs) / 3) + 40 * len(fam_W["all_keys"])) + 3e6,
                row_bytes=bytes_per_node(fam_W) + bytes_per_node(fam_b) + bytes_per_node(fam_z))


def cell_centre(grid, cplan, bs, lam, bits, mem, rows, zs=(), pairings=None):

    centre_expressions = cplan["prog"]
    deg = cplan["int_deg"]
    rule = {d: grid.weights(d)[0] for (k, d) in deg.items() if k != "z"}
    wz, z_error = grid.weights(deg["z"], 1) if "z" in deg else (None, 0.)
    residues = moduli_plan(2 * bits, 0)
    values_W = slot_values(grid, cplan["base"])
    values_b = slot_values(grid, cplan["forcing"])
    if grid.dry:
        return "z" in deg and slot_values(grid, cplan["tests"])

    n_nodes = grid.nt * grid.N[1]
    torus_n = cplan["torus"]
    n_samp = torus_n[0] * torus_n[1]
    at_nodes = node_symbols(grid)
    terms = []
    names = [(0,) + y for y in values_W]
    groups = (([t for t in names if t[1] < 12], cplan["base"]["vel_keys"]),
              ([t for t in names if t[1] >= 12], cplan["base"]["all_keys"]))
    samplers = [torus_samples(grid, sel, select_field(values_W, sel), keys, torus_n, bits, residues)
                for (sel, keys) in groups if sel]
    n_fields = len(values_W) + len(values_b)
    del values_W

    if values_b:

        mixed = {(2,) + y: [(c0, forcing_mix(lam, x, len(bs), (n_nodes, -1))) for (c0, x) in chunk]
                 for (y, chunk) in values_b.items()}
        samplers.append(torus_samples(grid, list(mixed), mixed, cplan["forcing"]["vel_keys"], torus_n, bits,
                                      residues))
        del mixed, values_b

    tests = test_field_analysis(grid, cplan["tests"], wz, at_nodes, torus_n) if "z" in deg else None
    row_op = row_operator(rows, torus_n, bits, residues) if rows is not None else None
    sub = max(128, int(mem / (n_fields * (n_samp * 48 + len(cplan["base"]["all_keys"]) * 120)
                              + 3 * n_samp * (60 + residues.n_chan))) // 128 * 128)

    for a in range(0, n_nodes, sub):
        e = min(n_nodes, a + sub)
        binds = {k: v[a:e] for k, v in at_nodes.items()}
        for sample in samplers:
            binds.update({("V",) + y: v for y, v in sample(a, e).items()})
        EH, e2 = pairing_buffers(1, e - a, tests) if tests else (0, 0)
        for power, kernel in centre_expressions["kernels"].items():
            w = rule[deg[power]][a:e]
            binds[("wt",)] = w
            rows_F, total = kernel.run((e - a, n_samp), {y: binds[y] for y in kernel.symbols})
            terms.append((("sq", power), total[0], n_samp))
            if tests and power == ():
                for i, y in zip(centre_expressions["e_slots"], rows_F):
                    analyse_samples(tests, y, EH[0, i], e2[0, i])
            if row_op and power == ():
                for i, y in zip(centre_expressions["e_slots"], rows_F):
                    amp = ball_product(IntegerOperand(Ball.leaf(*y), bits, residues), row_op[0]).evaluate()
                    bind = {("a",): amp, ("w",): (w * binds[("q",)]).evaluate() if i else w, ("c",): row_op[1]}
                    terms.append((("sq_rows", ()), small_program(1).run(amp.shape, bind)[1][0], 1))
        if tests:
            pair_with_tests(pairings, "centre_tests", slice(None), 1, EH, e2, tests, a, e, z_error)
    return terms


def parseval_sums(grid, slot_vals, nf, w, weight_q, slot_ok=lambda i: True):

    mu = on_card(2. - (grid.keys[slot_vals["__keys__"]] == 0).all(1))[None]
    out = []
    for (i, _), chunk in slot_vals["values"].items():
        if not slot_ok(i):
            continue
        for c0, x in chunk:
            mu_c = mu[:, c0:c0 + x[0].shape[2]]
            for n in range(nf):
                bind = {("a",): Ball.leaf(*[u[:, n] for u in x]),
                        ("c",): Ball.leaf(mu_c, 0 * mu_c, 0 * mu_c),
                        ("w",): weight_q(i)}
                out.append((("sq", (n,)), parseval_program(0).run(x[0][:, n].shape, bind)[1][0], 1))
    return out


def _parseval_plan(grid, fam, d):
    return dict(fam=fam, deg=d, nodes=rounded_rule(grid, grid.weight_rule(d)[2]), torus=(1, 1),
                cost=len(fam["vel_keys"]) * fam["n_fields"] * 1e5 + 3e7, row_bytes=bytes_per_node(fam))


def plan_norms(grid, A):

    fam = plan_families(grid, A, "v", False)
    if not fam["slot_deg"]:
        return None
    squares = [square_degree(d, LEAF_DEGREE["q"] if i else (0,) * 7) for ((i, _), d) in fam["slot_deg"].items()]
    return _parseval_plan(grid, fam, functools.reduce(join_degrees, squares))


def cell_norms(grid, cplan):
    w = grid.weights(cplan["deg"])[0]
    values = slot_values(grid, cplan["fam"])
    if grid.dry:
        return None
    q = node_symbols(grid)[("q",)]
    return parseval_sums(grid, dict(values=values, __keys__=cplan["fam"]["vel_keys"]), cplan["fam"]["n_fields"], w,
                         lambda i: (w * q).evaluate() if i else w)


def plan_curl(grid, A):


    fam = plan_families(grid, A, "R", False)
    if not fam["slot_deg"] or grid.chi_class[grid.i] or grid.at_ends[1]:
        return None
    squares = [square_degree(d, LEAF_DEGREE["q"] if i > 3 else (0,) * 7, LEAF_DEGREE["r"])
               for ((i, _), d) in fam["slot_deg"].items() if i >= 3]
    return _parseval_plan(grid, fam, functools.reduce(join_degrees, squares))


def cell_curl(grid, cplan, pairings):
    w, E = grid.weights(cplan["deg"], 1)
    values = slot_values(grid, cplan["fam"])
    if grid.dry:
        return None
    at_nodes = node_symbols(grid)
    r_inv = at_nodes[("r",)].inv()

    w = (w * (r_inv * r_inv)).evaluate()
    pairings["weight_error"] = max(pairings.get("weight_error", 0.), E)
    return parseval_sums(grid, dict(values=values, __keys__=cplan["fam"]["vel_keys"]), cplan["fam"]["n_fields"], w,
                         lambda i: (w * at_nodes[("q",)]).evaluate() if i > 3 else w, slot_ok=lambda i: i >= 3)


def join_parts(parts):

    first = parts[0]
    cells = [c for p in parts for c in p["cells"]]
    n_t = len(first["t_breaks"]) - 1
    n_x = len(first["x_breaks"]) - 1
    require(len(cells) == len(set(cells)) == first["n_cells"]
            and (first["n_cells"] != n_t * n_x or set(cells) == {(i, j) for i in range(n_t) for j in range(n_x)})
            and all(np.array_equal(p["t_breaks"], first["t_breaks"]) and np.array_equal(p["x_breaks"], first["x_breaks"])
                    and np.array_equal(p["chi_class"], first["chi_class"]) and p["n_cells"] == first["n_cells"]
                    for p in parts),
            "cells missing or twice")

    totals, quad, pairs, sup = {}, {}, {}, {}
    for p in parts:
        for k, v in p.get("suprema", {}).items():
            require(np.isfinite(v).all() and (v >= 0).all(), "suprema and L^p sums finite and >= 0")

            sup[k] = sup.get(k, 0) + v
        for k, v in p["sums"].items():
            old = totals.get(k, [Fraction(0)] * 2)
            totals[k] = [old[0] + v[0], old[1] + v[1]]
        for i, v in p["quadratic_bound"].items():
            quad[i] = quad.get(i, 0) + v
        for k, (mid, rad) in p.get("pairings", {}).items():
            acc = pairs.setdefault(k, [[[Fraction(0), Fraction(0)] for _ in row] for row in mid])
            for i in range(len(mid)):
                for j in range(len(mid[i])):
                    entry = acc[i][j]
                    entry[0:2] = [entry[0] + Fraction(mid[i][j]), entry[1] + Fraction(rad[i][j])]

    require(all(np.isfinite(v).all() and (v >= 0).all() for v in quad.values()),
            "bounds of the quadratic term finite and >= 0")
    return dict(sums=totals, quadratic_bound=quad, pairings=pairs, suprema=sup,
                weight_error=max(p.get("weight_error", 0.) for p in parts), t_breaks=first["t_breaks"],
                chi_class=first["chi_class"], n_rechecked=sum(p.get("n_rechecked", 0) for p in parts))


def export_pairings(summary, pairings):
    raise_if_fault()
    summary["weight_error"] = pairings.pop("weight_error", 0.)
    require(all(bool(torch.isfinite(u).all()) for bufs in pairings.values() for u in bufs), "pairings finite")
    summary["pairings"] = {k: [u.cpu().tolist() for u in bufs] for (k, bufs) in pairings.items()}
    return summary


def zone_norm(J, c, be, zone):


    if "by_ring" not in J:
        J["by_ring"] = {}
        for k, v in J["sums"].items():
            J["by_ring"].setdefault(k[:2], {})[k[2]] = v[0] + v[1]
    require((c, be) in J["by_ring"], "a sum of the order %s in the pass" % (be,))
    chosen = [v for (i, v) in J["by_ring"].get((c, be), {}).items() if zone(i)]
    return norm_from_square(sum(chosen, Fraction(0)))

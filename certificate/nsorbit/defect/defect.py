













import math
import os
from fractions import Fraction

import numpy as np
from flint import arb

from nsorbit.arith import balls, build
from nsorbit.arith.checks import require
from nsorbit.arith.precision import working_precision
from nsorbit.orbit import box, suprema
from nsorbit.orbit.defect_program import cell_batches
from nsorbit.orbit.families import field_on_card
from nsorbit.orbit.tables import PRECISION, exact_arb
from nsorbit.orbit.torus import norm_from_square

PASSES = ("C", "D", "H", "S", "F", "T", "Q", "L", "N")
PARTS = 8

GRID_RATIO = 1.5
SUPREMUM_GRID_RATIO = 1.2
SUPREMUM_PASSES = ("S", "F")
FAR_KEYS = ((False, (), 0), (False, (), 1), (True, (), 0), (True, (), 1), (False, (-1,), 0), (False, (-1,), 1),
            (True, (-1,), 0), (True, (-1,), 1), (True, (-1, -1), 0), (True, (-1, -1), 1))
NODES_PER_DIRECTION = 8
FINE_NODES_PER_DIRECTION = 16
FINE_PASSES = ("L", "N")
EXTRA_NODES = 0
DEGREE_TEST_PERIOD = 97
DEGREE_TESTED_PASSES = ("C", "D", "T", "Q", "L", "N")
OVERSAMPLING = 5.0
BATCH = {"C": 64, "T": 48, "Q": 40, "H": 40, "L": 64}
LARGE_PASSES = ("T", "Q")
CHUNK_BYTES, LARGE_CHUNK_BYTES = 4e9, 8e9
SLAB_BYTES, LARGE_SLAB_BYTES = 1e10, 2.2e10


def _upper(a):

    return arb(a.upper())


def upper_decimal(a):

    require(a.is_finite() and not a < 0, "a bound of a norm is finite and not negative")
    if a == 0:
        return "0"
    return "%.17e" % (float(a.upper()) * (1 + 1e-14) + 1e-300)


def midpoint_and_radius(value, extra):

    midpoint = value.mid().str(30, radius=False)
    return [midpoint, upper_decimal(extra + abs(value - arb(midpoint)))]


def _root_sum_of_squares(values, zero):

    total = sum((_upper(v) ** 2 for v in values), zero)
    return arb(total.upper()).sqrt()


def _zones(first):

    classes = first["chi_class"]
    inner = [i for i, c in enumerate(classes) if c == 0]
    far = [i for i, c in enumerate(classes) if c != 0]
    every = list(range(len(classes)))
    inside_pi = [i for i, inside in enumerate(first["inside_pi"]) if inside]
    return inner, far, every, inside_pi


def _norm_on(J, name, exponent, zone):

    members = set(zone)
    return box.zone_norm(J[name], "sq", exponent, members.__contains__)


def _quadratic_factory(J, k, four_pi):

    matrices = {}

    def quadratic(i, l, zone):
        key = tuple(zone)
        if key not in matrices:
            by_ring = J["Q"]["quadratic_bound"]
            require(all(n in by_ring for n in zone), "a bound of the quadratic term on every ring")
            total = np.zeros((k, k))
            for n in zone:
                if n in by_ring:
                    total = total + by_ring[n]
            matrices[key] = total * (1 + 1e-8) + 1e-280
        P = matrices[key]
        return (four_pi * arb(P[i, l])).sqrt() + ((four_pi * arb(P[l, i])).sqrt() if i < l else 0)

    return quadratic


def defect_bounds(J, first, radius, d_beta, kappa_run):

    with working_precision(PRECISION):
        k = len(radius)
        K_exact = sum((abs(v) * radius[i] for i, v in d_beta.items()), Fraction(0))
        require(K_exact <= kappa_run, "sum_i |dbeta_i| r_i <= the bound of |kappa| used by the passes")
        require(all(J[name]["n_rechecked"] > 0 for name in DEGREE_TESTED_PASSES if name in J),
                "cells recomputed in every pass with the degree test")
        K_b = exact_arb(K_exact)
        r = [exact_arb(v) for v in radius]
        zero = arb(0)
        four_pi = 4 * arb.pi()
        inner, far, every, inside_pi = _zones(first)

        def orders(name):
            if name not in J:
                return []
            return sorted({key[1] for key in J[name]["sums"] if key[0] == "sq"})

        kappa_orders = orders("C")
        tangent_orders = orders("T")
        require(set(d_beta) <= set(range(k)), "d beta indexed by the tangents")
        require(all(b == (-1,) * len(b) for b in kappa_orders), "centre: powers of kappa only")
        require(all(b and all(v == -1 for v in b[:-1]) and 0 <= b[-1] < k for b in tangent_orders),
                "tangents: powers of kappa times one q_i")
        quadratic = _quadratic_factory(J, k, four_pi)

        def linear(zone):

            by_tangents = sum((r[i] * _norm_on(J, "T", (i,), zone) for i in range(k)), zero)
            tangent_pairings = J["T"]["pairings"]
            gram = [tangent_pairings["gram", n] for n in zone if ("gram", n) in tangent_pairings] if k else []
            require(k == 0 or all(("gram", n) in tangent_pairings for n in zone
                                  if ("sq", (0,), n) in J["T"]["sums"]),
                    "a Gram matrix of the F_(e_i) on every radial cell")
            square = sum((radius[i] * radius[l] * (abs(sum(G[i][l][0] for G in gram)) + sum(G[i][l][1] for G in gram))
                          for i in range(k) for l in range(k)), Fraction(0))
            return _upper(by_tangents).min(_upper(norm_from_square(square)))

        def terms(zone):

            higher = sum((K_b ** len(b) * _norm_on(J, "C", b, zone) for b in kappa_orders if len(b) > 1), zero) + \
                sum((r[b[-1]] * K_b ** (len(b) - 1) * _norm_on(J, "T", b, zone) for b in tangent_orders if len(b) > 1),
                    zero)
            quadratic_term = sum((r[i] * r[l] * quadratic(i, l, zone) for l in range(k) for i in range(l + 1)), zero)
            return [_norm_on(J, "C", (), zone), linear(zone), higher, quadratic_term]

        ring_terms = [terms([i]) for i in every]
        ring = [sum(t, zero) for t in ring_terms]
        without_F0 = [sum(t[1:], zero) for t in ring_terms]
        return dict(
            x_star=upper_decimal(_root_sum_of_squares(ring, zero)),
            x_centre=upper_decimal(_norm_on(J, "C", (), every)),
            x_inner=upper_decimal(_root_sum_of_squares([ring[i] for i in inner], zero)),
            x_far=upper_decimal(_root_sum_of_squares([ring[i] for i in far], zero)),
            x_star_pi=upper_decimal(_root_sum_of_squares([ring[i] for i in inside_pi], zero)),
            x_star_box=upper_decimal(_root_sum_of_squares([without_F0[i] for i in inner], zero)),
            x_star_box_pi=upper_decimal(_root_sum_of_squares([without_F0[i] for i in inside_pi], zero)),
            terms_all=[upper_decimal(v) for v in terms(every)],
            terms_pi=[upper_decimal(v) for v in terms(inside_pi)],
            kappa_bound=upper_decimal(K_b),
            F_tangent=[upper_decimal(_norm_on(J, "T", (i,), every)) for i in range(k)],
        )


def norms_bounds(J, first, radius, d_beta, kappa, n_forces, n_adjoints, adjoint_rows, x_far):

    with working_precision(PRECISION):
        k = len(radius)
        r = [exact_arb(v) for v in radius]
        zero = arb(0)
        four_pi = 4 * arb.pi()
        inner, far, every, _ = _zones(first)
        quadratic = _quadratic_factory(J, k, four_pi)


        E = arb(J["D"]["weight_error"])
        require(E < 0.5, "relative error of the weights of pass D below 1/2")

        def curl_square(n, sign):
            return sum((v[0] + sign * v[1] for key, v in J["D"]["sums"].items() if key[1] == (n,)), Fraction(0))

        require(all(("sq", (n,), ring) in J["D"]["sums"] for n in range(k + 1) for ring in inner),
                "pass D: a sum of every curl on every inner ring")
        lower = norm_from_square(curl_square(0, -1)) / (1 + E).sqrt() - \
            sum((r[i] * norm_from_square(curl_square(i + 1, 1)) / (1 - E).sqrt() for i in range(k)), zero)
        gradW_lower = "%.17e" % (float(lower.lower()) * (1 - 1e-14))


        far_suprema = J["F"]["suprema"] if "F" in J else {}
        require(all(key in far_suprema for key in FAR_KEYS), "pass F: the ten suprema beyond R_m")
        far_cells = np.asarray(J["F"]["chi_class"]) != 0
        require(all(np.shape(far_suprema[key])[:1] == far_cells.shape
                    and bool((np.asarray(far_suprema[key])[far_cells] > 0).all()) for key in FAR_KEYS),
                "pass F: the suprema of every cell beyond R_m")

        def far_max(key):
            return arb(float(np.max(far_suprema[key]))) if key in far_suprema else zero

        t_m = exact_arb(first["t_breaks"][min(far)]) if far else exact_arb(Fraction(1, 2))
        R_m = exact_arb(first["par"]["L0"]) * t_m / (1 - t_m)

        def kappa_series(gradient):
            return sum((kappa ** a * far_max((gradient, (-1,) * a, 0)) for a in (1, 2, 3)), zero)

        require("F" not in J or all(len(key[1]) < 4 for key in far_suprema), "powers of kappa below 4 beyond R_m")
        U_sup = [upper_decimal(arb(float(v))) for v in np.max(J["S"]["suprema"][(False, (), 0)], axis=(0, 1))]
        gradU_L3 = [upper_decimal((four_pi * arb(float(v) * (1 + 1e-8))).root(3))
                    for v in np.sum(J["H"]["suprema"]["L3"], axis=(0, 1))]
        far_sup = upper_decimal((kappa * far_max((False, (), 1)) / arb.const_e() + kappa_series(False)) / R_m)
        far_gradL3 = upper_decimal(four_pi.root(3) / R_m * (kappa * far_max((True, (), 1)) * (arb(6) / 81).root(3)
                                                            + kappa_series(True) * (arb(1) / 3).root(3)))


        zeta_norms = [_norm_on(J, "N", (n_forces + j,), inner) for j in range(n_adjoints)]

        def pairing(name, table, i, j, norm_of_factor):
            v = J[name]["pairings"][table][i][j]
            return (four_pi * exact_arb(v[0]),
                    four_pi * exact_arb(v[1]) + arb(J[name]["weight_error"]) * norm_of_factor * zeta_norms[j])

        def kappa_gradient(i, j):
            if d_beta:
                return pairing("L", "kappa_tests", i, j, _norm_on(J, "T", (-1, i), inner))
            return (zero, zero)

        def d_beta_ball(i):
            return exact_arb(d_beta.get(i, 0))

        def second_order(j, i, l):

            if j in adjoint_rows:
                column = adjoint_rows.index(j)
                entries = J["Q"]["pairings"]["second_order_tests"]
                both = [entries[i][l * len(adjoint_rows) + column]]
                if i < l:
                    both.append(entries[l][i * len(adjoint_rows) + column])
                a = (four_pi * exact_arb(sum(e[0] for e in both)),
                     four_pi * exact_arb(sum(e[1] for e in both))
                     + arb(J["Q"]["weight_error"]) * quadratic(i, l, inner) * zeta_norms[j])
            else:
                a = (zero, quadratic(i, l, inner) * zeta_norms[j])
            linear_terms = [(d_beta_ball(i), kappa_gradient(l, j))]
            if i < l:
                linear_terms.append((d_beta_ball(l), kappa_gradient(i, j)))
            return midpoint_and_radius(-a[0] - sum(c * g[0] for c, g in linear_terms),
                                       a[1] + sum(abs(c) * g[1] for c, g in linear_terms))

        adjoints = range(n_adjoints)
        return dict(
            gradW_lower=gradW_lower,
            U_sup=U_sup,
            gradU_L3=gradU_L3,
            far_sup=far_sup,
            far_gradL3=far_gradL3,
            pair_F0=[midpoint_and_radius(*pairing("C", "centre_tests", 0, j, _norm_on(J, "C", (), inner)))
                     for j in adjoints],
            pair_Fe=[[midpoint_and_radius(*pairing("T", "tangent_tests", i, j, _norm_on(J, "T", (i,), inner)))
                      for i in range(k)] for j in adjoints],
            pair_b=[[midpoint_and_radius(*pairing("L", "linear_tests", k + l, j, _norm_on(J, "N", (l,), every)))
                     for l in range(n_forces)] for j in adjoints],
            m2=[[[i, l, second_order(j, i, l)] for l in range(k) for i in range(l + 1)] for j in adjoints],
            res=[upper_decimal(arb(x_far) * _norm_on(J, "N", (n_forces + j,), far)) for j in adjoints],
        )


def _encode(value, arrays):

    if isinstance(value, np.ndarray):
        name = "a%d" % len(arrays)
        arrays[name] = value
        return {"array": name}
    if isinstance(value, np.generic):
        return _encode(value.item(), arrays)
    if isinstance(value, Fraction):
        return {"q": "%d/%d" % (value.numerator, value.denominator)}
    if value is None or isinstance(value, (bool, int, str)):
        return value
    if isinstance(value, float):
        return {"d": value.hex()}
    if isinstance(value, tuple):
        return {"tuple": [_encode(v, arrays) for v in value]}
    if isinstance(value, list):
        return [_encode(v, arrays) for v in value]
    if isinstance(value, dict):
        return {"map": [[_encode(key, arrays), _encode(v, arrays)] for key, v in value.items()]}
    require(False, "a part holds numbers, arrays, lists, tuples and dicts")


def _decode(value, arrays):

    if isinstance(value, list):
        return [_decode(v, arrays) for v in value]
    if isinstance(value, dict):
        if "array" in value:
            return arrays[value["array"]]
        if "q" in value:
            return Fraction(value["q"])
        if "d" in value:
            return float.fromhex(value["d"])
        if "tuple" in value:
            return tuple(_decode(v, arrays) for v in value["tuple"])
        if "map" in value:
            return {_decode(key, arrays): _decode(v, arrays) for key, v in value["map"]}
    return value


def _read_part(ctx, unit):

    arrays, stored = ctx.store.get("defect", unit, "part")
    return _decode(stored["part"], arrays or {})


class _MeshFamily:

    keys = []

    def __init__(self, t_breaks, x_breaks):
        self.sig = (0, (0, tuple(t_breaks)), (0, tuple(x_breaks)))


def _cutoff(chi):

    if chi is None:
        return None
    return (tuple(float(v) for v in chi["KT"]), int(chi["d"]), tuple(float(v) for v in np.ravel(chi["C"])))


def _fields_of_pass(ctx, name, k):


    def read(field, decay):
        half = ctx.data.half_domain(field, decay)
        require(decay == 0 or not any(family["f"] == "pressure" for family in half["families"]),
                "the forces and the adjoints carry no pressure")
        return field_on_card(half)

    W0 = read("state", 0)
    tangents = [read("tangent_%02d" % (i + 1), 0) for i in range(k)] if name in ("T", "Q", "L", "D", "H", "S") else []
    forces = [read("force_%02d" % (i + 1), 1) for i in range(k)] if name in ("C", "T", "L", "N") else []
    adjoints = [read("adjoint_%02d" % (i + 1), 2) for i in range(k)] if name in ("C", "T", "Q", "L", "N") else []
    require(all(F["par"] == W0["par"] for F in tangents + forces + adjoints),
            "one set of constants m, L0, r_c, beta_c for all fields")
    require(all(_cutoff(F["chi"]) == _cutoff(W0["chi"]) for F in tangents),
            "one cut-off chi_m for the centre and the tangents")
    return W0, tangents, forces, adjoints


def _ball_matrix(rows):

    parts = np.array([[balls.rational_to_ball(v) for v in row] for row in rows])
    return balls.Ball.from_data(*parts.transpose(2, 0, 1))


def _covered(name):

    def test(grid, planned):
        n_t, n_x = len(grid.t_cells), len(grid.x_cells)
        far = [bool(grid.chi_class[i]) for i in range(n_t)]
        if name == "D":
            rings = [i for i in range(n_t - 1) if not far[i]]
        elif name in ("N", "L"):
            rings = [i for i in range(n_t) if not far[i]]
        elif name == "F":
            rings = [i for i in range(n_t) if far[i]]
        else:
            rings = list(range(n_t))
        expected = {(i, j) for i in rings for j in range(n_x)}
        require(expected <= planned and (name != "D" or planned == expected),
                "pass %s: a plan for every cell that the pass covers" % name)

    return test


def _sweep_part(ctx, name, index):
    import torch

    part = (index, PARTS)
    P = ctx.params
    k = P["k"]
    W0, tangents, forces, adjoints = _fields_of_pass(ctx, name, k)
    par, chi = W0["par"], W0["chi"]

    d_beta = {i: 2 * par["m"] * Fraction(v) for i, v in enumerate(P["d_a"])}
    moving = bool(d_beta)
    require(not moving or chi, "a(q) moves: chi_m is needed")
    K_exact = Fraction(P["kappa_bound"]) if moving else 0
    K_double = float(K_exact)
    if Fraction(K_double) < K_exact:
        K_double = math.nextafter(K_double, math.inf)

    require(not P["exact_pairs"], "no exactly paired rows")
    second_order_rows = list(P["m2_rows"])
    lambda_0 = [Fraction(v) for v in P["lambda_bar_0"]]
    lambda_rows = [[Fraction(v) for v in row] for row in P["lambda_bar"]]

    families = [f for F in [W0] + tangents + forces + adjoints for f in F["families"].values()]
    t_breaks = sorted(set().union(*[f.sig[1][1] for f in families]))
    x_breaks = sorted(set().union(*[f.sig[2][1] for f in families]))
    require(set(t_breaks) <= set(P["breaks_t"]) and set(x_breaks) <= set(P["breaks_x"]),
            "the breaks of the parameters contain those of every field (one grid for all passes)")
    mesh = dict(families={0: _MeshFamily(P["breaks_t"], P["breaks_x"])})

    R_Pi = Fraction(P["R_Pi"])
    large = name in LARGE_PASSES
    memory = LARGE_CHUNK_BYTES if large else CHUNK_BYTES
    pairings = {}
    accumulated = {}

    def support(g):

        if g.chi_class[g.i] or g.at_ends[1]:
            require(not cell_batches(g, forces, "v"), "a forcing field beyond r <= R_m")
        return g

    kappa_kind = "ball" if moving else False
    if name == "C":
        lambda_0_balls = _ball_matrix([lambda_0])
        prepare = lambda g: box.plan_centre(support(g), W0, forces if any(lambda_0) else [], moving, adjoints)
        compute = lambda g, p: box.cell_centre(g, p, forces, lambda_0_balls, BATCH["C"], memory, None, adjoints,
                                               pairings)
    elif name == "T":
        lambda_balls = _ball_matrix(lambda_rows)
        prepare = lambda g: box.plan_tangent(support(g), W0, tangents, forces, moving, adjoints)
        compute = lambda g, p: box.cell_tangent(g, p, W0, tangents, forces, lambda_balls, d_beta, moving, BATCH["T"],
                                                memory, None, adjoints, pairings, True)
    elif name == "Q":
        prepare = lambda g: box.plan_quadratic(g, tangents, moving, adjoints if second_order_rows else (),
                                               [adjoints[j] for j in second_order_rows])
        compute = lambda g, p: box.cell_quadratic(g, p, tangents, [], BATCH["Q"], memory, adjoints, pairings)
    elif name == "L":
        prepare = lambda g: box.plan_linear(g, tangents + forces, adjoints)
        compute = lambda g, p: box.cell_linear(g, p, k + len(forces), k, BATCH["L"], pairings)
    elif name == "N":
        prepare = lambda g: box.plan_norms(g, forces + adjoints)
        compute = box.cell_norms
    elif name == "D":
        prepare = lambda g: box.plan_curl(g, [W0] + tangents)
        compute = lambda g, p: box.cell_curl(g, p, pairings)
    elif name == "H":
        prepare = lambda g: suprema.plan_lp(g, tangents, kappa_kind)
        compute = lambda g, p: suprema.cell_lp(g, p, accumulated, BATCH["H"], memory)
    elif name == "S":
        prepare = lambda g: suprema.plan_suprema(g, tangents, "v", kappa_kind, 0, OVERSAMPLING)
        compute = lambda g, p: suprema.cell_suprema(g, p, accumulated, 0)
    elif name == "F":
        prepare = lambda g: suprema.plan_suprema(g, [W0], "vG", moving, 1, OVERSAMPLING) if g.chi_class[g.i] else None
        compute = lambda g, p: suprema.cell_suprema(g, p, accumulated, (0, 1))
    else:
        require(False, "the passes are C, D, H, S, F, T, Q, L, N")

    swept = box.sweep(par, [W0, mesh] + tangents + forces + adjoints, chi, prepare, compute, part,
                      lambda *_: None, kappa_bound=K_double,
                      ratio=SUPREMUM_GRID_RATIO if name in SUPREMUM_PASSES else GRID_RATIO,
                      nw=FINE_NODES_PER_DIRECTION if name in FINE_PASSES else NODES_PER_DIRECTION,
                      extra=EXTRA_NODES,
                      chk=DEGREE_TEST_PERIOD if name in DEGREE_TESTED_PASSES else 0,
                      pairings=pairings, slab_memory=LARGE_SLAB_BYTES if large else SLAB_BYTES,
                      covered=_covered(name))
    result = box.export_pairings(swept, pairings)

    if name == "H":
        accumulated = dict(zip(("L3", "L2"), suprema.l3_bounds(accumulated))) if accumulated else {}
    result["suprema"] = {key: v.cpu().numpy() if isinstance(v, torch.Tensor) else v
                         for key, v in accumulated.items()}
    result["par"] = par
    result["kappa_run"] = K_exact
    result["d_beta"] = d_beta

    result["inside_pi"] = [Fraction(par["L0"]) * Fraction(t) < R_Pi * (1 - Fraction(t))
                           for t in result["t_breaks"][:-1]]
    arrays = {}
    encoded = _encode(result, arrays)
    ctx.store.put("part", arrays=arrays, summary={"part": encoded})


def units(ctx):
    return ["%s.%d" % (name, i) for name in PASSES for i in range(PARTS)]


def run(ctx, unit):

    name, index = unit.split(".")
    build.set_build_dir(os.path.join(ctx.work, "build"))
    balls.configure(keep_low_parts=True)
    try:
        with working_precision(PRECISION):
            _sweep_part(ctx, name, int(index))
    finally:
        balls.configure(keep_low_parts=False)


def _same(a, b):
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        return np.array_equal(a, b)
    return a == b


def merge(ctx):

    P = ctx.params
    J = {}
    first = None
    for name in PASSES:
        parts = [_read_part(ctx, "%s.%d" % (name, i)) for i in range(PARTS)]
        if first is None:
            first = parts[0]
        opening = parts[0]
        require(opening["n_cells"] == (len(opening["t_breaks"]) - 1) * (len(opening["x_breaks"]) - 1),
                "every cell of the grid belongs to the pass")
        shared = ("x_breaks", "par", "kappa_run", "d_beta")
        if name not in SUPREMUM_PASSES:
            shared += ("t_breaks", "chi_class", "inside_pi")
        require(all(_same(p[key], first[key]) for p in parts for key in shared),
                "the parts of a pass share the grid and the constants")
        J[name] = box.join_parts(parts)

    radius = [Fraction(v) for v in P["radius"]]
    k = len(radius)
    require(len(P["c_pins"]) == k and len(P["lambda_bar"]) == k, "one adjoint and one force for every tangent")
    with working_precision(PRECISION):
        summary = defect_bounds(J, first, radius, first["d_beta"], first["kappa_run"])
        kappa = exact_arb(sum((abs(v) * radius[i] for i, v in first["d_beta"].items()), Fraction(0)))
        summary.update(norms_bounds(J, first, radius, first["d_beta"], kappa, k, k, list(P["m2_rows"]),
                                    summary["x_far"]))
    summary["rechecked_cells"] = {name: J[name]["n_rechecked"] for name in J}
    summary["float64_products"] = True
    summary["passed"] = True
    return summary

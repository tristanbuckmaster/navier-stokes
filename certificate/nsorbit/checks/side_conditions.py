


























































import math
import numbers
import os
import re
from ast import literal_eval
from collections import Counter
from fractions import Fraction

import numpy as np

from .. import final
from ..data import require
from . import clauses, data_conditions
from .clauses import at_most, outcome

PI_BELOW = Fraction(314159265358979, 10 ** 14)
NOT_FINITE_WORDS = re.compile(r"[+-]?(nan|inf|infinity)", re.IGNORECASE)
HEXADECIMAL = re.compile(r"[+-]?0[xX][0-9a-fA-F]*\.?[0-9a-fA-F]*p[+-]?\d+")


def not_finite(value, path=()):


    if isinstance(value, dict):
        return [p for key, item in value.items() for p in not_finite(item, path + (key,))]
    if isinstance(value, (list, tuple)):
        return [p for i, item in enumerate(value) for p in not_finite(item, path + (i,))]
    if isinstance(value, bool):
        return []
    if isinstance(value, float):
        return [] if math.isfinite(value) else [path]
    if isinstance(value, str):
        text = value.strip()
        if NOT_FINITE_WORDS.fullmatch(text):
            return [path]
        if HEXADECIMAL.fullmatch(text):
            return [] if math.isfinite(float.fromhex(text)) else [path]
    return []


def as_number(value):

    return final.exact(float.fromhex(value) if isinstance(value, str) and HEXADECIMAL.fullmatch(value.strip())
                       else value)




SIZE_BOUNDS = {"weight": 10 ** 60, "cell_nodes": 10 ** 4, "cells": 10 ** 5, "nodes": 10 ** 9, "table": 4 * 10 ** 19,
               "coefficient": 10 ** 4, "r_max": 10 ** 14, "r_inv": 10 ** 4, "inverse_q": 10 ** 8, "keys": 2 * 10 ** 3,
               "key_max": 100, "fields": 10 ** 3}


def ranges_clauses(summary):

    out = {}
    bad = not_finite(summary)
    out["rangesFinite"] = outcome(not bad, Fraction(len(bad)), Fraction(0))
    out["rangesFinite"]["faults"] = [list(map(str, p)) for p in bad[:5]]
    faults = []
    sizes = summary.get("adjoint_sizes", {})
    require(set(sizes) == {"adjoint", "norms"}, "the summary of ranges keeps the factor sizes of adjoint and norms")
    for lane, x in sorted(sizes.items()):
        require(set(SIZE_BOUNDS) | {"weight_min", "weight_min_radial", "weight_min_angular"} <= set(x),
                "the factor sizes of %s are all kept" % lane)
        if not_finite(x):
            faults.append([lane, "not finite"])
            continue
        if not as_number(x["weight_min"]) >= Fraction(1, 10 ** 30):
            faults.append([lane, "weight_min"])
        for key in ("weight_min_radial", "weight_min_angular"):
            if not as_number(x[key]) > 0:
                faults.append([lane, key])
        for key, bound in SIZE_BOUNDS.items():
            if not as_number(x[key]) <= bound:
                faults.append([lane, key])
    out["rangesSizes"] = outcome(not faults, Fraction(len(faults)), Fraction(0))
    out["rangesSizes"]["faults"] = faults[:5]
    return out




def disc_tables():

    from ..holds.covers import GRID_TABLE
    rows = []
    for kind, _, sizes in GRID_TABLE:
        if kind in ("boundary", "full"):
            n = int(sizes[0])
            half_step = PI_BELOW / (2 * n)
            rows.append((kind, n, half_step ** 3 / 25 > Fraction(3, 10 ** 13)))
    return rows




def cell_modes(ctx):


    from ..bounds import cell_polynomials
    stored, counted = 0, 0
    for first, end in cell_polynomials.row_ranges(ctx):
        unit = "rows-%d-%d" % (first, end)
        counted += int(ctx.store.get("bounds_second_model", unit, "cell_polynomials")[1]["stats"]["cell_modes"])
        for i in range(first, end):
            path = ctx.store.path("bounds_second_model", unit, "row_%d" % i) + ".npz"
            ctx.store.checked("bounds_second_model", unit, "row_%d.npz" % i)
            with np.load(path, allow_pickle=False) as archive:
                stored += sum(len(archive[name]) for name in archive.files if name.endswith(":mode"))
    return stored, counted


def weight_errors(ctx):

    from ..defect.defect import _read_part
    found = []
    for unit in ctx.store.plan("defect")["units"]:
        part = _read_part(ctx, unit)
        pairings = part.get("pairings") if isinstance(part, dict) else None
        if isinstance(pairings, dict) and "weight_error" in pairings:
            found.append((unit, pairings["weight_error"]))
        if isinstance(part, dict) and "weight_error" in part:
            found.append((unit, part["weight_error"]))
    return found


def hold_columns(data):

    faults, members = [], 0
    for cell in sorted(data.cells()["cells"]):
        hold = data.hold(cell)
        if hold is None:
            continue
        for kind, by_mode in hold.items():
            for mode, value in by_mode.items():
                members += 1
                if not bool(np.isfinite(value).all()):
                    faults.append([list(cell), kind, list(mode)])
    return faults, members


def hold_parts(ctx):

    from ..holds.stage import FAMILIES, PARTS
    faults = []
    for family in FAMILIES:
        for i in range(PARTS):
            arrays = ctx.store.get("holds", "%s_%d" % (family, i), "part")[0]
            if len(arrays["e2"]) != len(arrays["keys"]):
                faults.append(["%s_%d" % (family, i), len(arrays["e2"]), len(arrays["keys"])])
    return faults




COUNT_JSON = ("cells.json", "errors.json", "weights.json", "weights_low.json", "weight_functions.json",
              "booking_rectangles.json", "stage_parameters.json", "final_parameters.json", "block_options.json",
              "leaf_ranges.json", "hold_error_modes.json", "plane_credit_rows.json", "elimination_order.json")
COUNT_NPZ = ("weights.npz", "weights_low.npz", "plane_credit.npz", "hold_splines.npz", "errors_folded.npz")
COUNT_NPZ_FOLDERS = ("models",)


def data_finiteness(data):





    from ..data.read import COUNT, ORBIT, _json, decode
    faults, absent, leaves, arrays = [], [], 0, 0

    def walk(tag, value):
        nonlocal leaves
        leaves += 1
        faults.extend([tag] + list(map(str, p)) for p in not_finite(value)[:3])

    for name in COUNT_JSON:
        path = data._path(COUNT, name)
        if os.path.exists(path):
            walk(name, decode(_json(path, data.root)))
        elif name != "stage_parameters.json":
            absent.append(name)
    for name in ("parameters.json", "bubble_constants.json", "field_constants.json"):
        path = data._path(ORBIT, name)
        if os.path.exists(path):
            walk(name, _json(path, data.root))
        else:
            absent.append(name)
    fields = data._path(ORBIT, "fields")
    for field in sorted(os.listdir(fields)):
        path = os.path.join(fields, field, "index.json")
        if os.path.exists(path):
            walk(field + "/index.json", _json(path, data.root))
    files = [(name,) for name in COUNT_NPZ]
    for folder in COUNT_NPZ_FOLDERS:
        top = data._path(COUNT, folder)
        if not os.path.isdir(top):
            absent.append(folder)
            continue
        for root, _, names in os.walk(top):
            files += [(os.path.relpath(os.path.join(root, name), data._path(COUNT)),)
                      for name in sorted(names) if name.endswith(".npz")]
    for (name,) in files:
        path = data._path(COUNT, name)
        if not os.path.exists(path):
            absent.append(name)
            continue
        for member, value in data._count_npz(name).items():
            if np.issubdtype(value.dtype, np.inexact):
                arrays += 1
                if not bool(np.isfinite(value).all()):
                    faults.append([name, member])
    return faults, absent, leaves, arrays




def second_model_frame(ctx):


    state, surrogate = ctx.data.field_index("state"), ctx.data.field_index("surrogate")
    shared = all(state[key] == surrogate[key] for key in ("m", "beta_c", "L0", "rc"))
    scalars = ctx.store.summary("bounds_second_model")
    L0, r_c, a_frame = (float.fromhex(scalars[key]) for key in ("L0", "r_c", "a_frame"))
    m = int(scalars["m"])
    quotient = Fraction(state["beta_c"]) / (2 * state["m"])
    kept = (L0 == state["L0"] and r_c == state["rc"] and m == state["m"]
            and abs(Fraction(a_frame) - quotient) <= Fraction(math.ulp(a_frame)))
    result = outcome(shared and kept, Fraction(a_frame), quotient)
    result.update(shared=shared, kept=kept)
    return result





STATED_RADII = (
    "7.2e-4", "6.55e-4", "1.93e-4", "8.44e-5", "5.68e-5", "6.86e-5", "5.75e-5", "5.6e-5",
    "4.27e-5", "4.67e-5", "4.94e-5", "3.91e-5", "3.47e-5", "4.5e-5", "6.42e-5", "6.56e-5",
    "5.71e-5", "3.89e-5", "2.73e-5", "3.12e-5", "2.13e-5", "3.09e-5", "4.35e-5", "4.31e-5",
    "2.1e-5", "1.78e-5", "2.83e-5", "4.86e-5", "4.84e-5", "2.8e-5", "2.92e-5", "2.96e-5",
    "2.93e-5", "2.05e-5", "2.35e-5", "2.04e-5", "1.86e-5", "2.65e-5", "2.22e-5", "3.07e-5",
    "3.09e-5", "2.38e-5", "2.73e-5", "3.13e-5", "5.82e-5", "5.6e-5", "3.11e-5", "2.27e-5",
)



PAPER_SCALARS = {("n", "a"): "4.8649", ("p", "K_0_undivided"): "19.861", ("p", "K_pi_undivided"): "81.650",
                 ("n", "eps"): "1.257e-4", ("n", "eps_prime"): "7.071e-5", ("n", "eta"): "0.01276",
                 ("n", "K_0"): "20.118", ("n", "K_pi"): "82.706", ("n", "K_N"): "102.83", ("n", "K_2"): "130.78",
                 ("n", "L1_w"): "0.30018", ("n", "S_3"): "0.42727", ("n", "M_minus"): "635.4",
                 ("n", "P_half"): "0.180297", ("n", "m_bound"): "230.41", ("n", "beta"): "9.1774",
                 ("n", "N_prime"): "1.0227e-4", ("n", "rho_star"): "2.3208e-4"}


def paper_scalars(ctx):


    from ..driver.stages import BY_NAME
    read = [stage for stage, _ in final.SOURCES.values()] + final.CONSISTENCY_SUMMARIES + list(BY_NAME["final"].reads)
    summaries = {stage: ctx.store.summary(stage) for stage in dict.fromkeys(read)}
    q, p = final.gather(summaries), final.parameters(ctx.params)
    final.check_consistency(q, p)
    from ..arith.precision import working_precision
    with working_precision(final.PRECISION):
        numbers, _, _, parts = final.last_inequalities(q, p, details=True)
        out = {}
        for (where, name), stated in PAPER_SCALARS.items():
            value = (numbers if where == "n" else parts)[name]
            upper = clauses.up(value)
            out[name] = {"computed": clauses.double_above(upper), "stated": stated,
                         "within": bool(upper <= Fraction(stated))}
    return out




def eigenvalue_radial(j, box):

    r1, r2 = Fraction(box[0]), Fraction(box[1])
    return Fraction(4 * j * (j + 1 + int(r1 == 0))) / (r2 - r1) ** 2


def eigenvalue_vertical(j, box):

    return Fraction(4 * j * (j + 1)) / (Fraction(box[3]) - Fraction(box[2])) ** 2


def m2_exact(arguments, b):



    box, k, Q, e, e_omega = arguments[:5]
    shares, extra = arguments[10], arguments[11]
    x = {name: Fraction(float(value)) for name, value in b.items()}
    r1, r2 = Fraction(box[0]), Fraction(box[1])
    r_near = Fraction(1) if r1 == 0 else r1
    mu = r_near * min(eigenvalue_radial(Q + 1, box), eigenvalue_vertical(Q + 1, box))
    Lambda = mu + Fraction(max(abs(k) - 2, 0) ** 2) / r2
    Lambda_omega = mu + Fraction(max(abs(k) - 1, 0) ** 2) / r2
    Lambda_v = min(eigenvalue_radial(Q, box), eigenvalue_vertical(Q, box))
    e, e_omega = Fraction(float(e)), Fraction(float(e_omega))
    extra_s, extra_v = Fraction(float(extra[0])), Fraction(float(extra[1]))
    faults = []
    if extra_s != 0 or extra_v != 0 or x["gamma_v"] != 0:
        faults.append("extras or gamma_v not 0")
    if not (x["beta_s"] > 0 and x["beta_v"] > 0 and x["lambda_s"] > 0 and x["lambda_v"] > 0 and x["gamma_s"] >= 0):
        faults.append("a budget beta or lambda not positive, or gamma_s negative")
    right = (x["A_s"] + 2 * max(Fraction(0), x["A_omega"] - e_omega * Lambda_omega) + extra_s + x["beta_s"]
             + x["lambda_s"] + x["gamma_s"] + x["a_v_K"] / Lambda_v)
    if not e * Lambda >= right:
        faults.append("e Lambda < alpha^s + beta^s + lambda^s + gamma^s + a^v_K / Lambda^v")
    if not x["a_v_K"] >= max(Fraction(0), x["A_v"] + extra_v + x["beta_v"] + x["lambda_v"] + x["gamma_v"]):
        faults.append("a^v_K < (A^v + extra^v + beta^v + lambda^v + gamma^v)_+")
    return faults, (e * Lambda - right) / (e * Lambda) if e * Lambda > 0 else None


def condition_m2(ctx):





    from ..cells import budgets
    from ..cells.leaf_setup import binary32, leaf_setup_of, shade_down
    data = ctx.data
    runs = data.block_runs()
    setups = {}

    def setup_of(l):
        first = next(a for a, z in runs if a <= l <= z)
        if first not in setups:
            setups[first] = leaf_setup_of(ctx, first, with_columns=False)
        return setups[first], first

    calls = []
    original = budgets.tail_budgets

    def recorded(*arguments, **named):
        result = original(*arguments, **named)
        calls.append((arguments, named, result))
        return result

    faults, least, keys = [], None, 0
    budgets.tail_budgets = recorded
    try:
        cells = data.cells()["cells"]
        for c in sorted(cells):
            entry = cells[c]
            harmonics = data.model_harmonics(c)
            S0, _ = setup_of(0)
            seen = set()
            for l in range(S0.last_block(c) + 1):
                S, first = setup_of(l)
                opt, R = S.opt, S.eps
                C = R.field_constants(c, S.suprema[c][0], harmonics)
                ell = R.free_numbers(c).ell
                low = bool(opt.shares_low) and abs(l) <= opt.l_shares_low
                shares = opt.shares_low if low else opt.shares
                tau = binary32(S.row_weight_nominal(l) * entry["taufac"])
                for n in range(-entry["J"], entry["J"] + 1):
                    w = S.weights(c, n, l)
                    key = (n, tuple(map(float, w)), first, tuple(S.run_of(l)), S.row_weight_nominal(l), l <= R.l_b, low)
                    if key in seen:
                        continue
                    seen.add(key)
                    keys += 1
                    del calls[:]
                    b, _ = R.mode_charges(c, entry["box"], n, l, S.m, S.Q_of[c], w, shade_down, C, ell, shares, tau)
                    if b is None or len(calls) != 1 or calls[0][2] is None or calls[0][1]:
                        faults.append([list(c), n, l, "no budgets"])
                        continue
                    found, room = m2_exact(calls[0][0], calls[0][2])
                    faults += [[list(c), n, l, f] for f in found]
                    if room is not None and (least is None or room < least):
                        least = room
    finally:
        budgets.tail_budgets = original
    return keys, faults, least




def flip_knots(wf):

    pairs = [(family, a, b) for family in ("th", "vp") for (a, b) in sorted(wf[family]) if a != b]
    faults = [[family, a, b] for family, a, b in pairs
              if (b, a) not in wf[family]
              or not (wf[family][(a, b)]["d"] == wf[family][(b, a)]["d"]
                      and np.array_equal(wf[family][(a, b)]["KT"], wf[family][(b, a)]["KT"])
                      and np.array_equal(wf[family][(a, b)]["KX"], wf[family][(b, a)]["KX"]))]
    empty = [family for family in ("th", "vp") if not any(a != b for a, b in wf[family])]
    result = outcome(not empty and not faults, Fraction(len(faults) + len(empty)), Fraction(0))
    result.update(pairs=len(pairs), empty=empty, faults=faults[:5])
    return result


def skeleton_degree(cells):

    q = cells.get("q")
    exact = type(q) is int
    result = outcome(exact and 3 <= q <= 6, Fraction(q) if exact else None, Fraction(6))
    result["q"] = q if exact else repr(q)
    return result




def complex_front_le(orders, variables):

    result = at_most(Fraction(max(orders)), Fraction(152642))
    result.update(fronts=len(orders), variables=variables)
    return result


def complex_fronts(ctx):



    from ..assembly import final_system
    from ..assembly.final_map import PLANE
    with np.load(ctx.store.checked("assembly", "all", final_system.COMPLEMENT), allow_pickle=False) as z:
        passive = [literal_eval(str(key)) for key in z["passive_keys"]]
        rows = dict(literal_eval(str(row)) for row in z["complex_rows"])
    with np.load(ctx.store.checked("assembly", "all", final_system.TABLE), allow_pickle=False) as z:
        moments = np.asarray(z["pt"], dtype=np.int64).reshape(-1, 6)
    patches = sorted(set(moments[:, 0].tolist()))
    require(patches == list(range(len(patches))), "the credits of the table are numbered 0, 1, ...")
    credits = {}
    for u in patches:
        keys = [(PLANE,) + tuple(int(v) for v in row[1:]) for row in moments[moments[:, 0] == u]]
        require(len({key[2] for key in keys}) == 1, "the moments of a credit lie in one block")
        credits.setdefault(keys[0][2], []).append((keys,))
    return fronts_of(passive, rows, credits)


def fronts_of(passive, rows, credits):



    from ..elimination.symbolic import symbolic_fronts
    ix = {}

    def ids(keys):
        return np.array([ix.setdefault(key, len(ix)) for key in keys], dtype=np.int64)

    order = sorted((l for l in rows if rows[l]), reverse=True)
    require(len(order) > 0, "the complement of the assembly has rows C_l")
    leaves = [(l, "C", ids([key for key, _ in rows[l]])) for l in order]
    uses = np.bincount(np.concatenate([x[2] for x in leaves]), minlength=len(ix))
    patches = [(l, t) for l in sorted(credits) for t in range(len(credits[l]))]
    require(all(key in ix and uses[ix[key]] == 1 for l, t in patches for key in credits[l][t][0]),
            "a credited moment is a datum of one block only")
    leaves += [(("pt",) + x, "C", ids(credits[x[0]][x[1]][0])) for x in patches]
    sequence = []
    for l in order:
        sequence.append(l)
        sequence.extend(("pt",) + y for y in patches if y[0] == l)
    tree = order[0]
    for part in sequence[1:]:
        tree = [tree, part]
    fronts, _ = symbolic_fronts(leaves, tree, ids(passive), 1, 2.0)
    return [len(front[0]) for front in fronts], len(ix)




def force_format_faults(ctx):

    from ..data.format import field_names
    k = int(dict(ctx.params, **ctx.data.stage_parameters())["k"])
    names = [name for name, role in field_names(k) if role in ("force", "generator")]
    faults = clauses.field_format_faults(ctx.data.root, names)
    for name in names:
        faults += ["%s %s: %s kx1" % (name, sc["key"], sc["name"])
                   for sc in ctx.data.field_index(name)["scalars"] if sc["kx"] == 1]
    return faults, len(names)


def potentials_repeated(data):

    names = [name for name in data.field_names() if name.startswith("potentials_")]
    repeated = []
    for name in names:
        counts = Counter((sc["key"], sc["name"]) for sc in data.field_index(name)["scalars"])
        repeated += [[name, list(key), scalar] for (key, scalar), n in sorted(counts.items()) if n > 1]
    return repeated, len(names)


def grid_points(ctx):

    from ..weights.functions import spline_breaks
    with np.load(ctx.store.checked("bounds_second_model", "all", "potentials.npz"), allow_pickle=False) as z:
        t_grid, x_grid = set(z["t_grid"].tolist()), set(z["x_grid"].tolist())
    index = ctx.data.field_index("surrogate")
    spaces = index["spaces"]

    def breaks(role):
        used = sorted({sc[role] for sc in index["scalars"]})
        return {float(b) for s in used if spaces[s][0] == "hs" for b in spaces[s][1]}

    bt, bx = spline_breaks(ctx.data.weight_functions())
    points = {"surrogate_t": (breaks("t_space"), t_grid),
              "surrogate_x": ({x for x in breaks("x_space") if x >= 0}, x_grid),
              "weights_t": ({float(t) for t in bt}, t_grid),
              "weights_x": ({float(x) for x in bx if x >= 0}, x_grid)}
    missing = {name: sorted(p - grid) for name, (p, grid) in points.items()}
    return missing, {name: len(p) for name, (p, _) in points.items()}


def eb_faults(errors):

    entries = errors["cells"].values() if isinstance(errors["cells"], dict) else errors["cells"]
    without = [entry for entry in entries if as_number(entry.get("eX", 0)) == 0]
    return sum(as_number(entry.get("eb", 0)) != 0 for entry in without), len(without)




def side_conditions(ctx):

    summary = clauses.side_conditions(ctx)
    summary.pop("passed")
    new = ranges_clauses(ctx.store.summary("ranges"))

    tables = disc_tables()
    new["discTables"] = outcome(bool(tables) and all(ok for _, _, ok in tables),
                                Fraction(sum(not ok for _, _, ok in tables)), Fraction(0))
    new["discTables"]["tables"] = [[kind, n] for kind, n, _ in tables]

    stored, counted = cell_modes(ctx)
    new["cellModes"] = outcome(stored == counted, Fraction(stored), Fraction(counted))

    errors = weight_errors(ctx)
    bad = [unit for unit, value in errors if not_finite(value)]
    new["weightErrors"] = outcome(bool(errors) and not bad, Fraction(len(bad)), Fraction(0))
    new["weightErrors"].update(found=len(errors), faults=bad[:5])

    column_faults, members = hold_columns(ctx.data)
    new["holdColumns"] = outcome(not column_faults, Fraction(len(column_faults)), Fraction(0))
    new["holdColumns"].update(members=members, faults=column_faults[:5])
    part_faults = hold_parts(ctx)
    new["holdParts"] = outcome(not part_faults, Fraction(len(part_faults)), Fraction(0))
    new["holdParts"]["faults"] = part_faults[:5]

    params = ctx.params
    radius = [final.exact(r) for r in params["radius"]]
    new["radius_pos"] = outcome(bool(radius) and min(radius) > 0, Fraction(0), min(radius))

    R_Pi = final.exact(params["R_Pi"])
    rows = [final.exact(ctx.store.summary(stage)["R_rows"]) for stage in ("count", "defect_projected")]
    new["rowsRadius_le"] = at_most(max(rows), R_Pi)

    new["secondModelFrame"] = second_model_frame(ctx)

    options = ctx.store.summary("underflow")["options"]
    outside = [first for first, o in sorted(options.items())
               if not (Fraction(float.fromhex(o["smallest"])) >= Fraction(1, 10 ** 100)
                       and Fraction(float.fromhex(o["largest"])) <= 10 ** 100)]
    new["leafScalars_range"] = outcome(bool(options) and not outside,
                                       min(Fraction(float.fromhex(o["smallest"])) for o in options.values()),
                                       Fraction(1, 10 ** 100))
    new["leafScalars_range"].update(option_sets=len(options), outside=outside,
                                    largest=max(float.fromhex(o["largest"]) for o in options.values()))

    spelled = [str(r) for r in ctx.data.final_parameters()["radii"]]
    differing = [j for j, (r, t) in enumerate(zip(radius, STATED_RADII)) if r != Fraction(t)]
    new["radii_stated"] = outcome(len(radius) == len(STATED_RADII) and not differing, Fraction(len(differing)),
                                  Fraction(0))
    new["radii_stated"].update(differing=differing[:5], spelled=spelled)

    knots = ctx.data.field_index("state")["chi_m"]["knots"]
    inner = sorted({float(k) for k in knots if min(knots) < k < max(knots)})
    breaks_t = [float(b) for b in params["breaks_t"]]
    require(len(inner) > 0 and len(breaks_t) >= 2, "the cut-off has inner knots and breaks_t inner breaks")
    new["cutoffKnots"] = outcome(inner[0] in breaks_t and breaks_t[-2] >= inner[-1], Fraction(inner[-1]),
                                 Fraction(breaks_t[-2]))
    new["cutoffKnots"].update(first_inner=inner[0].hex(), last_inner=inner[-1].hex(), in_breaks=inner[0] in breaks_t)

    from ..holds.stage import FAMILIES, PARTS
    gram_parts = [ctx.store.get("holds", "X_%d" % i, "part")[0] for i in range(PARTS)]
    require("X" in FAMILIES, "the holds have the family X of the Gram matrix")
    n_1 = max(int(part["gram_length"]) for part in gram_parts)
    n_2 = sum(int(part["gram_additions"]) for part in gram_parts) + len(gram_parts)
    new["gramCounts_le"] = outcome(n_1 <= 432000 and n_2 <= 36041, Fraction(n_1), Fraction(432000))
    new["gramCounts_le"]["n_2"] = n_2

    keys, m2_faults, least = condition_m2(ctx)
    new["m2Exact"] = outcome(keys > 0 and not m2_faults, Fraction(len(m2_faults)), Fraction(0))
    new["m2Exact"].update(keys=keys, least_relative_room=None if least is None else float(least),
                          faults=m2_faults[:5])

    wf = ctx.data.weight_functions()
    new["flipKnots"] = flip_knots(wf)
    new["skeletonDegree"] = skeleton_degree(ctx.data.cells())
    new["complexFront_le"] = complex_front_le(*complex_fronts(ctx))

    format_faults, format_fields = force_format_faults(ctx)
    new["forceFormat"] = outcome(format_fields > 0 and not format_faults, Fraction(len(format_faults)), Fraction(0))
    new["forceFormat"].update(fields=format_fields, faults=format_faults[:5])

    repeated, potential_fields = potentials_repeated(ctx.data)
    new["potentialsOnce"] = outcome(potential_fields > 0 and not repeated, Fraction(len(repeated)), Fraction(0))
    new["potentialsOnce"].update(fields=potential_fields, faults=repeated[:5])

    missing, tested = grid_points(ctx)
    absent = sum(len(points) for points in missing.values())
    new["potentialGrid"] = outcome(all(tested.values()) and not absent, Fraction(absent), Fraction(0))
    new["potentialGrid"].update(points=tested,
                                faults={name: [x.hex() for x in p[:3]] for name, p in missing.items() if p})

    H0 = ctx.data.cells().get("H0")
    new["cellsH0_eq"] = outcome(H0 is not None and as_number(H0) == 40960, None if H0 is None else as_number(H0),
                                Fraction(40960))
    with_eb, without_x = eb_faults(ctx.data.errors())
    new["ebZero"] = outcome(not with_eb, Fraction(with_eb), Fraction(0))
    new["ebZero"]["cells_without_eX"] = without_x

    faults, absent, leaves, arrays = data_finiteness(ctx.data)
    new["dataFinite"] = outcome(not faults and not absent, Fraction(len(faults) + len(absent)), Fraction(0))
    new["dataFinite"].update(json_files=leaves, arrays=arrays, absent=absent, faults=faults[:5])

    conditions = condition_clauses(ctx.data, ctx.store)
    require(not set(conditions) & (set(new) | set(summary)), "the clauses of data_conditions have names of their own")
    new.update(conditions)

    summary.update(new)
    summary["paper_scalars"] = paper_scalars(ctx)

    summary["passed"] = all(value["holds"] for value in summary.values()
                            if isinstance(value, dict) and "holds" in value)
    return summary


def units(ctx):
    return ["side_conditions"]


def run(ctx, unit):

    summary = side_conditions(ctx)
    ctx.store.put(unit, summary=summary)
    failed = [key for key, value in summary.items() if isinstance(value, dict) and value.get("holds") is False]
    require(summary["passed"] is True, "the clauses of side_conditions: %s" % (failed[0] if failed else "none named"))


CONDITIONS = ("holdKeys", "holdSampleAllowance", "holdColumnAllowance", "splineLevels", "holdPieces", "breaks_params",
          "breaks_passes", "couplings_normal", "a_omega_le", "projected_conditions", "exponent_sums",
          "prefactor_range", "sums_k1", "sums_k2", "sums_k3", "sums_k4", "sums_k5", "sums_k6", "sums_k7", "sums_k8",
          "sums_k9", "recordsFinite", "divisionFactors", "tauNormal", "paperScalars_within", "weightDegrees_le",
          "pressureOrders", "modelDegrees", "weightSpans")


def condition_clauses(data, store):

    require(tuple(name for name, _ in data_conditions.CHECKS) == CONDITIONS,
            "the clauses of data_conditions are the package's, each once")
    out = {}
    for name, test in data_conditions.CHECKS:
        holds, count, detail = test(data, store)
        require(isinstance(holds, (bool, np.bool_)), "the clause %s gives a truth value" % name)
        counted = isinstance(count, numbers.Integral) and not isinstance(count, bool) and bool(count > 0)
        out[name] = dict(holds=bool(holds) and counted, count=int(count) if counted else repr(count),
                         detail=repr(detail)[:4000])
    require(len(out) == len(CONDITIONS), "every clause of data_conditions has its entry")
    return out


CLAUSES = {"side_conditions": 63 + len(CONDITIONS)}


def merge(ctx):
    merged = {unit: ctx.store.get("side_conditions", unit, unit)[1] for unit in units(ctx)}
    counts = {unit: sum(1 for value in summary.values() if isinstance(value, dict) and "holds" in value)
              for unit, summary in merged.items()}
    require(all(summary.get("passed") is True for summary in merged.values()), "every unit of side_conditions passed")
    require(all(value["holds"] is True for summary in merged.values() for value in summary.values()
                if isinstance(value, dict) and "holds" in value), "every clause of side_conditions holds")
    require(counts == CLAUSES, "the units of side_conditions hold %s clauses, not %s" % (counts, CLAUSES))
    merged["clauses"] = counts
    from ..driver.store import package_checksum
    merged["starts"] = final.starts_and_package(ctx.store.work, ["final", "clauses", "side_conditions"], package_checksum())
    merged["passed"] = True
    return merged

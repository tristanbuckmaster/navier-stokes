import json
import math
import operator
import os
from collections import Counter
from fractions import Fraction
from types import SimpleNamespace

import numpy as np

from ..arith.checks import require


def _stored(store, stage, unit, name):

    with open(os.path.join(store.unit_dir(stage, unit), "DONE")) as f:
        listed = json.load(f)
    for ext in (".npz", ".json"):
        if name + ext in listed:
            require(os.path.exists(store.path(stage, unit, name) + ext),
                    "%s/%s/%s%s is listed and is on this machine" % (stage, unit, name, ext))
    return store.get(stage, unit, name)


HOLDS_U = Fraction(1, 2 ** 53)
HOLDS_BUDGET = Fraction(9, 10 ** 10)
HOLDS_FAMILIES = ("force_", "generator_")
HOLDS_CACHE = {}
HOLDS_OUTER = 1 + Fraction(1, 10 ** 9)
HOLDS_RC_LEAST = Fraction(10)
HOLDS_R_LAST_MOST = Fraction(270)


def holds_exact(value):

    if isinstance(value, bool):
        return None
    if isinstance(value, Fraction):
        return value
    if isinstance(value, (int, np.integer)):
        return Fraction(int(value))
    if isinstance(value, str):
        text = value.strip()
        try:
            number = float.fromhex(text) if "x" in text.lower() else float(text)
        except ValueError:
            return None
    else:
        try:
            number = float(value)
        except (TypeError, ValueError):
            return None
    return Fraction(number) if math.isfinite(number) else None


def holds_sqrt_above(q):

    require_nonnegative = q >= 0
    if not require_nonnegative:
        return None
    scaled = q * 4 ** 64
    return Fraction(math.isqrt(scaled.numerator // scaled.denominator) + 1, 2 ** 64)


def holds_single(index, key, name):

    found = [sc for sc in index["scalars"] if tuple(sc["key"]) == key and sc["name"] == name]
    return found[0] if len(found) == 1 else None


def holds_names(data, prefix):

    return sorted(name for name in data.field_names() if name.startswith(prefix))


def holds_modes(data):

    return [tuple(int(v) for v in row) for row in data.hold_splines()["modes"]]


def holds_reference(data, name):

    index = data.field_index(name)
    sc = holds_single(index, (1, 0), "u_r")
    if sc is None:
        return index, None, None
    return index, index["spaces"][sc["t_space"]], index["spaces"][sc["x_space"]]


def holds_space_same(space, reference):

    return (len(space) == 5 and len(reference) == 5 and space[0] == "hs" and reference[0] == "hs"
            and np.array_equal(np.asarray(space[1], dtype=float), np.asarray(reference[1], dtype=float))
            and space[3] == reference[3]
            and np.array_equal(np.asarray(space[4], dtype=float), np.asarray(reference[4], dtype=float)))


def holds_used(keys, modes):

    used = set()
    for n, l in modes:
        key = (n - l, l)
        conjugate = not (n > 0 or (n == 0 and key[0] >= 0))
        if conjugate:
            key = (-key[0], -key[1])
        partner = key[0] < key[1]
        stored = key[::-1] if partner else key
        if stored in keys:
            used.add((stored, partner))
    return used


def holds_key_rows(data):

    if ("keys", data.root) in HOLDS_CACHE:
        return HOLDS_CACHE[("keys", data.root)]
    k = int(data.hold_splines()["k"])
    forces = holds_names(data, "force_")
    names = {prefix: holds_names(data, prefix) for prefix in HOLDS_FAMILIES}
    expected = all(names[prefix] == [prefix + "%02d" % i for i in range(1, k + 1)] for prefix in HOLDS_FAMILIES)
    _, ref_t, ref_x = holds_reference(data, forces[0])
    n_x = (len(ref_x[1]) - 1) // 2
    cut = n_x * (ref_x[3] - 1)
    rows, empty = [], []
    for name in [n for prefix in HOLDS_FAMILIES for n in holds_names(data, prefix)]:
        index = data.field_index(name)
        if not index["scalars"]:
            empty.append(name)
        _, cols, values = data.field_entries(name)
        for sc in index["scalars"]:
            first, end = sc["start"], sc["start"] + sc["count"]
            c = np.asarray(cols[first:end]).astype(np.int64)
            v = np.asarray(values[first:end])
            nonzero = ~(v == 0)
            x_space = index["spaces"][sc["x_space"]]
            jets = x_space[2] if x_space[0] == "hs" else 0
            rows.append({"field": name, "key": tuple(sc["key"]), "name": sc["name"],
                         "t": index["spaces"][sc["t_space"]], "x": x_space,
                         "inside": end <= len(values) and len(c) == sc["count"],
                         "nonzero": int(nonzero.sum()), "high": int((nonzero & (c >= cut)).sum()),
                         "partner_half": int((nonzero & (c < cut + jets)).sum())})
    gathered = rows, ref_t, ref_x, holds_modes(data), cut, {"k": k, "fields_as_expected": expected,
                                                               "fields_without_scalars": empty}
    HOLDS_CACHE[("keys", data.root)] = gathered
    return gathered


def holds_keys_verdict(rows, ref_t, ref_x, modes):

    faults = []
    for r in rows:
        if not (r["inside"] and holds_space_same(r["t"], ref_t) and holds_space_same(r["x"], ref_x)):
            faults.append([r["field"], list(r["key"]), r["name"], "space"])
    fields = {}
    for r in rows:
        fields.setdefault(r["field"], []).append(r)
    for field, group in fields.items():
        used = holds_used({r["key"] for r in group}, modes)
        for r in group:
            k = r["key"]
            self_paired = k[0] == k[1] or k[0] + k[1] == 0
            first, second = (k, False) in used, (k, True) in used
            if not first and (self_paired or not second):
                if r["nonzero"]:
                    faults.append([field, list(k), r["name"], "outside the modes", r["nonzero"]])
            elif not self_paired and first != second:
                left = r["partner_half"] if first else r["high"]
                if left:
                    faults.append([field, list(k), r["name"], "unused half", left])
    return bool(rows) and ref_t is not None and not faults, len(rows), faults


def check_holdKeys(data, store):

    rows, ref_t, ref_x, modes, cut, fields = holds_key_rows(data)
    ok, count, faults = holds_keys_verdict(rows, ref_t, ref_x, modes)
    return ok and fields["fields_as_expected"] and not fields["fields_without_scalars"], count, dict(fields, scalars=count, modes=len(modes),
                                                            fields=len({r["field"] for r in rows}),
                                                            split_column=cut, faults=len(faults), first_faults=faults[:5])


def holds_mesh(data, prefix):

    from ..holds.stage import RADIUS_OF_SUPPORT
    names = holds_names(data, prefix)
    index, t_space, x_space = holds_reference(data, names[0])
    t = np.array(t_space[1], dtype=float)
    x_full = np.array(x_space[1], dtype=float)
    n_x = (len(x_full) - 1) // 2
    x = x_full[n_x:]
    s = 1 - t
    half_t = np.where(t[:-1] >= .5, (s[:-1] - s[1:]) / 2, np.diff(t) / 2)
    half_x = np.diff(x) / 2
    r = index["L0"] * t / np.where(s > 0, s, 1e-300)
    last = int(np.searchsorted(r, float(RADIUS_OF_SUPPORT) - 1e-6))
    return {"family": prefix, "field": names[0], "p": int(t_space[3]), "p_x": int(x_space[3]), "t": t, "x": x,
            "half_t": half_t,
            "half_x": half_x, "r": r, "last": last, "beta_c": index["beta_c"], "rc": index["rc"]}


def holds_allowance_inputs(data):

    if ("allowance", data.root) in HOLDS_CACHE:
        return HOLDS_CACHE[("allowance", data.root)]
    gathered = [holds_mesh(data, prefix) for prefix in HOLDS_FAMILIES], holds_modes(data)
    HOLDS_CACHE[("allowance", data.root)] = gathered
    return gathered


def holds_cell_maxima(lo, hi):

    half = Fraction(1, 2)
    if lo <= half <= hi:
        return Fraction(1, 4), half
    return max(lo * (1 - lo), hi * (1 - hi)), max(min(lo, 1 - lo), min(hi, 1 - hi))


def holds_allowance_verdict(meshes, modes):

    faults, tested, out = [], 0, []
    slack = Fraction(2)
    for mesh in meshes:
        family = mesh["family"]
        t = [holds_exact(v) for v in mesh["t"]]
        x = [holds_exact(v) for v in mesh["x"]]
        half_t = [holds_exact(v) for v in mesh["half_t"]]
        half_x = [holds_exact(v) for v in mesh["half_x"]]
        last = mesh["last"]
        if any(v is None for v in t + x + half_t + half_x):
            faults.append([family, "a knot or half width not finite"])
            continue
        rings = list(range(3, min(last, len(half_t))))
        if not rings or last > len(half_t) or not half_x:
            faults.append([family, "no rings 3 <= i < last", last])
            continue
        if not (x[0] == 0 and x[-1] == 1 and mesh.get("p_x", mesh["p"]) == mesh["p"]):
            faults.append([family, "x knots not from 0 to 1, or p not equal in t and x"])
        a = mesh["p"] + 1
        if not a <= 48:
            faults.append([family, "a = p + 1 > 48", a])
        if not all(h > 0 for h in [half_t[i] for i in rings] + half_x):
            faults.append([family, "a half width not positive"])
            continue
        radial = max((43 * holds_cell_maxima(t[i], t[i + 1])[0] + 4 * holds_cell_maxima(t[i], t[i + 1])[1])
                     / half_t[i] for i in rings)
        q_above = [holds_sqrt_above(1 - x[j] ** 2) for j in range(len(half_x))]
        if any(q is None for q in q_above):
            faults.append([family, "an x knot outside [-1, 1]"])
            continue
        angular = max((40 * q_above[j] + 4) / half_x[j] for j in range(len(half_x)))
        S = Fraction(a * (a + 1), 2) * (radial + angular + 12) * HOLDS_U
        if not S <= HOLDS_BUDGET:
            faults.append([family, "S > 9e-10", float(S)])
        ratios = [t[i + 1] * (1 - t[i]) <= slack * t[i] * (1 - t[i + 1]) for i in rings]
        if not all(ratios):
            faults.append([family, "outer / inner radius > 2", [i for i, ok in zip(rings, ratios) if not ok][:5]])
        exact = [t[i + 1] * (1 - t[i]) / (t[i] * (1 - t[i + 1])) for i in rings if t[i] > 0 and t[i + 1] < 1]
        rc = holds_exact(mesh.get("rc"))
        r_last = holds_exact(mesh["r"][last]) if last < len(mesh["r"]) else None
        if rc is None or r_last is None or not (rc >= HOLDS_RC_LEAST and r_last <= HOLDS_R_LAST_MOST):
            faults.append([family, "r_c < 10 or r_knots[last] > 270 or not finite", str(rc), str(r_last)])
        tested += len(rings) * len(half_x)
        out.append({"family": family, "field": mesh["field"], "a": a, "rings": [rings[0], rings[-1]],
                    "columns": len(half_x), "S": float(S), "radial": float(radial), "angular": float(angular),
                    "largest_ratio": float(max(exact)) if exact else None,
                    "ratio_at_most_2_exactly": bool(exact) and max(exact) <= 2,
                    "rc": None if mesh.get("rc") is None else float(mesh["rc"]),
                    "r_last": float(mesh["r"][last]) if last < len(mesh["r"]) else None,
                    "half_is_a_t_knot": Fraction(1, 2) in t})
    beta = [holds_exact(mesh["beta_c"]) for mesh in meshes]
    phase = max((abs(n - 2 * l) for n, l in modes), default=None)
    if phase is None or any(b is None for b in beta):
        faults.append(["phase", "no modes or beta_c not finite"])
    elif not max(beta) / 2 * phase <= 1000:
        faults.append(["phase", "|n - 2l| beta_c / 2 > 1000", float(max(beta) / 2 * phase)])
    tested += len(modes)
    detail = {"families": out, "modes": len(modes),
              "phase": None if phase is None or any(b is None for b in beta) else float(max(beta) / 2 * phase),
              "faults": len(faults), "first_faults": faults[:5]}
    return tested > len(modes) and not faults, tested, detail


def check_holdSampleAllowance(data, store):

    meshes, modes = holds_allowance_inputs(data)
    return holds_allowance_verdict(meshes, modes)


def holds_column_inputs(data):

    if ("columns", data.root) in HOLDS_CACHE:
        return HOLDS_CACHE[("columns", data.root)]
    splines = data.hold_splines()
    meshes, _ = holds_allowance_inputs(data)
    reach = [mesh["r"][mesh["last"]] if mesh["last"] < len(mesh["r"]) else float("nan") for mesh in meshes]
    boxes = [list(entry["box"]) for _, entry in sorted(data.cells()["cells"].items())]
    gathered = int(splines["p"]), splines["Rd"], reach, boxes
    HOLDS_CACHE[("columns", data.root)] = gathered
    return gathered


def holds_column_verdict(p, Rd, reach, boxes):

    faults = []
    d = p + 1
    if not d <= 12:
        faults.append(["d = p + 1 > 12", d])
    radii = [holds_exact(v) for v in list(reach) + [Rd]]
    if any(v is None for v in radii):
        return False, 0, {"faults": 1, "first_faults": [["a radius not finite"]]}
    M = max(radii) * (1 + Fraction(1, 10 ** 12))
    room = HOLDS_BUDGET / (d * (d + 1) * HOLDS_U) - 6
    limit = room / 80
    selected, worst, corner = 0, Fraction(0), Fraction(0)
    for box in boxes:
        b = [holds_exact(v) for v in box]
        if len(b) != 4 or any(v is None for v in b):
            faults.append(["a box not finite", [str(v) for v in box]])
            continue
        r1, r2, z1, z2 = b
        if not r1 ** 2 + z1 ** 2 <= M ** 2:
            continue
        selected += 1
        side = r2 - r1
        if not (side > 0 and z2 - z1 == side):
            faults.append(["not a square", [float(v) for v in b]])
            continue
        rho2 = (r2 ** 2 + z2 ** 2) / side ** 2
        worst = max(worst, rho2)
        corner = max(corner, r2, z2)
        if not (room >= 0 and rho2 <= limit ** 2):
            faults.append(["d(d+1)(80 rho + 6) u > 9e-10", [float(v) for v in b]])
        if not max(r2, z2) <= 2000:
            faults.append(["max(r2, z2) > 2000", [float(v) for v in b]])
    if not selected <= 8000:
        faults.append(["more than 8,000 cells", selected])
    rho = math.sqrt(float(worst))
    return selected > 0 and not faults, selected, {
        "d": d, "radius": float(M), "cells": selected, "largest_rho": rho,
        "S_prime": float(d * (d + 1) * (80 * holds_sqrt_above(worst) + 6) * HOLDS_U),
        "largest_corner": float(corner), "faults": len(faults), "first_faults": faults[:5]}


def check_holdColumnAllowance(data, store):

    return holds_column_verdict(*holds_column_inputs(data))


def holds_levels_inputs(data):

    if ("levels", data.root) in HOLDS_CACHE:
        return HOLDS_CACHE[("levels", data.root)]
    from ..holds.splines import SplineTree

    class Levels(SplineTree):

        def _number_functions(self):
            pass

    d = data.hold_splines()
    tree = Levels(d["boxes"], int(d["p"]), float(d["H0"]), int(d["cap"]), float(d["Rd"]), d["bub"])
    gathered = [level for level, _, _ in tree.squares], int(d["cap"]), d["H0"], data.cells().get("H0")
    HOLDS_CACHE[("levels", data.root)] = gathered
    return gathered


def holds_levels_verdict(levels, cap):

    if not levels:
        return False, 0, {"squares": 0}
    lowest, finest = min(levels), max(levels)
    ok = lowest >= 0 and finest <= 20
    return ok, len(levels), {"squares": len(levels), "lowest": lowest, "finest": finest,
                             "levels": finest - lowest + 1, "cap": cap}


def check_splineLevels(data, store):

    levels, cap, spline_step, cell_step = holds_levels_inputs(data)
    ok, count, detail = holds_levels_verdict(levels, cap)
    detail["root_step_record"] = holds_root_step_verdict(spline_step, cell_step)[2]
    return ok, count, detail


def holds_root_step_verdict(spline_step, cell_step):

    a, b = holds_exact(spline_step), holds_exact(cell_step)
    if a is None or b is None or not (a > 0 and b > 0):
        return False, 1, {"spline_root_step": str(spline_step), "cells_H0": str(cell_step)}
    q = b / a
    j = q.numerator.bit_length() - 1
    ok = q.denominator == 1 and q.numerator == 2 ** j and j >= 0
    return ok, 1, {"spline_root_step": float(a), "cells_H0": float(b), "j": j if ok else None}


def holds_piece_inputs(data):

    if ("pieces", data.root) in HOLDS_CACHE:
        return HOLDS_CACHE[("pieces", data.root)]
    from ..holds import covers
    from ..holds.enclosures import Mesh
    meshes, _ = holds_allowance_inputs(data)
    Rd = float(data.hold_splines()["Rd"])
    cells = [tuple(float(v) for v in entry["box"]) for _, entry in sorted(data.cells()["cells"].items())]
    found = []
    for m in meshes:
        index = data.field_index(m["field"])
        mesh = Mesh(index["L0"], index["rc"], index["beta_c"], np.array(m["t"]), np.array(m["x"]))
        ends = [float(mesh.r_knots[m["last"]]), Rd, float(mesh.r_knots[3])]
        if not all(math.isfinite(v) for v in ends):
            found.append((m["family"], None, None, None, [], None))
            continue
        reach = max(ends[0], Rd)
        inner = ends[2] * (1 - 1e-9)
        for b in cells:
            if not all(math.isfinite(v) for v in b):
                found.append((m["family"], b, None, None, [], None))
                continue
            if not math.hypot(b[0], b[2]) < reach or not math.hypot(b[1], b[3]) > inner:
                continue
            D = math.hypot(b[1], b[3])
            for q in covers.pieces(mesh, b, cover_ends="slivers"):
                q = [float(v) for v in q]
                values = [(int(kind), c, covers.boundary_value(int(kind), c, v))
                          for kind, c in ((q[5], q[6]), (q[7], q[8])) for v in (q[3], q[4])]
                i = int(q[0])
                outer = float(mesh.r_knots[i + 1]) if 3 <= i < m["last"] else None
                found.append((m["family"], b, D, q, values, outer))
    HOLDS_CACHE[("pieces", data.root)] = found
    return found


def holds_piece_verdict(found):

    faults, side, arc, arc_value = [], 0.0, 0.0, math.inf
    outer_quotient, ringed = None, 0
    for family, b, D, q, values, outer in found:
        if q is None:
            faults.append([family, None if b is None else list(b), "a box, Rd or a knot radius not finite"])
            continue
        if outer is not None:
            ringed += 1
            if not (math.isfinite(outer) and outer > 0):
                faults.append([family, list(b), "outer radius of the ring not finite or not positive"])
            else:
                if not Fraction(q[4]) <= Fraction(outer) * HOLDS_OUTER:
                    faults.append([family, list(b), "outer coordinate above the outer radius of the ring"])
                for kind, c, w in values:
                    if not math.isfinite(w):
                        continue
                    if not w >= 0:
                        faults.append([family, list(b), "side value negative in a ring"])
                    if kind == 2 and not Fraction(c) <= Fraction(outer) * HOLDS_OUTER:
                        faults.append([family, list(b), "arc radius above the outer radius of the ring"])
                    quotient = w / outer
                    outer_quotient = quotient if outer_quotient is None else max(outer_quotient, quotient)
                    if not Fraction(w) <= Fraction(outer) * HOLDS_OUTER:
                        faults.append([family, list(b), "side value above the outer radius of the ring", quotient])
        if q[2] == 2:
            faults.append([family, list(b), "polar piece"])
        if not q[3] >= 0:
            faults.append([family, list(b), "outer coordinate negative or not a number"])
        for kind, c, w in values:
            if not (math.isfinite(w) and math.isfinite(c) and math.isfinite(D)):
                faults.append([family, list(b), "not finite"])
                continue
            side = max(side, abs(w) / D)
            if kind == 2:
                arc = max(arc, c / D)
                arc_value = min(arc_value, w / c if c else -math.inf)
    if not side <= 2:
        faults.append(["side value > 2 D_K", side])
    if not arc <= 2.05:
        faults.append(["arc radius > 2.05 D_K", arc])
    if not arc_value >= .49:
        faults.append(["arc value < 0.49 radius", arc_value])
    return bool(found) and ringed > 0 and not faults, len(found), {
        "pieces": len(found), "pieces_in_rings": ringed, "largest_outer_quotient": outer_quotient,
        "largest_side": side, "largest_arc": arc,
        "least_arc_value": None if arc_value == math.inf else arc_value,
        "faults": len(faults), "first_faults": faults[:5]}


def check_holdPieces(data, store):

    return holds_piece_verdict(holds_piece_inputs(data))


CHECKS_HOLDS = [("holdKeys", check_holdKeys), ("holdSampleAllowance", check_holdSampleAllowance),
                  ("holdColumnAllowance", check_holdColumnAllowance), ("splineLevels", check_splineLevels),
                  ("holdPieces", check_holdPieces)]


_SMALLEST_NORMAL = Fraction(1, 2 ** 1022)
_T_SECOND = Fraction(1, 10 ** 3)
_T_LAST_GAP = Fraction(1, 10 ** 5)
_X_LAST_GAP = Fraction(4, 10 ** 4)
_T_LENGTH = 300
_X_LENGTH = 100


_A_OMEGA = 80000.0


def _fraction(value):
    if isinstance(value, (bool, np.bool_)):
        return None
    if isinstance(value, Fraction):
        return value
    if isinstance(value, (int, np.integer)):
        return Fraction(int(value))
    if isinstance(value, (float, np.floating)):
        value = float(value)
        return Fraction(value) if math.isfinite(value) else None
    if isinstance(value, str):
        text = value.strip()
        try:
            number = float.fromhex(text) if text.lstrip("+-")[:2].lower() == "0x" else None
        except ValueError:
            return None
        if number is not None:
            return Fraction(number) if math.isfinite(number) else None
        try:
            return Fraction(text)
        except (ValueError, ZeroDivisionError):
            return None
    return None


def _list(values):
    points = [_fraction(v) for v in values]
    finite = len(points) >= 2 and all(p is not None for p in points)
    increasing = finite and all(a < b for a, b in zip(points, points[1:]))
    ends = finite and points[0] == 0 and points[-1] == 1
    return points, bool(finite and increasing and ends)


def _double(x):
    return None if x is None else float(x)


def _pair(t, x, lengths):
    pt, ok_t = _list(t)
    px, ok_x = _list(x)
    holds = ok_t and ok_x
    detail = {"t_length": len(pt), "x_length": len(px), "t_increasing_0_to_1": ok_t, "x_increasing_0_to_1": ok_x}
    if holds:
        holds = (pt[1] >= _T_SECOND and 1 - pt[-2] >= _T_LAST_GAP
                 and 1 - px[-2] >= _X_LAST_GAP)
        detail.update(t_second=_double(pt[1]), t_one_minus_last_but_one=_double(1 - pt[-2]),
                      x_one_minus_last_but_one=_double(1 - px[-2]),
                      t_least_gap=_double(min(b - a for a, b in zip(pt, pt[1:]))),
                      x_least_gap=_double(min(b - a for a, b in zip(px, px[1:]))))
        if lengths:
            holds = holds and len(pt) <= _T_LENGTH and len(px) <= _X_LENGTH
    return bool(holds), pt, px, detail


def _params_test(t, x):
    holds, pt, px, detail = _pair(t, x, True)
    count = len(pt) + len(px)
    return bool(holds and count > 0), count, detail


def check_breaks_params(data, store):
    return _params_test(data.params["breaks_t"], data.params["breaks_x"])


def _defect_grids(store):
    from ..defect import defect
    units = list(store.plan("defect")["units"])
    expected = ["%s.%d" % (name, i) for name in defect.PASSES for i in range(defect.PARTS)]
    grids = {}
    if sorted(units) == sorted(expected):
        parts = _parts(store)
        for name in defect.PASSES:
            for i, part in enumerate(parts[name]):
                grids["%s.%d" % (name, i)] = (list(part["t_breaks"]), list(part["x_breaks"]))
    return grids, sorted(units) == sorted(expected), defect.PASSES


def _grids_test(grids, complete, passes, t_params, x_params):
    faults = []
    for unit, (t, x) in sorted(grids.items()):
        holds, _, _, _ = _pair(t, x, False)
        if not holds:
            faults.append([unit, "order, ends or bounds"])
    for name in passes:
        own = [grids[u] for u in sorted(grids) if u.split(".")[0] == name]
        if not own:
            faults.append([name, "no part"])
            continue
        if not all(g[0] == own[0][0] and g[1] == own[0][1] for g in own):
            faults.append([name, "parts of one pass on different grids"])
        if name in passes:
            st = {_fraction(v) for g in own for v in g[0]}
            sx = {_fraction(v) for g in own for v in g[1]}
            if not (all(_fraction(v) in st for v in t_params)
                    and all(_fraction(v) in sx for v in x_params)):
                faults.append([name, "a break of the parameters is not a break of the pass"])
    count = len(grids)
    lengths = {name: [len(grids[u][0]), len(grids[u][1])] for name in passes
               for u in sorted(grids) if u.split(".")[0] == name}
    detail = {"parts": count, "all_parts": bool(complete), "lengths_t_x": lengths, "faults": faults[:5]}
    return bool(complete and count > 0 and not faults), count, detail


def check_breaks_passes(data, store):
    grids, complete, passes = _defect_grids(store)
    return _grids_test(grids, complete, passes, data.params["breaks_t"], data.params["breaks_x"])


def _couplings_test(c, k):
    shaped = type(k) is int and k > 0 and len(c) == k and all(len(row) == k for row in c)
    entries = [_fraction(v) for row in c for v in row]
    bad = [i for i, v in enumerate(entries) if v is None or not (v == 0 or abs(v) >= _SMALLEST_NORMAL)]
    nonzero = [abs(v) for v in entries if v is not None and v != 0]
    detail = {"k": k, "entries": len(entries), "zeros": sum(1 for v in entries if v == 0),
              "least_nonzero": None if not nonzero else float(min(nonzero)), "faults": bad[:5]}
    count = len(entries)
    return bool(shaped and count > 0 and not bad), count, detail


def check_couplings_normal(data, store):
    return _couplings_test(data.params["c_pins_exact"], data.params["k"])


def _a_omega_tables(data):
    from ..cells.mode_weights import ModeWeights
    base = np.asarray(ModeWeights(data.weights()).base[2], float)
    low = np.asarray(data.weights_low()["values"][:, 2, :], float)
    return base, low


def _a_omega_test(base, low):
    tables = {"base_2": base, "low_values_2": low}
    finite = {name: bool(np.isfinite(b).all()) for name, b in tables.items()}
    within = {name: finite[name] and bool((b <= _A_OMEGA).all()) for name, b in tables.items()}
    count = int(base.size + low.size)
    detail = {"entries": {name: int(b.size) for name, b in tables.items()}, "finite": finite,
              "largest": {name: float(np.max(b)) if finite[name] and b.size else None for name, b in tables.items()},
              "over": {name: int((b > _A_OMEGA).sum()) for name, b in tables.items()}}
    return bool(base.size > 0 and low.size > 0 and all(within.values())), count, detail


def check_a_omega_le(data, store):
    return _a_omega_test(*_a_omega_tables(data))


_CHECKS_PARAMETERS = [("breaks_params", check_breaks_params), ("breaks_passes", check_breaks_passes),
               ("couplings_normal", check_couplings_normal), ("a_omega_le", check_a_omega_le)]


_PI_BELOW = Fraction(314159265358979, 10 ** 14)
_PROJECTED_PARTS = 8


_PROJECTED_LIMITS = {"kappa": Fraction("4e-8"), "pieces_per_cell": Fraction(2300), "tilt": Fraction(1000),
                             "degree": Fraction(60), "q": Fraction(10)}


_EXPONENT_SUM_MAX = Fraction(147)
_COEFFICIENT_AXES_MAX = 10 ** 4
_SHORT_EXPONENT_SUM_MAX = Fraction(20)


_SHORT_LOW, _SHORT_HIGH = Fraction(1, 2 ** 45), Fraction(2 ** 45)


_scans = {}


def _number(value):

    if isinstance(value, bool):
        return None
    if isinstance(value, Fraction):
        return value
    if isinstance(value, (int, np.integer)):
        return Fraction(int(value))
    if isinstance(value, dict) and set(value) == {"~double"}:
        value = value["~double"]
    if isinstance(value, (float, np.floating)):
        return Fraction(float(value)) if math.isfinite(value) else None
    if isinstance(value, str):
        text = value.strip()
        if text.lstrip("+-")[:2].lower() == "0x":
            try:
                number = float.fromhex(text)
            except ValueError:
                return None
            return Fraction(number) if math.isfinite(number) else None
        try:
            return Fraction(text)
        except (ValueError, ZeroDivisionError):
            return None
    return None


def _projected_read(store):

    units = list(store.plan("defect_projected")["units"])
    return units, [(unit, _stored(store, "defect_projected", unit, "moments")[1].get("conditions")) for unit in units]


def _projected_test(units, records):

    faults, read = [], 0
    largest = {key: None for key in _PROJECTED_LIMITS}
    for unit, conditions in records:
        if not isinstance(conditions, dict):
            faults.append([unit, "conditions"])
            continue
        values = {key: _number(conditions.get(key)) for key in _PROJECTED_LIMITS}
        absent = [key for key, value in values.items() if value is None]
        if absent:
            faults.append([unit, "not finite or absent"] + absent)
            continue
        if not (values["kappa"] > 0 and values["pieces_per_cell"] >= 1):
            faults.append([unit, "kappa not positive or no piece"])
            continue
        read += 1
        for key, value in values.items():
            if largest[key] is None or value > largest[key]:
                largest[key] = value
    over = [key for key, value in largest.items()
            if value is not None and not value <= _PROJECTED_LIMITS[key]]
    holds = (len(units) == _PROJECTED_PARTS and len(set(units)) == _PROJECTED_PARTS
             and len(records) == len(units) and read == len(units) and not faults and not over)
    detail = {"parts": len(units), "read": read, "over": over, "faults": faults[:5],
              "largest": {key: None if value is None else float(value) for key, value in largest.items()}}
    return holds and read > 0, read, detail


def check_projected_conditions(data, store):

    return _projected_test(*_projected_read(store))


def _member_shape(archive, member):

    readers = {(1, 0): np.lib.format.read_array_header_1_0, (2, 0): np.lib.format.read_array_header_2_0}
    with archive.zip.open(member + ".npy") as f:
        version = np.lib.format.read_magic(f)
        if version in readers:
            return tuple(readers[version](f)[0])
    return archive[member].shape


def _exponent_scan(store):

    key = id(store)
    if key in _scans and _scans[key][0] is store:
        return _scans[key][1]
    from ..bounds.cell_polynomials import AMPLITUDES
    units = [unit for unit in store.plan("bounds_second_model")["units"] if unit.startswith("rows-")]
    faults, covered, meshes, metas, rows = [], [], set(), set(), set()
    cells, widest, axes, tb, xb, meta = 0, 0, [0, 0], None, None, None
    for unit in units:
        first, end = (int(v) for v in unit[len("rows-"):].split("-"))
        arrays, stored = _stored(store, "bounds_second_model", unit, "cell_polynomials")
        tb, xb = np.asarray(arrays["tb"]), np.asarray(arrays["xb"])
        meshes.add((tb.tobytes(), xb.tobytes()))
        meta = {name: stored.get(name) for name in ("L0", "rc", "Nt", "Nx")}
        metas.add(tuple(str(meta[name]) for name in ("L0", "rc", "Nt", "Nx")))
        if list(stored.get("rows", [])) != [first, end]:
            faults.append([unit, "rows"])
        for i in range(first, end):
            covered.append(i)
            path = store.checked("bounds_second_model", unit, "row_%d.npz" % i)
            with np.load(path, allow_pickle=False) as archive:
                names = set(archive.files)
                for name in sorted(names):
                    if not name.endswith(":exponents"):
                        continue
                    cell = name[:-len(":exponents")]
                    if cell + ":coefficients" not in names:
                        faults.append([unit, i, cell, "coefficients"])
                        continue
                    exponents = np.asarray(archive[name])
                    shape = _member_shape(archive, cell + ":coefficients")
                    cells += 1
                    if not (exponents.ndim == 3 and exponents.shape[1:] == (AMPLITUDES, 4) and len(shape) >= 2
                            and shape[0] == exponents.shape[0]):
                        faults.append([unit, i, cell, "shape", list(exponents.shape), list(shape)])
                        continue
                    if not bool(np.isfinite(exponents).all()):
                        faults.append([unit, i, cell, "not finite"])
                        continue
                    widest = max(widest, int(shape[-2]) * int(shape[-1]))
                    axes = [max(axes[0], int(shape[-2])), max(axes[1], int(shape[-1]))]
                    rows |= set(map(tuple, np.unique(exponents.reshape(-1, 4), axis=0).tolist()))
    scan = dict(units=len(units), cells=cells, expected=None if tb is None else (len(tb) - 1) * (len(xb) - 1),
                mesh_ok=bool(units) and len(meshes) == 1 and len(metas) == 1,
                rows_ok=tb is not None and sorted(covered) == list(range(len(tb) - 1)),
                faults=faults, rows=rows, widest=widest, axes=axes, tb=tb, xb=xb, meta=meta)
    _scans[key] = (store, scan)
    return scan


def _exponent_sum(rows):

    return max((abs(Fraction(pt)) + abs(Fraction(ps)) + abs(Fraction(pd)) + 2 * abs(Fraction(pq)) for pt, ps, pd, pq in rows),
               default=None)


def _exponent_test(s):

    worst = _exponent_sum(s["rows"])
    holds = (s["mesh_ok"] and s["rows_ok"] and s["cells"] > 0 and s["cells"] == s["expected"] and not s["faults"]
             and worst is not None and worst <= _EXPONENT_SUM_MAX
             and s["widest"] <= _COEFFICIENT_AXES_MAX)
    detail = {"units": s["units"], "cells": s["cells"], "expected_cells": s["expected"], "one_mesh": s["mesh_ok"],
              "rows_once": s["rows_ok"], "largest_exponent_sum": None if worst is None else float(worst),
              "exponent_vectors": len(s["rows"]), "largest_coefficient_axes": s["widest"], "faults": s["faults"][:5]}
    return holds, s["cells"], detail


def check_exponent_sums(data, store):

    return _exponent_test(_exponent_scan(store))


def _node_gap(n):

    theta = _PI_BELOW / (2 * n)
    return theta ** 2 / 2 - theta ** 4 / 24


def _prefactor_test(s):

    meta, faults = s["meta"], []
    if s["tb"] is None or meta is None or len(s["tb"]) < 2 or len(s["xb"]) < 2:
        return False, 0, {"faults": ["no mesh"]}
    if not all(math.isfinite(float(v)) for v in list(s["tb"]) + list(s["xb"])):
        return False, 0, {"faults": ["mesh not finite"]}
    tb = [Fraction(float(v)) for v in s["tb"]]
    xb = [Fraction(float(v)) for v in s["xb"]]
    L0, rc = _number(meta["L0"]), _number(meta["rc"])
    Nt, Nx = meta["Nt"], meta["Nx"]
    if L0 is None or rc is None or not (L0 > 0 and rc > 0) or not (type(Nt) is int and type(Nx) is int
                                                                    and Nt > 0 and Nx > 0):
        return False, 0, {"faults": ["L0, rc, Nt, Nx"]}
    if not (tb[0] >= 0 and tb[-1] <= 1 and xb[0] >= 0 and xb[-1] <= 1):
        faults.append("mesh outside [0, 1]")
    if not (all(a < b for a, b in zip(tb, tb[1:])) and all(a < b for a, b in zip(xb, xb[1:]))):
        faults.append("mesh not strictly increasing")
    if not (s["axes"][0] <= Nt and s["axes"][1] <= Nx):
        faults.append("coefficient axes above (Nt, Nx)")
    gt, gx = _node_gap(Nt), _node_gap(Nx)
    t_low = tb[0] + (tb[1] - tb[0]) / 2 * gt
    one_minus_t_low = 1 - tb[-1] + (tb[-1] - tb[-2]) / 2 * gt
    x_high = xb[-1] - (xb[-1] - xb[-2]) / 2 * gx
    q_square_low = 1 - x_high ** 2
    d_low, d_high = min(L0, rc) ** 2 / 2, max(L0, rc) ** 2
    worst = _exponent_sum(s["rows"])
    tested = {"t": t_low >= _SHORT_LOW, "1 - t": one_minus_t_low >= _SHORT_LOW,
              "Q": q_square_low >= _SHORT_LOW ** 2, "d low": d_low >= _SHORT_LOW,
              "d high": d_high <= _SHORT_HIGH,
              "exponent sum": worst is not None and worst <= _SHORT_EXPONENT_SUM_MAX}
    faults += [name for name, ok in tested.items() if not ok]
    holds = (not faults and s["cells"] > 0 and s["cells"] == s["expected"] and not s["faults"]
             and s["mesh_ok"] and s["rows_ok"])
    detail = {"cells": s["cells"], "one_mesh": s["mesh_ok"], "rows_once": s["rows_ok"], "coefficient_axes": s["axes"], "t_low": float(t_low), "one_minus_t_low": float(one_minus_t_low),
              "q_square_low": float(q_square_low), "d_low": float(d_low), "d_high": float(d_high),
              "largest_exponent_sum": None if worst is None else float(worst), "Nt": Nt, "Nx": Nx,
              "faults": faults[:5]}
    return holds, s["cells"], detail


def check_prefactor_range(data, store):

    return _prefactor_test(_exponent_scan(store))


_CHECKS_PROJECTED = [("projected_conditions", check_projected_conditions), ("exponent_sums", check_exponent_sums),
                ("prefactor_range", check_prefactor_range)]


class _Lazy:

    def __init__(self, load):
        self._load, self._module = load, None

    def __getattr__(self, name):
        if self._module is None:
            self._module = self._load()
        return getattr(self._module, name)


def _load_adjoint():
    from ..adjoint import adjoint_defect
    return adjoint_defect


def _load_read():
    from ..data import read
    return read


def _load_defect():
    from ..defect import defect
    return defect


def _load_box():
    from ..orbit import box
    return box


_ad = _Lazy(_load_adjoint)
_read = _Lazy(_load_read)
_defect = _Lazy(_load_defect)
_box = _Lazy(_load_box)


def _sum_columns():
    return (_ad.THETA, _ad.PHI, _ad.FLUX, _ad.REMAINDER, _ad.ROUNDING,
            _ad.GROWTH, _ad.VALUE, _ad.GRADIENT)


_F_KEYS = tuple((gradient, order, power) for gradient, order in ((False, ()), (True, ()), (False, (-1,)),
                                                                         (True, (-1,)), (True, (-1, -1)))
                        for power in (0, 1))
_C_ORDERS_INNER = ((), (-1,))
_C_ORDERS_FAR = ((), (-1,), (-1, -1), (-1, -1, -1))
_DEFECT_SCALARS = ("x_star", "x_centre", "x_inner", "x_star_box", "gradW_lower")
_DEFECT_BALLS = ("pair_F0", "pair_Fe", "pair_b")
_NORMS_SCALARS = ("far", "g3", "beta")
_SUMMARY_LISTS = ("F_tangent", "U_sup", "gradU_L3", "res")
_SUMMARY_SCALARS = ("far_sup", "far_gradL3", "x_far")
_CACHE = {}
_PARTS_CACHE = {}


def _exact(value):

    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool):
        return None
    if isinstance(value, str):
        text = value.strip()
        try:
            value = float.fromhex(text) if text.lstrip("+-").lower().startswith("0x") else Fraction(text)
        except (ValueError, ZeroDivisionError):
            return None
        if isinstance(value, Fraction):
            return value
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    return Fraction(value) if math.isfinite(value) else None


def _positive(value):

    x = _exact(value)
    return x is not None and x > 0


def _ball_positive(v):

    mid, rad = _exact(v[0]), _exact(v[1])
    return mid is not None and rad is not None and mid + rad > 0


def _array_positive(a):

    a = np.asarray(a, dtype=float)
    return a.size > 0 and bool(np.isfinite(a).all() and (a > 0).all())


def _read_parts(store):

    parts = {}
    for name in _defect.PASSES:
        parts[name] = []
        for i in range(_defect.PARTS):
            arrays, stored = _stored(store, "defect", "%s.%d" % (name, i), "part")
            parts[name].append(_defect._decode(stored["part"], arrays or {}))
    return parts


def _parts(store):

    hit = _PARTS_CACHE.get(id(store))
    if hit is not None and hit[0] is store:
        return hit[1]
    parts = _read_parts(store)
    _PARTS_CACHE[id(store)] = (store, parts)
    return parts


def _joined(store):

    hit = _CACHE.get(id(store))
    if hit is not None and hit[0] is store:
        return hit[1]
    parts = _parts(store)
    world = dict(parts=parts, J={name: _box.join_parts(parts[name]) for name in _defect.PASSES})
    first = parts["C"][0]
    world["classes"] = [int(c) for c in first["chi_class"]]
    world["rings"] = len(first["t_breaks"]) - 1
    world["t_breaks"] = [_exact(b) for b in first["t_breaks"]]
    _CACHE[id(store)] = (store, world)
    return world


def _ring_sets(world):

    cls, nr = world["classes"], world["rings"]
    return [n for n in range(nr) if cls[n] == 0], [n for n in range(nr) if cls[n] != 0]


def _present(sums, key):

    return key in sums and _ball_positive(sums[key])


def _k1(J, k, cls, nr, inner, far):

    C = J["C"]["sums"]
    orders = {}
    for key in C:
        if key[0] == "sq":
            orders.setdefault(key[2], set()).add(key[1])
    per_class = {}
    for n in range(nr - 1):
        per_class.setdefault(cls[n], set()).add(frozenset(orders.get(n, set())))
    tested = nr + sum(len(orders.get(n, ())) for n in range(nr))
    holds = (bool(inner) and bool(far) and nr > 0
             and all(_present(C, ("sq", (), n)) for n in range(nr))
             and all(len(v) == 1 for v in per_class.values())
             and all(_present(C, ("sq", o, n)) for n in range(nr) for o in orders.get(n, set()))
             and any(c != 0 for c in per_class)
             and all(any((-1, -1) in s for s in v) for c, v in per_class.items() if c != 0))
    absent = [[n, list(o)] for n in range(nr) for o in (_C_ORDERS_INNER if cls[n] == 0 else _C_ORDERS_FAR)
              if not _present(C, ("sq", o, n))]
    tested += sum(len(_C_ORDERS_INNER if cls[n] == 0 else _C_ORDERS_FAR) for n in range(nr))
    holds = holds and not absent
    detail = dict(rings=nr, inner=len(inner), far=len(far), absent_by_name=absent[:5],
                  orders={str(c): sorted(sorted(s) for s in v) for c, v in per_class.items()},
                  last_ring=[str(o) for o in sorted(orders.get(nr - 1, set()))])
    return holds, tested, detail


def _k2(J, k, cls, nr, inner, far):

    T = J["T"]
    S = T["sums"]
    tested = 0
    a = b = True
    for n in range(nr):
        for i in range(k):
            a = a and _present(S, ("sq", (i,), n))
            b = b and _present(S, ("sq", (-1, i), n))
            tested += 2
    far_orders = {}
    for key in S:
        if key[0] == "sq" and len(key[1]) > 1 and key[2] in far and key[2] != nr - 1 and _present(S, key):
            far_orders.setdefault((cls[key[2]], key[1][:-1]), set()).add((key[1][-1], key[2]))
    c = bool(far_orders) and all(
        len(v) == k * len([n for n in far if cls[n] == cl and n != nr - 1]) for (cl, _), v in far_orders.items())
    tested += sum(len(v) for v in far_orders.values())
    last_missing = [[str(pre), i] for (_, pre) in far_orders for i in range(k)
                    if not _present(S, ("sq", pre + (i,), nr - 1))]
    gram = True
    for n in range(nr):
        g = T["pairings"].get(("gram", n))
        gram = gram and g is not None and len(g) == k and all(len(row) == k for row in g) \
            and all(_positive(g[i][i][0]) for i in range(k))
        tested += 1
    by_name = [[n, list(pre + (i,))] for n in far for pre in ((-1, -1), (-1, -1, -1)) for i in range(k)
               if not _present(S, ("sq", pre + (i,), n))]
    tested += 2 * k * len(far)
    holds = a and b and c and gram and not last_missing and not by_name and k > 0
    detail = dict(tangents=a, second=b, far_orders=c, far_absent_by_name=by_name[:5], prefixes=sorted({str(p) for (_, p) in far_orders}),
                  last_missing=len(last_missing), last_faults=last_missing[:3], gram=gram)
    return holds, tested, detail


def _k3(J, k, cls, nr, inner, far, m2_rows):

    Q = J["Q"]
    qb = Q["quadratic_bound"]
    a = all(n in qb and np.shape(qb[n]) == (k, k) and _array_positive(qb[n]) for n in range(nr))
    so = Q["pairings"].get("second_order_tests")
    shape = (len(so), len(so[0])) if so else None
    b = shape is not None and m2_rows > 0 and shape == (k, k * m2_rows)
    radii = b and all(_positive(e[1]) for row in so for e in row)
    return a and b and radii and nr > 0, nr, dict(quadratic_bound=a, second_order_tests=shape, m2_rows=m2_rows,
                                                  radii_positive=bool(radii))


def _acting_rings(data, field, t_breaks, nr):

    ix = data.field_index(field)
    rows, _, vals = data.field_entries(field)
    act = set()
    for sc in ix["scalars"]:
        I = np.asarray(rows[sc["start"]:sc["start"] + sc["count"]]).astype(np.int64)
        V = np.asarray(vals[sc["start"]:sc["start"] + sc["count"]])
        I = I[V != 0]
        if not len(I):
            continue
        sp = ix["spaces"][sc["t_space"]]
        if sp[0] != "hs":
            act |= set(range(nr))
            continue
        _, c0, c1, _ = _read._entities(sp, np.unique(I))
        knots = [Fraction(float(x)) for x in sp[1]]
        for a, b in zip(c0, c1):
            lo, hi = knots[a], knots[b + 1]
            for n in range(nr):
                if min(hi, t_breaks[n + 1]) > max(lo, t_breaks[n]):
                    act.add(n)
    return act


def _acting(data, world, k):

    if world.get("acting_k") != k:
        nr, tb = world["rings"], world["t_breaks"]
        world["acting"] = ([_acting_rings(data, "adjoint_%02d" % (j + 1), tb, nr) for j in range(k)],
                           [_acting_rings(data, "force_%02d" % (l + 1), tb, nr) for l in range(k)])
        world["acting_k"] = k
    return world["acting"]


def _k4_faults(N, k, nr, inner, far, act_adjoint, act_force):

    bad, tested = [], 0
    for j in range(k):
        for n in inner + [n for n in far if n in act_adjoint[j]]:
            tested += 1
            if not _present(N, ("sq", (k + j,), n)):
                bad.append(["adjoint", j, n])
    for l in range(k):
        seen = 0
        for n in range(nr):
            key = ("sq", (l,), n)
            if _present(N, key):
                seen += 1
            if n in act_force[l]:
                tested += 1
                if not _present(N, key):
                    bad.append(["force", l, n])
        if seen == 0:
            bad.append(["force never positive", l, None])
    return bad, tested


def _k5(J, k, cls, nr, inner, far):

    D = J["D"]["sums"]
    holds = bool(inner) and all(_present(D, ("sq", (n,), ring)) for n in range(k + 1) for ring in inner)
    return holds, (k + 1) * len(inner), dict(inner=len(inner))


def _suprema_present(F):

    return set(F) == set(_F_KEYS) and all(key in F and np.asarray(F[key]).size > 0 and bool(np.isfinite(F[key]).all())
               and float(np.max(F[key])) > 0 for key in _F_KEYS)


def _cell_entries(a, k):

    if a is None:
        return None, None
    a = np.asarray(a, dtype=float)
    ok = a.ndim >= 1 and a.shape[-1] == k and a.size > 0 and bool(np.isfinite(a).all() and (a > 0).all())
    return ok, [list(a.shape), int((~(a > 0)).sum())]


def _k6(J, k, cls, nr, inner, far, grids=None):

    Fs = J["F"]["suprema"]
    a = _suprema_present(Fs)
    s_ok, s_shape = _cell_entries(J["S"]["suprema"].get((False, (), 0)), k)
    h_ok, h_shape = _cell_entries(J["H"]["suprema"].get("L3"), k)
    if grids is not None:
        s_ok = s_ok and s_shape is not None and tuple(s_shape[0]) == grids["S"] + (k,)
        h_ok = h_ok and h_shape is not None and tuple(h_shape[0]) == grids["H"] + (k,)
    holds = a and bool(s_ok) and bool(h_ok)
    tested = len(_F_KEYS) + (s_shape[0][0] if s_shape else 0) + (h_shape[0][0] if h_shape else 0)
    detail = dict(F_keys=sorted(map(str, Fs)), velocity_cubed=(True, (-1, -1, -1), 0) in Fs, S=s_shape, H=h_shape)
    return holds, tested, detail


def _radii_positive(J, name, table, shape):

    t = J[name]["pairings"].get(table)
    if t is None:
        return False, None
    got = (len(t), len(t[0]) if len(t) else 0)
    return got == shape and all(_positive(e[1]) for row in t for e in row), list(got)


def _k7(J, k, cls, nr, inner, far, first):

    tables = [("C", "centre_tests", (1, k)), ("T", "tangent_tests", (k, k)), ("L", "linear_tests", (2 * k, k)),
              ("L", "kappa_tests", (k, k))]
    found = [_radii_positive(J, *t) for t in tables]
    db = first["d_beta"]
    db_ok = set(db) == set(range(k)) and all(_exact(v) is not None and _exact(v) != 0 for v in db.values())
    tested = sum(a * b for _, _, (a, b) in tables) + len(db)
    holds = all(ok for ok, _ in found) and db_ok and k > 0
    return holds, tested, dict(tables={t[1]: s for t, (_, s) in zip(tables, found)}, d_beta=len(db), d_beta_ok=db_ok)


def _summary_faults(S, k):

    bad, tested = [], 0
    for key in _SUMMARY_LISTS:
        v = S.get(key)
        if not isinstance(v, list) or len(v) != k:
            bad.append(key)
            continue
        tested += len(v)
        if not all(_positive(x) for x in v):
            bad.append(key)
    for key in _SUMMARY_SCALARS:
        tested += 1
        if not _positive(S.get(key)):
            bad.append(key)
    for key in _DEFECT_SCALARS:
        tested += 1
        if not _positive(S.get(key)):
            bad.append(key)
    for key, number in zip(_DEFECT_BALLS, (k, k * k, k * k)):
        radii = []
        _ball_radii(S.get(key), radii)
        tested += len(radii)
        if len(radii) != number or not all(_positive(r) for r in radii):
            bad.append(key + " radii")
    m2_radii = []
    for row in S.get("m2") or []:
        for entry in row if isinstance(row, list) else []:
            if isinstance(entry, list) and len(entry) == 3:
                _ball_radii(entry[2], m2_radii)
    tested += len(m2_radii)
    if len(m2_radii) != k * (k * (k + 1) // 2) or not all(_positive(r) for r in m2_radii):
        bad.append("m2 radii")
    m2 = S.get("m2")
    width = k * (k + 1) // 2
    if not isinstance(m2, list) or len(m2) != k or not all(isinstance(r, list) and len(r) == width for r in m2):
        bad.append("m2")
    else:
        tested += k * width
    return bad, tested


def _ball_radii(x, radii):

    if isinstance(x, list) and len(x) == 2 and not any(isinstance(v, list) for v in x):
        radii.append(x[1])
    elif isinstance(x, list):
        for v in x:
            _ball_radii(v, radii)


def _adjoint_columns(SA, k, n_sharp):

    SA = np.asarray(SA, dtype=float)
    if SA.ndim != 2 or SA.shape[0] != k or SA.shape[1] <= _ad.SHARP or not 0 <= n_sharp <= k:
        return False
    cols = SA[:, list(_sum_columns())]
    sharp = SA[:n_sharp, _ad.SHARP]
    return bool(np.isfinite(cols).all() and (cols > 0).all() and np.isfinite(sharp).all() and (sharp > 0).all())


def _summary_lists(x, path, tested, bad, text):

    if isinstance(x, dict):
        for key, v in x.items():
            _summary_lists(v, path + "/" + str(key), tested, bad, text)
    elif isinstance(x, list):
        if any(isinstance(v, (dict, list)) for v in x):
            for v in x:
                if isinstance(v, (dict, list)):
                    _summary_lists(v, path + "[]", tested, bad, text)
            return
        not_finite = [(isinstance(v, str) and v.strip().lower().lstrip("+-") in ("inf", "infinity", "nan"))
                      or (isinstance(v, float) and not math.isfinite(v)) for v in x]
        numbers = [None if nf else _exact(v) for v, nf in zip(x, not_finite)]
        if any(n is None and not nf for n, nf in zip(numbers, not_finite)) or any(isinstance(v, bool) for v in x):
            text.append(path)
            return
        if numbers:
            tested.append(path)
            failing = sum(1 for n, nf in zip(numbers, not_finite) if nf or not n > 0)
            if failing:
                bad.append([path, len(numbers), failing])


def _norms_grid(store, units):

    grids = set()
    for unit in units:
        summary = _stored(store, "norms", unit, "sums")[1]
        grids.add((len(summary["t_breaks"]) - 1) * (len(summary["x_breaks"]) - 1))
    return grids.pop() if len(grids) == 1 else None


def _sums_of(store, stage):

    units = store.plan(stage)["units"]
    return units, [_stored(store, stage, unit, "sums")[0] for unit in units]


def _context(data, store):

    world = _joined(store)
    k = int(data.params["k"])
    inner, far = _ring_sets(world)
    return world, k, inner, far


def check_sums_k1(data, store):
    world, k, inner, far = _context(data, store)
    return _k1(world["J"], k, world["classes"], world["rings"], inner, far)


def check_sums_k2(data, store):
    world, k, inner, far = _context(data, store)
    return _k2(world["J"], k, world["classes"], world["rings"], inner, far)


def check_sums_k3(data, store):
    world, k, inner, far = _context(data, store)
    return _k3(world["J"], k, world["classes"], world["rings"], inner, far, len(data.params["m2_rows"]))


def check_sums_k4(data, store):
    world, k, inner, far = _context(data, store)
    nr = world["rings"]
    act_adjoint, act_force = _acting(data, world, k)
    bad, tested = _k4_faults(world["J"]["N"]["sums"], k, nr, inner, far, act_adjoint, act_force)
    far_active = [len([n for n in far if n in a]) for a in act_adjoint]
    return (k > 0 and tested > 0 and not bad, tested,
            dict(faults=len(bad), first=bad[:3], far_active=[min(far_active, default=0), max(far_active, default=0)]))


def check_sums_k5(data, store):
    world, k, inner, far = _context(data, store)
    return _k5(world["J"], k, world["classes"], world["rings"], inner, far)


def check_sums_k6(data, store):
    world, k, inner, far = _context(data, store)
    grids = {name: (len(world["parts"][name][0]["t_breaks"]) - 1, len(world["parts"][name][0]["x_breaks"]) - 1)
             for name in ("S", "H")}
    return _k6(world["J"], k, world["classes"], world["rings"], inner, far, grids)


WEIGHT_ERROR_PASSES = ("C", "T", "Q", "L", "D")


def check_sums_k7(data, store):
    world, k, inner, far = _context(data, store)
    holds, tested, detail = _k7(world["J"], k, world["classes"], world["rings"], inner, far, world["parts"]["C"][0])
    errors = {name: world["J"].get(name, {}).get("weight_error") for name in WEIGHT_ERROR_PASSES}
    not_positive = [name for name, value in errors.items() if not _positive(value)]
    detail = dict(detail, weight_error={name: repr(value) for name, value in errors.items()},
                  weight_error_not_positive=not_positive)
    return holds and not not_positive, tested + len(errors), detail


def check_sums_k8(data, store):
    k = int(data.params["k"])
    bad, tested = _summary_faults(store.summary("defect"), k)
    return k > 0 and tested > 0 and not bad, tested, dict(faults=bad)


def check_sums_k9(data, store):
    k = int(data.params["k"])
    n_sharp = int(data.params["rows_with_sharper_drift"])
    units, arrays = _sums_of(store, "adjoint")
    SA = None
    for a in arrays:
        SA = np.asarray(a["S"], dtype=float) if SA is None else SA + a["S"]
    n_units, n_arrays = _sums_of(store, "norms")
    TL = np.concatenate([np.asarray(a["tangent_l3"], dtype=float) for a in n_arrays], axis=0) if n_arrays else None
    columns = SA is not None and _adjoint_columns(SA, k, n_sharp)
    l3 = TL is not None and TL.ndim >= 1 and TL.shape[-1] >= k and TL.size > 0 and \
        bool(np.isfinite(TL[..., :k]).all() and (TL[..., :k] > 0).all())
    tested, bad, text = [], [], []
    norms = store.summary("norms")
    _summary_lists(norms, "norms", tested, bad, text)
    scalars = [key for key in _NORMS_SCALARS if not _positive(norms.get(key))]
    second = data.params.get("M_route") == "S0"
    grid = _norms_grid(store, n_units)
    shaped = (TL is not None and TL.ndim == 2 and TL.shape[1] == k + (1 if second else 0)
              and grid is not None and TL.shape[0] == grid)
    if second and not _positive(norms.get("gradWs_L3")):
        scalars.append("gradWs_L3")
    column_k = shaped and (not second or bool(np.isfinite(TL[:, k]).all() and (TL[:, k] > 0).all()))
    holds = bool(columns and l3 and column_k and tested and not bad and not text and not scalars and units
                 and n_units) and k > 0
    size = (0 if SA is None else k * len(_sum_columns()) + n_sharp) + (0 if TL is None else int(TL[..., :k].size)) + len(tested)
    detail = dict(adjoint_units=len(units), adjoint_shape=None if SA is None else list(SA.shape), columns=bool(columns),
                  norms_units=len(n_units), tangent_l3=None if TL is None else list(TL.shape), l3=bool(l3),
                  lists=len(tested), non_positive=bad[:3], text_lists=len(text), scalars_not_positive=scalars,
                  second_model=second, norms_grid_cells=grid, tangent_l3_shaped=bool(shaped),
                  second_model_column=bool(column_k) if second else None)
    return holds, size, detail


_CHECKS_SUMS = [("sums_k%d" % i, f) for i, f in enumerate(
    (check_sums_k1, check_sums_k2, check_sums_k3, check_sums_k4, check_sums_k5, check_sums_k6, check_sums_k7,
     check_sums_k8, check_sums_k9), 1)]


def _counted(check):

    def guarded(data, store):
        holds, count, detail = check(data, store)
        return bool(holds and count > 0), count, detail
    return guarded


CHECKS_BREAKS = [(name, _counted(check)) for name, check in _CHECKS_PARAMETERS + _CHECKS_PROJECTED + _CHECKS_SUMS]
FINITE_NORMAL = Fraction(1, 2 ** 1022)
FINITE_LOG2 = 1000.0


def finite_double(value):

    if isinstance(value, str):
        text = value.strip()
        if text.lower().lstrip("+-").startswith("0x"):
            return float.fromhex(text)
        return float(Fraction(text)) if "/" in text else float(text)
    return float(value)


def finite_decoded(x):

    if isinstance(x, list):
        return [finite_decoded(v) for v in x]
    if isinstance(x, str) and (x.lower().lstrip("+-").startswith("0x") or x.lower().lstrip("+-") in ("inf", "nan")):
        return finite_double(x)
    return x


def finite_geometry_faults(records):

    faults, tested, failed = [], 0, 0
    for r in records:
        tested += 1
        numbers = r[2:5]
        ok = len(numbers) == 3 and all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
                                       for v in numbers)
        if not ok:
            faults.append(r[0])
        failed += bool(r[1])
    return faults, tested, failed


def finite_geometry_records(store):

    records = []
    for unit in store.plan("geometries")["units"]:
        _, rec = _stored(store, "geometries", unit, "geometries")
        records += [finite_decoded(r) for r in rec["results"]]
    return records


def finite_not_finite(value, path=()):

    if isinstance(value, dict):
        return [p for key, item in value.items() for p in finite_not_finite(item, path + (key,))]
    if isinstance(value, (list, tuple)):
        return [p for i, item in enumerate(value) for p in finite_not_finite(item, path + (i,))]
    if isinstance(value, bool):
        return []
    if isinstance(value, (int, float)):
        return [] if math.isfinite(value) else [path]
    if isinstance(value, str):
        text = value.strip().lower().lstrip("+-")
        if text in ("nan", "inf", "infinity"):
            return [path]
        if text.startswith("0x") and "p" in text:
            try:
                return [] if math.isfinite(float.fromhex(value.strip())) else [path]
            except ValueError:
                return []
    return []


def finite_level_faults(summaries):

    faults, tested = [], 0
    for unit, summary in summaries:
        tested += 1
        found = finite_not_finite(summary)
        if found:
            faults.append([unit] + [list(map(str, p)) for p in found[:2]])
    return faults, tested


def finite_level_summaries(store):

    for unit in store.plan("conformity")["units"]:
        yield unit, _stored(store, "conformity", unit, "level")[1]


def check_geometryRecords(data, store):

    records = finite_geometry_records(store)
    faults, tested, failed = finite_geometry_faults(records)
    level_faults, levels = finite_level_faults(finite_level_summaries(store))
    finite = [r for r in records if r[0] not in faults]
    ok = tested > 0 and levels > 0 and not faults and not failed and not level_faults
    return ok, tested + levels, dict(records=tested, level_units=levels, faults=len(faults), first=faults[:5],
                                     with_failures=failed, level_faults=level_faults[:5],
                                     largest_radius=max([r[2] for r in finite] + [0.0]),
                                     largest_deviation=max([r[4] for r in finite] + [0.0]))


def finite_log2_bounds(ex, t_ends, x_ends, L0, rc):

    t = np.asarray(t_ends, dtype=np.float64)
    x = np.asarray(x_ends, dtype=np.float64)
    lt, ls = np.log2(t), np.log2(1 - t)
    ld = np.log2(L0 * L0 * t ** 2 + rc * rc * (1 - t) ** 2)
    tm = rc * rc / (L0 * L0 + rc * rc)
    if t[0] < tm < t[1]:
        ld = np.append(ld, math.log2(L0 * L0 * tm * tm + rc * rc * (1 - tm) ** 2))
    lq = np.log2(1 - x * x)
    p0, p1, p2 = ex[:, 0], ex[:, 1], ex[:, 2]
    p3 = np.round(2 * ex[:, 3])
    terms = [(np.minimum(p0 * lt[0], p0 * lt[1]), np.maximum(p0 * lt[0], p0 * lt[1])),
             (np.minimum(p1 * ls[0], p1 * ls[1]), np.maximum(p1 * ls[0], p1 * ls[1])),
             (np.minimum(-p2 * ld.min(), -p2 * ld.max()), np.maximum(-p2 * ld.min(), -p2 * ld.max()))]
    partial = (terms[0][0] + terms[1][0], terms[0][1] + terms[1][1])
    lower = partial[0] + terms[2][0]
    upper = partial[1] + terms[2][1]
    x_lower = np.minimum(p3 * lq[0] / 2, p3 * lq[1] / 2)
    x_upper = np.maximum(p3 * lq[0] / 2, p3 * lq[1] / 2)
    return terms + [partial, (lower, upper), (x_lower, x_upper), (lower + x_lower, upper + x_upper)]


def finite_factor_outside(ex, t_ends, x_ends, L0, rc):

    inside = np.ones(len(ex), dtype=bool)
    for low, high in finite_log2_bounds(ex, t_ends, x_ends, L0, rc):
        inside &= (low >= -FINITE_LOG2) & (high <= FINITE_LOG2)
    return int(np.count_nonzero(~inside))


def finite_node_ends(breaks, i, n):

    mid, half = (breaks[i] + breaks[i + 1]) / 2, (breaks[i + 1] - breaks[i]) / 2
    c = math.cos(math.pi / (2 * n))
    return mid - half * c, mid + half * c


def finite_factor_items(store):

    from ..driver.store import DONE
    stage = "bounds_second_model"
    for unit in store.plan(stage)["units"]:
        if not unit.startswith("rows-"):
            continue
        meta, summary = _stored(store, stage, unit, "cell_polynomials")
        summary = summary.get("summary", summary)
        L0, rc = finite_double(summary["L0"]), finite_double(summary["rc"])
        n_t, n_x = int(summary["Nt"]), int(summary["Nx"])
        tb, xb = np.asarray(meta["tb"], dtype=np.float64), np.asarray(meta["xb"], dtype=np.float64)
        with open(os.path.join(store.unit_dir(stage, unit), DONE)) as f:
            listed = json.load(f)
        rows = sorted(int(name[4:-4]) for name in listed if name.startswith("row_") and name.endswith(".npz"))
        for i in rows:
            arrays = _stored(store, stage, unit, "row_%d" % i)[0]
            t_ends = finite_node_ends(tb, i, n_t)
            for member, value in arrays.items():
                if member.endswith(":exponents"):
                    j = int(member.split(":")[0])
                    yield (unit, i, j, len(tb) - 1), np.asarray(value, dtype=np.float64).reshape(-1, 4), \
                        t_ends, finite_node_ends(xb, j, n_x), L0, rc


def check_divisionFactors(data, store):

    outside, tested, first, rows, radial = 0, 0, None, {}, set()
    for (unit, i, j, n_rows), ex, t_ends, x_ends, L0, rc in finite_factor_items(store):
        rows.setdefault(i, set()).add(unit)
        radial.add(n_rows)
        bad = finite_factor_outside(ex, t_ends, x_ends, L0, rc)
        tested += len(ex)
        outside += bad
        if bad and first is None:
            first = [unit, i, j]
    covered = len(radial) == 1 and sorted(rows) == list(range(next(iter(radial)))) \
        and all(len(units) == 1 for units in rows.values())
    ok = tested > 0 and outside == 0 and covered
    return ok, tested, dict(outside=outside, first=first, rows=len(rows), rows_cover_once=covered,
                            log2_limit=FINITE_LOG2)


def finite_tau_faults(rows, factors):

    faults, doubles, raised = [], [], []
    largest = Fraction(2 ** 1024)
    for n, v in enumerate(rows):
        d = finite_double(v)
        if not (math.isfinite(d) and FINITE_NORMAL <= Fraction(d) < largest):
            faults.append(["tau_rows_projected", n])
        else:
            doubles.append(Fraction(d))
    for cell, f in factors:
        d = finite_double(f)
        w = d * (1 + 2.0 ** -22)
        if not (math.isfinite(d) and FINITE_NORMAL <= Fraction(d) < largest):
            faults.append(["taufac", list(cell)])
        elif not (math.isfinite(w) and FINITE_NORMAL <= Fraction(w) < largest):
            faults.append(["raised taufac", list(cell)])
        else:
            raised.append(Fraction(w))
    if doubles and raised:
        if not min(doubles) * min(raised) >= FINITE_NORMAL:
            faults.append(["least product"])
        if not 2 * max(doubles) * max(raised) < largest:
            faults.append(["largest product"])
    return faults, len(rows) + 2 * len(factors), bool(doubles and raised)


def finite_tau_inputs(data):

    rows = list(data.params["tau_rows_projected"])
    factors = [(cell, entry["taufac"]) for cell, entry in sorted(data.cells()["cells"].items())]
    return rows, factors


def check_tauNormal(data, store):

    rows, factors = finite_tau_inputs(data)
    faults, tested, both = finite_tau_faults(rows, factors)
    plain = data.params.get("tau_rows")
    same = None if plain is None else [finite_double(v) for v in plain] == [finite_double(v) for v in rows]
    return both and not faults, tested, dict(rows=len(rows), cells=len(factors), faults=faults[:5],
                                             least_row=min(map(finite_double, rows), default=None),
                                             least_factor=min((finite_double(f) for _, f in factors), default=None),
                                             equal_to_tau_rows=same)


CHECKS_FINITE = [("recordsFinite", check_geometryRecords),
                   ("divisionFactors", check_divisionFactors), ("tauNormal", check_tauNormal)]


DEGREE_MAX = 12
SCALARS = 18


def _within(out, expected):

    faults = [name for name in expected
              if name not in out or out[name].get("within") is not True]
    faults += [name for name in out if name not in expected]
    count = sum(1 for name in expected if name in out)
    ok = count == SCALARS and len(expected) == SCALARS and not faults
    return ok, count, {"faults": faults[:5],
                       "values": {name: [out[name].get("computed"), out[name].get("stated")]
                                  for name in expected if name in out}}


def paper(data, store):

    from . import side_conditions
    out = side_conditions.paper_scalars(SimpleNamespace(data=data, store=store, params=data.params))
    return out, [name for _, name in side_conditions.PAPER_SCALARS]


def check_paperScalars_within(data, store):

    out, expected = paper(data, store)
    return _within(out, expected)


def _splines(wf):

    found = []
    for j, piece in enumerate(wf["pieces"]):
        found += [("eps", j, piece["eps"]), ("mu", j, piece["mu"])]
    for family in ("th", "vp"):
        found += [(family, list(key), g) for key, g in sorted(wf[family].items())]
    return found


def integer(v, default):

    if isinstance(v, bool) or v is None:
        return default
    if isinstance(v, float):
        return int(v) if math.isfinite(v) and v.is_integer() else default
    try:
        return operator.index(v)
    except TypeError:
        return default


def _degrees(wf):

    splines = _splines(wf)
    faults = [[family, where, repr(g.get("d"))] for family, where, g in splines
              if not (1 <= integer(g.get("d"), 0) <= DEGREE_MAX)]
    degrees = Counter(str(g.get("d")) for _, _, g in splines)
    return bool(splines) and not faults, len(splines), {"degrees": dict(degrees), "bound": DEGREE_MAX,
                                                       "faults": faults[:5]}


def check_weightDegrees_le(data, store):

    return _degrees(data.weight_functions())


def pressure(fields):

    count, faults = 0, []
    for name, scalars in fields:
        for sc in scalars:
            if sc["name"] != "pressure" or sum(sc["key"]) == 0:
                continue
            count += 1
            if not (sc["e"][0] >= 1 and sc["kq"] >= 1):
                faults.append([name, list(sc["key"]), list(sc["e"]), sc["kq"]])
    return count > 0 and not faults, count, {"faults": faults[:5], "faulty": len(faults)}


def _fields(data):

    return [(name, data.field_index(name)["scalars"]) for name in data.field_names()]


def check_pressureOrders(data, store):

    return pressure(_fields(data))


CHECKS_SCALARS = [("paperScalars_within", check_paperScalars_within), ("weightDegrees_le", check_weightDegrees_le),
                ("pressureOrders", check_pressureOrders)]


MODELS_DEGREE_MAX = 100
MODELS_LEADING = {"W": 3, "O": 3, "S": 9, "G": 9}


def models_shapes(data):

    from ..data.read import COUNT, _harmonic, _opened, cell_name
    for cell in sorted(data.cells()["cells"]):
        path = _opened(data.root, data._path(COUNT, "models", cell_name(cell) + ".npz"))
        with np.load(path, allow_pickle=False) as archive:
            shapes = [(member, _harmonic(member)[0], _member_shape(archive, member))
                      for member in archive.files if member != "harmonics"]
        yield cell, shapes


def models_verdict(items):

    faults, cells, members, largest, kinds = [], 0, 0, None, Counter()
    for cell, shapes in items:
        cells += 1
        sizes = set()
        if not shapes:
            faults.append([list(cell), "no member"])
        for member, kind, shape in shapes:
            members += 1
            kinds[kind] += 1
            lead = MODELS_LEADING.get(kind)
            if (lead is None or len(shape) < 3 or shape[-1] != shape[-2] or shape[-1] < 1
                    or int(np.prod(shape[:-2])) != lead):
                faults.append([list(cell), member, list(shape)])
                continue
            sizes.add(int(shape[-1]))
        if len(sizes) > 1:
            faults.append([list(cell), "sizes", sorted(sizes)])
        for size in sizes:
            largest = size if largest is None else max(largest, size)
            if not size - 1 <= MODELS_DEGREE_MAX:
                faults.append([list(cell), "degree", size - 1])
    return cells > 0 and members > 0 and not faults, members, {
        "cells": cells, "members": members, "kinds": dict(kinds), "largest_size": largest, "bound": MODELS_DEGREE_MAX,
        "faults": len(faults), "first_faults": faults[:5]}


def check_modelDegrees(data, store):

    return models_verdict(models_shapes(data))


SPANS_BITS = 1023
SPANS_SPLINES = 10


def spans_key(table, a, b):

    for key in ((a, b), "%d,%d" % (a, b), "%d%d" % (a, b)):
        if key in table:
            return table[key]
    raise KeyError((a, b))


def spans_splines(wf):

    found = [("eps", wf["pieces"][0]["eps"], 1), ("mu", wf["pieces"][0]["mu"], 1)]
    for family in ("th", "vp"):
        for a in (0, 1):
            for b in (0, 1):
                found.append(("%s%d%d" % (family, a, b), spans_key(wf[family], a, b), 2))
    return found


def spans_of(knots, breaks):

    return np.searchsorted(knots, (breaks[:-1] + breaks[1:]) / 2, side="right") - 1


def spans_hold(knots, breaks, mu):

    mu = np.asarray(mu)
    if len(mu) == 0 or (mu < 0).any() or (mu + 1 >= len(knots)).any():
        return False
    return bool(np.all(knots[mu] <= breaks[:-1]) and np.all(breaks[1:] <= knots[mu + 1]))


def spans_scan(breaks):

    mid = (breaks[:-1] + breaks[1:]) / 2
    return len(breaks) >= 2 and bool(np.all(breaks[:-1] <= mid) and np.all(mid < breaks[1:]))


def spans_weights(knots, deg, breaks, mu):

    from flint import fmpq

    from ..bounds.bernstein import blossom

    def q(v):
        return fmpq(*float(v).as_integer_ratio())

    kq = [q(v) for v in knots]
    largest, ok, rows = 0, True, 0
    for cell, span in enumerate(mu):
        a, b = q(breaks[cell]), q(breaks[cell + 1])
        for j in range(deg + 1):
            w = blossom(kq, deg, int(span), [a] * (deg - j) + [b] * j)
            rows += 1
            if sum(w) != 1:
                ok = False
            for x in w:
                if x < 0:
                    ok = False
                largest = max(largest, int(x.p).bit_length(), int(x.q).bit_length())
    return ok and largest < SPANS_BITS, largest, rows


def spans_inputs(data, store):

    arrays = _stored(store, "bounds_second_model", "all", "potentials")[0]
    return (spans_splines(data.weight_functions()), np.asarray(arrays["t_grid"], dtype=float),
            np.asarray(arrays["x_grid"], dtype=float))


def spans_verdict(splines, BT, BX, weights=None):

    weights = weights or spans_weights
    span_faults, weight_faults, tests, cells, rows, largest = [], [], 0, 0, 0, 0
    for name, g, strip in splines:
        d = g["d"]
        if not (type(d) is int and d >= 1):
            span_faults.append([name, "degree", repr(d)])
            continue
        for axis, knots, B in (("t", np.asarray(g["KT"], dtype=float), BT), ("x", np.asarray(g["KX"], dtype=float), BX)):
            variants = [(knots, d), (knots[1:-1], d - 1)] + ([(knots[2:-2], d - 2)] if strip == 2 else [])
            for v, (kn, dg) in enumerate(variants):
                tests += 1
                mu = spans_of(kn, B)
                cells += len(mu)
                if not spans_hold(kn, B, mu):
                    span_faults.append([name, axis, v])
                    continue
                ok, big, n = weights(kn, dg, B, mu)
                rows += n
                largest = max(largest, big)
                if not ok:
                    weight_faults.append([name, axis, v, big])
    scan = spans_scan(BT) and spans_scan(BX)
    holds = len(splines) == SPANS_SPLINES and tests > 0 and scan and not span_faults and not weight_faults
    return holds, cells, {
        "splines": len(splines), "tests": tests, "cells": cells, "weight_rows": rows, "largest_bits": largest,
        "scan": scan, "span_faults": span_faults[:5], "weight_faults": weight_faults[:5],
        "least_gap_t": float(np.diff(BT).min()) if len(BT) > 1 else None,
        "least_gap_x": float(np.diff(BX).min()) if len(BX) > 1 else None}


def check_weightSpans(data, store):

    return spans_verdict(*spans_inputs(data, store))


CHECKS_MODELS = [("modelDegrees", check_modelDegrees), ("weightSpans", check_weightSpans)]


CHECKS = CHECKS_HOLDS + CHECKS_BREAKS + [(name, _counted(check))
                                             for name, check in CHECKS_FINITE + CHECKS_SCALARS + CHECKS_MODELS]

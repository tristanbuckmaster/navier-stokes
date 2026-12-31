















import math
from fractions import Fraction

import numpy as np

from nsorbit.data import require
from nsorbit.data.exact import rational_value as read_exact


NOT_FINITE = ("nan", "+nan", "-nan", "inf", "+inf", "-inf", "infinity", "+infinity", "-infinity")


def require_finite(values, what):

    require(all(bool(np.isfinite(np.asarray(v)).all()) for v in values), what + ": a number that is not finite")


def exact(value):

    if isinstance(value, Fraction):
        return value
    return read_exact(value)






def _check_mesh(space, radial):

    _, breaks, nl, p, scales = space
    b = np.asarray(breaks, dtype=float)
    s = np.asarray(scales, dtype=float)
    h = np.diff(b) / 2
    require(p + nl - 2 <= 48, "field data: degree of a basis above 48")
    require(bool(np.all(h <= 10 * np.minimum(s[1:], s[:-1]))),
            "field data: a half width exceeds ten times the scale of an end")
    if radial:

        near_ends = np.minimum(b[1:] * (1 - b[:-1]), 0.25)
        require(bool(np.all(near_ends <= 200 * h)) and b[1] >= 1e-3 and 1 - b[-2] >= 1e-5,
                "field data: a radial cell is too narrow for its distance to t = 0 or t = 1")
    else:
        require(bool(np.all(h >= 2e-4)),
                "field data: an angular cell of half width below 2e-4")


def _largest_modulus(parts):
    return float(np.max(np.abs(parts))) if parts.size else 0.0


def field_data_size(index, values):

    scalars = index["scalars"]
    spaces = index["spaces"]
    require(len({tuple(scalar["key"]) for scalar in scalars}) <= 2000,
            "field data: more than 2000 harmonics")
    require(3 <= index["m"] <= 20 and 0 < index["beta_c"] <= 40
            and 10 <= index["L0"] <= 100 and 10 <= index["rc"] <= 200,
            "field data: m, beta_c, L0 or r_c out of range")
    largest = 0.0
    for scalar in scalars:
        j1, j2 = scalar["key"]
        require(max(abs(j1), abs(j2)) <= 100, "field data: a harmonic index above 100")
        start = scalar["start"]
        coefficients = values[start:start + scalar["count"]]
        require_finite([coefficients], "field data")
        largest = max(largest, _largest_modulus(coefficients.real),
                      _largest_modulus(coefficients.imag))
        require(max(scalar["e"]) <= 4 and max(scalar["kx"], scalar["kq"]) <= 2,
                "field data: a prefactor exponent out of range")
        for space_index, radial in ((scalar["t_space"], True), (scalar["x_space"], False)):
            space = spaces[space_index]
            if space[0] == "hs":
                _check_mesh(space, radial)
    require(largest <= 5e5, "field data: a coefficient above 5e5")
    return largest


def smallest_accumulated_radius(parts):

    totals = {}
    for part in parts:
        for key, radius in part.items():
            totals[key] = totals.get(key, 0) + np.asarray(radius, dtype=float)
    require(len(totals) > 0, "accumulated radii: no accumulated radii")
    require_finite(totals.values(), "accumulated radii")
    smallest = min(float(np.min(total)) for total in totals.values())
    require(smallest >= 1e-30, "accumulated radii: an accumulated radius below 1e-30")
    return smallest


def check_tangent_suprema(U_sup):
    require(max(exact(v) for v in U_sup) <= 10 ** 10,
            "tangent suprema: a supremum of a tangent above 1e10")


def _is_number(value):

    if isinstance(value, bool):
        return False
    if isinstance(value, float):
        require(math.isfinite(value), "summary numbers: a number that is not finite")
        return True
    if isinstance(value, int):
        return True
    if isinstance(value, str):
        require(value.strip().lower() not in NOT_FINITE, "summary numbers: a number that is not finite")
        try:
            read_exact(value)
        except (ValueError, ZeroDivisionError):
            return False
        return True
    return False


def recorded_numbers(summary, skip, path=()):

    if isinstance(summary, dict):
        found = []
        for key, value in summary.items():
            if key not in skip:
                found += recorded_numbers(value, skip, path + (key,))
        return found
    if isinstance(summary, list):
        found = []
        for position, value in enumerate(summary):
            found += recorded_numbers(value, skip, path + (position,))
        return found
    if _is_number(summary):
        return [(path, Fraction(exact(summary)))]
    return []


def check_magnitudes(numbers):

    nonzero = [(path, v) for path, v in numbers if v != 0]
    lowest, highest = Fraction(1, 10 ** 100), Fraction(10 ** 100)
    outside = [(path, v) for path, v in nonzero if not (lowest <= abs(v) <= highest)]
    require(not outside, "summary numbers: a bound or radius outside [1e-100, 1e100]: %s"
            % ([(path, float(v)) for path, v in outside[:3]],))
    return len(nonzero), float(min(abs(v) for _, v in nonzero))


def check_rule_parameters(kappa_radius, d_a, lambda_bar, radius, breaks_t, breaks_x):
    require(exact(kappa_radius) <= 1, "rule parameters: radius of the ball for kappa above 1")
    require(all(abs(exact(v)) <= 1 for v in d_a), "rule parameters: a derivative of a above 1")
    require(all(abs(exact(v)) <= 10 for row in lambda_bar for v in row),
            "rule parameters: a coefficient of lambda_bar above 10")
    require(len(radius) <= 100, "rule parameters: more than 100 directions of the box")
    require(all(len(b) >= 2 and all(math.isfinite(v) for v in b) and b[0] == 0 and b[-1] == 1
                and all(u < v for u, v in zip(b, b[1:])) for b in (breaks_t, breaks_x)),
            "rule parameters: breaks of the common grid finite, from 0 to 1 and strictly increasing")
    require(breaks_t[1] >= 1e-3 and 1 - breaks_t[-2] >= 1e-5 and 1 - breaks_x[-2] >= 4e-4
            and len(breaks_t) <= 300 and len(breaks_x) <= 100,
            "rule parameters: breaks of the common grid out of range")






FACTOR = 1 + 1e-9


def upper(ball):

    hi, lo, rad = ball
    return float(np.max(np.abs(hi) + np.abs(lo) + rad))


def lower(ball):

    hi, lo, rad = ball
    return float(np.min(hi - np.abs(lo) - rad))


def _low(ball):
    return lower(ball) / FACTOR


def _up(ball):
    return upper(ball) * FACTOR


def factor_sizes(*, radial_weights, angular_weights, tables, radial_nodes, nodes_per_side,
                 n_t_cells, n_x_cells, last_x_cell, last_rule_node, keys, coefficient_max,
                 n_fields):

    N = nodes_per_side
    a, b = last_x_cell
    end = b if b < 1 else a
    require_finite([part for ball in list(radial_weights) + list(angular_weights) + list(tables) for part in ball]
                   + [radial_nodes, coefficient_max, last_rule_node], "factor sizes")
    radial_min = min(_low(w) for w in radial_weights)
    angular_min = min(_low(w) for w in angular_weights)
    return {
        "weight_min_radial": radial_min,
        "weight_min_angular": angular_min,
        "weight_min": radial_min * angular_min / FACTOR,
        "cell_nodes": N * N,
        "cells": n_t_cells * n_x_cells,
        "weight": max(_up(w) for w in radial_weights)
        * max(_up(w) for w in angular_weights) * FACTOR,
        "table": max(_up(t) for t in tables),
        "coefficient": coefficient_max * FACTOR,
        "r_max": float(np.max(radial_nodes)) * FACTOR,
        "r_inv": float(1 / np.min(radial_nodes)) * FACTOR,
        "inverse_q": 1 / ((1 - end) * (1 - last_rule_node)) * 2,
        "nodes": n_t_cells * n_x_cells * N * N,
        "keys": len(keys),
        "key_max": int(np.max(np.abs(np.asarray(keys)))),
        "fields": n_fields,
    }


def check_factor_sizes(x, *, m, beta, kappa_bound):
    require(x["weight_min_radial"] > 0 and x["weight_min_angular"] > 0,
            "factor sizes: a least radial or angular weight not positive")
    require(1e-30 <= x["weight_min"] and x["weight"] <= 1e60,
            "factor sizes: weights outside [1e-30, 1e60]")
    require(x["cell_nodes"] <= 1e4 and x["cells"] <= 1e5 and x["nodes"] <= 1e9,
            "factor sizes: too many nodes or cells")
    require(x["table"] <= 4e19 and x["coefficient"] <= 1e4,
            "factor sizes: a table entry above 4e19 or a coefficient above 1e4")
    require(x["r_max"] <= 1e14 and x["r_inv"] <= 1e4 and x["inverse_q"] <= 1e8,
            "factor sizes: r, 1/r or 1/q at a node out of range")
    require(x["keys"] <= 2e3 and x["key_max"] <= 100 and x["fields"] <= 1e3,
            "factor sizes: too many harmonics or fields")
    require(m <= 50 and abs(Fraction(beta)) + Fraction(kappa_bound) <= 49,
            "factor sizes: m above 50 or |beta| + K_b above 49")


def check_adjoint_parameters(couplings, rho, radius):
    require(max(abs(c) for row in couplings for c in row) <= 1e3,
            "factor sizes: a coupling above 1e3")
    rho = [exact(v) for v in rho]
    radius = [exact(v) for v in radius]
    smallest = Fraction(1, 10 ** 12)
    require(all(smallest <= v <= 1 for v in rho + radius),
            "factor sizes: rho_i or r_i outside [1e-12, 1]")
    require(all(r_i * r_i <= 1000 * rho_i for rho_i, r_i in zip(rho, radius)),
            "factor sizes: r_i^2 above 1e3 rho_i")
    require(len(radius) <= 1000, "factor sizes: more than 1000 directions")






NOT_BOUNDS = ("rechecked_cells", "float64_products", "n_rechecked", "passed")
PAIRINGS = ("pair_F0", "pair_Fe", "pair_b")


def defect_bounds(summary):

    found = []
    for key, value in summary.items():
        if key in NOT_BOUNDS:
            continue
        if key == "pair_F0":
            radii = [entry[1] for entry in value]
        elif key in PAIRINGS:
            radii = [entry[1] for row in value for entry in row]
        elif key == "m2":
            radii = [entry[2][1] for row in value for entry in row]
        else:
            found += recorded_numbers(value, (), (key,))
            continue
        found += recorded_numbers(radii, (), (key,))
    return found


def units(ctx):
    return ["round_off", "adjoint_sizes"]


def _round_off(ctx):
    from nsorbit.defect.defect import PARTS, _read_part
    P = ctx.params
    k = P["k"]
    names = (["state", "surrogate"]
             + [f"tangent_{i:02d}" for i in range(1, k + 1)]
             + [f"force_{i:02d}" for i in range(1, k + 1)]
             + [f"adjoint_{i:02d}" for i in range(1, k + 1)])
    largest = max(field_data_size(ctx.data.field_index(name), ctx.data.field_entries(name)[2])
                  for name in names)
    smallest_radius = {}
    for sweep in ("C", "T", "Q", "L"):
        parts = []
        for i in range(PARTS):
            pairings = _read_part(ctx, f"{sweep}.{i}")["pairings"]
            parts.append({key: entry[1] for key, entry in pairings.items() if key != "weight_error"})
        smallest_radius[sweep] = smallest_accumulated_radius(parts)
    defect = ctx.store.summary("defect")
    second = ctx.store.summary("second_model")
    check_tangent_suprema(defect["U_sup"])
    counts = {
        "defect": check_magnitudes(defect_bounds(defect)),
        "second_model": check_magnitudes(recorded_numbers(second, ())),
    }
    check_rule_parameters(P["kappa_bound"], P["d_a"], P["lambda_bar"] + [P["lambda_bar_0"]],
                          P["radius"], P["breaks_t"], P["breaks_x"])
    return {"largest_coefficient": largest, "files": len(names),
            "smallest_radius": smallest_radius, "numbers": counts}


def _adjoint_sizes(ctx):
    from nsorbit.adjoint import adjoint_defect, adjoint_stage, norms, norms_stage
    from nsorbit.orbit.cell_grid import radial_node_values
    from nsorbit.orbit.tables import (angular_weights_on_cell, basis_table_on_cell, gauss_nodes,
                                      radial_weights_on_cell)
    P = ctx.params
    sizes = {}
    for name, module in (("adjoint", adjoint_defect), ("norms", norms)):
        if name == "adjoint":
            D = adjoint_stage.inputs(ctx)
        else:
            D = norms_stage.inputs(ctx)[0]
        D = dict(D, radius=[Fraction(1)] * len(D["radius"]), dbeta=[Fraction(1)] * len(D["dbeta"]))
        grid = module.prepare(dict(D))["grid"]

        def values_of(fn):
            return [value for (f, arg), value in grid.jobs.items() if f is fn]

        N = max(arg[2] for (f, arg) in grid.jobs
                if f is radial_weights_on_cell or f is angular_weights_on_cell)
        fields = [D["base_state"]] + D["tangents"]
        if name == "adjoint":
            fields += D["adjoints"] + D["pins"] + D["potentials"] + D["potential_pressures"]
        else:
            fields += D["test_fields"]
        maxima = [float(g.host[3].abs().max()) for F in fields for g in F["families"].values() if g.n > 0]
        require_finite(maxima, "factor sizes")
        coefficient_max = max(maxima)
        x = factor_sizes(
            radial_weights=[value[0] for value in values_of(radial_weights_on_cell)],
            angular_weights=[value[0] for value in values_of(angular_weights_on_cell)],
            tables=values_of(basis_table_on_cell),
            radial_nodes=np.concatenate([value["r"][0] for value in values_of(radial_node_values)]),
            nodes_per_side=N,
            n_t_cells=len(grid.t_cells),
            n_x_cells=len(grid.x_cells),
            last_x_cell=grid.x_cells[-1],
            last_rule_node=float(gauss_nodes(0.0, 1.0, N)[0][-1].mid()),
            keys=grid.keys,
            coefficient_max=coefficient_max,
            n_fields=len(fields),
        )
        check_factor_sizes(x, m=grid.par["m"], beta=grid.par["beta"],
                           kappa_bound=P["kappa_bound_adjoint"])
        sizes[name] = x
    check_adjoint_parameters(P["c_pins"], P["rho_shape"], P["radius"])
    return sizes


_UNITS = {"round_off": _round_off, "adjoint_sizes": _adjoint_sizes}


def run(ctx, unit):
    ctx.store.put(unit, summary=_UNITS[unit](ctx))


def merge(ctx):
    result = {unit: ctx.store.get("ranges", unit, unit)[1] for unit in units(ctx)}
    result["floor"] = Fraction(1, 10 ** 20)
    result["passed"] = True
    return result

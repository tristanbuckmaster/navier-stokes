








from fractions import Fraction

import numpy as np

from ..arith.checks import require
from .exact import rational_value
from .field_guards import check_cutoff_support, check_orders
from .read import (
    basis_size,
    check_cutoff,
    dense_block,
    field_constants,
    field_index,
    full_domain,
    vanishing_order_at_origin,
)

VELOCITY = ("u_r", "u_theta", "psi", "omega", "swirl")


SMALLEST_DECAY = {"force": 2, "generator": 3, "adjoint": 3}

SUPPORTED_ROLES = ("force", "generator", "adjoint")

PRESSURE = "pressure"


def field_names(k):

    names = [("state", "state"), ("surrogate", "surrogate")]
    for role in ("tangent", "force", "generator", "adjoint"):
        for i in range(1, k + 1):
            names.append((f"{role}_{i:02d}", role))
    return names


def _cutoff_key(chi):
    if chi is None:
        return None
    return (tuple(chi["knots"]), chi["degree"], tuple(chi["coefficients"]))


def _support_end(t_space, rows):

    if len(rows) == 0:
        return 0.0
    last_row = int(np.max(rows))
    require(t_space[0] == "hs",
            "a scalar of a force, a generator or an adjoint is piecewise polynomial in t")
    breaks = t_space[1]
    stride = t_space[3] - 1
    return float(breaks[min(last_row // stride + 1, len(breaks) - 1)])


def _origin_conventions(key, name, scalar):

    if key[0] + key[1] != 0:
        return
    e0 = scalar["e"][0]
    kx = scalar["kx"]
    kq = scalar["kq"]
    v = vanishing_order_at_origin(scalar)
    x_space = scalar["x_space"]
    if name == "psi":
        if x_space[0] != "hs":
            require(e0 == 1 and kx == 1 and kq == 0, "the term alpha x g(t) of psi")
        else:
            require(e0 + v >= 2, "psi vanishes like t^2 at the origin")
    elif name == PRESSURE and e0 + v == 0:
        require(kx == 0 and kq == 0,
                "a pressure that does not vanish at the origin has kx = kq = 0")
        n = basis_size(x_space)
        at_origin = dense_block(scalar, slice(0, 1), slice(0, n))[0]
        if x_space[0] == "hs":
            stride = x_space[3] - 1
            is_node = [1 if c % stride == 0 else 0 for c in range(n)]
        else:
            is_node = [1] * n

        require(all(at_origin[c] == at_origin[0] * is_node[c] for c in range(n)),
                "the pressure at t = 0 is constant in x")


def check_field(root, name, role):

    index = field_index(root, name)
    require(all(np.isfinite(index[c]) for c in ("L0", "rc", "beta_c")),
            "L0, r_c, beta_c are finite")

    chi = index["chi_m"]
    if chi is not None:
        check_cutoff(chi)
        constants = field_constants(root)
        require(name not in constants["fields_without"],
                "a field without the radius R_m carries no cut-off")
        check_cutoff_support(chi, constants["Rm"], index["L0"])

    names_at_key = {}
    for entry in index["scalars"]:
        names_at_key.setdefault(tuple(entry["key"]), set()).add(entry["name"])
    require(all(not {"omega", "swirl"} <= names for names in names_at_key.values()),
            "a key carries omega or swirl, not both")

    fields = full_domain(root, name)
    check_orders(fields)

    t_end = 0.0
    j_max = 0
    decay = 99
    for key, scalars_by_name in fields.items():
        j_max = max(j_max, abs(key[0]), abs(key[1]))
        for scalar_name, scalars in scalars_by_name.items():
            for scalar in scalars:
                _origin_conventions(key, scalar_name, scalar)
                if scalar_name in VELOCITY:
                    decay = min(decay, scalar["e"][1] - (1 if scalar_name == "omega" else 0))
                if role in ("force", "generator") or (role == "adjoint" and scalar["w"] != 0):
                    t_end = max(t_end, _support_end(scalar["t_space"], scalar["rows"]))

    if role in SMALLEST_DECAY:
        require(decay >= SMALLEST_DECAY[role],
                "the decay of a force (e_1 >= 2), a generator or an adjoint (e_1 >= 3)")

    return dict(name=name, role=role, m=index["m"], L0=index["L0"], rc=index["rc"],
                beta_c=index["beta_c"], chi_m=chi, t_end=t_end, j_max=j_max, passed=True)


def check_rounding():

    half_ulp = 2.0 ** -53
    require(np.finfo(np.float64).nmant == 52
            and 1.0 + half_ulp == 1.0
            and 1.0 + 3 * half_ulp == 1.0 + 2.0 ** -51,
            "doubles round to nearest, ties to even")


def combine(results, R_m, d_a):

    check_rounding()
    state = results[0]
    require(state["role"] == "state", "the first result is that of the state")

    def constants_of(result):
        return (result["m"], result["L0"], result["rc"], result["beta_c"],
                _cutoff_key(result["chi_m"]))

    for result in results:
        require(constants_of(result) == constants_of(state)
                or (result["role"] == "surrogate" and result["m"] == state["m"]),
                "one set of constants m, L0, r_c, beta_c, chi_m in all files (the surrogate: the same m)")

    if any(Fraction(derivative) != 0 for derivative in d_a):
        require(all(result["chi_m"] is not None for result in results
                    if result["role"] in ("state", "tangent")),
                "a(q) moves: the state and the tangents carry chi_m")


    R = Fraction(R_m)
    L0 = rational_value(state["L0"])
    t_m = R / (R + L0)

    chi = state["chi_m"]
    if chi is not None:
        t_chi = min(rational_value(knot)
                    for knot, coefficient in zip(chi["knots"], chi["coefficients"])
                    if rational_value(coefficient) != 0)
        require(t_m <= t_chi, "chi_m vanishes for r <= R_m")
        t_m = t_chi

    t_b = Fraction(0)
    j_b = 0
    for result in results:
        if result["role"] in SUPPORTED_ROLES:
            t_support = rational_value(result["t_end"])
            require(t_support <= t_m, "the support lies in r <= R_m")
            if result["role"] == "force":
                t_b = max(t_b, t_support)
                j_b = max(j_b, result["j_max"])

    require(state["m"] >= 3 and L0 > 0 and rational_value(state["rc"]) > 0,
            "m >= 3, L0 > 0, r_c > 0")

    return dict(m=state["m"], beta_c=state["beta_c"], largest_force_mode=j_b,
                r_b=L0 * t_b / (1 - t_b))


def units(ctx):
    return [name for name, _ in field_names(ctx.params["k"])]


def run(ctx, unit):
    role = dict(field_names(ctx.params["k"]))[unit]
    ctx.store.put("field", summary=check_field(ctx.data.root, unit, role))


def merge(ctx):

    k = ctx.params["k"]
    require(k >= 1, "k >= 1: the data carry at least one tangent, force, generator and adjoint")
    names = [name for name, _ in field_names(k)]
    results = []
    for name in names:
        try:
            result = ctx.store.get("format", name, "field")[1]
        except FileNotFoundError:
            result = None
        require(result is not None, f"field {name}: no stored result")
        require(result.get("name") == name and result.get("passed") is True,
                f"field {name}: the stored result is not a passed test of this field")
        results.append(result)
    summary = combine(results, ctx.params["R_m"], ctx.params["d_a"])
    return dict(summary, forces=k, generators=k, fields=names, passed=True)








import dataclasses
import math
from fractions import Fraction as Q

import numpy as np

from ..data import require


PI_BELOW = Q(314159265358979, 10 ** 14)
SHIFT_MAX = 1e-15
RETRY_FACTOR = 10 ** 4
ENVELOPE_MARGIN = Q(1, 2 ** 19)
LEAF_SWITCHES_OFF = ("fixtr", "nout", "nox", "win")
COVER_TEST = "cover of the (M3) labels"
PER_BLOCK_OPTIONS = ("dc", "dp3", "elc", "ldc", "lp3", "lsp", "p3r", "pd3", "tlo")
NO_SUCH_OPTIONS = ("tls", "okcode", "elv", "wts")


def _admitted(name, value) -> bool:



    from ..cells.leaf_setup import FIXED, NUMERIC_FIXED
    fixed = dict(FIXED)
    if value is None:
        return True
    if name not in fixed:
        return value in ("", 0) and value is not False
    if name in NUMERIC_FIXED:
        try:
            return float(value) == float(fixed[name])
        except (TypeError, ValueError):
            return False
    return str(value) == fixed[name]


def finite(value):

    return (type(value) is int or type(value) is float) and math.isfinite(value)


def check_final_system(final, index_summary):

    require(all(finite(final.get(name)) for name in ("sur", "delta", "sur_complex", "eps")),
            "final system: residuals, shift and eps are finite numbers")
    delta = final["delta"]
    require(0 < delta <= SHIFT_MAX, "final system: 0 < shift <= 1e-15")
    require(0 <= final["sur"] < RETRY_FACTOR * delta and 0 <= final["sur_complex"] < RETRY_FACTOR * delta,
            "final system: residual below 1e4 times the shift")
    require(final["eps"] == 0, "final system: no charge eps is taken off the free columns")
    require(type(final.get("map_checked")) is int and final["map_checked"] > 0,
            "final system: the identification of the partner modes was tested")
    require(final.get("trees_checked") is True, "final system: every tree was tested")
    require(index_summary["outcome"] == "PASS", "index data: every index test passed")
    require(final["outcome"] == "PASS", "final system: the sweep passed")
    require(final["n_neg"] == final["b"] == final["b_index"] == index_summary["b"],
            "count: n_- = b (the number of negative directions equals the dimension of the free space)")
    require(final["index_consistent"] is True and final["global_leaf"] is True,
            "count: the keys of the final system are those of the index tests, and the global leaf is added once")


def check_constants(params, form, info, dc_first_block, l_star):

    c_form = Q(form.get("c", "0"))
    w0 = Q(form.get("w0", "0"))
    tau = Q(params.get("tau") or params["tau_nominal"])
    dc = Q(str(info.get("dc", 0)))
    c_low = c_form - dc
    c = Q(params.get("c") or c_low)
    require(dc == dc_first_block >= 0, "constants: the raise of c is that of block 0 and not negative")
    require(c_low == Q(params.get("c_low") or c_form), "constants: c_low = c_form - dc")
    require(0 < c <= c_low <= c_form == Q(params["c_form"]), "constants: 0 < c <= c_low <= c_form")
    require(w0 == Q(params["w0"]), "constants: w0 of the leaves = w0")
    require(0 < Q(form.get("tau", 0)) <= Q(params["tau_nominal"]) <= tau,
            "constants: 0 < tau of the leaves <= nominal tau <= tau")
    require(int(form.get("ls", -1)) == l_star == int(params["l_star"]), "constants: last block l_* of the leaves")
    from ..cells.leaf_setup import leaf_options
    leaf_options(form)

    require(_admitted("s", form.get("s", "1")) and all(_admitted(name, form.get(name)) for name in LEAF_SWITCHES_OFF),
            "constants: the leaves are formed with the plain options")
    return dict(c=c, c_low=c_low, c_form=c_form, dc=dc, w0=w0, tau=tau)


def shared_options(options):

    return {name: value for name, value in options.items() if name not in PER_BLOCK_OPTIONS}


def check_block_runs(runs, c_form, w0, tau_nominal, l_star):

    require(len(runs) > 0 and runs[0]["first"] == 0, "options: the runs of blocks start at block 0")
    shared_with_block_0 = shared_options(runs[0]["options"])
    for run in runs:
        options = run["options"]
        label = "options of blocks %s..%s" % (run["first"], run["last"])
        require(Q(options["c"]) == c_form and Q(options["w0"]) == w0 and int(options["ls"]) == l_star
                and 0 < Q(options["tau"]) <= tau_nominal,
                label + ": c, w0, l_* of the theorem and tau <= the nominal tau")
        require(shared_options(options) == shared_with_block_0,
                label + ": equal to those of block 0 outside the per-block options")
        require(not any(name in options and not _admitted(name, options[name]) for name in NO_SUCH_OPTIONS),
                label + ": no option outside the method (absent or empty, or at the value the leaves fix for it)")
        if run["hold_folders"] == 0 and run["port_folders"] == 0:
            require(not any(name in options for name in PER_BLOCK_OPTIONS if name != "lsp"),
                    label + ": blocks without columns carry no option of the low blocks")
    low_block_options = [run["options"] for run in runs
                         if any(name in run["options"] for name in PER_BLOCK_OPTIONS)]
    require(len({options.get("p3r") for options in low_block_options}) <= 1,
            "options: one cap rule for all runs with the low options")


def omega1_interval(cells, errors):

    require(errors is not None
            and not any(entry.get(part) for entry in errors["cells"].values()
                        for part in ("pW", "pO", "pS", "pG", "pX")),
            "budgets: no part of the cell errors beyond the polynomial models")
    e_a = Q(errors["ea"])
    boxes = cells["cells"]
    require(e_a >= 0 and Q(errors["a"]) == Q(cells["a"]) and errors["m"] == cells["m"]
            and all(tuple(errors["box"][cell]) == tuple(boxes[cell]["box"]) for cell in boxes),
            "budgets: ea >= 0, and a, m and the boxes of the budgets are those of the cells")
    omega = cells["m"] * Q(cells["a"])
    return omega - e_a, omega + e_a, e_a


def tau_rows_in_envelope(params, info, cells, tau, l_star):

    envelope = [Q(value) for value in info.get("tau_envelope", [])]
    tau_rows = [Q(str(value)) for value in params.get("tau_rows", [])]
    inside = (len(envelope) == len(tau_rows) == l_star + 1
              and all(0 < envelope[l] <= tau_rows[l] for l in range(len(envelope)))
              and max(tau_rows) <= tau * (1 + ENVELOPE_MARGIN))
    return inside and all(0 < Q(cell["taufac"]) <= 1 for cell in cells["cells"].values())


def cell_radii(cells):

    radius_squared = max(Q(cell["box"][1]) ** 2 + Q(cell["box"][3]) ** 2 for cell in cells["cells"].values())
    return Q(cells["H0"]), math.isqrt(math.ceil(radius_squared)) + 1


def check_global_leaf(glob, form, params, info, free_numbers, error_cells, block0_ids, c_form):

    from .assembly import _decoded
    formed_with = glob["par"]
    form_values = _decoded(form)
    require(all(formed_with[name] == value for name, value in form_values.items())
            and all(Q(formed_with[leaf_name]) == Q(params[theorem_name]) > 0
                    for leaf_name, theorem_name in (("k", "k"), ("t", "t"), ("mu", "mu_kappa")))
            and int(formed_with["k"]) == info.get("k"),
            "global leaf: formed with the options of the leaves and k, t, mu of the theorem")
    k = int(params["k"])
    upsilon_budget = zeta_budget = Q(0)
    for cell, entry in error_cells.items():
        upsilon_b, gamma_o, gamma_D = free_numbers(cell)
        require(not entry.get("pX"), "global leaf: no error of the pins beyond their polynomials")
        upsilon_budget += Q(upsilon_b) * Q(entry.get("eb", 0.))
        if Q(entry.get("eX", 0.)) != 0:
            zeta_budget += Q(entry["eX"]) / Q(gamma_o)
        if Q(entry.get("xD", 0.)) != 0:
            zeta_budget += Q(entry["xD"]) / Q(gamma_D)
    H, L = np.asarray(glob["H"]), np.asarray(glob["L"])

    kappa = c_form * Q(params["mu_kappa"]) ** 2 / (4 * PI_BELOW) + upsilon_budget + zeta_budget / 4
    required = [kappa] * k + [1 / (4 * PI_BELOW * Q(params["t"]))] * k
    off_diagonal = ~np.eye(2 * k, dtype=bool)
    diagonal_ok = (H.shape == L.shape == (2 * k, 2 * k)
                   and H.dtype == np.float64 and L.dtype == np.float64
                   and not np.any(H[off_diagonal] != 0) and not np.any(L[off_diagonal] != 0)
                   and all(Q(float(H[i, i])) + Q(float(L[i, i])) <= -required[i] for i in range(2 * k))
                   and [tuple(key) for key in glob["keys"]]
                   == [("kappa", i) for i in range(k)] + [("zeta", i) for i in range(k)]
                   and np.array_equal(glob["ids"], np.concatenate([block0_ids["kappa"], block0_ids["zeta"]])))
    require(diagonal_ok, "global leaf: diagonal, and H + L below the negative coefficients of kappa and zeta")


def check_exterior(m3, params, index_summary, omega1, c_form, w0, glob_digest, deactivated_digest, labels_deactivated,
                   labels_glob=None):




    omega1_low, omega1_high = omega1
    require(labels_glob == glob_digest and bool(m3.get("glob_D")) and set(m3["glob_D"]) == {glob_digest},
            "exterior: the label records that carry glob_D, the exterior's among them, name the digest of the global "
            "leaf's charges that this run books")
    require(labels_deactivated == deactivated_digest,
            "exterior: the labels name the digest of this run's deactivated charges of the cells")
    require(len(m3) > 0 and COVER_TEST in index_summary["passed"]
            and all(name in m3 for name in ("Omega1_low", "Omega1_high", "c", "w0"))
            and Q(m3["Omega1_low"]) <= omega1_low and Q(m3["Omega1_high"]) >= omega1_high
            and Q(m3["c"]) >= c_form and Q(m3["w0"]) >= w0,
            "exterior: the labels cover every pair, for the whole interval of Omega_1 and c >= c_form")
    require(params.get("c_mu") is not None and "c_mu" in m3 and 0 < Q(params["c_mu"]) == Q(m3["c_mu"]) < 1,
            "exterior: 0 < c_mu < 1, the c_mu of the weights")


def check_plane_patches(plane, final, m3, omega1, c_form, w0):

    if plane is None:
        require(not final.get("credits"), "plane patches: none added without their tests")
        return
    omega1_low, omega1_high = omega1
    bounds = plane["ties"]
    for name in ("c_test", "w0", "c_mu", "Omega1_low", "Omega1_high"):
        require(name in bounds, "plane patches: the tests of the patches give the constant " + name)
    require(plane["patches"] == final.get("credits") and Q(bounds["c_test"]) >= c_form
            and Q(bounds["w0"]) >= w0 and Q(bounds["c_mu"]) == Q(m3["c_mu"])
            and Q(bounds["Omega1_low"]) <= omega1_low and Q(bounds["Omega1_high"]) >= omega1_high,
            "plane patches: every patch added once, tested for c >= c_form, w0, c_mu and the interval of Omega_1")


def count_summary(params, form, dc_block0, index_summary, final, cells, errors, glob, block0_ids, free_numbers, m3, pt,
                 blocks_done, runs, leaf_form=None, glob_digest=None, deactivated_digest=None, labels_deactivated=None,
                 labels_glob=None):

    info = index_summary["info"]
    l_star = int(params["l_star"])
    check_final_system(final, index_summary)
    require(sorted(blocks_done) == list(range(l_star + 1)), "blocks: every block 0..l_* was made")
    constants = check_constants(params, form, info, Q(str(dc_block0)), l_star)
    check_block_runs(runs, constants["c_form"], constants["w0"], Q(params["tau_nominal"]), l_star)
    omega1_low, omega1_high, _ = omega1_interval(cells, errors)
    inside = tau_rows_in_envelope(params, info, cells, constants["tau"], l_star)
    require(inside, "rows: inside the envelope of the cells and the row weights")
    r_inner, R = cell_radii(cells)
    check_global_leaf(glob, leaf_form if leaf_form is not None else form, params, info, free_numbers,
                      errors["cells"], block0_ids, constants["c_form"])
    check_exterior(m3, params, index_summary, (omega1_low, omega1_high), constants["c_form"], constants["w0"], glob_digest,
                   deactivated_digest, labels_deactivated, labels_glob)
    check_plane_patches(pt, final, m3, (omega1_low, omega1_high), constants["c_form"], constants["w0"])
    return {
        "n_neg": final["n_neg"],
        "dim_free": final["b"],
        "a": index_summary["a"],
        "m": int(cells["m"]),
        "k": int(params["k"]),
        "c": constants["c"],
        "c_low": constants["c_low"],
        "c_form": constants["c_form"],
        "dc_max": constants["dc"],
        "dc_last_block": info.get("dc_last_block"),
        "dc_per_block": info.get("raise_of_block"),
        "row_weight_tables": info.get("row_weight_tables"),
        "c_mu": m3.get("c_mu"),
        "w0": constants["w0"],
        "tau": constants["tau"],
        "t": params.get("t"),
        "mu_kappa": params.get("mu_kappa"),
        "omega1_low": omega1_low,
        "omega1_high": omega1_high,
        "r_inner": r_inner,
        "R_rows": Q(R),
        "tau_rows": [Q(str(value)) for value in params.get("tau_rows", [])],
        "rows_within_envelope": inside,
        "l_b": info.get("l_b"),
        "b_largest_j": info.get("hold_degree_max"),
        "residuals": [final.get("sur"), final.get("sur_complex")],
        "delta": final.get("delta"),
        "exterior": {
            "c": m3.get("c"),
            "c_mu": m3.get("c_mu"),
            "w0": m3.get("w0"),
            "omega1_low": m3.get("Omega1_low"),
            "omega1_high": m3.get("Omega1_high"),
            "global_charges": bool(m3.get("glob_D")),
        },
        "plane": pt,
        "glob_terms": glob.get("terms"),
    }


def units(ctx):
    return ["all"]


def block_runs(ctx, l_star):

    runs = []
    for l in range(l_star + 1):
        block = ctx.data.block_options(l)
        if (runs and runs[-1]["options"] == block["options"] and runs[-1]["hold_folders"] == block["hold_folders"]
                and runs[-1]["port_folders"] == block["port_folders"]):
            runs[-1]["last"] = l
        else:
            runs.append({"first": l, "last": l, "options": dict(block["options"]),
                         "hold_folders": block["hold_folders"], "port_folders": block["port_folders"]})
    return runs


def run(ctx, unit):
    from ..cells.leaf_setup import leaf_options, leaf_setup_of
    from ..driver.store import encode, untyped

    from .assembly import _decoded
    assembly = _decoded(ctx.store.summary("assembly"))
    index, final = assembly["index"], assembly["final"]
    info = index["info"]
    require("partner_credit" in info, "index data: the partner credit is given, or given as absent")
    l_star = int(ctx.params["l_star"])
    runs = block_runs(ctx, l_star)
    setup = leaf_setup_of(ctx, 0)
    form = dict(runs[0]["options"])
    leaf_form = encode(dataclasses.asdict(leaf_options(form)))
    from .global_stage import arrays_digest
    arrays, global_leaf = ctx.store.get("global_leaf", "all", "global_leaf")
    global_leaf = _decoded(global_leaf)
    glob = {"H": arrays["H"], "L": arrays["L"], "ids": arrays["ids"], "keys": global_leaf["keys"],
            "par": global_leaf["par"], "terms": global_leaf["terms"]}
    import sys
    from .tree_stage import RECURSION_DEPTH
    sys.setrecursionlimit(max(sys.getrecursionlimit(), RECURSION_DEPTH))
    _, tree_of_block_0 = ctx.store.get("trees", "l00", "tree")
    block0_ids = {entry[0]: np.asarray(entry[2]) for entry in untyped(tree_of_block_0["index"])["extra"]["column_groups"]}
    blocks_done = [block["l"] for block in ctx.store.summary("trees")["blocks"].values()]

    def free_numbers(cell):
        numbers = setup.eps.free_numbers(cell)
        return numbers.upsilon_b, numbers.gamma_o, numbers.gamma_D

    summary = count_summary(params=ctx.params, form=form, dc_block0=form.get("dc", 0), index_summary=index, final=final,
                           cells=ctx.data.cells(), errors=ctx.data.errors(), glob=glob, block0_ids=block0_ids,
                           free_numbers=free_numbers,
                           m3=info.get("m3") or {},
                           labels_deactivated=ctx.store.get("exterior", "all", "labels")[1].get("deactivated_D"),
                           labels_glob=ctx.store.get("exterior", "all", "labels")[1].get("glob_D"),
                           pt=info["partner_credit"],
                           blocks_done=blocks_done, runs=runs, leaf_form=leaf_form,
                           glob_digest=arrays_digest(ctx.store.get("global_leaf", "all", "global_charges")[0]),
                           deactivated_digest=arrays_digest(ctx.store.get("cell_suprema", "all", "deactivated_charges")[0]))
    ctx.store.put("count", summary=summary)
    print("n_neg", summary["n_neg"], "c", summary["c"])


def merge(ctx):
    _, summary = ctx.store.get("count", "all", "count")
    return dict(summary, passed=True)

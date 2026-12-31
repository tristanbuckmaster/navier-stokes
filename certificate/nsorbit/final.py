








import hashlib
import json
import math
import os
import sys
from fractions import Fraction

from flint import arb, fmpq

from .arith.precision import working_precision
from .data import OPENED, require
from .data.exact import rational_value

PRECISION = 200
FLOOR = Fraction(1, 10 ** 20)
TAU_MARGIN = Fraction(1, 2 ** 19)
ROOT_RAISE = 1e-9




def exact(v):

    return v if isinstance(v, Fraction) else rational_value(v)


def ball(v):

    if isinstance(v, list):
        middle, radius = v
        require(exact(radius) >= 0, "the radius of a ball is not negative")
        return ball(middle) + arb(0, 1) * ball(radius)
    q = exact(v)
    return arb(fmpq(q.numerator, q.denominator))


def floored(v):

    if isinstance(v, list):
        return [floored(entry) for entry in v]
    return ball(exact(v) + FLOOR)


def upper(v):
    return float(v.upper())


def lower(v):
    return float(v.lower())


def double_root_up(v):

    return arb(upper(v) * (1 + ROOT_RAISE))


def square_up(v):

    return arb(v.abs_upper()) ** 2


def root_up(v):

    return arb(v.upper()).sqrt()


def upper_end(v):

    if not v.is_finite():
        return math.inf
    man, exp = (int(x) for x in v.upper().mid().man_exp())
    if man == 0:
        return 0.0
    if exp + man.bit_length() > 1100:
        return math.inf if man > 0 else -sys.float_info.max
    if exp + man.bit_length() < -1100:
        return math.nextafter(0.0, math.inf) if man > 0 else -0.0
    end = Fraction(man * 2 ** exp) if exp >= 0 else Fraction(man, 2 ** -exp)
    try:
        x = float(end)
    except OverflowError:
        return math.inf
    return x if not math.isfinite(x) or Fraction(x) >= end else math.nextafter(x, math.inf)





SOURCES = {
    "x_star": ("defect", "x_star"), "x_star_box": ("defect", "x_star_box"), "U_sup": ("defect", "U_sup"),
    "gradU_L3": ("defect", "gradU_L3"), "far_sup": ("defect", "far_sup"), "far_gradL3": ("defect", "far_gradL3"),
    "defect_rechecked": ("defect", "rechecked_cells"), "gradW_lower": ("defect", "gradW_lower"),
    "x_pi": ("defect_projected", "x_pi"), "tau_pi": ("defect_projected", "tau"),
    "tau_rows_pi": ("defect_projected", "tl"), "R_rows": ("defect_projected", "R_rows"),
    "lambda_bar_pi": ("defect_projected", "lambda_bar_0"),
    "d_grad": ("second_model", "d_grad"), "d_0": ("second_model", "d_0"),
    "zeta_L2_sup": ("norms", "zeta_L2_sup"), "zeta_L3_sup": ("norms", "zeta_L3_sup"), "beta": ("norms", "beta"),
    "g3": ("norms", "g3"), "gradWs_L3": ("norms", "gradWs_L3"),
    "delta_adj": ("adjoint", "delta_adj"), "c_norm": ("adjoint", "c_norm"), "e_row": ("adjoint", "e_row"),
    "m0": ("adjoint", "m0"), "m1": ("adjoint", "m1"), "m2": ("adjoint", "m2"), "res": ("adjoint", "res"),
    "d_sup": ("adjoint", "d_sup"), "c_sup": ("adjoint", "c_sup"), "pin_N_adjoint": ("adjoint", "pin_norms"),
    "adjoint_rechecked": ("adjoint", "n_rechecked"),
    "sup_S": ("bounds_second_model", "sup_S"), "sup_S_norm": ("bounds_second_model", "sup_S_norm"),
    "eps_chi": ("holds", "eps_chi"), "pin_gram": ("holds", "pin_gram"), "pin_N_cells": ("holds", "pin_N"),
    "hold_lmax": ("holds", "hold_lmax"),
    "hold_format": ("cell_models", "hold_format"), "w0_of_eps_chi": ("cell_models", "pin_weight"),
    "within_budgets": ("cell_models", "within_budgets"), "m_cells": ("cell_models", "m"),
    "range_floor": ("ranges", "floor"),
}


SUMMARY_KEYS = {
    "count": ("count", None, {
        "c": "c", "c_mu": "c_mu", "w0": "w0", "t": "t", "tau": "tau", "c_form": "c_form", "r_inner": "r_inner",
        "rows_within_envelope": "rows_within_envelope", "k": "k", "m": "m", "exterior": "exterior",
        "n_neg": "n_neg", "dc_per_block": "dc_per_block", "mu": "mu_kappa", "c0": "c_low", "dc": "dc_max",
        "omega1_low": "omega1_low", "omega1_high": "omega1_high", "lb": "l_b", "tl": "tau_rows",
        "b": "dim_free"}),
    "weights": ("weights", None, {
        "c_mu": "c_mu", "w0": "w0", "range_events": "range_events", "c": "c_test", "sup_epsilon": "sup_epsilon",
        "sup_grad_epsilon": "sup_grad_epsilon", "varkappa": "kappa_bound", "first_tail_level": "first_tail_level",
        "cex": "ell_exterior", "l_star": "last_level", "omega1_low": "Omega1_low", "omega1_high": "Omega1_high"}),
    "exterior": ("exterior", "labels", {
        "c_mu": "c_mu", "w0": "w0", "cex": "cex", "range_events": "range_events", "c": "c_test",
        "omega1_low": "Omega1_low", "omega1_high": "Omega1_high"}),
    "plane_patches": ("exterior", "plane_credit_rows", {
        "c_mu": "c_mu", "w0": "w0", "range_events": "range_events", "c": "c_test", "ls": "l_star",
        "omega1_low": "Omega1_low", "omega1_high": "Omega1_high"}),
    "format": ("format", None, {
        "beta_c": "beta_c", "m": "m", "largest_force_mode": "largest_force_mode", "r_b": "r_b",
        "forces": "forces", "generators": "generators"}),
    "holds": ("holds", None, {"range_events": "range_events"}),
    "free_count": ("free_count", None, {"b_independent": "b"}),
    "exterior_m3": ("count", "exterior", {
        "c": "c", "c_mu": "c_mu", "w0": "w0", "omega1_low": "omega1_low", "omega1_high": "omega1_high"}),
    "cell_models": ("cell_models", None, {"range_events": "range_events"}),
    "bounds_second_model": ("bounds_second_model", None, {"range_events": "range_events"}),
}

CONSISTENCY_SUMMARIES = sorted({stage for stage, _, _ in SUMMARY_KEYS.values()})

NOT_NEGATIVE_SCALARS = ("x_star", "beta", "d_sup", "x_star_box", "eps_chi", "x_pi")
NOT_NEGATIVE_LISTS = ("zeta_L3_sup", "zeta_L2_sup", "delta_adj", "c_norm", "e_row", "res")


def stages_passed(summaries):

    for stage, summary in summaries.items():
        require(isinstance(summary, dict) and summary.get("passed") is True,
                "the stage %s wrote a summary that says it passed" % stage)
        for part in summary.values():
            if isinstance(part, dict) and "passed" in part:
                require(part["passed"] is True, "the stage %s passed its tests" % stage)


def gather(summaries):

    q = {}
    for name, (stage, key) in SOURCES.items():
        if key in summaries[stage]:
            q[name] = summaries[stage][key]
    compared = {}
    for name, (stage, part_name, keys) in SUMMARY_KEYS.items():
        part = summaries[stage] if part_name is None else summaries[stage][part_name]
        compared[name] = {n: part[key] for n, key in keys.items() if key in part}
    q["summaries"] = compared

    gram = dict(q["pin_gram"])
    gram["GH"] = [[repr(float(exact(v))) for v in row] for row in gram["GH"]]
    q["pin_gram"] = gram
    return q


def parameters(params):

    require(params["twisted"] is True and params["pin_gram"] is True and params["xpi"] is True
            and params["lp"] is True and params["ws_constant"] is True and params["xpi_tan"] is False
            and params["M_route"] == "S0",
            "the formulas of this stage: the twisted class, the Gram matrix of the pins, the projected defect "
            "without tangent terms, the norms of the adjoints, a constant second model and M_- from the second model")
    require(params["J_s"] == [], "no stiff group: the box is a product of intervals")
    p = {name: params[name] for name in ("c", "c_low", "c_form", "c_mu", "w0", "t", "tau", "tau_nominal", "m",
                                         "tau_rows", "R_m", "radius", "s", "J_a", "U", "d_a", "lambda_bar_0")}
    p["mu"] = params["mu_kappa"]
    p["tau_rows_pi"] = params["tau_rows_projected"]
    p["couplings"] = params["c_pins_exact"]
    p["kappa_bound"] = min(params["kappa_bound"], params["kappa_bound_adjoint"])
    return p


def check_consistency(q, p):

    compared = q["summaries"]
    count = dict(compared["count"])
    weights, exterior = compared["weights"], compared["exterior"]
    exterior_m3, patches, fields = compared["exterior_m3"], compared["plane_patches"], compared["format"]
    count["b_independent"] = compared["free_count"]["b_independent"]
    k = len(p["radius"])
    tau_rows = [exact(v) for v in p["tau_rows"]]
    tau = exact(p["tau"])

    require(tau >= exact(p["tau_nominal"]) > 0, "tau >= the nominal tau > 0")
    require(max(tau_rows) <= tau * (1 + TAU_MARGIN) and min(tau_rows) > 0, "0 < tau_l <= tau (1 + 2^-19)")
    require([exact(v) for v in count["tl"]] == tau_rows, "the count used the table tau_l")
    require(exact(count["tau"]) == tau, "the count was made for tau")
    require(count["rows_within_envelope"] is True, "the rows of the count lie inside the envelope of the cells")
    require(weights["l_star"] == patches["ls"] == len(tau_rows) - 1, "l_* is the last block")
    for key in ("c", "c_mu", "w0", "t", "mu"):
        require(exact(count[key]) == exact(p[key]), "the count was made for the parameter " + key)
    require(count["k"] == k and count["m"] == p["m"] == fields["m"] == q["m_cells"],
            "k and m of the count, of the field files and of the cell models")
    require(fields["forces"] == fields["generators"] == k, "one force and one generator for every tangent")

    dc, c_form = exact(count["dc"]), exact(count["c_form"])
    raises = {int(block): exact(v) for block, v in count["dc_per_block"].items()}
    require(exact(count["c0"]) == c_form - dc == exact(p["c_low"]) and c_form == exact(p["c_form"]),
            "c_low = c_form - dc_max")
    require(dc >= 0 and ((dc == 0 and not raises)
                         or (bool(raises) and dc == max(raises.values()) and min(raises.values()) > 0
                             and all(block in range(len(tau_rows)) for block in raises))),
            "dc_max is the largest raise of a block")
    require(exact(p["c"]) <= exact(count["c0"]) <= c_form, "c <= c_low <= c_form")
    require(all(c_form <= exact(x["c"]) for x in (weights, exterior, exterior_m3, patches)),
            "c_form <= the c of the weights, the exterior, (M3), the patches")
    for name, x in (("weights", weights), ("exterior", exterior), ("(M3)", exterior_m3), ("patches", patches)):
        require(exact(x["c_mu"]) == exact(p["c_mu"]) and exact(x["w0"]) == exact(p["w0"]),
                "c_mu and w0 of the " + name)
    require(exact(weights["cex"]) == exact(exterior["cex"]) > 0, "one cex > 0 for the weights and the exterior")
    require(exact(patches["omega1_low"]) <= exact(count["omega1_low"])
            and exact(patches["omega1_high"]) >= exact(count["omega1_high"]),
            "the patches cover the frequencies of the count")
    require(all(compared[name]["range_events"] == 0 for name in
                ("weights", "exterior", "plane_patches", "holds", "cell_models", "bounds_second_model")),
            "no range event in the producing stages")
    require(isinstance(weights["first_tail_level"], int)
            and fields["largest_force_mode"] <= weights["first_tail_level"],
            "no piece of the weights contains a mode of a forcing field")
    require(isinstance(count["lb"], int) and count["lb"] <= weights["first_tail_level"],
            "l_b <= first_tail_level")
    require(isinstance(q["hold_lmax"], int) and q["hold_lmax"] <= count["lb"],
            "the modes of the cell holds lie below the blocks without holds")
    require(0 < exact(fields["r_b"]) <= exact(count["r_inner"]), "the supports of the b_i lie inside the mesh")
    require(q["hold_format"] is True and exact(q["w0_of_eps_chi"]) >= exact(p["w0"]) and q["within_budgets"] is True,
            "the cell fields are certified against their budgets")
    require([exact(v) for v in q["pin_N_cells"]] == [exact(v) for v in q["pin_N_adjoint"]],
            "one normalisation of the generators in the cell models and the adjoints")
    require(isinstance(count["b"], int) and count["n_neg"] == count["b"] == count["b_independent"] >= k,
            "n_- = b >= k, and the two counts of b agree")
    tau_rows_pi = [exact(v) for v in p["tau_rows_pi"]]
    require([exact(v) for v in q["tau_rows_pi"]] == tau_rows_pi and len(tau_rows_pi) == len(tau_rows)
            and min(tau_rows_pi) > 0, "the table of the projected defect")
    require(q["sup_S_norm"] == "operator", "sup |S| bounds the operator norm")
    require(exact(q["R_rows"]) <= exact(p["R_m"]), "the rows of the projected defect lie inside R_m")
    require(all(exact(v) == 0 for v in q["lambda_bar_pi"]) and all(exact(v) == 0 for v in p["lambda_bar_0"]),
            "lambda_bar^0 = 0 in the parameters and in the projected defect")
    kappa_sum = sum((abs(2 * int(p["m"]) * exact(d)) * exact(r) for d, r in zip(p["d_a"], p["radius"])), 0)
    require(kappa_sum <= exact(p["kappa_bound"]), "sum 2m |da_i| r_i <= the bound of kappa")
    require(exact(q["range_floor"]) <= FLOOR, "the floor of the range tests is at most 1e-20")
    require(exact(q["d_sup"]) == 0, "the pins have no defect")
    require(all(q["defect_rechecked"].get(name, 0) > 0 for name in ("C", "D", "T", "Q", "L", "N"))
            and q["adjoint_rechecked"] > 0,
            "cells recomputed in the passes C, D, T, Q, L, N of the defect and in the adjoints")


def inside(folder, name):

    path = os.path.normpath(os.path.join(folder, name))
    require(bool(name) and not os.path.isabs(name) and ".." not in name.split("/")
            and os.path.commonpath([folder, path]) == folder and path != folder,
            "a name that stays inside its folder: " + name)
    return path


def one_file_each(work, plan, stages):









    work = os.path.abspath(work)
    for stage in stages:
        folder = inside(work, stage)
        require(os.path.isdir(folder), "the folder of the stage " + stage + " is in WORK")
        for unit in plan(stage)["units"]:
            require(os.path.isfile(os.path.join(inside(folder, unit), "read.json")),
                    "the data files read are listed for the unit " + stage + "/" + unit)
    digests = {}
    for stage in stages:
        top = inside(work, stage)
        if os.path.isdir(top):
            compare_reads(work, top, digests)
    return digests


def compare_reads(work, top, digests):

    for folder, subfolders, names in os.walk(top):
        subfolders[:] = sorted(name for name in subfolders if not name.endswith(".tmp"))
        if "read.json" not in names:
            continue
        where = os.path.relpath(folder, work)
        require(where != os.curdir, "a list of data files read lies in a stage folder or below it")
        with open(os.path.join(folder, "read.json")) as f:
            content = json.load(f)
        require(isinstance(content, dict) and isinstance(content.get("read"), dict),
                "the data files read are listed in " + where)
        require(content.get("arithmetic") is True,
                "a unit or merge ran without the tested binary64 arithmetic: " + where)
        for name, digest in content["read"].items():
            require(digests.setdefault(name, digest) == digest, "two contents of the data file " + name)


def data_digest(digests):

    text = "".join(digest + "  " + name + "\n" for name, digest in sorted(digests.items()))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def data_listed(store, root, options, read):

    from .driver.data_hash import list_of, read_list
    from .driver.store import file_checksum
    hashed = store.summary("data_hash")
    listing, _ = list_of(root, options)
    require(file_checksum(listing) == hashed.get("list_sha256"), "the list of the data files is the list that data_hash hashed")
    listed = read_list(listing)
    others = sorted(path for path, digest in read.items() if listed.get(path) != digest)
    require(not others, "data files read by the stages and not in the list with the same sum: " + ", ".join(others[:5]))
    require(len(read) == hashed.get("files") and data_digest(read) == hashed.get("data_sha256"),
            "the stages read every file of the list that data_hash hashed: %d of %d" % (len(read), len(listed)))
    return hashed, listed


def data_named(stage, unit, content, merged):

    named = [x for x in content.get("units_read", []) if isinstance(x, list) and len(x) == 3 and x[0] == "data_hash"]
    require(len(named) == 1 and named[0][1] in merged and bool(named[0][2]),
            "the unit %s/%s read one unit of data_hash that the merge of data_hash holds" % (stage, unit))


def releases(work, stages):

    from .driver.store import AUDIT, COMPLETE, DONE, RELEASED, file_checksum, released_mark
    work = os.path.abspath(work)
    counted = {"stages": 0, "units": 0, "audited": 0}
    for stage in stages:
        top = inside(work, stage)
        for folder, subfolders, names in os.walk(top):
            subfolders[:] = sorted(name for name in subfolders if not name.endswith(".tmp"))
            if RELEASED not in names:
                continue
            unit = None if folder == top else os.path.relpath(folder, top)
            where = stage if unit is None else stage + "/" + unit
            listing = COMPLETE if unit is None else DONE
            require(released_mark(folder, listing), where + ": the mark of its release names its listing and every file hashed")
            with open(os.path.join(folder, RELEASED)) as f:
                mark = json.load(f)
            if mark.get("fresh") is not True:
                kept = os.path.join(folder, AUDIT)
                require(os.path.isfile(kept) and file_checksum(kept) == mark.get("fresh"),
                        where + ": the audit kept with its release is the one its mark names")
                try:
                    with open(kept) as f:
                        audit = json.load(f)
                    with open(os.path.join(folder, listing)) as f:
                        listed = json.load(f)
                except ValueError:
                    audit, listed = None, {}
                require(isinstance(audit, dict) and audit.get("verdict") == "PASS" and audit.get("stage") == stage
                        and audit.get("unit") == unit and audit.get("done_sha256") == mark["listing"]
                        == file_checksum(os.path.join(folder, listing)) and audit.get("untested") == 0
                        and type(audit.get("untested")) is int and audit.get("files_hashed") == len(listed),
                        where + ": the audit kept with its release hashed every listed file of this listing")
                counted["audited"] += 1
            counted["units" if unit is not None else "stages"] += 1
    return counted


def records(work, stages):

    work = os.path.abspath(work)
    for stage in stages:
        top = inside(work, stage)
        require(os.path.isdir(top), "the folder of the stage " + stage + " is in WORK")
        for folder, subfolders, names in os.walk(top):
            subfolders[:] = sorted(name for name in subfolders if not name.endswith(".tmp"))
            if "read.json" not in names:
                continue
            with open(os.path.join(folder, "read.json")) as f:
                content = json.load(f)
            unit = None if folder == top else os.path.relpath(folder, top)
            yield stage, unit, content


def one_package(stage, unit, content, package):

    where = stage if unit is None else stage + "/" + unit
    made = content.get("package") if isinstance(content, dict) else None
    require(made == package, "%s was made by the package %s, not by this package %s"
            % ("the merge of " + stage if unit is None else "the unit " + where,
               "none" if made is None else str(made)[:12], package[:12]))


def starts_of(stage, unit, content):

    where = "the merge of " + stage if unit is None else "the unit " + stage + "/" + unit
    lines = content.get("starts") if isinstance(content, dict) else None
    require(isinstance(lines, list) and all(isinstance(x, dict) for x in lines),
            where + " lists its starts")
    require(all(x.get("stage") == stage and x.get("unit") == unit for x in lines),
            "the starts listed by " + where + " are its own")
    from .driver.worker import ARITHMETIC_KINDS, JUDGING_STAGES
    failed = [x["failed"] for x in lines if "failed" in x]
    faults = [x["fault"] for x in lines if "fault" in x]
    require(unit is None or stage in JUDGING_STAGES or not failed,
            "a test failed at an earlier start of %s: %s" % (where, str(failed[0])[:300] if failed else ""))
    count = dict(starts=sum(1 for x in lines if not {"failed", "machine", "fault"} & set(x)),
                 machine=sum(1 for x in lines if "machine" in x), failed=len(failed), fault=len(faults))
    require(count["starts"] >= 1, "the driver recorded the start of " + where)
    count["messages"] = [kind + ": " + str(x[kind])[:200] for x in lines for kind in ("failed", "machine", "fault") if kind in x]
    elsewhere = content.get("starts_elsewhere") or {}
    require(isinstance(elsewhere, dict) and all(isinstance(v, list) and all(isinstance(x, dict) for x in v)
                                                for v in elsewhere.values()),
            where + " lists the starts carried from other folders")
    count["remade"] = []
    for source, carried in sorted(elsewhere.items()):
        for x in carried:
            if "failed" in x:
                count["remade"].append({"from": source, "kind": x.get("kind"), "arithmetic": x.get("kind") in ARITHMETIC_KINDS,
                                        "own": x.get("stage") == stage and x.get("unit") == unit,
                                        "message": str(x["failed"])[:200]})
            for kind in ("machine", "fault"):
                if kind in x:
                    count["messages"].append("%s in %s: %s" % (kind, source, str(x[kind])[:200]))
    return count


def starts_and_package(work, stages, package):

    listed = {}
    for stage, unit, content in records(work, stages):
        one_package(stage, unit, content, package)
        count = starts_of(stage, unit, content)
        if count["starts"] > 1 or count["messages"] or count["remade"]:
            listed[stage if unit is None else stage + "/" + unit] = count
    return listed




def over_box(values, far, radius):

    k = len(radius)
    terms = [ball(v) for v in values] + [ball(far)]
    require(all(term >= 0 for term in terms), "a negative bound of a tangent")
    return sum((radius[i] * terms[i] for i in range(k)), terms[k])


def pin_charge(q, p, n, w0):

    zero = arb(0)
    charge = ball(q["c_norm"][n]) * ball(q["eps_chi"]) / w0.sqrt()
    gram = q["pin_gram"]
    G = [[ball(v) for v in row] for row in gram["GH"]]
    coupling = [ball(v) for v in p["couplings"][n]]
    k = len(p["radius"])
    E_T, round_Xi2, round_Xh = ball(gram["ET"]), ball(gram["round_Xi2"]), ball(gram["round_Xh"])
    require(len(G) == len(coupling) == k and all(len(row) == k for row in G)
            and E_T >= 0 and round_Xi2 >= 0 and round_Xh >= 0 and all(G[i][i] >= 0 for i in range(k)),
            "the Gram matrix of the pins")
    coupling_square = sum((coupling[i] ** 2 for i in range(k)), zero)
    form = sum((coupling[i] * G[i][l] * coupling[l] for i in range(k) for l in range(k)), zero) \
        + ball("1e-9") * sum((G[i][i] for i in range(k)), zero) * coupling_square
    require(not form < 0, "the quadratic form of the pins is not negative")

    def root(y):
        return arb(y.upper()).sqrt() if y.upper() > 0 else zero

    return charge.min(ball("1.001") * (root(form) + root(coupling_square * E_T))
                      + root(coupling_square * round_Xi2) + root(coupling_square) * round_Xh / w0.sqrt())


def last_inequalities(q, p, sobolev=None, details=False, ratios=None):





    with working_precision(PRECISION):
        compared = q["summaries"]
        count, weights, exterior, exterior_m3, fields = (compared[name] for name in
                                                         ("count", "weights", "exterior", "exterior_m3", "format"))
        k = len(p["radius"])
        zero = arb(0)
        floor = ball(FLOOR)
        tests = {}


        c, w0, t = ball(count["c"]), ball(count["w0"]), ball(count["t"])
        tau = ball(p["tau"])
        sup_epsilon, sup_grad_epsilon, varkappa = (ball(weights[name]) for name in
                                                   ("sup_epsilon", "sup_grad_epsilon", "varkappa"))
        c_mu, mu = ball(p["c_mu"]), ball(p["mu"])
        require(0 < c_mu < 1 and mu > 0 and c > 0 and w0 > 0 and sup_epsilon >= 0 and sup_grad_epsilon >= 0
                and varkappa >= 0,
                "0 < c_mu < 1, mu > 0, c > 0, w0 > 0, and the sums of the weights are not negative")
        a = ((1 + sup_epsilon + sup_grad_epsilon / w0.sqrt()) ** 2 / c + varkappa / c_mu).sqrt() + floor


        omega_c = ball(fields["beta_c"]) / 2
        d_omega = sum((fields["m"] * abs(ball(d)) * ball(r) for d, r in zip(p["d_a"], p["radius"])), arb(0))
        require(omega_c > d_omega, "(U1): Omega_1^c > sup |delta Omega_1|")
        P = 2 * arb.pi() / (omega_c - d_omega)
        P_half = P / 2
        for name, x in (("count", count), ("weights", weights), ("exterior", exterior), ("(M3)", exterior_m3)):
            require(ball(x["omega1_low"]) <= omega_c - d_omega and omega_c + d_omega <= ball(x["omega1_high"]),
                    "the frequencies of the box lie in the interval of the " + name)
        require(c < 1 and tau > 0 and t > 0 and P > 0, "c < 1, tau > 0, t > 0, P > 0")


        pi = arb.pi()
        S_3 = ((4 / pi.sqrt()) ** (arb(2) / 3) / (3 * pi)).sqrt() if sobolev is None else sobolev
        L1_w = (2 * pi).rsqrt() * (2 * w0.sqrt()).rsqrt()
        K_0 = a / c.sqrt()
        K_pi = (tau * (1 + arb(2) ** -18) / c).sqrt()
        K_2 = (t / c).sqrt()
        require(a >= 0 and not any(ball(q[name]) < 0 for name in NOT_NEGATIVE_SCALARS)
                and not any(ball(v) < 0 for name in NOT_NEGATIVE_LISTS for v in q[name]),
                "a bound of a norm is negative")
        x_star = ball(q["x_star"])


        d_grad, d_0 = ball(q["d_grad"]), ball(q["d_0"])
        require(d_grad >= 0 and d_0 >= 0, "the bounds of the second model are not negative")
        epsilon = L1_w * d_grad + d_0 / w0.sqrt()
        epsilon_prime = L1_w * d_grad + d_0 / (2 * w0.sqrt())
        require(len(q["U_sup"]) == len(q["gradU_L3"]) == k, "one sup and one L^3 norm for every tangent")
        radius = [ball(v) for v in p["radius"]]
        g3_norms = ball(q["g3"])
        require(g3_norms >= 0, "g_3 is not negative")
        g3 = (g3_norms + floor).min(over_box(q["gradU_L3"], q["far_gradL3"], radius))
        b0 = over_box(q["U_sup"], q["far_sup"], radius)
        e_box = (S_3 * g3 + b0) / w0.sqrt()
        epsilon = epsilon + e_box + floor
        epsilon_prime = epsilon_prime + e_box / 2 + floor


        eta = (K_0 + K_pi) * epsilon
        tests["K_N eps_sm < 1"] = eta < 1
        quotients = {"K_N eps_sm < 1": eta}
        g = 1 / (1 - (K_0 + K_pi) * epsilon)
        K_0_undivided, K_pi_undivided, K_2_undivided = K_0, K_pi, K_2
        K_0, K_pi, K_2 = K_0 * g, K_pi * g, K_2 * g
        K_N = K_0 + K_pi

        delta_adj = floored(q["delta_adj"])
        zeta_L2_sup = floored(q["zeta_L2_sup"])
        zeta_L3 = floored(q["zeta_L3_sup"])
        beta_norm = floored(q["beta"])
        x_pi = floored(q["x_pi"])


        tau_rows = [exact(v) for v in count["tl"]]
        tau_rows_pi = [exact(v) for v in p["tau_rows_pi"]]
        k_x = ball(max(r / r_pi for r, r_pi in zip(tau_rows, tau_rows_pi))).sqrt()
        tau_pi = exact(q["tau_pi"]) / max(tau_rows_pi) * max(tau_rows)
        require(tau_pi <= exact(p["tau"]) * (1 + TAU_MARGIN), "the tau of the projected defect")
        N_prime = (K_pi * x_star).min(g * k_x * x_pi / c.sqrt() + K_pi * ball(q["x_star_box"]))


        require(ball(q["gradWs_L3"]) >= 0 and ball(q["sup_S"]) >= 0,
                "the bounds of S and of grad W^s are not negative")
        r_L = S_3 * (ball(q["gradWs_L3"]) + floor)
        beta = beta_norm / mu
        M_minus = ball(q["sup_S"]) / w0 + r_L / (2 * w0.sqrt()) + epsilon_prime + floor
        m_bound = 1 / w0 + 2 * P_half * M_minus
        rho = K_0 * x_star + N_prime + K_2 * ball(q["d_sup"]) + floor
        linear = 8 * P_half * L1_w * rho * rho
        constant = 4 * m_bound * rho * rho + 4 * P_half * rho * (x_star + 2 * beta * rho)
        r_inf = double_root_up((linear + (linear * linear + 4 * constant).sqrt()) / 2)
        bracket = m_bound + 2 * P_half * beta + 2 * P_half / K_N
        r_inf = r_inf.max(double_root_up((4 * rho * rho * bracket).sqrt()))
        r_max = 1 / (2 * K_N * L1_w)
        tests["master theorem (i)"] = 2 * K_N * L1_w * r_inf < 1
        tests["master theorem (ii)"] = 4 * rho * rho * bracket <= r_inf * r_inf
        tests["master theorem (iii)"] = (4 * m_bound * rho * rho
                                         + 4 * P_half * rho * (x_star + 2 * L1_w * rho * r_inf + 2 * beta * rho)
                                         <= r_inf * r_inf)
        quotients["master theorem (i)"] = 2 * K_N * L1_w * r_inf
        quotients["master theorem (ii)"] = 4 * rho * rho * bracket / (r_inf * r_inf)
        quotients["master theorem (iii)"] = (4 * m_bound * rho * rho
                                             + 4 * P_half * rho * (x_star + 2 * L1_w * rho * r_inf + 2 * beta * rho)
                                             ) / (r_inf * r_inf)


        s = [ball(v) for v in p["s"]]
        U = [[ball(v) for v in row] for row in p["U"]]
        J_a = list(p["J_a"])
        require(len(s) == k == len(U) and all(len(row) == k for row in U) and sorted(set(J_a)) == J_a
                and all(abs(s_i) > 0 for s_i in s),
                "sizes of s and U; J_a sorted; s_j != 0")
        frobenius = zero
        for i in range(k):
            for j in range(k):
                entry = sum((U[l][i] * U[l][j] for l in range(k)), zero) - (1 if i == j else 0)
                frobenius = frobenius + square_up(entry)
        u = root_up(frobenius)
        tests["(U4) |U^T U - I|_F < 1"] = u < 1
        quotients["(U4) |U^T U - I|_F < 1"] = u


        n_a = len(J_a)
        require(all(len(q[name]) == n_a for name in ("zeta_L3_sup", "zeta_L2_sup", "delta_adj", "c_norm", "e_row",
                                                     "res", "m0", "m1", "m2", "c_sup"))
                and all(len(row) == k for row in q["m1"])
                and all(0 <= i < k and 0 <= l < k for pairing in q["m2"] for i, l, _ in pairing),
                "lists of the adjoint components")
        require(J_a == list(range(k)), "every component is in J_a")
        rows = []
        components = []
        for n, j in enumerate(J_a):
            ell = (L1_w / w0.sqrt() * zeta_L2_sup[n]).min(S_3 * zeta_L3[n] / w0)
            adjoint_defect = delta_adj[n] + pin_charge(q, p, n, w0)
            delta = ell * (2 * rho) ** 2 + 2 * rho * root_up(square_up(adjoint_defect)
                                                             + square_up(ball(q["e_row"][n]) / mu))
            deviation = [abs(ball(q["m1"][n][i]) - (s[j] if i == j else 0)) for i in range(k)]
            linear_part = sum((deviation[i] * radius[i] for i in J_a), zero)
            pairing = q["m2"][n]
            pairs = {(min(i, l), max(i, l)) for i, l, _ in pairing}
            require(len(pairs) == len(pairing) == k * (k + 1) // 2, "a pairing m_{j,il} for every i <= l")
            quadratic_part = sum((abs(ball(v)) * radius[i] * radius[l] for i, l, v in pairing), zero)
            left = floor + delta + abs(ball(q["m0"][n])) + linear_part + quadratic_part + ball(q["res"][n])
            right = abs(s[j]) * radius[j]
            tests["inclusion of component %d" % (j + 1)] = left <= right
            quotients["inclusion of component %d" % (j + 1)] = left / right
            rows.append((j + 1, upper(delta), upper(left) / lower(right)))
            if details:
                offset = floor + abs(ball(q["m0"][n])) + linear_part + quadratic_part + ball(q["res"][n])
                components.append(dict(component=j + 1, ell=ell, adjoint_defect=adjoint_defect,
                                       error=ball(q["e_row"][n]), offset=offset, left=left, right=right))


        tests["(N5)"] = ball(q["gradW_lower"]) > 2 * rho / w0.sqrt() + floor
        quotients["(N5)"] = (2 * rho / w0.sqrt() + floor) / ball(q["gradW_lower"])
        if ratios is not None:
            ratios.update(quotients)

        numbers = dict(a=a, K_0=K_0, K_pi=K_pi, K_2=K_2, K_N=K_N, L1_w=L1_w, S_3=S_3, P_half=P_half, eps=epsilon,
                       eps_prime=epsilon_prime, eta=eta, x_star=x_star, N_prime=N_prime, M_minus=M_minus,
                       m_bound=m_bound, beta=beta, rho_star=rho, r_inf=r_inf, r_max=r_max, u=u)
        if details:

            model_form = ball(q["sup_S"]) / w0 + r_L / (2 * w0.sqrt())
            parts = dict(K_0_undivided=K_0_undivided, K_pi_undivided=K_pi_undivided, K_2_undivided=K_2_undivided,
                         g=g, eta=eta, epsilon=epsilon, epsilon_prime=epsilon_prime, model_form=model_form,
                         N_prime=N_prime, omega_c=omega_c, d_omega=d_omega, P_half=P_half, beta_norm=beta_norm,
                         mu=mu, zeta_L2_sup=zeta_L2_sup, u=u, rho=rho, r_inf=r_inf, K_N=K_N, M_minus=M_minus,
                         x_star=x_star, components=components)
            return numbers, rows, tests, parts
    return numbers, rows, tests


def report(numbers, rows, tests):


    up = {name: upper(v) for name, v in numbers.items()}
    print("S_3 " + numbers["S_3"].str(6))
    print("K_N %.6g = K_0 %.6g + K_pi %.6g; K_2 %.6g; eta %.3g"
          % (up["K_N"], up["K_0"], up["K_pi"], up["K_2"], up["eta"]))
    print("x %.4g N' %.4g rho <= %.4g m <= %.4g M_- <= %.5g beta <= %.5g P/2 <= %.6g L1w <= %.5g"
          % (up["x_star"], up["N_prime"], up["rho_star"], up["m_bound"], up["M_minus"], up["beta"], up["P_half"],
             up["L1_w"]))
    margin = lower(numbers["r_max"]) / up["r_inf"]
    print("r_inf %.4g r_max %.4g margin %.3g |U^T U - I|_F <= %.3g" % (up["r_inf"], up["r_max"], margin, up["u"]))
    for component, delta, ratio in rows:
        print("component %d: delta_j <= %.2e, left side / (|s_j| r_j) <= %.3g" % (component, delta, ratio))
    failed = [name for name, holds in tests.items() if not holds]
    print("the last inequalities: all %d tests hold" % len(tests) if not failed
          else "the last inequalities: the test " + failed[0] + " fails")
    return not failed


def units_by_code(work, plan, stages):








    from .driver.code import stage_code
    from .driver.stages import BY_NAME
    work = os.path.abspath(work)
    codes = {}
    for stage in stages:
        folder = inside(work, stage)
        require(os.path.isdir(folder), "the folder of the stage " + stage + " is in WORK")
        path = os.path.join(folder, "code.json")
        require(os.path.isfile(path), "the stage " + stage + " has no code.json")
        with open(path) as f:
            code = json.load(f)["sha256"]
        running = stage_code(BY_NAME[stage])["sha256"]
        require(code == running, "the stage %s was made by code %s, not by this package's %s"
                % (stage, code[:12], running[:12]))
        path = os.path.join(folder, "read.json")
        c = None
        if os.path.isfile(path):
            with open(path) as f:
                c = json.load(f).get("code")
        require(c == code, "the merge of %s was made by code %s, not by the stage's code %s"
                % (stage, "none" if c is None else str(c)[:12], code[:12]))
        found = set()
        for where, subfolders, names in os.walk(folder):
            for name in sorted(subfolders + names):
                entry = os.path.join(where, name)
                require(not os.path.islink(entry), "a linked folder or file in the stage %s: %s"
                        % (stage, os.path.relpath(entry, folder)))
            subfolders[:] = sorted(name for name in subfolders if not name.endswith(".tmp"))
            if where == folder or "read.json" not in names:
                continue
            unit = os.path.relpath(where, folder)
            with open(os.path.join(where, "read.json")) as f:
                c = json.load(f).get("code")
            require(c == code, "unit %s of stage %s was made by code %s, not by the stage's code %s"
                    % (unit, stage, "none" if c is None else str(c)[:12], code[:12]))
            found.add(unit)
        planned = set(plan(stage)["units"])
        require(found == planned, "the units of %s found in WORK are not its plan: missing %s, extra %s"
                % (stage, sorted(planned - found)[:5], sorted(found - planned)[:5]))
        codes[stage] = {"code": code, "units": len(found)}
    return codes


def report_codes(codes):

    for stage, c in codes.items():
        print("code of %s: %d units made by the stage's code %s, this package's" % (stage, c["units"], c["code"]))



TIED = ("leaves", "tree_parts", "trees", "exterior", "weights", "global_leaf", "assembly", "count")


def reads_current(store, work, stages):








    work = os.path.abspath(work)
    checked = 0
    empty = {}
    for stage in stages:
        folder = inside(work, stage)
        require(os.path.isdir(folder), "the folder of the stage " + stage + " is in WORK")
        lists = [("the merge of " + stage, os.path.join(folder, "read.json"), False)]
        for where, subfolders, names in os.walk(folder):
            subfolders[:] = sorted(name for name in subfolders if not name.endswith(".tmp"))
            if where == folder or "read.json" not in names:
                continue
            lists.append((stage + "/" + os.path.relpath(where, folder), os.path.join(where, "read.json"), True))
        for where, path, is_unit in lists:
            units_read = None
            if os.path.isfile(path):
                with open(path) as f:
                    units_read = json.load(f).get("units_read")
            require(isinstance(units_read, list), where + " lists no units read")
            try:
                store.require_current(where, units_read)
            except RuntimeError as e:
                require(False, str(e))
            checked += 1
            if is_unit and not [x for x in units_read if x[0] != "data_hash"]:
                if stage in TIED:
                    require(False, where + " read no other unit, and the units of " + stage + " record what they read")
                empty[stage] = empty.get(stage, 0) + 1
    return checked, empty




def units(ctx):
    return ["all"]


def run(ctx, unit):
    from .driver.stages import BY_NAME
    stages = [stage for stage, _ in SOURCES.values()] + CONSISTENCY_SUMMARIES + list(BY_NAME["final"].reads)
    summaries = {stage: ctx.store.summary(stage) for stage in dict.fromkeys(stages)}
    stages_passed(summaries)
    q = gather(summaries)
    p = parameters(ctx.params)
    check_consistency(q, p)
    units_of_format = ctx.store.plan("format")["units"]
    k = len(p["radius"])
    require(sum(1 for u in units_of_format if u.startswith("force_")) == k
            and sum(1 for u in units_of_format if u.startswith("generator_")) == k,
            "one force file and one generator file for every tangent (the units of format)")
    names = list(BY_NAME)
    before = names[:names.index("final")]
    read = one_file_each(ctx.store.work, ctx.store.plan, before)
    from .driver.store import file_checksum, package_checksum
    for path in sorted(OPENED):
        digest = file_checksum(os.path.join(ctx.data.root, path))
        require(path in read, "the data file " + path + " that final reads was read by no stage before it")
        require(read[path] == digest, "two contents of the data file " + path)
    hashed, listed = data_listed(ctx.store, ctx.data.root, ctx.store.plan("final").get("options", {}), read)
    merged = set(hashed.get("units", {}))
    for stage, unit, content in records(ctx.store.work, before):
        if stage != "data_hash" and unit is not None:
            data_named(stage, unit, content, merged)
    released = releases(ctx.store.work, before)
    print("released: %d stages and %d units, %d of them with an audit kept beside" % (released["stages"], released["units"], released["audited"]))
    package = package_checksum()
    restarted = starts_and_package(ctx.store.work, before, package)
    remade = {where: c["remade"] for where, c in restarted.items() if c["remade"]}
    print("remade: %d units failed a test at a start in another WORK and were remade here (%d of them an arithmetic test)%s"
          % (len(remade), sum(1 for r in remade.values() if all(x["arithmetic"] for x in r)),
             "".join("; %s (%s, %s): %s" % (where, x["from"], x["kind"], x["message"]) for where, r in sorted(remade.items())
                     for x in r)))
    print("starts: every unit and merge before final ran this package %s, no unit with a failed test; "
          "%d units or merges started more than once or stopped by a check of the machine or, for a merge, by a test"
          % (package[:12], len(restarted)))
    quotients = {}
    numbers, rows, tests = last_inequalities(q, p, ratios=quotients)
    codes = units_by_code(ctx.store.work, ctx.store.plan, before)
    report_codes(codes)
    current, empty = reads_current(ctx.store, ctx.store.work, before)
    print("units read: %d units and merges checked are current" % current)
    for stage, n in empty.items():
        print("units read: %s: %d units read no other unit" % (stage, n))
    passed = report(numbers, rows, tests)
    bad = [name for name, v in numbers.items() if not v.is_finite()]
    if bad:
        require(False, "the last inequalities: the numbers " + ", ".join(bad) + " are not finite")
    ends = {name: upper_end(v) for name, v in quotients.items()}
    inclusions = [name for name in ends if name.startswith("inclusion of component ")]
    largest = max(inclusions, key=lambda name: ends[name]) if inclusions else None
    ctx.store.put("last_step", summary=dict(numbers, data_sha256=data_digest(read), data_files=len(read),
                                            tests=tests, passed=passed, codes=codes, reads_checked=current,
                                            reads_empty=empty, package=package, restarted=restarted,
                                            data_list_sha256=hashed.get("list_sha256"), data_listed=len(listed),
                                            released=released,
                                            quotients={name: x.hex() for name, x in ends.items()},
                                            largest_quotient=None if largest is None else ends[largest].hex(),
                                            largest_quotient_of=largest))
    require(passed, "the last inequalities")


def merge(ctx):
    return ctx.store.get("final", "all", "last_step")[1]

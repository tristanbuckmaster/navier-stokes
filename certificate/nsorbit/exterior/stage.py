


import hashlib

from ..arith import range_monitor_numpy as monitor
from ..arith.checks import require
from ..plane import admissible_charge
from ..weights.stage import tail_state
from . import labels as labels_module


def arrays_digest(arrays):


    return hashlib.sha256(b"".join(arrays[name].tobytes() for name in sorted(arrays))).hexdigest()


def units(ctx):
    return ["all"]


def run(ctx, unit):
    require(monitor.active() and monitor.rewritten(labels_module) and monitor.rewritten(admissible_charge),
            "the exterior stage and its modules run under the range monitor")
    par = dict(ctx.params, **ctx.data.stage_parameters())
    enc, cc, table, cells, tail_summary, _ = tail_state(ctx)
    suprema, _ = ctx.store.get("cell_suprema", "all", "deactivated_charges")
    charges, charges_summary = ctx.store.get("global_leaf", "all", "global_charges")
    labels = labels_module.exterior_labels(enc, cells, table, suprema, dict(charges, lb=int(charges_summary["lb"])),
                                           a_lo=par["a_lo"], a_hi=par["a_hi"], kappa=par["kappa_deactivated"])
    rows, layers, rows_summary = admissible_charge.admissible_charges(
        enc, cc, bool(tail_summary["passed"]), n_max=par["plane_credit_n_max"], layers=par["plane_credit_layers"],
        fraction=par["plane_credit_fraction"], z0=par["plane_credit_z0"], height_fraction=par["plane_credit_height_fraction"])
    seen = monitor.report()
    labels.update(range_events=seen["events"], glob_D=arrays_digest(charges), deactivated_D=arrays_digest(suprema))
    labels["passed"] = labels["passed"] and seen["events"] == 0
    rows_summary.update(rows=rows, layers_rows=layers, range_events=seen["events"])
    rows_summary["passed"] = seen["events"] == 0
    ctx.store.put("labels", summary=labels)
    ctx.store.put("plane_credit_rows", summary=rows_summary)
    require(labels["passed"] and rows_summary["passed"], "the exterior tests pass and the range monitor saw no event")


def merge(ctx):
    _, labels = ctx.store.get("exterior", "all", "labels")
    _, rows = ctx.store.get("exterior", "all", "plane_credit_rows")
    return dict(labels=labels, plane_credit_rows=rows, passed=labels["passed"] and rows["passed"])


from nsorbit.arith import range_monitor_numpy as monitor
from nsorbit.arith.checks import require


def units(ctx):

    return ["all"]


def tail_state(ctx):


    from nsorbit.bounds import bernstein
    from nsorbit.cells import mode_weights
    from nsorbit.weights import class_certificates, functions, tail
    require(monitor.active() and all(monitor.rewritten(m) for m in (tail, functions, class_certificates, bernstein, mode_weights)),
            "the modules of the tests of the weights run under the range monitor")
    data, par = ctx.data, ctx.params
    arrays, _ = ctx.store.get("bounds_second_model", "all", "potentials")
    scalars = ctx.store.summary("bounds_second_model")
    potentials = dict(arrays, L0=float.fromhex(scalars["L0"]), r_c=float.fromhex(scalars["r_c"]), m=int(scalars["m"]),
                      a_frame=float.fromhex(scalars["a_frame"]))
    tree, _ = ctx.store.get("cell_suprema", "all", "deactivated_charges")
    table, cells = data.weights(), data.cells()
    enc = tail.tail_enclosures(data.weight_functions(), potentials, forcing_modes=data.forcing_modes(),
                               a_lo=float(par["omega1_low"] / par["m"]), a_hi=float(par["omega1_high"] / par["m"]),
                               c0=float(par["c_form"]))
    cc = tail.certificate_cells(enc, tree, table, cells)
    summary, entries = tail.tail_tests(enc, cc, low_table=data.weights_low(), c_theorem=float(par["c"]))
    return enc, cc, table, cells, summary, entries


def run(ctx, unit):


    _, _, _, _, summary, entries = tail_state(ctx)
    seen = monitor.report()
    summary.update(range_events=seen["events"], range_results=seen["results"], range_sums=seen["sums"])
    summary["passed"] = summary["passed"] and seen["events"] == 0
    ctx.store.put("pointwise_entries", summary=entries)
    ctx.store.put("weights", summary=summary)
    require(summary["passed"], "the weights pass the pointwise tests, the tables, the low table and the range monitor")


def merge(ctx):

    _, summary = ctx.store.get("weights", "all", "weights")
    ctx.store.put("weights", summary=summary)
    require(summary["passed"], "the weights pass the pointwise tests, the tables, the low table and the range monitor")
    return summary

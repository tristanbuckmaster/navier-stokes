


import sys

import numpy as np

from ..arith.checks import require

PARTS = 3
FAMILIES = {"b": dict(tol=1.5e-7, chunk=800), "X": dict(tol=5e-8, chunk=1200)}
N = 18
CACHE = 8
RADIUS_OF_SUPPORT = 135
MONITORED = tuple(__package__ + "." + name for name in ("fields", "covers", "enclosures"))
FIELD_NAMES = {"b": "force_%02d", "X": "generator_%02d"}


def units(ctx):
    return ["columns"] + ["%s_%d" % (f, i) for f in FAMILIES for i in range(PARTS)]


def _splines(ctx):
    from .splines import HoldSplines
    return HoldSplines(ctx.data.hold_splines())


def _boxes(cells):
    return {c: tuple(float(v) for v in e["box"]) for c, e in cells.items()}


def run(ctx, unit):
    cells = ctx.data.cells()["cells"]
    if unit == "columns":
        from .columns import rounding_of_columns
        splines = _splines(ctx)
        require(splines.check_traces() and splines.check_structure(), "the hold splines pass their exact tests")
        boxes = _boxes(cells)
        rounding = rounding_of_columns(splines, {c: (boxes[c], int(e["J"])) for c, e in cells.items()}, ctx.data.hold, processes=4)
        ctx.store.put("columns", summary={name: value.hex() for name, value in rounding.items()})
        return
    family, part = unit.split("_")
    from ..arith import range_monitor_torch
    range_monitor_torch.install(MONITORED)
    from .enclosures import HoldErrors, family_part
    require(range_monitor_torch.loaded_modules() >= set(MONITORED)
            and all(sys.modules[name].math is range_monitor_torch.math for name in MONITORED),
            "fields, covers and enclosures were compiled with the range monitor and see its math")
    splines = _splines(ctx)
    names = [FIELD_NAMES[family] % (l + 1) for l in range(splines.holds)]
    errors = HoldErrors(splines, ctx.data, names, family, N=N, radius_of_support=RADIUS_OF_SUPPORT, cache=CACHE, **FAMILIES[family])
    out = family_part(errors, _boxes(cells), int(part), PARTS, ctx.data.hold)
    ctx.store.put("part", arrays={k: np.asarray(v) for k, v in out.items()})


def merge(ctx):
    from .merge import merge_parts
    cells = ctx.data.cells()["cells"]
    parts = {f: [ctx.store.get("holds", "%s_%d" % (f, i), "part")[0] for i in range(PARTS)] for f in FAMILIES}
    rounding = {name: float.fromhex(v) for name, v in ctx.store.get("holds", "columns", "columns")[1].items()}
    modes = {tuple(int(v) for v in c.split(",")) if isinstance(c, str) else c: J for c, J in ctx.data.hold_error_modes().items()}
    require(all(modes[c] <= int(e["J"]) for c, e in cells.items()), "the mode bound J'(K) of the hold errors is at most J(K) on every cell")
    budgets = ctx.data.errors()["cells"]
    budgets = {tuple(int(v) for v in c.split(",")) if isinstance(c, str) else c: e for c, e in budgets.items()}
    summary, errors, GH = merge_parts(parts["b"], parts["X"], _boxes(cells), modes, rounding, ctx.params["w0"], budgets)
    summary["cells"] = {"%d,%d,%d" % c: {t: v.hex() for t, v in e.items()} for c, e in errors.items()}
    summary["b"] = [FIELD_NAMES["b"] % (l + 1) for l in range(len(GH))]
    summary["generators"] = [FIELD_NAMES["X"] % (l + 1) for l in range(len(GH))]
    for key in ("eps_b", "eps_l", "eps_Xi_frobenius", "eps_Xi", "round_Xh", "eps_chi", "ET_root", "ET", "round_Xi2", "round_b", "round_Xb"):
        summary[key] = "%d/%d" % (summary[key].numerator, summary[key].denominator)
    summary["pin_gram"] = dict(GH=[[float(v).hex() for v in row] for row in GH], ET=summary["ET"], round_Xi2=summary["round_Xi2"], round_Xh=summary["round_Xh"])
    summary["above_budget"] = [["%d,%d,%d" % q, t] for q, t in summary["above_budget"]]
    summary["largest_ratio"] = float(summary["largest_ratio"]).hex()
    require(summary["passed"], "hold errors within the budgets and no range event")
    return summary

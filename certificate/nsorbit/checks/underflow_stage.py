
from nsorbit.arith.checks import require
from nsorbit.checks.underflow import merged, underflow_summary

PARTS = 8
DOUBLES = ("smallest", "largest")


def _stored(summary):
    return {k: (float(v).hex() if k in DOUBLES else v) for k, v in summary.items()}


def _read(summary):
    return {k: (float.fromhex(v) if k in DOUBLES else v) for k, v in summary.items()}


def units(ctx):

    from nsorbit.cells.leaf_setup import option_sets
    return ["%d:%d" % (first, i) for first in option_sets(ctx) for i in range(PARTS)]


def run(ctx, unit):

    from nsorbit.cells.leaf_setup import leaf_setup_of
    first, part = (int(x) for x in unit.split(":"))
    S = leaf_setup_of(ctx, first, with_columns=False)
    cells = sorted(S.cells["cells"])[part::PARTS]
    ctx.store.put("range", summary=_stored(underflow_summary(S, ctx.data.model_harmonics, cells)))


def merge(ctx):

    from nsorbit.cells.leaf_setup import option_sets
    out = {}
    for first in option_sets(ctx):
        parts = [_read(ctx.store.get("underflow", "%d:%d" % (first, i), "range")[1]) for i in range(PARTS)]
        out[str(first)] = _stored(merged(parts, len(ctx.data.cells()["cells"])))
    passed = all(v["passed"] for v in out.values())
    summary = dict(options=out, passed=passed)
    ctx.store.put("underflow", summary=summary)
    require(passed, "the host scalars of the leaves keep their range on every cell, for every set of leaf options")
    return summary

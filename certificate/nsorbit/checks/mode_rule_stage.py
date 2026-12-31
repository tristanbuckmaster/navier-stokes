

import json

from ..cells.charges import ChargeOptions
from ..cells.leaf_setup import leaf_options_for_block
from ..cells.mode_weights import ModeWeights
from ..arith.checks import require
from .mode_rule import mode_rule_tests


def units(ctx):
    return ["all"]


def run(ctx, unit):
    data = ctx.data
    cells = {k: dict(DL=v["DL"], J=v["J"]) for k, v in data.cells()["cells"].items()}
    errors = data.errors()
    runs = data.block_runs()
    first = [r for r in runs if r[0] <= 0 <= r[1]]
    join_options = data.block_options(0)
    join = leaf_options_for_block(ctx, 0)
    others = [r for r in runs if r not in first]
    other_runs = [leaf_options_for_block(ctx, r[0]) for r in others]
    ported_runs = [leaf_options_for_block(ctx, r[0]) for r in others if data.block_options(r[0])["port_folders"] > 0]
    table = data.weights()
    table.setdefault("upsilon", table.get("ups"))
    d8 = float(join_options["options"].get("d8", ChargeOptions().frequency_share))
    summary = mode_rule_tests(ModeWeights(table), cells, [tuple(h) for h in errors["W"]], errors["cells"],
                             join, other_runs, ported_runs, d8)
    summary["runs"] = json.loads(json.dumps(runs))
    ctx.store.put("mode_rule", summary=summary)
    require(summary["passed"], "the tests of the mode tables and of the free data pass; failed: " + ", ".join(summary["failed"]))


def merge(ctx):
    _, summary = ctx.store.get("mode_rule", "all", "mode_rule")
    return summary

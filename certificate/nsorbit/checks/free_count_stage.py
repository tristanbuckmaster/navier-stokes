
from ..arith.checks import require
from ..cells.leaf_setup import LeafOptions
from .free_count import count_free, index_from_data


def units(ctx):
    return ["all"]


def run(ctx, unit):
    data, par = ctx.data, ctx.params
    k = int(par["k"])
    cells = {key: dict(DL=v["DL"], J=v["J"]) for key, v in data.cells()["cells"].items()}
    join, leaves = data.join_options(), LeafOptions
    summary = count_free(index_from_data(data, k), cells, k=k, l_star=int(par["l_star"]),
                        reach=int(join.get("dp", leaves.port_reach)), reach_low=int(join.get("dp3", leaves.port_reach_low)),
                        l_low=int(join.get("lp3", leaves.l_ports_low)))
    ctx.store.put("free_count", summary=summary)
    require(summary["passed"], "every named port column is used by some cell")


def merge(ctx):
    _, summary = ctx.store.get("free_count", "all", "free_count")
    return summary

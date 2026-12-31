








from __future__ import annotations

import json
import multiprocessing
import os
import sys

import numpy as np

from ..data import require
from ..driver.ranks import run_ranks
from ..driver.store import untyped, as_double

SHIFT = 1e-19
SHIFT_MAX = 1e-15
RETRY_FACTOR = 10 ** 4
GROUP_BOUNDS = [0, 1]


def units(ctx) -> list[str]:
    return ["all"]


def _block_files(paths):


    from .tree_stage import RECURSION_DEPTH
    sys.setrecursionlimit(max(sys.getrecursionlimit(), RECURSION_DEPTH))
    block_path, tree_path = paths
    with open(block_path) as f:
        rec = json.load(f)
    with open(tree_path) as f:
        tree = json.load(f)
    return rec, untyped(tree["tree"]), untyped(tree["index"])


def _blocks(ctx) -> dict:


    from .tree_stage import RECURSION_DEPTH
    sys.setrecursionlimit(max(sys.getrecursionlimit(), RECURSION_DEPTH))
    paths, roots = [], []
    for u in ctx.store.summary("trees")["blocks"]:
        for name in ("block", "tree"):
            if os.path.exists(ctx.store.path("trees", u, name + ".npz")):
                ctx.store.checked("trees", u, name + ".npz")
        paths.append((ctx.store.checked("trees", u, "block.json"), ctx.store.checked("trees", u, "tree.json")))
        roots.append([ctx.store.checked("trees", u, "root.npz"), ctx.store.checked("trees", u, "root.json")])
    read = []
    if paths:
        with multiprocessing.get_context("fork").Pool(min(8, os.cpu_count() or 1, len(paths))) as pool:
            read = pool.map(_block_files, paths, chunksize=1)
    out = {}
    for (rec, tree, index), root in zip(read, roots):
        out[rec["l"]] = dict(summary=rec, root=root, tree=tree, index=index)
    return out


def _storable(x):

    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, dict):
        return {k: _storable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(_storable(v) for v in x)
    return x


def _mode_rule(setup) -> dict:


    rule = setup.rule
    return {"index": dict(rule.cell_column), "l_max": [int(v) for v in rule.top_block]}


def _common(ctx, setup) -> dict:

    p, cells = ctx.params, setup.cells
    errors = ctx.data.errors()
    table = {K: dict(box=v["box"], J=v["J"], shifts=v.get("DL"), coupled=v.get("coupled"), tau_factor=v["taufac"])
             for K, v in cells["cells"].items()}
    holds = {K: all(k in errors["cells"].get(K, {}) for k in ("eb", "eX", "xD")) for K in table}

    return dict(l_star=int(p["l_star"]), q=setup.q, m=setup.m, depth=cells.get("Lmax"), H0=cells["H0"],
                tau_nominal=p["tau_nominal"], tau_max=p["tau"], cells=table, mode_rule=_mode_rule(setup),
                Q_table=dict(setup.Q_of), budgets=dict(l_b=errors["lb"], hold_terms=holds))


def _inputs(ctx, l: int) -> dict:
    o = ctx.data.block_options(l)
    return dict(budgets=True, holds=o["hold_folders"] > 0, port_families=o["port_folders"])


def _decoded(x):


    if isinstance(x, dict):
        return {k: _decoded(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_decoded(v) for v in x]
    if isinstance(x, str) and (x.startswith(("0x", "-0x")) or x in ("inf", "-inf", "nan")):
        return as_double(x)
    return x


def run(ctx, unit: str) -> None:
    from ..assembly.final_system import sweep_phase
    from ..assembly.index_checks import check_index
    from ..assembly.index_layout import index_of_run
    from ..assembly.skeleton_data import book_tables
    from ..cells.leaf_setup import leaf_setup_of
    l_star = int(ctx.params["l_star"])
    setup = leaf_setup_of(ctx, 0)
    blocks = _blocks(ctx)
    require(sorted(blocks) == list(range(l_star + 1)), "assembly: a root for every block 0..l_*")
    cfg = dict(work=ctx.unit_folder(), L=l_star, group_bounds=GROUP_BOUNDS,
               real_roots={0: blocks[0]["root"]}, block_roots={l: blocks[l]["root"] for l in range(1, l_star + 1)},
               global_leaf=ctx.store.checked("global_leaf", "all", "global_leaf.npz"),
               credits=ctx.store.checked("plane_patches", None, "credits.npz"), delta=SHIFT)
    final_table = sweep_phase(cfg, "table")
    from ..cells.skeleton import block_numbering
    cells = {K: dict(v, shifts=v.get("DL")) for K, v in setup.cells["cells"].items()}
    skeletons, surrogate = book_tables(lambda a: block_numbering(setup, a, gauges=True), setup.last_block, cells,
                                       dict(setup.Q_of), setup.q, setup.m, setup.cells.get("Lmax"), setup.cells["H0"],
                                       l_star, ctx.data, workers=min(8, os.cpu_count() or 1))
    labels = [_decoded(ctx.store.get("weights", "all", "pointwise_entries")[1]),
              _decoded(ctx.store.get("exterior", "all", "labels")[1])]
    patches = ctx.store.summary("plane_patches")
    plane_credit = dict(summary=_decoded(ctx.store.get("exterior", "all", "plane_credit_rows")[1]),
                        spec=_decoded(patches["spec"]), segments=_decoded(patches["segments"]))
    tables = dict(skeletons=skeletons, surrogate=surrogate, final=final_table, plane_credit=plane_credit,
                  label_summaries=labels)
    index = check_index(index_of_run(_common(ctx, setup), blocks, {l: _inputs(ctx, l) for l in blocks}, tables))
    require(index["outcome"] == "PASS", "assembly: every test of the index data passed")
    shared = blocks[0]["index"]["extra"]["shared"]
    require(all(b["index"]["extra"]["shared"] == shared for b in blocks.values()),
            "assembly: all blocks formed with one set of shared data")
    cfg["index_check"] = dict(b=index["b"], L=l_star, lc=GROUP_BOUNDS[1] - 1, group_bounds=GROUP_BOUNDS, shared=shared,
                              passed=index["outcome"] == "PASS")
    run_ranks(_phase, len(ctx.cards), cfg["work"], cfg, "complex")
    final = run_ranks(_phase, len(ctx.cards), cfg["work"], cfg, "real")[0]
    require(all(final["t_block"][str(l)] == blocks[l]["summary"]["n_neg"] for l in range(1, l_star + 1))
            and final["t_real"]["0"] == blocks[0]["summary"]["n_neg"],
            "assembly: every root carries the negative directions its tree found")
    require(final["sur"] < RETRY_FACTOR * final["delta"] and final["delta"] == SHIFT <= SHIFT_MAX
            and final["eps"] == 0 and final["map_checked"],
            "assembly: residual below the shift, eps = 0, identification of the partner modes tested")
    require(final["outcome"] == "PASS", "assembly: n_- = b in the final system")
    keys = index.get("keys")
    ctx.store.put("assembly", arrays={} if keys is None else {"keys": np.asarray(keys, dtype=np.int64)},
                  summary={"index": _storable({k: v for k, v in index.items() if k != "keys"}), "final": _storable(final)})
    print("n_neg", final["n_neg"], "b", final["b"])


def _phase(rank, world, rendezvous, cfg, phase):
    from ..assembly.final_system import sweep_phase
    return sweep_phase(dict(cfg, rendezvous=rendezvous, rank=rank, world=world), phase)


def merge(ctx) -> dict:
    _, rec = ctx.store.get("assembly", "all", "assembly")
    return dict(rec, passed=True)

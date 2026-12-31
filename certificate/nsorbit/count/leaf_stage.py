





from __future__ import annotations

import functools
import json
import math
import os
import sys
from fractions import Fraction

import numpy as np

from ..data import require
from ..driver.store import typed


def _ranges(ctx) -> list[dict]:
    return list(ctx.data.leaf_ranges())


def _name(i: int, r: dict) -> str:
    return f"r{i:02d}_{r['first']:02d}_{r['last']:02d}"


WORKERS_PER_CARD = 2


def units(ctx) -> list[str]:
    return [_name(i, r) for i, r in enumerate(_ranges(ctx))]


def _setup_of(data_root: str, work: str, first_block: int):


    from ..arith import build
    from ..cells.leaf_setup import leaf_setup_of
    from ..driver.worker import Context
    build.set_build_dir(os.path.join(os.path.abspath(work), "build"))
    return leaf_setup_of(Context(data_root, work, "leaves", None), first_block)


def _workers_per_card(ctx) -> int:


    options = ctx.store.plan("leaves").get("options", {})
    wanted = int(options.get("leaf_workers") or WORKERS_PER_CARD)
    cpus = int(options.get("cpus") or wanted * len(ctx.cards))
    return max(1, min(wanted, cpus // max(1, len(ctx.cards))))


def read_inputs(ctx) -> None:








    ctx.store.get("cell_suprema", "all", "cell_constants")


def run(ctx, unit: str) -> None:
    from ..cells.block_leaves import leaves_of_blocks
    read_inputs(ctx)
    i = int(unit[1:3])
    r = _ranges(ctx)[i]
    require(_name(i, r) == unit, "leaves: the unit names its range of blocks")
    blocks = list(range(r["first"], r["last"] + 1))
    out = ctx.unit_folder()
    per_card = _workers_per_card(ctx)
    print(f"leaves {unit}: {per_card} workers per card on {len(ctx.cards)} cards", file=sys.stderr, flush=True)
    from ..cells.leaf_setup import leaf_setup_of
    parent_setup = leaf_setup_of(ctx, blocks[0])
    made = leaves_of_blocks(functools.partial(_setup_of, ctx.data.root, ctx.work, blocks[0]), blocks, r.get("cells"),
                            out, list(range(len(ctx.cards))), memory=r["engine"],
                            workers_per_card=per_card, parent_setup=parent_setup)
    for l in blocks:
        reasons = sorted(set(map(str, made[l]["failed"].values())))
        from ..driver.worker import kind_of_stop
        machine = bool(reasons) and all(kind_of_stop(x, "failed") == "machine" for x in reasons)
        require(not made[l]["failed"], f"leaves of block {l}: every cell gives a leaf; "
                + ("reasons of the machine only: " if machine else "reasons: ")
                + json.dumps(reasons[:20] + (["and %d more" % (len(reasons) - 20)] if len(reasons) > 20 else [])))
        os.makedirs(os.path.join(out, str(l)), exist_ok=True)
        with open(os.path.join(out, str(l), "index.json"), "w") as f:
            json.dump(typed(made[l]), f)
    ctx.store.put("leaves", summary={"blocks": {str(l): {"cells": len(made[l]["leaves"])} for l in blocks}})


def check_cover(ctx) -> None:

    from ..cells.leaf_setup import leaf_setup_of
    setup = leaf_setup_of(ctx, 0)
    ranges, last = _ranges(ctx), setup.last_block
    for l in range(int(ctx.params["l_star"]) + 1):
        entries = [r for r in ranges if r["first"] <= l <= r["last"]]
        require(entries, f"leaf ranges: block {l} lies in a range")
        if any(r["cells"] is None for r in entries):
            require(len(entries) == 1, f"leaf ranges: block {l} is formed once")
            continue
        lists = [{tuple(c) for c in r["cells"]} for r in entries]
        union = set().union(*lists)
        require(sum(map(len, lists)) == len(union) and {c for c in setup.cells["cells"] if last(c) >= l} <= union,
                f"leaf ranges: every active cell of block {l} in exactly one entry")


def units_of_block(ctx, l: int) -> list[str]:

    return [_name(i, r) for i, r in enumerate(_ranges(ctx)) if r["first"] <= l <= r["last"]]


def merge(ctx) -> dict:

    check_cover(ctx)
    cells: dict[str, int] = {}
    for u in units(ctx):
        _, rec = ctx.store.get("leaves", u, "leaves")
        for l, x in rec["blocks"].items():
            cells[l] = cells.get(l, 0) + x["cells"]
    return {"cells_of_block": cells, "passed": True}

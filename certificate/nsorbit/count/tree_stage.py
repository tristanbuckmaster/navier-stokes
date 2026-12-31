














import json
import math
import os
import sys

import numpy as np

from nsorbit.data import require
from nsorbit.driver.store import typed, untyped

SHIFT = 1e-19


HOST_BYTES = 118e9


HOST_BYTES_PART = {65: 118e9}



RECURSION_DEPTH = 10 ** 5


def restrict(tree, cells):





    if isinstance(tree, str):
        cell = tuple(int(part) for part in tree.split(","))
        return cell if cell in cells else None
    left = restrict(tree[0], cells)
    right = restrict(tree[1], cells)
    if left is not None and right is not None:
        return [left, right]
    return left if right is None else right


def columns_of(index, l):

    extra = index["extra"]
    if l > 0:
        return len(extra["columns"])
    grouped = sum(len(group[2]) for group in extra["column_groups"])
    return grouped + len(extra["ports"]) + len(extra["real_ports"])


def entries(ctx, l):

    return [(position, leaf_range) for position, leaf_range in enumerate(ctx.data.leaf_ranges())
            if leaf_range["first"] <= l <= leaf_range["last"]]


def index_of_block(ctx, l):

    from nsorbit.cells.block_leaves import merge_indexes
    from nsorbit.count.leaf_stage import units_of_block

    holders = units_of_block(ctx, l)
    require(all(ctx.store.unit_done("leaves", unit) for unit in holders),
            f"tree of block {l}: its leaves are complete")
    held_indexes = []
    for unit in holders:
        with open(ctx.store.checked("leaves", unit, os.path.join(str(l), "index.json"))) as stream:
            held_indexes.append(untyped(json.load(stream)))
    index = held_indexes[0] if len(held_indexes) == 1 else merge_indexes(held_indexes)
    index["_folders"] = [ctx.store.path("leaves", unit, str(l)) for unit in holders]
    return index


def index_of_part(ctx, l, j):





    from nsorbit.count.leaf_stage import _name

    position, leaf_range = entries(ctx, l)[j]
    unit = _name(position, leaf_range)
    require(ctx.store.unit_done("leaves", unit), f"part {j} of block {l}: its leaves are complete")
    with open(ctx.store.checked("leaves", unit, os.path.join(str(l), "index.json"))) as stream:
        index = untyped(json.load(stream))
    index["_folders"] = [ctx.store.path("leaves", unit, str(l))]
    return index


def parts(ctx, l):

    return [[tuple(cell) for cell in leaf_range["cells"]] for (_, leaf_range) in entries(ctx, l)]


def host_bytes_of_part(first):

    keys = [key for key in HOST_BYTES_PART if key <= first]
    return HOST_BYTES_PART[max(keys)] if keys else HOST_BYTES


def tree_leaf_reader(places, index):




    import torch

    from nsorbit.cells.block_leaves import STORE_AS_FORM, _leaf_file
    from nsorbit.elimination.block import LowerTriangles

    leaves = index['leaves']
    by_cell, slot = {}, []
    for i, x in enumerate(leaves):
        at = by_cell.setdefault(tuple(x[0]), [])
        slot.append(len(at))
        at.append(i)
    block = index['extra']['block']
    listings = {}

    def listed(unit):
        if unit not in listings:
            require(not os.path.exists(os.path.join(unit, 'RELEASED'))
                    and not os.path.exists(os.path.join(os.path.dirname(unit), 'RELEASED')),
                    'the leaves of a block are read from a unit whose arrays are kept')
            with open(os.path.join(unit, 'DONE')) as stream:
                listings[unit] = json.load(stream)
        return listings[unit]

    def path(c):
        found = [os.path.join(p, _leaf_file(c)) for p in places if os.path.exists(os.path.join(p, _leaf_file(c)))]
        require(len(found) == 1, 'the leaves of a cell lie in exactly one place of the block')
        unit = os.path.dirname(os.path.dirname(found[0]))
        require(os.path.relpath(found[0], unit) in listed(unit), 'a leaf array is read only if its unit lists it with its sum')
        return found[0]

    def read_leaf(i):
        k = slot[i]
        with np.load(path(tuple(leaves[i][0]))) as f:
            if 'lt_hi_%d' % k in f.files:
                hi, lo = f['lt_hi_%d' % k], f['lt_lo_%d' % k]
                n = (math.isqrt(8 * len(hi) + 1) - 1) // 2
                require(n * (n + 1) // 2 == len(hi), 'a lower triangle of order n has n(n + 1)/2 entries')
                return LowerTriangles(hi, lo, n), None, 0, 0
            return torch.from_numpy(f['hi_%d' % k]), torch.from_numpy(f['lo_%d' % k]), 0, 0

    def as_form(i):
        c, key, ids = leaves[i][:3]
        single = len(by_cell[tuple(c)]) == 1 if block == 0 else key == 'C'
        return single and len(ids) >= STORE_AS_FORM

    read_leaf.as_form = as_form
    read_leaf.block = block
    return read_leaf


def block_call(ctx, l, index, sizes, host_bytes=HOST_BYTES, **options):






    from nsorbit.elimination.block import eliminate_block
    from nsorbit.elimination.stored_forms import Arena

    cells = frozenset(tuple(leaf[0]) for leaf in index["leaves"])
    sys.setrecursionlimit(max(sys.getrecursionlimit(), RECURSION_DEPTH))
    tree = restrict(ctx.data.elimination_order(l), cells)
    front_folder = os.path.join(ctx.unit_folder(), "fronts")
    os.makedirs(front_folder, exist_ok=True)
    stage = np.asarray(index["stage"]) if l == 0 else None
    read_leaf = tree_leaf_reader(index["_folders"], index)
    device = ctx.device
    if device == "cuda":
        import torch

        device = torch.device("cuda", torch.cuda.current_device())
    arena = Arena(device, sizes["device"] * 1e9, host_bytes)
    leaf_variables = [(c, k, np.asarray(ids, np.int64)) for c, k, ids, file, slot in index["leaves"]]
    result = eliminate_block(leaf_variables, tree, index["kept"], int(index["complex"]), read_leaf, arena,
                             delta=SHIFT, card_gb=sizes["card"], stage=stage,
                             n_columns=columns_of(index, l), dump_dir=front_folder,
                             packed=read_leaf.as_form, **options)
    return tree, cells, result, int(arena.peak)


def plain_file_name(name):

    if not name or name in (".", "..") or os.sep in name or (os.altsep and os.altsep in name):
        raise ValueError(f"not a plain file name: {name!r}")
    return name


def part_name(l, j):
    return f"l{l:02d}_p{j}"


def block_name(l):
    return f"l{l:02d}"


def decoded(value):





    if isinstance(value, dict):
        return {key: decoded(item) for key, item in value.items()}
    if isinstance(value, list):
        return [decoded(item) for item in value]
    if isinstance(value, str) and (value.startswith(("0x", "-0x")) or value in ("inf", "-inf", "nan")):
        return float.fromhex(value)
    return value




def part_units(ctx):

    names = []
    for l in range(int(ctx.params["l_star"]) + 1):
        count = len(entries(ctx, l))
        if count > 1:
            names.extend(part_name(l, j) for j in range(count))
    return names


def part_run(ctx, unit):

    l = int(unit[1:3])
    j = int(unit.partition("_p")[2])
    index = index_of_part(ctx, l, j)
    leaf_range = entries(ctx, l)[j][1]
    _, _, (arrays, numbers), host_peak = block_call(ctx, l, index, leaf_range["tree"],
                                                    host_bytes=host_bytes_of_part(leaf_range["first"]),
                                                    parts=parts(ctx, l), part=j,
                                                    handed_dir=ctx.unit_folder())
    numbers["host_peak_bytes"] = host_peak
    ctx.store.put("part", arrays=arrays, summary=numbers)


def part_merge(ctx):

    results = {}
    for name in part_units(ctx):
        require(ctx.store.unit_done("tree_parts", name), f"parts of the blocks: part {name} is complete")
        _, numbers = ctx.store.get("tree_parts", name, "part")
        results[name] = numbers
    return {"parts": results, "passed": True}




def units(ctx):

    return [block_name(l) for l in range(int(ctx.params["l_star"]) + 1)]


def run(ctx, unit):






    l = int(unit[1:])
    index = index_of_block(ctx, l)
    block_entries = entries(ctx, l)
    if len(block_entries) == 1:
        tree, cells, (arrays, numbers, result), host_peak = block_call(
            ctx, l, index, block_entries[0][1]["tree"], block_data=index["extra"])
    else:
        part_unit_names = [part_name(l, j) for j in range(len(block_entries))]
        require(all(ctx.store.unit_done("tree_parts", name) for name in part_unit_names),
                f"tree of block {l}: its parts are complete")
        part_results = []
        for name in part_unit_names:
            part_arrays, part_numbers = ctx.store.get("tree_parts", name, "part")
            part_results.append((part_arrays, decoded(part_numbers)))
        handed_folder = os.path.join(ctx.unit_folder(), "handed")
        os.makedirs(handed_folder, exist_ok=True)
        for name in part_unit_names:
            for file_name in sorted(os.listdir(ctx.store.path("tree_parts", name, ""))):
                if file_name.startswith("complement_"):
                    file_name = plain_file_name(file_name)
                    os.link(ctx.store.checked("tree_parts", name, file_name),
                            os.path.join(handed_folder, file_name))
        require(len({leaf_range["top"]["card"] for (_, leaf_range) in block_entries}) == 1,
                f"tree of block {l}: one top")
        tree, cells, (arrays, numbers, result), host_peak = block_call(
            ctx, l, index, block_entries[0][1]["top"], block_data=index["extra"],
            parts=parts(ctx, l), part="top", part_results=part_results,
            handed_dir=handed_folder)

    front_summaries = result["front_summaries"]
    leaf_summaries = result["leaf_summaries"]
    require(numbers["n_neg_leaves"] == 0 and numbers["n_free_leaves"] == 0,
            f"tree of block {l}: no negative direction and no free variable left inside a leaf")
    require(result["sur"] < SHIFT, f"tree of block {l}: residual below the shift")
    require(list(numbers["kept"]) == list(index["kept"]) and len(leaf_summaries) == len(index["leaves"]),
            f"tree of block {l}: every leaf once, the kept columns of the leaves")
    require(all(front[4] < front[5] or not front[2] for front in front_summaries)
            and sum(front[3] for front in front_summaries) == result["n_neg"] == numbers["n_neg"],
            f"tree of block {l}: every front below its shift, negatives counted front by front")

    del index["_folders"]
    ctx.store.put("root", arrays=arrays, summary=numbers)
    ctx.store.put("tree", summary={"tree": typed(tree), "index": typed(index)})
    ctx.store.put("block", summary={
        "l": l,
        "n_neg": result["n_neg"],
        "residual": result["sur"],
        "shift": SHIFT,
        "cells": len(cells),
        "kept": len(index["kept"]),
        "extra_attempts": result["extra_attempts"],
        "fronts": front_summaries,
        "passes": result["passes"],
        "n_neg_leaves": numbers["n_neg_leaves"],
        "n_free_leaves": numbers["n_free_leaves"],
        "host_peak_bytes": host_peak,
    })


def merge(ctx):

    blocks = {}
    for unit in units(ctx):
        _, block = ctx.store.get("trees", unit, "block")
        blocks[unit] = {key: block[key] for key in ("l", "n_neg", "residual", "cells", "kept")}
    return {"blocks": blocks, "passed": True}

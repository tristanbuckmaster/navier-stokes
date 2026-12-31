


import glob
import os
import re

from ..arith.checks import require
from .fronts_exact import check_file, merge as merge_fronts

PART_NAME = re.compile(r"l\d{2}_p\d+")


def units(ctx):
    return ["l%02d" % l for l in range(int(ctx.params["l_star"]) + 1)]


def front_files(ctx, unit):



    writers = [("trees", unit)]
    parts = ctx.store.stage_dir("tree_parts")
    for name in (sorted(os.listdir(parts)) if os.path.isdir(parts) else []):
        if PART_NAME.fullmatch(name) and name.startswith(unit + "_p"):
            require(ctx.store.unit_done("tree_parts", name), f"fronts of block {unit}: part {name} is complete")
            writers.append(("tree_parts", name))
    files = []
    for stage, writer in writers:
        for path in sorted(glob.glob(os.path.join(ctx.store.path(stage, writer, "fronts"), "front_*.npz"))):
            file_name = os.path.basename(path)
            files.append((writer + "/" + file_name, ctx.store.checked(stage, writer, "fronts/" + file_name)))
    return files


def run(ctx, unit):
    block = int(unit[1:])
    results = []
    for name, path in front_files(ctx, unit):
        rec = check_file(path)
        rec.update(block=block, front=name)
        results.append(rec)
    ctx.store.put("front_check", summary=dict(fronts=results))


def _decoded(rec):

    return {k: float.fromhex(v) if isinstance(v, str) and k != "front" and k != "error" else v for k, v in rec.items()}


def merge(ctx):
    results = []
    for unit in units(ctx):
        _, r = ctx.store.get("front_check", unit, "front_check")
        results.extend(_decoded(x) for x in r["fronts"])
    merged = merge_fronts(results)
    merged["passed"] = merged["dominant"]
    require(merged["dominant"], "every checked front is dominant; failed: " + ", ".join(map(str, merged["failed"][:5])))
    return merged

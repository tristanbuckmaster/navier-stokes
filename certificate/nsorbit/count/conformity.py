








import multiprocessing as mp
import os
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
import random
import types

from flint import fmpq

from nsorbit.arith.precision import working_precision
from nsorbit.data import require
from nsorbit.count.conformity_fields import TraceFields
from nsorbit.count.conformity_maps import check_cells
from nsorbit.count.conformity_gauge import check_gauge
from nsorbit.count.conformity_geometry import check_geometry

CHUNK = 16

_map_test_inputs = {}


def activation_levels(cells, l_star, last_block):

    above_last = {last_block(c) + 1 for c in cells if last_block(c) < l_star}
    return [0] + sorted(above_last)


def _test_chunk(chunk):

    full = _map_test_inputs["full"]
    return check_cells(chunk, full.mesh, _map_test_inputs["cells"], full.selections,
                       full.ball_maps, full.ids, full.slot_of,
                       _map_test_inputs["fields"], _map_test_inputs["q"])


def check_level(level, cells, last_block, numbering, q, workers=1):





    with working_precision(256):
        reduced = numbering(level, True)
    with working_precision(256):
        full = numbering(level, False)
    mesh = full.mesh
    unit = fmpq(*float(mesh.unit).as_integer_ratio())
    active = sorted(c for c in cells if last_block(c) >= level)
    with working_precision(400):
        fields = TraceFields(q, unit)
        chunks = [active[start:start + CHUNK] for start in range(0, len(active), CHUNK)]
        _map_test_inputs.update(full=full, cells=cells, fields=fields, q=q)
        if workers <= 1:
            parts = [_test_chunk(chunk) for chunk in chunks]
        else:
            with ProcessPoolExecutor(workers, mp_context=mp.get_context()) as pool:
                try:
                    parts = list(pool.map(_test_chunk, chunks, chunksize=1))
                except BrokenProcessPool:
                    parts = None
            require(parts is not None,
                    f"conformity at activation level {level}: a worker process ended without returning its result")
        tests, counts = check_gauge(mesh, unit, cells, active, reduced, full, q)
    failed = [failure for part in parts for failure in part[3]]
    summary = {
        "cells": len(active),
        "selections": sum(part[0] for part in parts),
        "ball_maps": sum(part[1] for part in parts),
        "radius": float(max(part[2] for part in parts)),
        "bad": failed[:4],
        "G": tests,
        **counts,
    }
    ok = not failed and all(tests.values())
    return summary, ok


def geometry_keys(cells, degree_of, m, every_mode=True):






    largest_j = {}
    for c, v in cells.items():
        box = v["box"]
        geometry = (float(box[0]), float(box[1]), float(box[3] - box[2]), int(degree_of[c]))
        largest_j[geometry] = max(largest_j.get(geometry, 0), v["J"])
    draw = random.Random(1)
    keys = set()
    for geometry, J in largest_j.items():
        for j in (range(J + 1) if every_mode else {0, min(1, J), J}):
            keys.add(geometry[0:3] + (j * m, geometry[3]))
    for geometry, J in sorted(largest_j.items()):
        if J > 0:
            keys.add(geometry[0:3] + (-draw.randint(1, J) * m, geometry[3]))
    return sorted(keys), len(largest_j), sum(J + 1 for J in largest_j.values())


def summarize_geometries(results, n_boxes, n_nonneg, mode):





    failures = [(r[0], r[1]) for r in results if r[1]]
    return {
        "ok": not failures,
        "geometries": len(results),
        "boxes": n_boxes,
        "all_nonnegative_k": n_nonneg,
        "mode": mode,
        "largest_radius": max([r[2] for r in results] + [0]),
        "smallest_ratio_E": min([r[3] for r in results] + [1]),
        "largest_deviation_E": max([r[4] for r in results if len(r) > 4] + [0]),
        "failed": len(failures),
        "bad": failures[:6],
    }


def setup(ctx):

    from nsorbit.cells.leaf_setup import leaf_setup_of
    return leaf_setup_of(ctx, 0)


def numbering_of(prepared, level, deletions):

    from nsorbit.cells.skeleton import block_numbering
    skeleton, selections, ball_maps, ids, _, _ = block_numbering(prepared, level, gauges=deletions)
    slot_of = {}
    for (key, j), slot_ids in list(skeleton.side_table.items()) + list(skeleton.vertex_table.items()):
        for slot, x in enumerate(slot_ids):
            if x >= 0:
                slot_of[int(x)] = (key, slot, j)
    return types.SimpleNamespace(mesh=skeleton.mesh, selections=selections,
                                 ball_maps=ball_maps, ids=ids, slot_of=slot_of)


def units(ctx):

    prepared = setup(ctx)
    levels = activation_levels(prepared.cells["cells"], int(ctx.params["l_star"]), prepared.last_block)
    return ["level_%02d" % L for L in levels]


def run(ctx, unit):

    prepared = setup(ctx)
    level = int(unit.partition("_")[2])
    summary, ok = check_level(level, prepared.cells["cells"], prepared.last_block,
                              lambda L, deletions: numbering_of(prepared, L, deletions),
                              prepared.q, workers=min(8, os.cpu_count() or 1))
    ctx.store.put("level", summary=dict(summary, level=level, tests_ok=ok))
    require(ok, f"conformity of the maps and the gauge at activation level {level}")


def merge(ctx):

    names = units(ctx)
    require(len(names) > 0, "conformity: at least one activation level is tested")
    levels = {}
    for name in names:
        summary = ctx.store.get("conformity", name, "level")[1]
        levels[str(summary.pop("level"))] = summary
    require(all(summary["tests_ok"] for summary in levels.values()),
            "conformity of the maps and the gauge at every level")
    return {"levels": levels, "tests_ok": True, "passed": True}

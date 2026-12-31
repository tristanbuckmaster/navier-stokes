







from fractions import Fraction

import numpy as np

from ..arith.checks import require
from . import check_bernstein, check_dual, credit_matrices


def layers_of(charges, H):

    return [entry if isinstance(entry, list) else [[0., H, entry]] for entry in charges]


def patch_form(patch, cells, H0, max_level, q, m):


    rho_1, rho_2, H = patch["box"]
    n = patch["n"]
    segments = credit_matrices.plane_segments(cells, rho_1, rho_2, n)
    require(len(patch["b"]) == len(segments), "one charge (or list of layers) per plane cell")
    grid_step = H0 / 2 ** max_level
    seg = np.array([[round(a / grid_step), round(b / grid_step)] for a, b in segments])
    upper, lower, eps = credit_matrices.patch_matrices(segments, layers_of(patch["b"], H), H, abs(n) * m, q)
    return seg, upper, lower, eps


def test_bernstein(patch, seg, upper, lower, H0, max_level, q, m):

    exact = credit_matrices.exact
    rho_1, rho_2, H = patch["box"]
    n = patch["n"]
    grid_step = H0 / 2 ** max_level
    segments = [(exact(a * grid_step), exact(b * grid_step)) for a, b in seg.tolist()]
    require(len(segments) > 0 and segments[0][0] == exact(rho_1) > 0 and segments[-1][1] == exact(rho_2),
            "the segments span [rho_1, rho_2] with rho_1 > 0")
    require(len(patch["b"]) == len(segments) and 0 < H <= H0,
            "one charge per plane cell and 0 < H <= H0")
    return check_bernstein.check_patch(segments, layers_of(patch["b"], H), H, abs(n) * m, q, upper, lower)


def test_dual(patch, seg, upper, lower, cells, H0, max_level, q, m):


    rho_1, rho_2, H = (Fraction(x) for x in patch["box"])
    n = patch["n"]
    plane_cells = sorted((tuple(Fraction(x) for x in box), J) for box, J in cells
                         if box[2] == 0 and rho_1 <= Fraction(box[0]) and Fraction(box[1]) <= rho_2)
    segments = [box[:2] for box, _ in plane_cells]
    height_bound = Fraction(float(H0))
    grid_step = height_bound / 2 ** int(max_level)
    k = -n * m
    require(len(segments) > 0 and segments[0][0] == rho_1 > 0 and segments[-1][1] == rho_2,
            "the plane cells span [rho_1, rho_2] with rho_1 > 0")
    require(all(left[1] == right[0] for left, right in zip(segments, segments[1:])),
            "the plane cells are adjacent")
    require(0 < H <= height_bound and k > 0, "0 < H <= H0 and k = -n m > 0")
    require(seg.tolist() == [[a / grid_step, b / grid_step] for a, b in segments],
            "the stored segments are these cells")
    require(len(patch["b"]) == len(segments), "one charge (or list of layers) per plane cell")
    layers = [[tuple(Fraction(x) for x in layer) for layer in entry] if isinstance(entry, list)
              else [(Fraction(0), H, Fraction(entry))] for entry in patch["b"]]
    return check_dual.check_patch(segments, layers, H, k, q, upper, lower)


def _inputs(ctx):

    count = ctx.data.cells()
    cells = [(entry["box"], entry["J"]) for entry in count["cells"].values()]
    return ctx.data.plane_credit_spec(), cells, count["H0"], count["Lmax"], count["q"], count["m"]


def units(ctx):

    return [f"patch_{i}" for i in range(len(ctx.data.plane_credit_spec()))]


def run(ctx, unit):

    patches, cells, H0, max_level, q, m = _inputs(ctx)
    names = [f"patch_{i}" for i in range(len(patches))]
    require(unit in names, "a unit is patch_i with 0 <= i < number of patches")
    i = names.index(unit)
    patch = patches[i]
    seg, upper, lower, eps = patch_form(patch, cells, H0, max_level, q, m)
    bernstein = test_bernstein(patch, seg, upper, lower, H0, max_level, q, m)
    dual = test_dual(patch, seg, upper, lower, cells, H0, max_level, q, m)
    require(bernstein[0], f"plane patch {i}: the Bernstein test fails at pivot {bernstein[1]}")
    require(dual[0], f"plane patch {i}: the dual test fails")
    ctx.store.put("plane_credit", arrays={f"seg_{i}": seg, f"H_{i}": upper, f"L_{i}": lower},
                  summary={"patch": patch, "eps": eps, "order": bernstein[1]})


def merge(ctx):

    patches = ctx.data.plane_credit_spec()
    require(len(patches) > 0, "the plane credit has at least one patch")
    arrays, summaries, segments = {}, [], []
    for i in range(len(patches)):
        stored, summary = ctx.store.get("plane_patches", f"patch_{i}", "plane_credit")
        summaries.append(summary)
        arrays[f"seg_{i}"] = stored[f"seg_{i}"]
        arrays[f"H_{i}"] = stored[f"H_{i}"]
        arrays[f"Lo_{i}"] = stored[f"L_{i}"]
        segments.append(stored[f"seg_{i}"].tolist())
    arrays["n"] = np.array([p["n"] for p in patches])
    arrays["l"] = np.array([p["l"] for p in patches])
    ctx.store.put("credits", arrays=arrays)
    return {"spec": patches, "segments": segments, "patches": summaries, "passed": True}

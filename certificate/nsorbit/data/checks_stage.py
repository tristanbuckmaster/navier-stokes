
import numpy as np

from ..arith.checks import require
from .read import OPENED


def units(ctx):

    return ["small", "models", "holds"] + ["ports/" + f for f in ctx.data.port_folders()]


def run(ctx, unit):

    ctx.store.put("checked", summary=dict(files=_check(ctx, unit)))


def _check(ctx, unit):
    D = ctx.data
    cells = sorted(D.cells()["cells"])
    if unit == "small":
        before = len(OPENED)
        D.orbit_parameters(); D.bubble_constants(); D.field_constants()
        D.errors(); D.weights(); D.weights_low(); D.hold_error_modes(); D.leaf_ranges()
        for first, last in D.block_runs():
            D.block_options(first)
            D.elimination_order(first)
        D.stage_parameters(); D.final_parameters(); D.booking_rectangles(); D.weight_functions()
        D.plane_credit_spec(); D.plane_credit_rows(); D.forcing_modes()
        return len(OPENED) - before
    if unit == "models":
        for c in cells:
            D.model(c)
        return len(cells)
    if unit == "holds":
        return sum(D.hold(c) is not None for c in cells)
    require(unit.startswith("ports/"), "a unit of the data checks")
    folder = unit[len("ports/"):]
    present = D.port_cells(folder)
    require(set(present) <= set(cells), "the port files belong to cells of the mesh")
    matrices = 0
    for c in present:
        port = D.port(folder, c)
        require(port is not None, "a port file that is listed is read")
        for f in ("w", "u"):
            for matrix, _ in port[f].values():
                require(matrix.dtype.kind in "fc" and bool(np.isfinite(matrix).all()),
                        "every matrix of a port file is a float or complex array with finite entries")
                matrices += 1
    require(not present or matrices > 0, "the port files of a folder hold matrices")
    return len(present)


def merge(ctx):

    return dict(files=sum(ctx.store.get("data_checks", u, "checked")[1]["files"] for u in units(ctx)), passed=True)


import multiprocessing
from fractions import Fraction

import numpy as np

from ..arith.checks import require

NAMES = ("b", "Xb", "Xc")


def exact_columns(splines, box, J):




    if not max(box[0], box[2]) < splines.tree.radius:
        return None
    d = splines.columns(box)
    if d is None:
        return None
    stored = {}
    for name in NAMES:
        require(all(abs(mode[0]) <= J for mode in d[name]), "no column of a mode with |n| > J(K)")
        stored[name] = {mode: np.ascontiguousarray(a.astype(np.complex64)) for mode, a in d[name].items() if mode[1] >= 0}
        energy = sum(float((abs(a) ** 2).sum()) for a in d[name].values())
        d["err2"][name] = (d["err2"][name] ** .5 + 2. ** -24 * (energy * 4 * np.pi * box[1] * 1.001) ** .5 + 1e-30) ** 2
        require((0, 0) not in d[name] or not d[name][0, 0].imag.any(), "the column of the mode (0, 0) is real")
    if not (stored["b"] or stored["Xc"]):
        return None
    return stored, d["err2"]


def same_columns(mine, given):

    if mine is None or given is None:
        return mine is None and given is None
    for name in NAMES:
        if set(mine[name]) != set(given.get(name, {})):
            return False
        for mode, a in mine[name].items():
            b = given[name][mode]
            if a.dtype != b.dtype or a.shape != b.shape or not np.array_equal(a.view(np.uint32), b.view(np.uint32)):
                return False
    return True


_shared = {}


def _one_cell(item):
    cell, box, J = item
    result = exact_columns(_shared["splines"], box, J)
    stored = result[0] if result else None
    return cell, (result[1] if result else None), same_columns(stored, _shared["read"](cell))


def rounding_of_columns(splines, cells, read_columns, processes=1):



    tree = splines.tree
    inside = [c for c in sorted(cells) if max(cells[c][0][0], cells[c][0][2]) < tree.radius
              and tree.square_at(np.array([sum(cells[c][0][:2]) / 2]), np.array([sum(cells[c][0][2:]) / 2]))[0] >= 0]
    area = sum((Fraction(cells[c][0][1]) - Fraction(cells[c][0][0])) ** 2 for c in inside)
    require(area == sum((Fraction(tree.root_step) / 2 ** s[0]) ** 2 for s in tree.squares), "the cells tile the spline tree")
    _shared.update(splines=splines, read=read_columns)
    items = [(c, cells[c][0], cells[c][1]) for c in sorted(cells)]
    if processes > 1:
        with multiprocessing.get_context("fork").Pool(processes) as pool:
            results = pool.map(_one_cell, items, chunksize=4)
    else:
        results = [_one_cell(i) for i in items]
    _shared.clear()
    differing = [c for c, _, same in results if not same]
    require(not differing, "stored hold columns equal the binary32 rounding of the exact ones (first differing cell %s)"
            % (differing[:1],))
    err2 = [(c, e) for c, e, _ in sorted(results) if e is not None]
    return {name: sum(e[name] for _, e in err2) ** .5 * (1 + 1e-9) for name in NAMES}

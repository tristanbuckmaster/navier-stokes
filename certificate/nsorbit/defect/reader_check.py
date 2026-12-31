






import json
import os

import numpy as np

from ..arith.checks import require
from ..data.read import half_domain

SIGN = {"u_r": 1, "pressure": 1, "u_theta": -1, "psi": -1, "swirl": -1, "omega": -1}


def _space(entry, half):

    if entry.get("constant"):
        return None
    b = [float.fromhex(s) for s in entry["breaks"]]
    s = [float.fromhex(v) for v in entry["scales"]]
    if half:
        b, s = b[len(b) // 2:], s[len(s) // 2:]
    return tuple(b), entry["nl"], entry["p"], tuple(s)


def _label(sp):

    return ("c",) if sp is None else (sp[0], sp[1], sp[2], sp[3] if sp[1] > 1 else ())


def _mirror(entry, cols):

    cells, nl, stride = len(entry["breaks"]) - 1, entry["nl"], entry["p"] - 1
    node, a = np.divmod(cols, stride)
    vertex = a < nl
    image = np.where(vertex, (cells - node) * stride + a, (cells - 1 - node) * stride + a)
    sign = np.where(vertex, (-1.) ** a, (-1.) ** (a - nl))
    return image, sign


def read_right_halves(folder):

    with open(os.path.join(folder, "index.json")) as f:
        ix = json.load(f)
    rows, cols, vals = (np.load(os.path.join(folder, n + ".npy"), mmap_mode="r", allow_pickle=False)
                        for n in ("rows", "cols", "values"))
    spaces = ix["spaces"]
    out = {}
    for j1, j2, name, e0, e1, kx, kq, ts, xs, start, count in ix["scalars"]:
        i = np.asarray(rows[start:start + count], np.int64)
        j = np.asarray(cols[start:start + count], np.int64)
        v = np.array(vals[start:start + count], np.complex128)
        xe = spaces[xs]
        group = out.setdefault((name, (e0, e1), (kx, kq), _label(_space(spaces[ts], False)), _label(_space(xe, True))), [])
        if xe.get("constant"):
            group.append((j1, j2, i, j, v))
            continue
        zero_col = (len(xe["breaks"]) // 2) * (xe["p"] - 1)
        right = j >= zero_col
        group.append((j1, j2, i[right], j[right] - zero_col, v[right]))
        if j1 != j2 and j1 + j2 != 0:
            left = j < zero_col + xe["nl"]
            image, sign = _mirror(xe, j[left])
            group.append((j2, j1, i[left], image - zero_col, SIGN[name] * (-1) ** kx * sign * np.conj(v[left])))
    return out


def _sorted(parts):
    a = [np.concatenate(x) for x in zip(*parts)]
    keep = a[4] != 0
    a = [x[keep] for x in a]
    a[4] = a[4] + 0.
    order = np.lexsort((a[3], a[2], a[1], a[0]))
    return [x[order] for x in a]


def compare_field(root, name):

    mine = {g: _sorted([(np.full(len(i), a), np.full(len(i), b), i, j, v) for a, b, i, j, v in parts])
            for g, parts in read_right_halves(os.path.join(root, "orbit", "fields", name)).items()}
    theirs = {}
    for fam in half_domain(root, name, 0)["families"]:
        keys = np.asarray(fam["keys"], np.int64).reshape(-1, 2)[fam["K"]]
        label = lambda sp: ("c",) if sp[0] != "hs" else (tuple(sp[1]), sp[2], sp[3], tuple(sp[4]) if sp[2] > 1 else ())
        g = (fam["f"], tuple(fam["e"]), tuple(fam["k"]), label(fam["st"]), label(fam["sx"]))
        theirs.setdefault(g, []).append((keys[:, 0], keys[:, 1], fam["I"].astype(np.int64), fam["J"].astype(np.int64), fam["V"]))
    theirs = {g: _sorted(p) for g, p in theirs.items()}
    theirs = {g: a for g, a in theirs.items() if len(a[0])}
    mine = {g: a for g, a in mine.items() if len(a[0])}
    require(set(mine) == set(theirs), "the two readers find the same families of scalars")
    for g in mine:
        a, b = mine[g], theirs[g]
        require(all(x.shape == y.shape for x, y in zip(a, b)) and all(np.array_equal(x, y) for x, y in zip(a[:4], b[:4]))
                and np.array_equal(a[4].view(np.uint64), b[4].view(np.uint64)), "the two readers agree on every coefficient")
    return sum(len(a[0]) for a in mine.values())




def units(ctx):
    k = ctx.params["k"]
    return ["state", "surrogate"] + ["%s_%02d" % (role, i + 1) for role in ("tangent", "force", "generator", "adjoint")
                                     for i in range(k)]


def run(ctx, unit):
    ctx.store.put("field", summary={"coefficients": compare_field(ctx.data.root, unit)})


def merge(ctx):
    n = [ctx.store.get("reader_check", name, "field")[1]["coefficients"] for name in units(ctx)]
    return {"files": len(n), "coefficients": sum(n), "passed": True}

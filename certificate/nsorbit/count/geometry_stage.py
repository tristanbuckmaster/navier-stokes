


from __future__ import annotations

import random

import numpy as np

from ..data import require
from ..driver.store import as_double
from .conformity import geometry_keys, summarize_geometries
from .conformity_geometry import check_geometry

KEYS_PER_UNIT = 40
MAPS = ("E", "E_omega", "top", "gram_S", "gram_Om", "gram_V", "S", "Omega", "V")
ROWS = ("Gamma", "y0", "yV", "yZ")
BAND_PRODUCTS = ("yy_S", "yy_V", "yy_Om")


def _setup(ctx):
    from ..cells.leaf_setup import leaf_setup_of
    return leaf_setup_of(ctx, 0)


def _every_mode(ctx) -> bool:

    try:
        options = ctx.store.plan("geometries").get("options", {})
    except FileNotFoundError:
        options = {}
    return not options.get("geometries_sample", False)


def _keys(ctx, s=None):
    s = _setup(ctx) if s is None else s
    return geometry_keys(s.cells["cells"], s.Q_of, s.m, every_mode=_every_mode(ctx))


def units(ctx) -> list[str]:
    keys = _keys(ctx)[0]
    return [f"keys_{i:03d}" for i in range(0, len(keys), KEYS_PER_UNIT)]


def geometry_of(key, q):

    import torch
    from ..arith.backends import BallBackend
    from ..arith.residue_product import raise_if_fault
    from ..cells import cell_geometry
    r1, r2, hz, k, Q = key
    ar = BallBackend()
    x = cell_geometry.geometry(ar, (r1, r2, 0., hz), k, q, Q)
    host = lambda A: [np.array(y.cpu().numpy()) for y in ar.as_complex(A).evaluate().parts()]
    g = {n: host(getattr(x, n)) for n in MAPS}
    g.update({n: host(x.rows[n]) for n in ROWS})
    phi = [host(y) for y in x.rows["phi"]]
    g["phi"] = [np.concatenate([y[e] for y in phi]) for e in range(3)]
    g2 = {n: host(getattr(x, n)) for n in BAND_PRODUCTS}
    sizes = (x.n_y, x.n_xi, x.n_x)
    raise_if_fault()
    del x
    cell_geometry.CACHE_GEOM.clear()
    torch.cuda.empty_cache()
    return g, g2, sizes


def run(ctx, unit: str) -> None:
    setup = _setup(ctx)
    i = int(unit.split("_")[1])
    out = []
    for key in _keys(ctx, setup)[0][i:i + KEYS_PER_UNIT]:
        g, g2, sizes = geometry_of(key, setup.q)
        r = check_geometry(key, g, g2, sizes, setup.q, random.Random(repr(key)))
        out.append([list(r[0]), r[1]] + list(r[2:]))
    ctx.store.put("geometries", summary={"results": out})


def _decoded(x):

    if isinstance(x, list):
        return [_decoded(v) for v in x]
    if isinstance(x, str) and (x.startswith(("0x", "-0x")) or x in ("inf", "-inf", "nan")):
        return as_double(x)
    return x


def merge(ctx) -> dict:
    keys, n_boxes, n_nonneg = _keys(ctx)
    results = []
    for u in units(ctx):
        _, rec = ctx.store.get("geometries", u, "geometries")
        results += [(tuple(_decoded(r[0])), r[1], *_decoded(r[2:])) for r in rec["results"]]
    require(sorted(r[0] for r in results) == sorted(tuple(k) for k in keys),
            "geometries: the units tested exactly the geometries of this run's key list")
    summary = summarize_geometries(results, n_boxes, n_nonneg, "all" if _every_mode(ctx) else "sample")
    require(summary["ok"], "conformity of the local geometries of the leaves with exact polynomial fields")
    return dict(summary, passed=True)

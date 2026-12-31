


from __future__ import annotations

import numpy as np

from ..data import require


def arrays_digest(arrays: dict) -> str:



    import hashlib
    return hashlib.sha256(b"".join(np.ascontiguousarray(arrays[k]).tobytes() for k in sorted(arrays))).hexdigest()


def units(ctx) -> list[str]:
    return ["all"]


def global_columns(index: dict) -> dict:

    return {y[0]: np.asarray(y[2]) for y in index["extra"]["column_groups"] if y[0] in ("kappa", "zeta")}


def run(ctx, unit: str) -> None:
    from ..cells.global_leaf import make_global_leaf
    from .tree_stage import index_of_block
    p = ctx.params
    index = index_of_block(ctx, 0)
    g = make_global_leaf(ctx, global_columns(index), k=p["k"], t=p["t"], mu=p["mu_kappa"])
    require(g["H"].shape == g["L"].shape == (2 * int(p["k"]),) * 2, "global leaf: one row for every kappa and zeta")
    kinds = np.array([k for k, _ in g["keys"]])
    numbers = np.array([i for _, i in g["keys"]], dtype=np.int64)
    ctx.store.put("global_leaf", arrays={"H": g["H"], "L": g["L"], "ids": g["ids"], "kinds": kinds, "numbers": numbers},
                  summary={"keys": g["keys"], "par": g["par"], "terms": g["terms"]})
    if g.get("charges") is not None:
        lb = np.asarray(g["charges"]["lb"])
        require(lb.shape == () and float(lb) == int(lb), "global leaf: the block l_b is one integer")
        ctx.store.put("global_charges", arrays={k: v for k, v in g["charges"].items() if k != "lb"},
                      summary={"lb": int(lb)})


def merge(ctx) -> dict:
    _, rec = ctx.store.get("global_leaf", "all", "global_leaf")
    return dict(rec, passed=True)

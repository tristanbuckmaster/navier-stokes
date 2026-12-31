









import dataclasses
import math
from fractions import Fraction

import numpy as np

from nsorbit.arith.checks import require
from nsorbit.cells.leaf_setup import leaf_options_for_block, remainder_charges_of


BLOCK_OF_OPTIONS = 0


PI_BELOW = Fraction(314159265358979, 10**14)


N_CAP = 10**6


def split_below(x):

    hi = float(x)
    gap = x - Fraction(hi)
    lo = float(gap)
    if Fraction(lo) > gap:
        lo = math.nextafter(lo, -math.inf)
    require(Fraction(hi) + Fraction(lo) <= x, "hi + lo lies below x")
    return hi, lo


def _no_fixed_error_columns(cell_bounds):
    return not any(entry.get("pX") for entry in cell_bounds.values())


def make_global_leaf(ctx, global_columns, *, k, t, mu):


    k = int(k)
    t = Fraction(t)
    mu = Fraction(mu)
    require(k > 0 and t > 0 and mu > 0, "k, t, mu are positive")

    opt = leaf_options_for_block(ctx, BLOCK_OF_OPTIONS)
    E = remainder_charges_of(ctx, opt)

    a, b, ups_eps, zeta2 = E.global_coefficients(opt.c, t, mu)

    b = b - zeta2
    require(
        b == 1 / (4 * PI_BELOW * t) and _no_fixed_error_columns(E.bounds["cells"]),
        "the coefficient of |zeta_h|^2 is 1/(4 pi t) with pi from below, "
        "and no cell carries fixed error columns",
    )


    H = np.zeros((2 * k, 2 * k), dtype=np.float64)
    L = np.zeros((2 * k, 2 * k), dtype=np.float64)
    for i, coef in enumerate([a] * k + [b] * k):
        H[i, i], L[i, i] = split_below(-coef)

    kappa = np.asarray(global_columns["kappa"], dtype=np.int64)
    zeta = np.asarray(global_columns["zeta"], dtype=np.int64)
    require(len(kappa) == len(zeta) == k, "k columns kappa and k columns zeta in block 0")

    form = dict(
        H=H,
        L=L,
        ids=np.concatenate([kappa, zeta]),
        keys=[("kappa", i) for i in range(k)] + [("zeta", i) for i in range(k)],
        par=dict(dataclasses.asdict(opt), k=k, t=str(t), mu=str(mu)),
        terms=dict(kappa=str(a), zeta=str(b), ups_eps=str(ups_eps), zeta2=str(zeta2)),
    )

    cells = ctx.data.cells()["cells"]
    order = sorted(cells)
    charged = [E.deactivated_charges(K) for K in order]
    per_cell = E.bounds["cells"]

    form["charges"] = dict(
        cell=np.array(order, dtype=np.int64),
        box=np.array([cells[K]["box"] for K in order]),
        ell=np.array([E.free_numbers(K).ell for K in order]),
        charges=np.array([ch[0] for ch in charged]),
        gD=np.array([ch[1] for ch in charged]),
        charges_low=np.array([E.deactivated_charges(K, 0)[0] for K in order]),
        n_low=np.array(
            [min([y["N"] for y in per_cell[K].get("hi", [])] + [N_CAP]) for K in order]
        ),
        lb=np.asarray(E.l_b),
    )
    return form

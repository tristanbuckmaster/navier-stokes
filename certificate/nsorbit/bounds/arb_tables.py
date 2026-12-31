






import numpy as np
from flint import arb, fmpq

from ..arith.balls import Ball, BandTable

TABLE_KAPPA = 2.0 ** -104


def ball_pair(v):

    hi = float(v.mid())
    lo = float((v - hi).mid())
    rad = float(abs(v - hi - lo).upper()) * (1 + 2.0 ** -50) + 1e-320
    return hi, lo, rad


def ball_vector(values):

    triples = np.array([ball_pair(v) for v in values])
    return Ball.from_data(triples[:, 0], triples[:, 1], triples[:, 2])


def band_table(rows, starts):





    t = np.array([[[ball_pair(v) for v in per_order] for per_order in node] for node in rows])
    t = t.transpose(3, 1, 2, 0)
    hi, lo, rad = t[0], t[1], t[2]
    excess = np.maximum(rad - TABLE_KAPPA * abs(hi) * (1 - 2.0 ** -50), 0).max()
    return BandTable(hi, lo, starts, TABLE_KAPPA, float(excess) * (1 + 2.0 ** -50))


def exact_ball(x):

    return arb(fmpq(*float(x).as_integer_ratio()))

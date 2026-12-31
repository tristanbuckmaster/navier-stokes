










import math
import struct
from fractions import Fraction

import numpy as np

from nsorbit.arith.checks import require
from nsorbit.cells import budgets, charges
from nsorbit.cells.leaf_setup import UP

SINGLE_FLOOR = 1e-30
_NOTE = [math.inf, 0., 0, 0]


def _bits(x):
    return struct.unpack("<Q", struct.pack("<d", float(x)))[0]


def _double(bits):
    return struct.unpack("<d", struct.pack("<Q", bits))[0]


def gradual_underflow():
    half, smallest = _double(0x0008000000000000), _double(0x0000000000000001)
    found = [_bits(x) for x in (_double(0x0010000000000000) / 2, half * 2, smallest + smallest, smallest * 1.0)]
    return found == [0x0008000000000000, 0x0010000000000000, 0x0000000000000002, 0x0000000000000001]


def _note(value, operands_nonzero):
    size = abs(value)
    _NOTE[3] += 1
    if size == 0:
        _NOTE[2] += operands_nonzero
    elif size < _NOTE[0]:
        _NOTE[0] = size
    if not size <= _NOTE[1]:
        _NOTE[1] = size if size == size else math.inf
    return Followed(value)


class Followed(float):


    def __mul__(a, b):
        return _note(float(a) * float(b), bool(a) and bool(b))

    __rmul__ = __mul__

    def __truediv__(a, b):
        return _note(float(a) / float(b), bool(a))

    def __rtruediv__(a, b):
        return _note(float(b) / float(a), bool(b))

    def __pow__(a, b):
        return _note(float(a) ** b, bool(a))

    def __add__(a, b):
        return Followed(float(a) + float(b))

    __radd__ = __add__

    def __sub__(a, b):
        return Followed(float(a) - float(b))

    def __rsub__(a, b):
        return Followed(float(b) - float(a))

    def __neg__(a):
        return Followed(-float(a))

    def __abs__(a):
        return Followed(abs(float(a)))

    __hash__ = float.__hash__


def followed(x):

    if isinstance(x, dict):
        return {k: (v if k in ("al", "N") else followed(v)) for k, v in x.items()}
    if isinstance(x, list):
        return [followed(v) for v in x]
    if isinstance(x, (float, np.floating)):
        return Followed(x)
    return x


def _lowered(x):
    return Followed(float(x)) - 1e-15 * abs(Followed(float(x)))


def cell_range(S, c, harmonics, single):

    _NOTE[:] = [math.inf, 0., 0, 0]
    o, R, rule = S.opt, S.eps, S.rule
    entry = S.cells["cells"][c]
    J = entry["J"]
    box = tuple(map(Followed, entry["box"]))
    S.cells["cells"][c] = dict(entry, box=box)
    R.bounds["cells"][c] = followed(R.bounds["cells"][c])
    R.eps_a = Followed(R.eps_a)
    R.forget_free_numbers(c)
    C, su, de = (followed(v) for v in S.suprema[c])
    m, Q = S.m, S.Q_of[c]
    C = R.field_constants(c, C, harmonics)
    taufac = Followed(entry["taufac"])
    ell = single((box[1] - box[0]) / 2 / np.sqrt(o.Q * (o.Q + 1)))
    shifts = sorted({h[1] for h in harmonics} - {0})
    K9 = Followed(3 / 8 ** .5) * UP
    reach = max(abs(h[0]) for h in harmonics)
    top = S.last_block(c)

    def shares(l):
        low = o.shares_low and abs(l) <= o.l_shares_low
        return tuple(map(Followed, map(float, o.shares_low if low else o.shares)))

    def length(capped):
        size = o.eta_gain * float(np.hypot(box[0] + box[1], box[2] + box[3])) / 2
        strain = .02 * max(C["lambda"], 0.)
        extra = min(strain, o.eta_cap[0]) if capped else strain
        return single(max(o.eta_floor, min(size, (o.eta_margin + extra) / (K9 * sum(su[abs(d)][1] for d in shifts) + 1e-300))))

    eta = length(False) if o.eta_gain and shifts else Followed(o.eta_floor)
    eta_low = length(True) if o.eta_cap and o.eta_gain and shifts else eta
    for d in shifts:
        for e in (eta, eta_low):
            for x in (1. * su[abs(d)][0], 1. * K9 * su[abs(d)][1] * e, 1. * K9 * su[abs(d)][1] / e):
                x * UP * (1 + 2. ** -50)
    beta, ups = Followed(rule.beta), Followed(rule.upsilon)
    for d in de:
        S_d, G_d, W_d, O_d, kappa = de[d]
        for x in (beta * S_d, beta * .5 * kappa * G_d * ell, beta * .5 * kappa * G_d / ell, 1 / ups, S_d / beta,
                  2 * ups * W_d ** 2, .5 * kappa * G_d * ell / beta, .5 * kappa * G_d / ell / beta, 2 * ups * O_d ** 2):
            x * UP
    R.deactivated_charges(c)
    R.deactivated_charges(c, 0)
    th, cf, w0 = o.theta, o.c, o.w0
    base = (th - cf, 1 - th, Fraction(0), Fraction(1, 4) - cf * w0, Fraction(0))
    for n in range(J + 1):
        budgets.tail_budgets(box, n * m, Q, *map(_lowered, base), C, ell, shares(99))
    seen = set()
    for l in range(top + 1):
        for n in range(-J - reach, J + reach + 1):
            w = S.weights(c, n, l)
            single(S.row_weight(l) * taufac)
            if abs(n) <= J:
                key = (n, w, S.run_of(l), S.row_weight_nominal(l), l <= R.l_b, l <= o.l_shares_low)
            else:
                key = (n, w, l <= R.l_b)
            if key in seen:
                continue
            seen.add(key)
            if abs(n) <= J:
                b, x = R.mode_charges(c, box, n, l, m, Q, w, _lowered, C, ell, shares(l), single(S.row_weight_nominal(l) * taufac))
                require(b is not None and (x["ups"] > 0 or not max(abs(2 * t - n) for t in S.run_of(l))),
                        f"(M2) holds for the mode ({n}, {l}) on the cell {c}")
            else:
                budgets.band_weights(box, n * m, *map(_lowered, w), C, ell, R.band_charges(c, (n, l), ell))
    return list(_NOTE)


def checked_single(rounding):

    def single(v):
        r = rounding(float(v))
        require((r == 0) == (v == 0) and (r == 0 or abs(r) > SINGLE_FLOOR),
                f"a value rounded to single precision keeps its range ({float(v)!r})")
        return Followed(r)
    return single


def underflow_summary(S, harmonics_of, cells):

    require(2. ** -1022 / 2 > 0 and 2. ** -1022 / 2 * 2 == 2. ** -1022 and 2. ** -1074 > 0, "gradual underflow on this host")
    require(gradual_underflow(), "gradual underflow on this host, by bits, on operands formed at this call")
    rounding = charges.single
    single = checked_single(rounding)
    charges.single = single
    try:
        ranges = {c: cell_range(S, c, harmonics_of(c), single) for c in cells}
    finally:
        charges.single = rounding
    at = min(ranges, key=lambda c: (ranges[c][0], c))
    return dict(cells=len(ranges), smallest=ranges[at][0], at=list(at), largest=max(r[1] for r in ranges.values()),
                zero_results=sum(r[2] for r in ranges.values()), operations=sum(r[3] for r in ranges.values()))


def merged(parts, n_cells):

    at = min(parts, key=lambda p: (p["smallest"], tuple(p["at"])))
    out = dict(cells=sum(p["cells"] for p in parts), smallest=at["smallest"], at=at["at"],
               largest=max(p["largest"] for p in parts), zero_results=sum(p["zero_results"] for p in parts),
               operations=sum(p["operations"] for p in parts))
    out["passed"] = bool(out["smallest"] >= 2. ** -1022 and out["zero_results"] == 0 and out["largest"] < 1e300
                         and out["cells"] == n_cells)
    return out

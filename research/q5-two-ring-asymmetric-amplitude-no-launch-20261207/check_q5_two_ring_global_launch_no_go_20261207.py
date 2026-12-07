#!/usr/bin/env python3
"""Outward-rounded interval checker for the Q5 two-Gaussian launch no-go.

This checks the compact interval cover only. The analytic tail is proved in
Q5_TWO_RING_GLOBAL_LAUNCH_NO_GO_20261207_GPT62.md.
"""
from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction
from functools import lru_cache
import json

import mpmath as mp

getcontext().prec = 60
iv = mp.iv
iv.dps = 50

PANELS = 100
MAJORANT_ORDER = 8
GRID_CELLS = 400


def point(x: Decimal) -> mp.iv.mpf:
    """Interval enclosing the exact finite-decimal endpoint x."""
    return iv.mpf([str(x), str(x)])


@lru_cache(maxsize=None)
def f_upper(d_text: str) -> mp.iv.mpf:
    """Upper enclosure of f(d) from a monotone 100-panel Riemann sum."""
    d = point(Decimal(d_text))
    s = (iv.mpf(2) / 3) * d * d
    total = iv.mpf(0)
    for j in range(PANELS):
        t_lo = point(Decimal(j) / PANELS)
        t_hi = point(Decimal(j + 1) / PANELS)
        # e^(-s*t) <= (1+s*t/8)^(-8); t^(3/2) is increasing.
        total += t_hi ** (iv.mpf(3) / 2) / (
            1 + s * t_lo / MAJORANT_ORDER
        ) ** MAJORANT_ORDER
    return (iv.mpf(5) / 2) * total / PANELS


def exp_minus(d: Decimal, numerator: int, denominator: int) -> mp.iv.mpf:
    di = point(d)
    x = (iv.mpf(numerator) / denominator) * di * di
    return iv.exp(-x)


def c_upper(d: Decimal) -> mp.iv.mpf:
    e1 = exp_minus(d, 1, 1)
    e15 = exp_minus(d, 3, 2)
    e2 = exp_minus(d, 2, 1)
    e25 = exp_minus(d, 5, 2)
    e3 = exp_minus(d, 3, 1)

    f2 = f_upper(str(d * 2))
    f1 = f_upper(str(d))
    fh = f_upper(str(d / 2))
    f15 = f_upper(str(d * Decimal(3) / 2))

    c = (
        1 + 6 * e3 + f2
        + (2 * e1 + 6 * e2) * f1
        + (4 * e15 + 8 * e25) * fh
        + 4 * e15 * f15
    )
    return c.b


def b_lower(d: Decimal) -> mp.iv.mpf:
    e53 = exp_minus(d, 5, 3)
    e83 = exp_minus(d, 8, 3)
    e3 = exp_minus(d, 3, 1)
    b = 2 + 12 * e53 + 30 * e83 + 20 * e3
    return b.a


def main() -> None:
    worst = None
    failures = []
    for i in range(GRID_CELLS):
        left = Decimal(i) / 100
        right = Decimal(i + 1) / 100
        gap = (iv.mpf(5) / 8) * b_lower(right) - c_upper(left)
        gap_lower = gap.a
        if worst is None or gap_lower < worst[0]:
            worst = (gap_lower, i)
        if not (gap_lower > 0):
            failures.append(i)

    # For delta >= 4:
    # f(2 delta) < 297/(1024 delta^5), all exponential coefficients sum to 30,
    # e^-16 < 2^-16, and B(delta) >= 2. Keep this tail check rational-exact.
    tail_c_upper = Fraction(1) + Fraction(297, 1024 * 4**5) + Fraction(30, 2**16)
    tail_pass = tail_c_upper < Fraction(5, 4)

    result = {
        "all_compact_intervals_pass": not failures,
        "compact_intervals_checked": GRID_CELLS,
        "grid_step": "0.01",
        "f_upper_panels": PANELS,
        "exponential_majorant_order": MAJORANT_ORDER,
        "interval_precision_decimal_digits": iv.dps,
        "worst_interval": [
            f"{worst[1] / 100:.2f}",
            f"{(worst[1] + 1) / 100:.2f}",
        ],
        "minimum_gap_lower_interval": str(worst[0]),
        "tail_bound_passes": bool(tail_pass),
        "tail_C_upper": str(tail_c_upper),
        "failures": failures,
        "claim": "Phi(delta) < 0 for every delta >= 0 in the specified symmetric two-Gaussian pure-swirl family",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if failures or not tail_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
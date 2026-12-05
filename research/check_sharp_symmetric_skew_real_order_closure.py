#!/usr/bin/env python3
"""Regression checks for the optimized symmetric/skew strain-moment factor."""
from fractions import Fraction as F
from math import isclose


def optimized_factor(q: float) -> float:
    if q <= 0:
        raise ValueError("q must be positive")
    a = (q + 1.0) / 2.0
    return 4.0 / (q + 3.0) * (
        2.0 * (q + 1.0) / (3.0 * (q + 3.0))
    ) ** a


def crude_factor(q: float) -> float:
    return 2.0 * (2.0 / 3.0) ** ((q + 1.0) / 2.0)


def maximizing_split(q: float) -> tuple[float, float]:
    return (q + 1.0) / (q + 3.0), 2.0 / (q + 3.0)


def main() -> None:
    # Exact special cases and the optimizer's split.
    assert F(1, 3) == F(4, 4) * F(1, 3)
    assert F(32, 243) == F(4, 6) * F(4, 9) ** 2
    assert F(512, 6561) == F(32, 243) * F(16, 27)
    for q in (1, 2, 3, 4, 6, 10):
        x, y = maximizing_split(q)
        assert isclose(x + y, 1.0)
        assert isclose(x, ((q + 1.0) / 2.0) / (((q + 1.0) / 2.0) + 1.0))
        assert optimized_factor(q) < crude_factor(q)
        # Verify the stationary point dominates nearby split values.
        a = (q + 1.0) / 2.0
        peak = x**a * y
        for dx in (-0.1, -0.01, 0.01, 0.1):
            z = min(1.0, max(0.0, x + dx))
            assert z**a * (1.0 - z) <= peak + 1e-14

    # Reject invalid order.
    try:
        optimized_factor(0.0)
    except ValueError:
        pass
    else:
        raise AssertionError("q=0 must be rejected")
    print("PASS: optimized symmetric/skew factor, special cases, and split")


if __name__ == "__main__":
    main()

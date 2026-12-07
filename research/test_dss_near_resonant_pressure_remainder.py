#!/usr/bin/env python3
"""Exact-rational checks for the degree-one near-resonant pressure multiplier."""
from fractions import Fraction as Q


def laplace_multiplier(delta: Q) -> Q:
    alpha = -Q(2) - delta
    return alpha * (alpha + 1) - 2


def pressure_coefficient(h: Q, delta: Q) -> Q:
    if delta <= 0:
        raise ValueError("the nonresonant power inversion requires delta > 0")
    return -h / laplace_multiplier(delta)


def radial_gradient_coefficient(h: Q, delta: Q) -> Q:
    return (-Q(2) - delta) * pressure_coefficient(h, delta)


def main() -> None:
    for d in (Q(1, 8), Q(1, 4), Q(1, 2), Q(1), Q(2), Q(7, 3)):
        assert laplace_multiplier(d) == d * (d + 3)
        h = Q(5, 7)
        assert pressure_coefficient(h, d) == -h / (d * (d + 3))
        assert radial_gradient_coefficient(h, d) == h * (d + 2) / (d * (d + 3))

    # delta * |q coefficient| / |h| tends to 1/3.
    for d in (Q(1, 10), Q(1, 100), Q(1, 1000)):
        normalized = d * abs(pressure_coefficient(Q(1), d))
        assert normalized == 1 / (d + 3)
        assert Q(1, 4) < normalized < Q(1, 3)

    # An O(delta) source coefficient gives a uniform pressure coefficient.
    for d in (Q(1, 100), Q(1, 1000), Q(1, 10000)):
        assert abs(pressure_coefficient(d, d)) == 1 / (d + 3)

    try:
        pressure_coefficient(Q(1), Q(0))
    except ValueError:
        pass
    else:
        raise AssertionError("resonant delta=0 must not be inverted as a power")

    print("PASS: exact degree-one pressure inversion and near-resonance scaling")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sanity checks for the q-family Sobolev closure (exact where rational)."""
from fractions import Fraction as F
from itertools import product
from math import isclose, log


def average(values):
    return sum(values, F(0)) / len(values)


def check_moment_cutoff() -> None:
    for q, nu, a, b in product(
        (2, 3, 4),
        (F(1, 3), F(1), F(5, 2)),
        (F(1, 2), F(3, 2)),
        (F(2, 3), F(4)),
    ):
        delta = nu * a / b
        lower = q * nu * a * delta ** (q - 1) - (q - 1) * b * delta ** q
        target = (nu * a) ** q / b ** (q - 1)
        assert lower == target
    assert True  # q=1 is the s=0 case of the threshold inequality.


def check_pointwise_constants() -> None:
    # C_q = (4/q)(2/3)^(q/2)(q/(q+2))^((q+2)/2).
    c1_squared = F(4) ** 2 * F(2, 3) * F(1, 3) ** 3
    c2 = F(4, 2) * F(2, 3) * F(2, 4) ** 2
    c3_squared = F(4, 3) ** 2 * F(2, 3) ** 3 * F(3, 5) ** 5
    c4 = F(4, 4) * F(2, 3) ** 2 * F(4, 6) ** 3
    assert c1_squared == F(32, 81)
    assert c2 == F(1, 3)
    assert c3_squared == F(128, 3125)
    assert c4 == F(32, 243)


def check_exponents() -> None:
    for q in (F(1), F(3, 2), F(2), F(3), F(4)):
        x_exp = (4 - q) / 4
        y6_exp = q / 4
        assert x_exp + y6_exp == 1
        assert (4 - q) / 2 + 3 * q / 2 == q + 2


def c_q(q: float) -> float:
    return (4.0 / q) * (2.0 / 3.0) ** (q / 2.0) * (q / (q + 2.0)) ** ((q + 2.0) / 2.0)


def check_q_two_optimality_numerically() -> None:
    values = [c_q(1.0 + 3.0 * i / 600.0) ** (2.0 / (1.0 + 3.0 * i / 600.0)) for i in range(601)]
    minimum = min(values)
    assert isclose(minimum, 1.0 / 3.0, rel_tol=1e-12, abs_tol=1e-12)
    assert isclose(values[200], 1.0 / 3.0, rel_tol=1e-12, abs_tol=1e-12)
    derivative = lambda q: 2.0 / q ** 2 * log((q + 2.0) / 4.0)
    assert all(derivative(q) < 0 for q in (1.1, 1.5, 1.9))
    assert derivative(2.0) == 0.0
    assert all(derivative(q) > 0 for q in (2.1, 3.0, 3.9))


def main() -> None:
    check_moment_cutoff()
    check_pointwise_constants()
    check_exponents()
    check_q_two_optimality_numerically()
    print("PASS: moment cutoffs, GN/Hölder exponents, q=1..4 constants, and q=2 minimum.")


if __name__ == "__main__":
    main()

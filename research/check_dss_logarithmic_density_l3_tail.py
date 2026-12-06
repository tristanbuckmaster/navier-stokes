#!/usr/bin/env python3
"""Exact-rational regression checks for logarithmic-density tail bounds.

This checks finite-window interval arithmetic only. It does not certify a
Navier-Stokes profile's angular mass or an asymptotic density hypothesis.
"""
from fractions import Fraction as Q


def log_lower(x: Q, terms: int = 32) -> Q:
    """Rational lower bound for log(x), x >= 1, via positive atanh series."""
    if x < 1 or terms < 1:
        raise ValueError("require x >= 1 and terms >= 1")
    if x == 1:
        return Q(0)
    z = (x - 1) / (x + 1)
    return 2 * sum((z ** (2 * k + 1)) / (2 * k + 1)
                   for k in range(terms))


def log_measure_lower(intervals: list[tuple[Q, Q]], terms: int = 32) -> Q:
    """Lower bound for sum_i log(b_i/a_i), requiring ordered disjoint shells."""
    total = Q(0)
    previous_right = None
    for left, right in intervals:
        if left <= 0 or right < left:
            raise ValueError("interval endpoints must satisfy 0 < left <= right")
        if previous_right is not None and left < previous_right:
            raise ValueError("intervals must be ordered and disjoint")
        total += log_lower(right / left, terms)
        previous_right = right
    return total


def main() -> None:
    lo8 = log_lower(Q(2), 8)
    lo32 = log_lower(Q(2), 32)
    assert 0 < lo8 < lo32
    assert lo32 < Q(7, 10)  # log(2) < 0.7

    measured = log_measure_lower([(Q(1), Q(2)), (Q(4), Q(8))], 32)
    assert measured == 2 * lo32

    m = Q(3, 5)
    assert m / lo32 > 0
    assert 4 * m > 3 * m

    for bad in ([(Q(0), Q(1))], [(Q(2), Q(1))],
                [(Q(1), Q(3)), (Q(2), Q(4))]):
        try:
            log_measure_lower(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid interval set accepted: {bad}")


if __name__ == "__main__":
    main()

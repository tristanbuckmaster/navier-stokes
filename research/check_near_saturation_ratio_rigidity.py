#!/usr/bin/env python3
"""Exact-rational regression checks for near-saturation rigidity algebra."""
from fractions import Fraction as F


def phi_minus_one(t: F) -> F:
    if t <= 0:
        raise ValueError("t must be positive")
    return (t - 1) ** 2 * (3 * t ** 2 + 2 * t + 1) / (4 * t ** 3)


def check_factorization_and_lower_bound(t: F) -> None:
    assert 3 * t ** 4 - 4 * t ** 3 + 1 == (
        (t - 1) ** 2 * (3 * t ** 2 + 2 * t + 1)
    )
    assert 3 * t ** 2 + 2 * t + 1 - 4 * t == (
        3 * (t - F(1, 3)) ** 2 + F(2, 3)
    )
    assert phi_minus_one(t) >= 0
    assert phi_minus_one(t) >= (1 - 1 / t) ** 2


def main() -> None:
    samples = (F(1, 2), F(3, 4), F(1), F(5, 4), F(2), F(3))
    for t in samples:
        check_factorization_and_lower_bound(t)

    # Exact rational grid: the analytic inequality holds for every t>0;
    # this finite grid is only a regression check.
    for numerator in range(1, 25):
        for denominator in range(1, 25):
            check_factorization_and_lower_bound(F(numerator, denominator))

    # Verify the implication phi-1 <= epsilon => reciprocal t interval.
    for epsilon_sqrt in (F(1, 10), F(1, 4), F(1, 2), F(3, 4)):
        epsilon = epsilon_sqrt ** 2
        for t in samples:
            if phi_minus_one(t) <= epsilon:
                assert F(1) / (F(1) + epsilon_sqrt) <= t
                assert t <= F(1) / (F(1) - epsilon_sqrt)

    # The one-percent necessary interval has outer endpoints 10/11 and 10/9.
    # These are bounds, not assertions that phi-1 equals epsilon at the endpoints.
    assert F(10, 11) < 1 < F(10, 9)
    assert F(10, 11) ** 4 < 1 < F(10, 9) ** 4

    print("PASS: stronger-floor near-saturation factorization and exact ratio intervals")


if __name__ == "__main__":
    main()

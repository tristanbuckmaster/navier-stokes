#!/usr/bin/env python3
"""Exact-rational checks for the cubic strain-excess Sobolev closure."""
from fractions import Fraction as F


def cubic_threshold_lower_bound(nu_a: F, b: F, delta: F) -> F:
    """Six times the integrated threshold lower bound."""
    if nu_a <= 0 or b <= 0 or delta <= 0:
        raise ValueError("nu*A, B, and delta must be positive")
    return 3 * nu_a * delta**2 - 2 * b * delta**3


def l5_interpolation_exponents() -> tuple[F, F]:
    """Powers in ||f||_5 <= ||f||_2^a ||f||_6^b."""
    return F(1, 10), F(9, 10)


def main() -> None:
    # The cubic lower bound is maximized at delta = nu*A/B.
    for nu_a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                    (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
        delta = nu_a / b
        optimum = cubic_threshold_lower_bound(nu_a, b, delta)
        assert optimum == nu_a**3 / b**2
        for factor in (F(1, 2), F(3, 4), F(5, 4), F(2)):
            trial = cubic_threshold_lower_bound(nu_a, b, delta * factor)
            assert trial <= optimum

    a, b = l5_interpolation_exponents()
    assert a + b == 1
    assert a / 2 + b / 6 == F(1, 5)
    assert 5 * a == F(1, 2)
    assert 5 * b == F(9, 2)

    # Squared pointwise prefactor [2*(2/3)^(3/2)]^2 = 32/27.
    assert (F(2) ** 2) * (F(2, 3) ** 3) == F(32, 27)
    # For s,k >= 0, s^3*k^2 <= (s+k)^5.
    for s, k in ((F(0), F(1)), (F(1), F(0)), (F(1), F(1)),
                 (F(3, 2), F(2, 3)), (F(7, 5), F(11, 7))):
        assert s**3 * k**2 <= (s + k)**5

    print("PASS: cubic threshold optimization, L5 interpolation, and pointwise prefactor")


if __name__ == "__main__":
    main()

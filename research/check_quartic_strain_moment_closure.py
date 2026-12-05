#!/usr/bin/env python3
"""Exact-rational checks for the quartic strain-excess Sobolev closure."""
from fractions import Fraction as F


def quartic_threshold_lower_bound(nu_a: F, b: F, delta: F) -> F:
    """Twelve times the integrated threshold lower bound."""
    if nu_a <= 0 or b <= 0 or delta <= 0:
        raise ValueError("nu*A, B, and delta must be positive")
    return 4 * nu_a * delta**3 - 3 * b * delta**4


def main() -> None:
    # The quartic lower bound is maximized at delta = nu*A/B.
    for nu_a, b in ((F(1), F(1)), (F(3, 2), F(2, 3)),
                    (F(7, 5), F(11, 7)), (F(9, 4), F(5, 3))):
        delta = nu_a / b
        optimum = quartic_threshold_lower_bound(nu_a, b, delta)
        assert optimum == nu_a**4 / b**3
        for factor in (F(1, 2), F(3, 4), F(5, 4), F(2)):
            trial = quartic_threshold_lower_bound(nu_a, b, delta * factor)
            assert trial <= optimum

    # (8/9) * C_S^6 = 128/(243*pi^4); check the rational factor.
    cs6_rational_factor = F(16, 27)
    assert F(8, 9) * cs6_rational_factor == F(128, 243)
    # Pointwise squared coefficient: [2*(2/3)^2]^2 = 64/81.
    assert (F(2) * F(2, 3) ** 2) ** 2 == F(64, 81)

    print("PASS: quartic threshold optimization and Sobolev coefficient factors")


if __name__ == "__main__":
    main()

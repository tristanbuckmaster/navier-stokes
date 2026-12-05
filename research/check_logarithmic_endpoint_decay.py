#!/usr/bin/env python3
"""Exact-rational exponent checks for the logarithmic profile-decay endpoint."""
from fractions import Fraction as F


def critical_power(dimension: int) -> F:
    if dimension < 2:
        raise ValueError("dimension must be at least two")
    return F(dimension - 2, 2)


def enstrophy_radial_power(dimension: int, alpha: F) -> F:
    """Power of r in the radial enstrophy integrand before its log factor."""
    return F(dimension - 1) - 2 * alpha - 2


def leading_cutoff_power(dimension: int, alpha: F) -> F:
    """Power of R in the leading annular cutoff terms."""
    return F(dimension) - 2 * alpha - 2


def nonlinear_cutoff_power(dimension: int, alpha: F) -> F:
    """Power of R in nonlinear/pressure cutoff terms."""
    return F(dimension) - 3 * alpha - 3


def logarithmic_enstrophy_integrable(beta: F) -> bool:
    """Integral dr/[r (log r)^(2 beta)] converges iff beta > 1/2."""
    return beta > F(1, 2)


def main() -> None:
    for d in range(2, 10):
        alpha = critical_power(d)
        assert enstrophy_radial_power(d, alpha) == -1
        assert leading_cutoff_power(d, alpha) == 0
        assert nonlinear_cutoff_power(d, alpha) == F(-d, 2)
        assert logarithmic_enstrophy_integrable(F(3, 4))
        assert not logarithmic_enstrophy_integrable(F(1, 2))
        assert not logarithmic_enstrophy_integrable(F(0))
        print(
            f"d={d}: alpha={alpha}; enstrophy radial power=-1; "
            f"leading cutoff power=0; nonlinear cutoff power={F(-d, 2)}"
        )

    # The tail integral is (log R)^(1-2 beta)/(2 beta-1).
    for beta in (F(3, 4), F(1), F(5, 4)):
        assert 1 - 2 * beta < 0
    assert 1 - 2 * F(1, 2) == 0

    # In d=3 the critical spatial decay is alpha=1/2.
    assert critical_power(3) == F(1, 2)
    print("PASS: logarithmic endpoint decay and cutoff exponent checks")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational dimension/decay checks for the periodic-profile cutoff audit."""
from fractions import Fraction


def enstrophy_cutoff_power(dimension: int, alpha: Fraction) -> Fraction:
    """Power of R in time/dilation/amplitude cutoff errors and enstrophy tails."""
    return Fraction(dimension) - 2 * alpha - 2


def nonlinear_cutoff_power(dimension: int, alpha: Fraction) -> Fraction:
    """Power of R in nonlinear and pressure cutoff errors."""
    return Fraction(dimension) - 3 * alpha - 3


def drift_amplitude_coefficient(dimension: int) -> Fraction:
    """Coefficient of ||grad W||_2^2 in dimension d."""
    return Fraction(4 - dimension, 4)


def threshold(dimension: int) -> Fraction:
    """Strict decay exponent required by absolute enstrophy integrability."""
    return Fraction(dimension - 2, 2)


def main() -> None:
    assert dimension_ok(2)
    assert dimension_ok(3)
    assert dimension_ok(4)
    assert drift_amplitude_coefficient(2) == Fraction(1, 2)
    assert drift_amplitude_coefficient(3) == Fraction(1, 4)
    assert drift_amplitude_coefficient(4) == Fraction(0)
    assert drift_amplitude_coefficient(5) == Fraction(-1, 4)

    # In d=3, alpha=1 (the formal profile decay) gives vanishing errors.
    assert enstrophy_cutoff_power(3, Fraction(1)) == -1
    assert nonlinear_cutoff_power(3, Fraction(1)) == -3

    # The threshold is strict: alpha=1/2 is borderline in d=3.
    assert enstrophy_cutoff_power(3, Fraction(1, 2)) == 0
    assert nonlinear_cutoff_power(3, Fraction(1, 2)) == Fraction(-3, 2)
    assert enstrophy_cutoff_power(3, Fraction(3, 4)) == Fraction(-1, 2)

    # The enstrophy threshold dominates cubic-tail integrability for d>=2.
    for d in range(2, 10):
        a = threshold(d) + Fraction(1, 10)
        assert enstrophy_cutoff_power(d, a) < 0
        assert nonlinear_cutoff_power(d, a) < 0
        viscous_power = Fraction(d) - 2 * a - 4
        assert viscous_power < 0
        print(
            f"d={d}: alpha>{threshold(d)}, "
            f"coefficient={drift_amplitude_coefficient(d)}, "
            f"enstrophy cutoff exponent at alpha={a}: "
            f"{enstrophy_cutoff_power(d, a)}"
        )

    print("PASS: exact-rational dimension/decay cutoff checks")


def dimension_ok(dimension: int) -> bool:
    return dimension >= 2 and threshold(dimension) >= 0


if __name__ == "__main__":
    main()

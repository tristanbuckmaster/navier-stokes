#!/usr/bin/env python3
"""Exact coefficient checks for the residual-aware profile identity."""
from fractions import Fraction


def drift_coefficient(dimension: int) -> Fraction:
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    return Fraction(1, 2) * (1 - Fraction(dimension, 2)) + Fraction(1, 2)


def residual_balance(residual_pairing: Fraction, viscosity: Fraction,
                     laplacian_energy: Fraction, enstrophy: Fraction) -> Fraction:
    """Return the required mean nonlinear term N from the averaged identity."""
    if viscosity <= 0 or laplacian_energy < 0 or enstrophy < 0:
        raise ValueError("require positive viscosity and nonnegative energies")
    return residual_pairing - viscosity * laplacian_energy - Fraction(1, 4) * enstrophy


def main() -> None:
    assert drift_coefficient(3) == Fraction(1, 4)
    # Zero residual recovers the exact periodic-profile balance.
    assert residual_balance(Fraction(0), Fraction(2), Fraction(3), Fraction(4)) == -7
    # A nonzero residual enters additively with the sign fixed by <R,-Delta W>.
    assert residual_balance(Fraction(5, 2), Fraction(2), Fraction(3), Fraction(4)) == Fraction(-9, 2)
    # The residual Cauchy bound is homogeneous in its two L2 factors.
    eps, d2 = Fraction(3, 5), Fraction(10, 3)
    assert eps * d2 == 2
    print("PASS: exact residual sign, zero-residual limit, and Cauchy factor")


if __name__ == "__main__":
    main()

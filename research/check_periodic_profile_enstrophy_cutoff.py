#!/usr/bin/env python3
"""Exact-rational checks for the polynomial-tail enstrophy cutoff audit."""
from fractions import Fraction


def drift_plus_amplitude_coefficient(dimension: int) -> Fraction:
    """Coefficient of ||grad W||_2^2 after pairing drift/amplitude with -Delta W."""
    if dimension <= 0:
        raise ValueError("dimension must be positive")
    return (
        Fraction(1, 2) * (1 - Fraction(dimension, 2))
        + Fraction(1, 2)
    )


def shell_power(*factor_powers: int) -> Fraction:
    """Power of R for a product on a 3D annulus, including its O(R^3) volume."""
    return sum((Fraction(power) for power in factor_powers), Fraction(0)) + 3


def main() -> None:
    assert drift_plus_amplitude_coefficient(3) == Fraction(1, 4)
    assert drift_plus_amplitude_coefficient(2) == Fraction(1, 2)
    assert drift_plus_amplitude_coefficient(4) == Fraction(0)

    # Each tuple lists pointwise powers of the factors in a cutoff error.
    # The shell volume contributes R^3; a negative net power vanishes.
    boundary_errors = {
        "time cutoff": (-1, -1, -2),             # grad chi, ds W, grad W
        "dilation cutoff": (-1, -1, -2),         # grad chi, y.grad W, grad W
        "dilation divergence": (0, -4),         # y.grad chi, |grad W|^2
        "amplitude cutoff": (-1, -1, -2),        # grad chi, W, grad W
        "nonlinear cutoff": (-1, -1, -2, -2),    # grad chi, W, grad W, grad W
        "nonlinear divergence": (-1, -1, -4),    # W, grad chi, |grad W|^2
        "pressure cutoff": (-2, -1, -3),         # q, grad chi, Delta W
    }
    for name, factors in boundary_errors.items():
        power = shell_power(*factors)
        assert power < 0, (name, power)
        print(f"{name}: O(R^{power})")

    # Bulk terms that must be integrable on dyadic annuli.
    bulk_terms = {
        "enstrophy": (-2, -2),                   # |grad W|^2
        "viscous dissipation": (-3, -3),          # |Delta W|^2
        "cubic stretching": (-2, -2, -2),        # |grad W|^3
        "dilation pairing": (1, -2, -3),         # y.grad W, Delta W
        "amplitude pairing": (-1, -3),           # W, Delta W
        "nonlinear pairing": (-1, -2, -3),        # W, grad W, Delta W
        "pressure pairing": (-3, -3),             # grad q, Delta W
    }
    for name, factors in bulk_terms.items():
        power = shell_power(*factors)
        assert power < 0, (name, power)
        print(f"{name}: annular integral O(R^{power})")

    # Uniform C^1 convergence of G_R(s)=int chi_R |grad W|^2:
    # G-G_R has tail |grad W|^2=O(R^-4), and
    # G_R' bulk tail is Delta W * ds W=O(R^-3 R^-1).
    derivative_tails = {
        "G tail": (-2, -2),
        "G_R_prime bulk tail": (-3, -1),
        "G_R_prime cutoff term": (-1, -2, -1),
    }
    for name, factors in derivative_tails.items():
        power = shell_power(*factors)
        assert power < 0, (name, power)
        print(f"{name}: O(R^{power})")

    # The profile equation gives ds W = O(R^-1):
    # max(Delta W, W.grad W, y.grad W, W, grad q) = max(-3,-3,-1,-1,-3).
    assert max((-3, -3, -1, -1, -3)) == -1
    # Integrating a radial pressure derivative O(R^-3) gives q = O(R^-2)
    # after subtracting its direction-independent limit at infinity.
    assert -3 + 1 == -2

    print("PASS: exact-rational polynomial-tail cutoff checks")


if __name__ == "__main__":
    main()

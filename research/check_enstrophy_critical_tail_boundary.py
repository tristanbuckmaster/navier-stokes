#!/usr/bin/env python3
"""Exact power-count regression for critical-tail enstrophy integrations by parts."""
from fractions import Fraction


def surface_power(*radial_powers: Fraction) -> Fraction:
    """Exponent of a product integrated over a sphere in R^3 (area ~ R^2)."""
    return sum(radial_powers, Fraction(0)) + 2


def radial_integral_converges(integrand_power: Fraction) -> bool:
    """Integral_R^infinity r^power dr converges exactly when power < -1."""
    return integrand_power < -1


def main() -> None:
    # Surface fluxes: each exponent must be strictly negative.
    fluxes = {
        "similarity drift": surface_power(Fraction(1), Fraction(-4)),
        "time pairing": surface_power(Fraction(-1), Fraction(-2)),
        "transport remainder": surface_power(Fraction(-1), Fraction(-4)),
        "pressure pairing": surface_power(Fraction(-2), Fraction(-3)),
        "nonlinear first integration": surface_power(Fraction(-3), Fraction(-2)),
    }
    expected = {
        "similarity drift": Fraction(-1),
        "time pairing": Fraction(-1),
        "transport remainder": Fraction(-3),
        "pressure pairing": Fraction(-3),
        "nonlinear first integration": Fraction(-3),
    }
    assert fluxes == expected, (fluxes, expected)
    assert all(power < 0 for power in fluxes.values())

    # Volume integrands include the radial Jacobian r^2.
    volume_powers = {
        "gradient square": Fraction(-4) + 2,
        "laplacian square": Fraction(-6) + 2,
        "cubic gradient": Fraction(-6) + 2,
        "time pairing": Fraction(-4) + 2,
    }
    assert all(radial_integral_converges(power) for power in volume_powers.values())
    print("PASS: critical-tail enstrophy volume integrals and boundary fluxes")
    for name, power in fluxes.items():
        print(f"{name}: O(R^{power})")


if __name__ == "__main__":
    main()

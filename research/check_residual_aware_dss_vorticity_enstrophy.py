#!/usr/bin/env python3
"""Exact-rational checks for the DSS vorticity enstrophy identity.

This checks only algebraic coefficients and radial cutoff exponents.  It is
not a PDE solver and does not verify the existence of a profile or certificate.
"""
from fractions import Fraction


def shell_power(dimension: int, *radial_powers: int) -> Fraction:
    """Power of R for a shell integral/flux, including its measure factor."""
    return Fraction(dimension - 1) + sum(map(Fraction, radial_powers))


def main() -> None:
    # In 3D, curl(1/2 y.grad W + 1/2 W) gives
    # 1/2 y.grad Omega + Omega. Pairing with Omega yields 1 - 3/4 = 1/4.
    drift_coefficient = Fraction(1) - Fraction(3, 4)
    assert drift_coefficient == Fraction(1, 4)

    # Boundary fluxes for |W|~R^-1, |Omega|~R^-2, |grad Omega|~R^-3.
    transport_flux = shell_power(3, -1, -4)       # R^2 W Omega^2
    drift_flux = shell_power(3, 1, -4)            # R^2 (y.n) Omega^2
    diffusion_flux = shell_power(3, -2, -3)       # R^2 Omega d_n Omega

    # Volume-shell tails: stretching ~ Omega^2 grad W; diffusion ~ |grad Omega|^2;
    # enstrophy ~ |Omega|^2.  Each must have radial power < -1.
    stretching_tail = shell_power(3, -4, -2)
    diffusion_tail = shell_power(3, -6)
    enstrophy_tail = shell_power(3, -4)

    assert (transport_flux, drift_flux, diffusion_flux) == (
        Fraction(-3), Fraction(-1), Fraction(-3)
    )
    assert all(power < 0 for power in (
        transport_flux, drift_flux, diffusion_flux
    ))
    assert (stretching_tail, diffusion_tail, enstrophy_tail) == (
        Fraction(-4), Fraction(-4), Fraction(-2)
    )
    assert all(power < -1 for power in (
        stretching_tail, diffusion_tail, enstrophy_tail
    ))

    theta = Fraction(1, 8)
    residual_margin = Fraction(1, 4) - theta
    assert residual_margin == Fraction(1, 8) and residual_margin > 0

    print("vorticity drift coefficient:", drift_coefficient)
    print("cutoff boundary powers:", transport_flux, drift_flux, diffusion_flux)
    print("integrable tail powers:", stretching_tail, diffusion_tail, enstrophy_tail)
    print("residual threshold theta=1/8 leaves margin:", residual_margin)
    print("PASS: coefficient, cutoff, and residual-margin checks")


if __name__ == "__main__":
    main()

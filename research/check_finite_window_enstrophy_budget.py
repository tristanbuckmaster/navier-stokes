#!/usr/bin/env python3
"""Exact-rational sign checks for the finite-window enstrophy error budget."""
from fractions import Fraction


def mean_nonlinearity(residual_pairing: Fraction, viscosity: Fraction,
                      mean_laplacian_energy: Fraction,
                      mean_enstrophy: Fraction,
                      endpoint_change: Fraction,
                      window: Fraction) -> Fraction:
    if viscosity <= 0 or mean_laplacian_energy < 0 or mean_enstrophy < 0 or window <= 0:
        raise ValueError("invalid viscosity, energy, or window")
    return (residual_pairing - viscosity * mean_laplacian_energy
            - Fraction(1, 4) * mean_enstrophy - endpoint_change / (2 * window))


def lower_bound_negative_mean(viscosity: Fraction,
                              mean_laplacian_energy: Fraction,
                              mean_enstrophy: Fraction,
                              residual_norm: Fraction,
                              rms_laplacian: Fraction,
                              endpoint_defect: Fraction,
                              window: Fraction) -> Fraction:
    if min(mean_laplacian_energy, mean_enstrophy, residual_norm,
           rms_laplacian, endpoint_defect) < 0 or viscosity <= 0 or window <= 0:
        raise ValueError("norms/energies/defect must be nonnegative")
    return (viscosity * mean_laplacian_energy + Fraction(1, 4) * mean_enstrophy
            - residual_norm * rms_laplacian - endpoint_defect / (2 * window))


def main() -> None:
    nu, d, g, eps, d2, defect, span = map(Fraction, ("2", "3", "4", "1/2", "3", "2", "2"))
    # Zero residual and exact endpoint closure recover the periodic identity.
    assert mean_nonlinearity(Fraction(0), nu, d, g, Fraction(0), span) == -7
    # A positive endpoint increase makes the mean nonlinear term more negative.
    assert mean_nonlinearity(Fraction(0), nu, d, g, defect, span) == Fraction(-15, 2)
    # A negative endpoint change reverses that correction.
    assert mean_nonlinearity(Fraction(0), nu, d, g, -defect, span) == Fraction(-13, 2)
    # Residual and absolute endpoint defects reduce the certified lower bound.
    assert lower_bound_negative_mean(nu, d, g, eps, d2, defect, span) == 5
    print("PASS: finite-window endpoint sign, periodic limit, and residual budget")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact rational regression checks for the DSS r^-3 pressure audit.

These checks validate scalar homogeneity and spherical-harmonic coefficients.
They do not prove the annular flux identity for arbitrary fields, establish a
far-field expansion, or construct a Navier-Stokes blow-up solution.
"""
from fractions import Fraction


def L(ell: int) -> int:
    return ell * (ell + 1)


def laplacian_radial_factor(alpha: Fraction) -> Fraction:
    return alpha * (alpha + 1)


def drift_factor(alpha: Fraction) -> Fraction:
    return (1 + alpha) / 2


def divergence_radial_factor(alpha: Fraction) -> Fraction:
    return alpha + 2


def pressure_poisson_eigenvalue(ell: int) -> int:
    # (Delta_S + 2) Y_lm = (2 - l(l+1)) Y_lm.
    return 2 - L(ell)


def pressure_q_over_source(ell: int) -> Fraction:
    # Q_lm = S_lm / (l(l+1)-2), except at the resonant ell=1 mode.
    if ell == 1:
        raise ValueError("ell=1 is the harmonic pressure resonance")
    return Fraction(1, L(ell) - 2)


def pressure_force_divergence_factor(ell: int) -> int:
    # div(r^-3 [2 Q Y theta - Q grad_S Y]) = r^-4 (L-2) Q Y.
    return L(ell) - 2


def degree_minus_three_divergence_residual(
    ell: int, radial: Fraction, poloidal: Fraction
) -> Fraction:
    # For C = radial*Y*theta + poloidal*grad_S Y + toroidal*J grad_S Y,
    # div(r^-3 C)=0 iff radial + L*poloidal = 0.
    return radial + L(ell) * poloidal


def log_pressure_radial_factor(alpha: Fraction, ell: int) -> Fraction:
    # Delta(r^alpha log(r) Y_lm) has log-free coefficient
    # (2 alpha + 1) r^(alpha-2) Y_lm when alpha(alpha+1)=L.
    return 2 * alpha + 1


def main() -> None:
    m1, m2, m3 = Fraction(-1), Fraction(-2), Fraction(-3)

    assert laplacian_radial_factor(m1) == 0
    assert laplacian_radial_factor(m3) == 6
    assert drift_factor(m1) == 0
    assert drift_factor(m3) == -1
    assert divergence_radial_factor(m1) == 1
    assert divergence_radial_factor(m3) == -1

    assert pressure_poisson_eigenvalue(0) == 2
    assert pressure_poisson_eigenvalue(1) == 0
    assert pressure_poisson_eigenvalue(2) == -4
    assert pressure_q_over_source(0) == Fraction(-1, 2)
    assert pressure_q_over_source(2) == Fraction(1, 4)

    assert pressure_force_divergence_factor(1) == 0
    assert pressure_force_divergence_factor(2) == 4
    assert degree_minus_three_divergence_residual(
        1, Fraction(-2), Fraction(1)
    ) == 0
    assert degree_minus_three_divergence_residual(
        2, Fraction(-6), Fraction(1)
    ) == 0

    # The resonant ell=1 pressure mode would require a log term if its
    # source projection were nonzero; the annular identity proves it is zero
    # for an exact homogeneous divergence-free leading field.
    assert log_pressure_radial_factor(m2, 1) == -3
    # Thus Delta(r^-2 log(r) Y_1m) = -3 r^-4 Y_1m.
    assert drift_factor(m3) == -1  # log-velocity coefficient: partial_s - 1

    print("PASS: exact pressure, angular projection, divergence, and log factors")


if __name__ == "__main__":
    main()

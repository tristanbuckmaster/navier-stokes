#!/usr/bin/env python3
"""Regression checks for the time-dependent resonant r^-3 coefficient.

The spherical-harmonic kernel and constant-forcing checks are exact.
The cosine-forcing ODE checks use floating-point trigonometry. Nothing here
establishes the far-field expansion or a Navier-Stokes blow-up theorem.
"""
from fractions import Fraction as F
from math import cos, expm1, isclose, pi, sin


def pressure_angular_eigenvalue(ell: int) -> F:
    """Eigenvalue of Delta_{S^2} + 2 on degree-ell spherical harmonics."""
    return F(2 - ell * (ell + 1))


def cosine_response(s: float, omega: float) -> float:
    """Periodic solution of C' - C = cos(omega*s)."""
    return (-cos(omega * s) + omega * sin(omega * s)) / (1 + omega * omega)


def cosine_response_derivative(s: float, omega: float) -> float:
    return (omega * sin(omega * s) + omega * omega * cos(omega * s)) / (
        1 + omega * omega
    )


def check_pressure_kernel() -> None:
    for ell in range(12):
        zero = pressure_angular_eigenvalue(ell) == 0
        assert zero == (ell == 1)
    assert pressure_angular_eigenvalue(0) == 2
    assert pressure_angular_eigenvalue(1) == 0
    assert pressure_angular_eigenvalue(2) == -4


def check_constant_forcing() -> None:
    # For F=1, C=-1 satisfies C' - C = 1 and is periodic.
    c = -1.0
    derivative = 0.0
    assert isclose(derivative - c, 1.0, rel_tol=0.0, abs_tol=1e-15)


def check_variable_periodic_forcing() -> None:
    for period in (0.75, 1.0, 2.5, 2.0 * pi):
        omega = 2.0 * pi / period
        for index in range(101):
            s = period * index / 100.0
            c = cosine_response(s, omega)
            cp = cosine_response_derivative(s, omega)
            forcing = cos(omega * s)
            assert isclose(cp - c, forcing, rel_tol=1e-12, abs_tol=1e-12)
            assert isclose(
                cosine_response(s + period, omega),
                c,
                rel_tol=1e-12,
                abs_tol=1e-12,
            )
        # At s=0, C=-1/(1+omega^2), not -F=-1.
        assert not isclose(
            cosine_response(0.0, omega),
            -1.0,
            rel_tol=1e-10,
            abs_tol=1e-10,
        )


def check_homogeneous_mode_is_not_periodic() -> None:
    # A nonzero e^s D mode cannot close over any positive period.
    for period in (0.25, 1.0, 3.0):
        assert expm1(period) > 0.0


def main() -> None:
    check_pressure_kernel()
    check_constant_forcing()
    check_variable_periodic_forcing()
    check_homogeneous_mode_is_not_periodic()
    print("PASS: pressure l=1 kernel and periodic r^-3 coefficient response")


if __name__ == "__main__":
    main()

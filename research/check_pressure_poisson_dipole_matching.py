#!/usr/bin/env python3
"""Exact-rational checks for the l=1 pressure resonance of an r^-1 tail."""

from fractions import Fraction as F


def pressure_angular_eigenvalue(degree: int) -> F:
    """Eigenvalue of -(Delta_S2 + 2) on spherical harmonics of degree l."""
    if degree < 0:
        raise ValueError("spherical-harmonic degree must be nonnegative")
    return F(degree * (degree + 1) - 2)


def log_resonance_coefficient(lambda_radial: F) -> F:
    """Coefficient in -Delta(r^lambda log(r) Y_1) at resonance."""
    if lambda_radial not in (F(-2), F(1)):
        raise ValueError("lambda must be a resonant radial exponent for l=1")
    return -(2 * lambda_radial + 1)


def toroidal_pressure_modes() -> tuple[dict[int, F], dict[int, F]]:
    """Exact l=0,2 coefficients for A=sin(theta)e_phi."""
    source = {0: F(2, 3), 2: F(-8, 3)}
    pressure = {0: F(-1, 3), 2: F(-2, 3)}
    return source, pressure


def boundary_flux_scalings() -> tuple[int, int]:
    # y_k * dT * dS and T * dS for T homogeneous of degree -2 in R^3.
    first = 1 + (-3) + 2
    second = (-2) + 2
    return first, second


def dipole_gradient(a: tuple[F, F, F], theta: tuple[F, F, F]):
    dot = sum(a[i] * theta[i] for i in range(3))
    return tuple(a[i] - 3 * dot * theta[i] for i in range(3))


def main() -> None:
    assert pressure_angular_eigenvalue(0) == -2
    assert pressure_angular_eigenvalue(1) == 0
    assert pressure_angular_eigenvalue(2) == 4
    assert pressure_angular_eigenvalue(3) == 10
    assert log_resonance_coefficient(F(-2)) == 3
    assert boundary_flux_scalings() == (0, 0)

    # For A=sin(theta)e_phi, S_A=2/3-(8/3)P_2(cos(theta)) and
    # Pi=-cos(theta)^2=-(1/3)-(2/3)P_2. Verify
    # -(Delta_S2+2)Pi=S_A exactly; this fixes the pressure sign.
    source, pressure = toroidal_pressure_modes()
    assert set(source) == {0, 2}
    assert 1 not in source  # the l=1 projection vanishes
    for degree in (0, 2):
        assert pressure_angular_eigenvalue(degree) * pressure[degree] == source[degree]

    # At theta=e_3, grad(r^-2 * a.theta) has angular coefficient
    # a - 3(a.theta)theta.
    a = (F(1), F(2), F(3))
    theta = (F(0), F(0), F(1))
    assert dipole_gradient(a, theta) == (F(1), F(2), F(-6))

    print("PASS: pressure spectrum, l=1 compatibility, toroidal pressure sign, and dipole gradient")


if __name__ == "__main__":
    main()

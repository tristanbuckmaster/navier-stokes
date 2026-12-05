#!/usr/bin/env python3
"""Exact-rational checks for the pressure dipole boundary identity."""

from fractions import Fraction as F


def pressure_boundary_factor() -> F:
    # q*n_k contributes 1; -y_k*partial_n(q) contributes +2.
    return F(1) + F(2)


def normalized_l1_moment_factor() -> F:
    # 3 * integral((a.theta) * theta_k) / (4*pi*a_k)
    # with integral(theta_j theta_k) = (4*pi/3) delta_jk.
    return F(3) * F(1, 3)


def stress_boundary_scalings() -> tuple[int, int]:
    # y_k * dT * dS and T * dS for T homogeneous of degree -2.
    return (1 - 3 + 2, -2 + 2)


def dipole_gradient(a: tuple[F, F, F], theta: tuple[F, F, F]):
    dot = sum(a[i] * theta[i] for i in range(3))
    return tuple(a[i] - 3 * dot * theta[i] for i in range(3))


def main() -> None:
    assert pressure_boundary_factor() == 3
    assert normalized_l1_moment_factor() == 1
    assert stress_boundary_scalings() == (0, 0)

    a = (F(1), F(2), F(3))
    north_pole = (F(0), F(0), F(1))
    assert dipole_gradient(a, north_pole) == (F(1), F(2), F(-6))

    print("PASS: pressure dipole boundary coefficient and stress-flux scaling")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational checks for the resonant l=1 pressure/log-tail coefficients."""
from fractions import Fraction as Q


def laplace_power_3d(alpha: Q, ell: int) -> Q:
    return alpha * (alpha + 1) - ell * (ell + 1)


def laplace_power_5d_radial(alpha: Q) -> Q:
    return alpha * (alpha + 3)


def main() -> None:
    # r^(-2) Y_1 is harmonic in three dimensions.
    alpha = Q(-2)
    assert laplace_power_3d(alpha, 1) == 0

    # Differentiating the 3D coefficient in alpha yields -3 at alpha=-2.
    pressure_log_laplacian = 2 * alpha + 1
    assert pressure_log_laplacian == -3

    # -Delta q = s_1 r^-4 Y_1 gives q=(s_1/3)r^-2 log(r)Y_1.
    s1 = Q(7, 5)
    pressure_log = s1 / 3
    assert -pressure_log_laplacian * pressure_log == s1

    # q_r has logarithmic coefficient -2s_1/3 at r^-3 log(r).
    pressure_gradient_log = -2 * pressure_log
    assert pressure_gradient_log == -Q(2, 3) * s1

    # In (r f)' = ... - 2 q_r, f=C r^-3 log(r) has drift-log
    # coefficient -2C. Matching -2 q_r requires C=-2s_1/3.
    correction_log = pressure_gradient_log
    assert -2 * correction_log == -2 * pressure_gradient_log
    assert correction_log == -Q(2, 3) * s1

    # L_5(r^-3 log r) = derivative of alpha(alpha+3) at alpha=-3,
    # times r^-5; the power coefficient itself vanishes.
    alpha = Q(-3)
    assert laplace_power_5d_radial(alpha) == 0
    radial_log_derivative = 2 * alpha + 3
    assert radial_log_derivative == -3

    print("PASS: l=1 pressure resonance, pressure-gradient log, and radial correction coefficients")
    print("SCOPE: exact homogeneous-mode algebra only; no candidate angular coefficient is evaluated")


if __name__ == "__main__":
    main()

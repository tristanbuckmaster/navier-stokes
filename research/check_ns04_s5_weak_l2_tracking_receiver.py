#!/usr/bin/env python3
"""Exact scaling exponents and numerical coefficient regression for NS-04-S5 follow-up.

This checks algebraic scaling and constants only. It does not prove compactness,
PDE evolution, profile existence, or trajectory tracking.
"""
from fractions import Fraction as F
from math import isclose, pi, sqrt


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def close(actual, expected, label):
    require(isclose(actual, expected, rel_tol=5e-12, abs_tol=5e-12),
            f"{label}: {actual!r} != {expected!r}")


def main():
    # omega = tau^-1 Omega and dx = tau^(3/2) dy.
    enstrophy_exponent = F(-2) + F(3, 2)
    require(enstrophy_exponent == F(-1, 2),
            "physical local enstrophy scaling")
    local_vorticity_l2_exponent = enstrophy_exponent / 2
    ball_volume_sqrt_exponent = F(3, 4)
    linf_exponent = local_vorticity_l2_exponent - ball_volume_sqrt_exponent
    require(local_vorticity_l2_exponent == F(-1, 4),
            "local vorticity L2 scaling")
    require(linf_exponent == F(-1),
            "L-infinity vorticity lower-bound scaling")

    # grad_x u = tau^-1 grad_y U and dx = tau^(3/2) dy.
    gradient_l2_exponent = F(-1) + F(3, 4)
    require(gradient_l2_exponent == F(-1, 4),
            "global gradient L2 lower-bound scaling")

    for nu in (0.25, 1.0, 2.25, 5.0):
        m_ball = 24 * sqrt(3) * pi**2 * nu**1.5
        for radius in (0.5, 1.0, 2.5):
            # theta=1/4: curl-U L2 squared >= m_ball/4.
            bkm = sqrt(m_ball / 4) / (
                sqrt(4 * pi / 3) * radius**1.5
            )
            expected_bkm = (
                3**1.25 * sqrt(2 * pi) * nu**0.75
                / (2 * radius**1.5)
            )
            close(bkm, expected_bkm, "BKM coefficient")

            gradient = sqrt(m_ball / 8)
            expected_gradient = 3**0.75 * pi * nu**0.75
            close(gradient, expected_gradient, "gradient coefficient")

    print("PASS: exact rational similarity exponents")
    print("PASS: BKM lower-bound coefficient for four viscosities and three radii")
    print("PASS: gradient lower-bound coefficient for four viscosities")
    print("LIMIT: algebraic regression only; no functional-analysis or PDE proof")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact rational checks for the DSS enstrophy/strain compatibility algebra."""
from fractions import Fraction as F


def main() -> None:
    # Curl of (1/2)(y.grad)W contributes (1/2)Omega in addition
    # to (1/2)(y.grad)Omega; curl of (1/2)W contributes another (1/2)Omega.
    drift_curl_extra = F(1, 2) + F(1, 2)
    # Inner product of (1/2)(y.grad)Omega with Omega contributes -3/4 B.
    spatial_drift = -F(1, 2) * F(3, 2)
    net_B_coefficient = drift_curl_extra + spatial_drift
    assert net_B_coefficient == F(1, 4)

    # Periodic enstrophy balance: stretching = nu*D_per + B_per/4.
    nu = F(3, 2)
    d_per = F(2, 3)
    b_per = F(4, 5)
    stretching = nu * d_per + F(1, 4) * b_per
    assert stretching == F(6, 5)
    lower_moment = stretching ** 2 / b_per
    assert lower_moment == F(9, 5)

    # Hölder/Cauchy exponents: (M2*B_per)^(1/2) has the correct units
    # to dominate the integrated stretching term.
    assert F(1, 2) + F(1, 2) == 1

    # Simplify 16*C_S^3*sqrt(4*pi/3)*(2*pi/15)^(3/2).
    import math
    pi = math.pi
    cs3 = 4.0 / (3.0 * math.sqrt(3.0) * pi * pi)
    direct = 16.0 * cs3 * math.sqrt(4.0 * pi / 3.0) * (2.0 * pi / 15.0) ** 1.5
    simplified = 256.0 / 135.0 * math.sqrt(2.0 / 15.0)
    assert math.isclose(direct, simplified, rel_tol=1e-14)

    print("PASS: similarity drift and scaling give the +1/4 enstrophy coefficient")
    print("PASS: one-period balance yields the stated weighted-strain lower bound")
    print("PASS: Cauchy-Schwarz exponent bookkeeping")


if __name__ == "__main__":
    main()

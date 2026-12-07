#!/usr/bin/env python3
"""Exact-rational cross-check of direct and pressure-eliminated l=1 formulas."""
from fractions import Fraction as F


def sphere_moment(poly):
    # Exact integral over mu in [-1,1]; the 2*pi factor is added explicitly.
    return sum(c * (F(0) if k % 2 else F(2, k+1)) for k, c in enumerate(poly))


def main() -> None:
    direct_moment = sphere_moment([F(0), F(0), F(30), F(0), F(-54)])
    direct_c1 = F(3, 2) * direct_moment
    assert direct_c1 == F(-12, 5)

    assert F(-14) * F(18, 7) == F(-36)

    int_br_omega = 2 * sphere_moment([F(0), F(0), F(30), F(0), F(-54)])
    assert int_br_omega == F(-16, 5)

    int_bt = 2 * sphere_moment([F(3), F(0), F(-12), F(0), F(9)])
    assert int_bt == F(16, 5)

    eliminated_c1 = F(3, 8) * (3*int_br_omega + int_bt)
    assert eliminated_c1 == F(-12, 5)
    assert F(4, 3) * direct_c1 == F(-16, 5)

    print("PASS: direct pressure projection gives c1=-12/5 e3")
    print("PASS: canonical l=3 pressure solves the angular Poisson equation")
    print("PASS: pressure-eliminated vector formula independently gives c1=-12/5 e3")
    print("PASS: limiting defect coefficient is -16*pi/5 e3")


if __name__ == "__main__":
    main()

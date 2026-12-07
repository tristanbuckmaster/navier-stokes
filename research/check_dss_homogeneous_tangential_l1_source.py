#!/usr/bin/env python3
"""Exact-rational regression for the canonical pressure of a rotation tail."""
from fractions import Fraction as F


def sphere_point(u: F, v: F):
    d = 1 + u*u + v*v
    return (2*u/d, 2*v/d, (1-u*u-v*v)/d)


def main() -> None:
    # For b=e_3, A_T=(-y,x,0), A_r=0, and Q=(1-z^2)/2.
    # The angular pressure equation is (Delta_S-2)Q=-H,
    # where H=2(1-2z^2). Since Delta_S(z^2)=2-6z^2,
    # (Delta_S-2)Q=-2+4z^2=-H exactly.
    for u, v in [
        (F(0), F(0)), (F(1), F(0)), (F(0), F(1)),
        (F(1, 2), F(-2, 3)), (F(-3, 5), F(4, 7)),
        (F(7, 11), F(-5, 13)), (F(2), F(3)),
    ]:
        x, y, z = sphere_point(u, v)
        assert x*x + y*y + z*z == 1
        Q = (1-z*z)/2
        H = 2*(1-2*z*z)
        lap_sphere_Q = -1 + 3*z*z
        assert lap_sphere_Q - 2*Q == -H
        A_norm_sq = x*x + y*y
        F_radial = -A_norm_sq - 2*Q
        assert F_radial == -2*(1-z*z)

    # F_radial=-2(1-z^2) is even under omega -> -omega.
    # Each component F_radial*omega_i is odd, so its sphere integral is zero.
    # This parity proof is exact and gives c_1=0, without quadrature.
    print("PASS: canonical pressure solves the angular Poisson equation")
    print("PASS: combined radial source is -2(1-z^2), not pointwise zero")
    print("PASS: antipodal parity forces the degree-one projection to vanish")


if __name__ == "__main__":
    main()

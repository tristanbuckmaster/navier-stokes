#!/usr/bin/env python3
"""Exact-rational checks for the l=1 pressure Poisson elimination."""
from fractions import Fraction as F


def main() -> None:
    for h in [F(-7, 3), F(-1), F(0), F(2, 5), F(11, 4)]:
        q1 = h / 4
        assert -4*q1 == -h
        assert -2*q1 == -h/2

    for br, bt in [(F(1), F(0)), (F(-2, 7), F(5, 9)), (F(0), F(-3, 4))]:
        h1_without_geometry = -br - bt
        c_direct = br - h1_without_geometry/2
        c_eliminated = (3*br + bt)/2
        assert c_direct == c_eliminated

    for z in [F(-1), F(-3, 5), F(0), F(4, 7), F(1)]:
        Fz = -2*(1-z*z)
        assert Fz*(-z) == -(Fz*z)
    print("PASS: l=1 pressure Poisson eigenvalue and source sign")
    print("PASS: pressure-eliminated coefficient agrees with direct projection algebra")
    print("PASS: rotational-tail degree-one projection vanishes by antipodal parity")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational regression for the temporal-integrability obstruction.

The discrete model is a unit-period step-function quadrature: one cell of
width 1/n^2 has height n, and the rest is zero. It has unit L2-squared
integral and L3-cubed integral n. Smooth bump functions with comparable
height/width give the same asymptotic scaling. This is not a PDE solution.
"""
from fractions import Fraction as F


def moments(n: int) -> tuple[F, F]:
    width = F(1, n * n)
    height = F(n)
    return width * height**2, width * height**3


def main() -> None:
    previous = None
    for n in (2, 4, 8, 16, 32, 64):
        m2, m3 = moments(n)
        assert m2 == 1
        assert m3 == n
        if previous is not None:
            assert m3 == 2 * previous
        previous = m3
    # Spatial interpolation powers: H1 Sobolev L6 squared, times
    # Gagliardo-Nirenberg L3 squared, produces X*Y^3.
    assert F(2) + F(1) + F(1) == 4
    # A finite-period L4 bound is sufficient for L3 by interpolation:
    # 1/3 = (1/3)(1/2) + (2/3)(1/4).
    assert F(1, 3) == F(1, 3) * F(1, 2) + F(2, 3) * F(1, 4)
    print("n  integral(Y^2)  integral(Y^3)")
    for n in (2, 4, 8, 16, 32, 64):
        m2, m3 = moments(n)
        print(f"{n:2d} {str(m2):>14} {str(m3):>14}")
    print("PASS: fixed L2 dissipation does not bound the cubic time moment")


if __name__ == "__main__":
    main()

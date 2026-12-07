#!/usr/bin/env python3
"""Exact-rational complex-component check of the SO(2) selection rule."""
from fractions import Fraction as Q


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def scale(c, z):
    return (c * z[0], c * z[1])


def i_times(c, z):
    return (-c * z[1], c * z[0])


def main():
    omega = Q(7, 3)
    u = ((Q(2, 5), Q(1, 7)),
         (Q(-3, 4), Q(2, 9)),
         (Q(5, 8), Q(-1, 6)))
    spin = (scale(Q(-1), u[1]), u[0], (Q(0), Q(0)))

    for m in (-3, -1, 0, 1, 4):
        orbital = (
            add(i_times(Q(m), u[0]), scale(Q(-1), u[1])),
            add(i_times(Q(m), u[1]), u[0]),
            i_times(Q(m), u[2]),
        )
        generator = tuple(scale(omega, add(spin[k], scale(Q(-1), orbital[k])))
                          for k in range(3))
        expected = tuple(scale(omega, i_times(Q(-m), u[k])) for k in range(3))
        assert generator == expected

    axisymmetric = tuple(scale(omega, add(spin[k], scale(Q(-1), (
        add(i_times(Q(0), u[0]), scale(Q(-1), u[1])),
        add(i_times(Q(0), u[1]), u[0]),
        i_times(Q(0), u[2]),
    )[k]))) for k in range(3))
    assert axisymmetric == ((Q(0), Q(0)),) * 3

    print("PASS: exact-rational SO(2) spin-orbit cancellation and m=0 selection")


if __name__ == "__main__":
    main()

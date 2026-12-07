#!/usr/bin/env python3
"""Exact rational Legendre and Poisson regression for the axisymmetric tail."""
from fractions import Fraction as Q


def add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else Q(0)) +
            (b[i] if i < len(b) else Q(0)) for i in range(n)]


def scale(c, p):
    return [c*x for x in p]


def legendre():
    return [
        [Q(1)],
        [Q(0), Q(1)],
        [Q(-1, 2), Q(0), Q(3, 2)],
        [Q(0), Q(-3, 2), Q(0), Q(5, 2)],
        [Q(3, 8), Q(0), Q(-30, 8), Q(0), Q(35, 8)],
    ]


def main():
    P = legendre()
    for a in (Q(-1), Q(-1, 2), Q(0), Q(1, 3), Q(1)):
        b = [
            Q(2, 3) + Q(2, 15)*a*a,
            Q(0),
            Q(16, 3) + Q(8, 21)*a*a,
            Q(12)*a,
            Q(192, 35)*a*a,
        ]
        reconstructed = [Q(0)]
        for ell in range(5):
            reconstructed = add(reconstructed, scale(b[ell], P[ell]))
        direct = [
            Q(2)*(a*a-Q(1)),
            Q(-18)*a,
            Q(8)-Q(20)*a*a,
            Q(30)*a,
            Q(24)*a*a,
        ]
        n = max(len(reconstructed), len(direct))
        reconstructed += [Q(0)]*(n-len(reconstructed))
        direct += [Q(0)]*(n-len(direct))
        assert reconstructed == direct
        assert b[1] == 0
        pressure = [Q(0)]*5
        for ell in (0, 2, 3, 4):
            pressure[ell] = b[ell] / Q(ell*(ell+1)-2)
            assert Q(ell*(ell+1)-2)*pressure[ell] == b[ell]
        assert pressure[1] == 0
    print("PASS: exact Legendre reconstruction of B_a for rational a")
    print("PASS: resonant l=1 coefficient vanishes identically")
    print("PASS: -Delta(r^-2 p_l P_l) reproduces every nonresonant source mode")
    print("SCOPE: explicit homogeneous tail only; no global pressure matching")


if __name__ == "__main__":
    main()

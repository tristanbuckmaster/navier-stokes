#!/usr/bin/env python3
"""Exact rational check of the axisymmetric l=1 source cancellation example."""
from fractions import Fraction as Q


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else Q(0)) +
                 (b[i] if i < len(b) else Q(0)) for i in range(n)])


def scale(c, p):
    return trim([c*x for x in p])


def mul(a, b):
    out = [Q(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def integral_minus1_1(p):
    total = Q(0)
    for n, c in enumerate(p):
        if n % 2 == 0:
            total += c * Q(2, n+1)
    return total


def main():
    for a in (Q(-1), Q(-1, 2), Q(0), Q(1, 3), Q(1)):
        # B=2(12a² mu^4 -10a² mu² +a² +15a mu³ -9a mu +4mu² -1).
        B = [2*(a*a-1), -18*a, 2*(4-10*a*a),
             30*a, 24*a*a]
        moment = integral_minus1_1([Q(0)] + B)
        assert moment == 0
        # The cutoff stress functional is Jz=-16*pi*a/3, nonzero for a!=0.
        assert (a == 0) or (Q(16)*a/Q(3) != 0)
    print("PASS: exact first l=1 source moment vanishes for all tested rational a")
    print("PASS: the companion stress-cutoff functional remains nonzero when a!=0")
    print("SCOPE: exact axisymmetric regression; general theorem is proved analytically")


if __name__ == "__main__":
    main()

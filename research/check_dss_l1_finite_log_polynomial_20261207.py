#!/usr/bin/env python3
"""Exact-rational polynomial regression for DSS degree-one log-tail rigidity."""
from fractions import Fraction as Q

def add(a, b):
    n = max(len(a), len(b))
    return tuple((a[i] if i < len(a) else Q(0)) +
                 (b[i] if i < len(b) else Q(0)) for i in range(n))

def deriv(a):
    return tuple(Q(i) * a[i] for i in range(1, len(a))) or (Q(0),)

def scale(a, c):
    return tuple(c * x for x in a)

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a

def main():
    samples = [
        (Q(7, 3),),
        (Q(2), Q(-5, 7)),
        (Q(1, 2), Q(3, 5), Q(-2, 9)),
        (Q(0), Q(0), Q(0), Q(11, 13)),
    ]
    for p in samples:
        p = trim(p)
        dp, ddp = deriv(p), deriv(deriv(p))
        trace = scale(add(scale(p, Q(4)), scale(dp, Q(-2))), Q(1, 3))
        assert trim(trace) != (Q(0),)
        assert len(trim(trace)) == len(p)
        assert trace[-1] == Q(4, 3) * p[-1]
        drift = add(p, scale(dp, Q(-1, 2)))
        assert trim(drift) != (Q(0),)
        assert drift[-1] == p[-1]
        visc = add(ddp, scale(dp, Q(-3)))
        assert len(trim(visc)) <= len(p)
    print("PASS: exact polynomial degree/leading-coefficient trace rigidity")

if __name__ == "__main__":
    main()

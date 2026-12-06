#!/usr/bin/env python3
"""Exact rational verification of Q5 Gaussian-periodic seed constants.

Verifies radial integrals and positivity for the paper seed and a degree-10
candidate. It does not verify the full Navier-Stokes source-current evolution.
"""
from fractions import Fraction as Q
from math import factorial, sqrt


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(*polys):
    n = max(len(p) for p in polys)
    out = [Q(0) for _ in range(n)]
    for p in polys:
        for i, c in enumerate(p):
            out[i] += c
    return trim(out)


def scale(p, c):
    return trim([Q(c) * x for x in p])


def mul(p, q):
    out = [Q(0) for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def xmul(p, power=1):
    return [Q(0)] * power + list(p)


def deriv(p):
    if len(p) <= 1:
        return [Q(0)]
    return trim([Q(i) * p[i] for i in range(1, len(p))])


def integral_exp(poly, rate):
    rate = Q(rate)
    return sum(c * Q(factorial(i), 1) / rate ** (i + 1)
               for i, c in enumerate(poly))


def constants(m, c):
    Pbase = [Q(27), Q(25), Q(4)]
    P0 = add(Pbase, scale(xmul([Q(1)], m), c))
    P1 = [Q(-26), Q(25), Q(-4)]
    w = [Q(-2), Q(1)]
    Q0 = add(P0, scale(xmul(P0), -1), xmul(deriv(P0)))
    Q1 = add(P1, scale(xmul(P1), -1), xmul(deriv(P1)))
    p0sq, p1sq = mul(P0, P0), mul(P1, P1)
    cv_poly = xmul(add(p0sq, scale(p1sq, Q(1, 2))), 2)
    CV = Q(1, 2) * integral_exp(cv_poly, 2)
    d_inner = add(
        scale(add(mul(Q0, Q0), scale(mul(Q1, Q1), Q(1, 2)),
                  scale(xmul(p1sq), Q(1, 8))), 3),
        p0sq, scale(p1sq, Q(1, 2)))
    CD = Q(1, 2) * integral_exp(xmul(d_inner), 2)
    source_poly = xmul(mul(mul(P0, P1), w), 2)
    Csigma = -Q(1, 2) * integral_exp(source_poly, 3)
    return P0, P1, CV, CD, Csigma


def nonnegative(p):
    return all(c >= 0 for c in p)


def report(label, m, c):
    P0, P1, CV, CD, Csigma = constants(m, c)
    assert nonnegative(add(P0, P1))
    assert nonnegative(add(P0, scale(P1, -1)))
    assert Csigma > 0
    print(f"[{label}] CV={CV}; CD={CD}; Csigma={Csigma}")
    print(f"CD/CV={float(CD/CV):.12g}; CD/Csigma={float(CD/Csigma):.12g}")
    return CV, CD, Csigma


def main():
    old = report("paper-seed", 9, Q(1))
    new = report("candidate-seed", 10, Q(1, 64))
    improvement = (old[1] / old[2]) / (new[1] / new[2])
    print(f"debit/source improvement={improvement} ~= {float(improvement):.12g}")
    S0, S1 = constants(10, Q(0))[4], constants(10, Q(1))[4]-constants(10, Q(0))[4]
    c_min = -S0 / S1
    D0 = constants(10, Q(0))[3]
    Dp, Dm = constants(10, Q(1))[3], constants(10, Q(-1))[3]
    D1, D2 = (Dp-Dm)/2, (Dp+Dm)/2-D0
    A = S1*D0-S0*D1
    c_opt = (-float(S0*D2)+sqrt(float((S0*D2)**2+S1*D2*A)))/float(S1*D2)
    print(f"positivity threshold c>{c_min} ~= {float(c_min):.12g}")
    print(f"exploratory c_opt ~= {c_opt:.12g}")
    print("PASS: exact rational radial constants and positivity checks")


if __name__ == "__main__":
    main()

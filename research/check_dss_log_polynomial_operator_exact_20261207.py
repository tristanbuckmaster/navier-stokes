#!/usr/bin/env python3
"""Exact-rational regression for log-polynomial DSS degree-one radial algebra."""
from fractions import Fraction as Q

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else Q(0)) +
                 (b[i] if i < len(b) else Q(0)) for i in range(n)])

def scale(a, c):
    return trim([c*x for x in a])

def deriv(a):
    return trim([Q(i)*a[i] for i in range(1, len(a))] or [Q(0)])

def op(a, c):
    return add(scale(a, c), deriv(a))

def lap_factored(delta, p):
    return op(op(p, Q(2)-delta), Q(-1)-delta)

def lap_direct(delta, p):
    first = op(p, Q(-1)-delta)
    second = op(first, Q(-2)-delta)
    return add(second, scale(first, Q(4)))

def drift_factored(delta, p):
    return scale(add(scale(p, delta), scale(deriv(p), -1)), Q(1,2))

def drift_direct(delta, p):
    return scale(add(deriv(p), scale(p, -delta)), Q(-1,2))

def inv_sigma_minus_D(sigma, q):
    assert sigma != 0
    out, d, power = [Q(0)], list(q), sigma
    for _ in range(len(q)):
        out = add(out, scale(d, Q(1)/power))
        d, power = deriv(d), power*sigma
    return trim(out)

def primitive_minus(q, constant=Q(0)):
    out = [constant]
    for i, c in enumerate(q):
        out.append(-c/Q(i+1))
    return trim(out)

def main():
    polys = [
        [Q(1)],
        [Q(2,3), Q(-5,7)],
        [Q(-1,2), Q(3,5), Q(7,11)],
        [Q(4,9), Q(-2,7), Q(5,13), Q(-3,8)],
    ]
    deltas = [Q(0), Q(1,2), Q(1), Q(2), Q(5,2), Q(3), Q(7,2)]
    for delta in deltas:
        for p in polys:
            assert lap_factored(delta, p) == lap_direct(delta, p)
            assert drift_factored(delta, p) == drift_direct(delta, p)
    for sigma in [Q(1,3), Q(1), Q(2), Q(5,2), Q(4)]:
        for q in polys:
            p = inv_sigma_minus_D(sigma, q)
            assert add(scale(p, sigma), scale(deriv(p), -1)) == trim(list(q))
    for q in polys:
        p = primitive_minus(q, Q(17,19))
        assert scale(deriv(p), -1) == trim(list(q))
        assert p[0] == Q(17,19)
    q = [Q(1), Q(2), Q(3)]
    p = primitive_minus(q)
    assert len(p)-1 == len(q)
    assert scale(deriv(p), -1) == q
    print("PASS: exact rational radial Laplacian, drift, recurrence inverse and zero-mode primitive")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational regression for the uniform enstrophy barrier constants."""
from fractions import Fraction as F

def add(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}

def mul(p, q):
    out = {}
    for (i, j), x in p.items():
        for (k, ell), y in q.items():
            key = (i + k, j + ell)
            out[key] = out.get(key, F(0)) + x * y
    return {k: v for k, v in out.items() if v}

def scale(p, c):
    return {k: c*v for k, v in p.items() if c*v}

def power(p, n):
    out = {(0, 0): F(1)}
    for _ in range(n):
        out = mul(out, p)
    return out

x = {(1, 0): F(1)}
y = {(0, 1): F(1)}
one = {(0, 0): F(1)}
four_a_plus_one = {(1, 0): F(4), (0, 0): F(1)}
lhs = add(scale(power(four_a_plus_one, 4), F(27)), {(3, 0): F(-16384)})
rhs = mul(power({(1, 0): F(4), (0, 0): F(-3)}, 2),
          {(2, 0): F(432), (1, 0): F(56), (0, 0): F(3)})
assert lhs == rhs

# For eigenvalues x,y,-x-y: q^3 - 6p^2 factors as
# 2(x-y)^2(x+2y)^2(2x+y)^2.
p = add(add(power(x, 3), power(y, 3)), scale(power(add(x, y), 3), F(-1)))
q = add(add(power(x, 2), power(y, 2)), power(add(x, y), 2))
trace_gap = add(power(q, 3), scale(power(p, 2), F(-6)))
factor = mul(mul(power(add(x, scale(y, F(-1))), 2),
                 power(add(x, scale(y, F(2))), 2)),
             scale(power(add(scale(x, F(2)), y), 2), F(2)))
assert trace_gap == factor, (trace_gap, factor)

# Equality cases: x=y, x=-2y, or y=-2x.
for xv, yv in [(F(1), F(1)), (F(2), F(-1)), (F(-1), F(2))]:
    gap = (xv*xv + yv*yv + (xv+yv)**2)**3 - 6*(xv**3 + yv**3 - (xv+yv)**3)**2
    assert gap == 0

assert 3**3 * 2 == 54
print("PASS: exact scalar minimizer, trace-free cubic sharpness, and threshold")

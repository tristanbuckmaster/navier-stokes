#!/usr/bin/env python3
"""Independent exact-rational D19 Neumann Rayleigh certificate.

Builds the divergence-free invariant polynomial fields F_0,...,F_4
from their definitions, integrates their Gram matrices over the unit
ball by exact monomial moments, and verifies the published trial quotient.
Only Python's standard library is required.
"""
from fractions import Fraction as Q
from math import factorial

ZERO = Q(0)
ONE = Q(1)

def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, ZERO) + v
        if not out[k]:
            del out[k]
    return out

def scale(a, c):
    c = Q(c)
    return {k: v*c for k, v in a.items() if v*c}

def mul(a, b):
    out = {}
    for (i,j,k), x in a.items():
        for (r,s,t), y in b.items():
            key = (i+r,j+s,k+t)
            out[key] = out.get(key, ZERO) + x*y
    return {k:v for k,v in out.items() if v}

def deriv(a, axis):
    out = {}
    for e, c in a.items():
        if e[axis]:
            ee = list(e)
            m = ee[axis]
            ee[axis] -= 1
            out[tuple(ee)] = c*m
    return out

def dot(a, b):
    out = {}
    for x,y in zip(a,b):
        out = add(out, mul(x,y))
    return out

def divergence(v):
    return add(add(deriv(v[0],0), deriv(v[1],1)), deriv(v[2],2))

def moment(exponent):
    if any(n % 2 for n in exponent):
        return ZERO
    a,b,c = (n//2 for n in exponent)
    N = a+b+c
    # Integral over B_1 in R^3 equals pi times this rational.
    numerator = factorial(2*a)*factorial(2*b)*factorial(2*c)
    denominator = (4**N)*factorial(a)*factorial(b)*factorial(c)
    return Q(numerator, denominator) * Q(4**(N+2)*factorial(N+2), factorial(2*N+4))

def integrate(poly):
    return sum((coef*moment(exp) for exp,coef in poly.items()), ZERO)

x = {(1,0,0): ONE}
y = {(0,1,0): ONE}
z = {(0,0,1): ONE}
zero = {}
Qx = (x, y, scale(z,-2))
s = add(add(mul(x,x),mul(y,y)),mul(z,z))
q = add(add(mul(x,x),mul(y,y)),scale(mul(z,z),-2))

def power(p, n):
    out = {(0,0,0): ONE}
    for _ in range(n):
        out = mul(out,p)
    return out

def field(n):
    first = tuple(mul(power(s,n), c) for c in Qx)
    if n == 0:
        return first
    coeff = Q(2*n, 2*n+3)
    second = tuple(scale(mul(mul(power(s,n-1),q), c), coeff)
                   for c in (x,y,z))
    return tuple(add(first[i], scale(second[i],-1)) for i in range(3))

F = [field(n) for n in range(5)]
for n,v in enumerate(F):
    assert not divergence(v), f"F_{n} is not divergence-free"

def grad(v):
    return tuple(tuple(deriv(component,axis) for axis in range(3))
                 for component in v)

def inner_velocity(a,b):
    return integrate(dot(a,b))

def inner_gradient(a,b):
    ga,gb = grad(a),grad(b)
    total = ZERO
    for i in range(3):
        for j in range(3):
            total += integrate(mul(ga[i][j],gb[i][j]))
    return total

G = [[inner_velocity(F[i],F[j]) for j in range(5)] for i in range(5)]
H = [[inner_gradient(F[i],F[j]) for j in range(5)] for i in range(5)]
# Each ball integral is pi times the displayed rational moment.
# The common pi factor cancels in the Rayleigh quotient.
a = [ONE, Q(-44791159,10**8), Q(7754119,10**8),
     Q(-668839,10**8), Q(31644,10**8)]

def quadratic(M):
    return sum((a[i]*M[i][j]*a[j] for i in range(5) for j in range(5)), ZERO)

num, den = quadratic(H), quadratic(G)
assert den > 0
rayleigh = num/den
expected = Q(146725476875285951048769827,32952245428124329089725135)
threshold = Q(4452670068,10**9)
assert rayleigh == expected, (rayleigh, expected)
assert rayleigh < threshold
print("PASS: F_0,...,F_4 are exactly divergence-free")
print("PASS: exact monomial moments reproduce the rational Gram quotient")
print(f"Rayleigh = {rayleigh.numerator}/{rayleigh.denominator}")
print(f"Rayleigh < {threshold.numerator}/{threshold.denominator}")
print("Scope: variational upper bound only; no DSS profile or blow-up proof.")

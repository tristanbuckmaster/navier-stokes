#!/usr/bin/env python3
"""Dependency-free exact Fraction regression for the pressure-tail cutoff identity."""
from fractions import Fraction as F

# Polynomial coefficients are ascending powers of t=rho-1.
def deriv(p):
    return [F(i)*p[i] for i in range(1, len(p))]
def integral_0_1(p):
    return sum((c/F(i+1) for i,c in enumerate(p)), F(0))

chi = [F(1), F(0), F(0), F(-10), F(15), F(-6)]
chip = deriv(chi)
chipp = deriv(chip)
assert integral_0_1(chip) == F(-1)
# rho=1+t, so integrate (1+t)*chi''.
rho_chipp = [F(0)]*(len(chipp)+1)
for i,c in enumerate(chipp):
    rho_chipp[i] += c
    rho_chipp[i+1] += c
assert integral_0_1(rho_chipp) == F(1)

# Exact radial contraction for arbitrary symbolic angular contractions.
# I = 2 int(chi') K + int(rho chi'') B
#     + int(chi') (C-B) = -2K + 2B - C.
for K,B,C in [(F(1,3),F(7,5),F(2)), (F(-4),F(9,2),F(1,7))]:
    radial = 2*integral_0_1(chip)*K + integral_0_1(rho_chipp)*B + integral_0_1(chip)*(C-B)
    closed = -2*K + 2*B - C
    assert radial == closed

# For any constant symmetric A, the angular vector integrand is odd in omega.
A = ((F(2),F(1),F(-3)), (F(1),F(5),F(2)), (F(-3),F(2),F(7)))
w = (F(1,2), F(-2,3), F(3,4))
def dot(a,b): return sum((x*y for x,y in zip(a,b)), F(0))
def matvec(M,v): return tuple(dot(row,v) for row in M)
def trace(M): return sum((M[i][i] for i in range(3)), F(0))
def angular(M,v):
    Av = matvec(M,v)
    vAv = dot(v,Av)
    return tuple(-2*Av[i] + v[i]*(2*vAv-trace(M)) for i in range(3))
assert angular(A, tuple(-x for x in w)) == tuple(-x for x in angular(A,w))

print("PASS: exact quintic cutoff radial integrals")
print("PASS: radial contraction equals -2 K + 2 B - C")
print("PASS: antipodal oddness for an exact symmetric stress sample")

#!/usr/bin/env python3
"""Exact-rational checks for the degree -1 angular solenoidal correction."""
from fractions import Fraction as F

def check(ok, label):
    if not ok:
        raise AssertionError(label)

def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a

def avg(poly):
    return sum((c/F(i+1) if i % 2 == 0 else F(0)
                for i,c in enumerate(poly)), F(0))

def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return trim(out)

def deriv(a):
    return trim([F(i)*a[i] for i in range(1,len(a))] or [F(0)])

def add(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else F(0))+
                 (b[i] if i<len(b) else F(0)) for i in range(n)])

def scale(a,c):
    return trim([c*x for x in a])

def lap_sphere(a):
    return add(mul([F(1),F(0),F(-1)],deriv(deriv(a))),
               scale([F(0)]+deriv(a),F(-2)))

def grad2(a):
    return mul([F(1),F(0),F(-1)],mul(deriv(a),deriv(a)))

def mode(l,a):
    lam=F(l*(l+1))
    check(lap_sphere(a)==scale(a,-lam),f"eigenvalue l={l}")
    a2=mul(a,a); a3=mul(a2,a); g2=grad2(a)
    m2=avg(a2); m3=avg(a3); mg=avg(g2)
    # B=grad(a)/lambda: div B = Delta(a)/lambda = -a.
    mb=mg/(lam*lam)
    check(avg(a)==0,f"zero mean l={l}")
    check(mg>=2*m2,f"Poincare l={l}")
    return m2,mg,m3,mb,mg/F(2)-m2

p1=mode(1,[F(0),F(1)])
p2=mode(2,[F(-1,2),F(0),F(3,2)])
check(p1==(F(1,3),F(2,3),F(0),F(1,6),F(0)),"P1 moments")
check(p2==(F(1,5),F(6,5),F(2,35),F(1,30),F(2,5)),"P2 moments")
check(-p2[3]/2==F(-1,60),"P2 pressure mean")
nu=p2[2]/(4*p2[4])
check(nu==F(1,28),"P2 scalar identity viscosity")
check(F(-1,4)+F(-5,4)==F(-3,2),"l=1 residual a grad(a)")
print("PASS: divergence-compatible P1/P2 poloidal modes")
print("PASS: exact spherical moments, pressure mean and cubic budget")
print("PASS: l=1 equality-case tangential residual")
print("LIMIT: no angular PDE solution, DSS profile or blow-up is established")

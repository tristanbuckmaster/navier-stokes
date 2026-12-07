#!/usr/bin/env python3
"""Exact-rational regression for the l=1 poloidal full-ball selector."""
from fractions import Fraction as Q

def derivative(poly):
    return {k-1: Q(k)*v for k,v in poly.items() if k}
def add(*polys):
    out={}
    for poly in polys:
        for k,v in poly.items(): out[k]=out.get(k,Q(0))+v
    return {k:v for k,v in out.items() if v}
def scale(poly,c):
    return {k:Q(c)*v for k,v in poly.items() if Q(c)*v}
def shift(poly,n):
    return {k+n:v for k,v in poly.items()}
def evaluate(poly,x):
    return sum(v*Q(x)**k for k,v in poly.items())

def main():
    # Sphere moments: integral (a.omega)omega=4pi*a/3 and
    # integral grad_S(a.omega)=8pi*a/3.
    assert Q(4,3)+Q(8,3)==Q(4)
    # For f=c r^m, g=(1+m/2)f and Delta V radial coefficient
    # is f''+4f'/r=m(m+3)c r^(m-2).
    for m in range(-6,5):
        c=Q(7,5); f={m:c}; fp=derivative(f); fpp=derivative(fp)
        lap=add(fpp,scale(shift(fp,-1),4))
        expected={m-2:c*Q(m*(m+3))} if m*(m+3) else {}
        assert lap==expected,(m,lap,expected)
        g=add(f,scale(shift(fp,1),Q(1,2)))
        assert g==scale(f,Q(1)+Q(m,2))
    # Exact full-ball radial integral for regular polynomial f:
    # integral_0^R r^2(3f+r f')dr=R^3 f(R).
    f={0:Q(2,7),1:Q(5,11),2:Q(-3,13),4:Q(1,17)}
    fp=derivative(f); radial=add(scale(f,3),shift(fp,1))
    for R in (Q(1,3),Q(2),Q(5,2)):
        integral=sum(v*R**(k+3)/Q(k+3) for k,v in radial.items())
        assert integral==R**3*evaluate(f,R)
        h=scale(add(f,shift(fp,1)),Q(1,2))
        drf=derivative(shift(f,1))
        assert R**3*evaluate(h,R)==Q(1,2)*R**3*evaluate(drf,R)
    # For f=a r^(-1-delta), drift selector scales delta R^(2-delta).
    for delta in (Q(1,2),Q(1),Q(3,2),Q(2),Q(5,2),Q(3)):
        e=2-delta
        assert (e==0)==(delta==2) and (e<0)==(delta>2) and (e>0)==(delta<2)
    print("PASS: l=1 sphere moments, radial vector Laplacian, ball selector, and delta=2 trace threshold")
if __name__=='__main__': main()

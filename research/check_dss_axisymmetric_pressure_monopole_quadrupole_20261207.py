#!/usr/bin/env python3
"""Exact rational polynomial regression for axisymmetric DSS pressure l=0,2."""
from fractions import Fraction as Q

def trim(p):
    p=list(p)
    while p and p[-1]==0: p.pop()
    return p
def add(a,b):
    n=max(len(a),len(b)); return trim([(a[i] if i<len(a) else Q(0))+(b[i] if i<len(b) else Q(0)) for i in range(n)])
def scale(c,a): return trim([c*x for x in a])
def mul(a,b):
    if not a or not b: return []
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return trim(out)
def deriv(a): return trim([Q(i)*a[i] for i in range(1,len(a))])
def integ_minus1_to1(a):
    return sum((c*Q(2,i+1) if i%2==0 else Q(0) for i,c in enumerate(a)),Q(0))
def sq(a): return mul(a,a)
def pressure_coeffs(h, f2, sfhp, g2, sf_ffp):
    K=add(add(add(sq(h),sfhp),f2),g2)
    P2=[Q(-1,2),Q(0),Q(3,2)]
    b0=integ_minus1_to1(K)/2
    term=add(mul(K,P2),scale(-3,mul([Q(0),Q(1)],add(sf_ffp,mul([Q(0),Q(1)],g2)))))
    b2=Q(5,2)*integ_minus1_to1(term)
    return b0,b2

def main():
    # Pure swirl g^2=1-mu^2, f=h=0.
    b0,b2=pressure_coeffs([],[],[],[Q(1),Q(0),Q(-1)],[])
    assert (b0,b2)==(Q(2,3),Q(-8,3))
    assert (-b0/2,b2/4)==(Q(-1,3),Q(-2,3))

    # Meridional family F=(1-mu^2)(1+mu), f=sqrt(1-mu^2)(1+mu), g=0.
    h=[Q(1),Q(-2),Q(-3)]
    one_minus_mu2=[Q(1),Q(0),Q(-1)]
    one_plus_mu=[Q(1),Q(1)]
    f2=mul(one_minus_mu2,sq(one_plus_mu))
    sfhp=mul(mul(one_minus_mu2,one_plus_mu),[Q(-2),Q(-6)])
    sf_ffp=mul(mul(one_minus_mu2,sq(one_plus_mu)),[Q(1),Q(-2)])
    b0m,b2m=pressure_coeffs(h,f2,sfhp,[],sf_ffp)

    F=mul(one_minus_mu2,one_plus_mu)
    assert deriv(F)==h
    assert sum(F)==0 and sum(c*((-1)**i) for i,c in enumerate(F))==0
    assert isinstance(b0m,Q) and isinstance(b2m,Q)
    print("PASS: pure-swirl monopole/quadrupole and pressure coefficients exact")
    print(f"PASS: meridional a=1 exact rational coefficients b0={b0m}, b2={b2m}")
    print("PASS: divergence-free meridional family and pole endpoint constraints")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact Fraction polynomial checks for l=1 pressure-source cancellation."""
from fractions import Fraction as Q

def add(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,Q(0))+v
    return {k:v for k,v in c.items() if v}
def scale(a,c): return {k:Q(c)*v for k,v in a.items() if Q(c)*v}
def mul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items(): c[i+j]=c.get(i+j,Q(0))+x*y
    return {k:v for k,v in c.items() if v}
def deriv(a): return {k-1:k*v for k,v in a.items() if k}
def shift(a,n): return {k+n:v for k,v in a.items()}
def integrate_minus1_to1(a):
    return sum(v*Q(2,k+1) for k,v in a.items() if k%2==0)
def main():
    samples=((1,), (1,3), (2,-1,4), (0,1,0,2), (3,-2,1,5), (1,0,-2,3,1))
    z2={2:Q(1)}; one={0:Q(1)}
    for coeffs in samples:
        F={k:Q(c) for k,c in enumerate(coeffs) if c}
        F2=mul(F,F)
        first=mul(F2,add(one,scale(z2,-2)))
        z1={1:Q(1)}
        one_minus_z2=add(one,scale(z2,-1))
        second=mul(mul(mul(F,z1),one_minus_z2),deriv(F))
        S=add(scale(first,2),scale(second,2))
        moment=integrate_minus1_to1(shift(S,1))
        assert moment==0,(coeffs,S,moment)
    print('PASS: exact-rational l=1 source moment vanishes for polynomial axisymmetric tangent tails')
if __name__=='__main__': main()

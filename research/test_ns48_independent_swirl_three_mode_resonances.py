#!/usr/bin/env python3
"""Exact-rational Legendre projection for all higher solenoidal swirl resonances."""
from fractions import Fraction as F


def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p


def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return trim(out)


def scale(a,c): return trim([F(c)*x for x in a])


def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return trim(out)


def derivative(a): return trim([F(i)*a[i] for i in range(1,len(a))] or [F(0)])


def legendre(n):
    if n==0: return [F(1)]
    if n==1: return [F(0),F(1)]
    p0,p1=[F(1)],[F(0),F(1)]
    for k in range(1,n):
        xpk=[F(0)]+p1
        p2=scale(add(scale(xpk,2*k+1),scale(p0,-k)),F(1,k+1))
        p0,p1=p1,p2
    return p1


def integrate_minus1_1(poly):
    total=F(0)
    for power,coef in enumerate(poly):
        if power%2==0: total += coef*F(2,power+1)
    return total


def source_angular(n):
    """F_n(c) where S_n=r^(-n-3) F_n(c)."""
    P=legendre(n); Pp=derivative(P)
    one_minus_c2=[F(1),F(0),F(-1)]
    term1=scale(P,-2)
    term2=mul(mul([F(0),F(1)],one_minus_c2),Pp)
    term3=scale(mul(one_minus_c2,P),n+3)
    return scale(add(add(term1,term2),term3),2)


def projected_coefficient(n):
    P=legendre(n)
    return F(2*n+1,2)*integrate_minus1_1(mul(source_angular(n),P))


def closed_coefficient(n):
    return F(2*n*(n-1),2*n-1)


def test_all_resonances():
    for n in range(1,17):
        observed=projected_coefficient(n)
        expected=closed_coefficient(n)
        assert observed==expected, (n,observed,expected)
        # Verify all three coupled angular modes, not just the resonant one.
        p_nm2, p_n, p_np2 = legendre(n-2), legendre(n), legendre(n+2)
        full = add(add(scale(p_np2, F(-2*(n+1)*(n+2), 2*n+1)),
                       scale(p_n, F(2*n*(n-1), 2*n-1))),
                   scale(p_nm2, F(-4*n*(n-1), (2*n-1)*(2*n+1))))
        assert source_angular(n)==full, (n,source_angular(n),full)
        if n==1: assert observed==0
        else: assert observed>0
        qlog=observed/F(2*n+1)
        assert qlog==F(2*n*(n-1),(2*n-1)*(2*n+1))
    assert projected_coefficient(2)==F(4,3)
    assert projected_coefficient(3)==F(12,5)
    assert projected_coefficient(4)==F(24,7)


if __name__=="__main__":
    test_all_resonances()
    print("PASS: exact Legendre projection excites every resonance ell=2..16; ell=1 cancels")

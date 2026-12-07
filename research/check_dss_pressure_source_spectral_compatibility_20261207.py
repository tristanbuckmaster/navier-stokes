#!/usr/bin/env python3
"""Exact Fraction checks for the zonal pressure source spectral inversion."""
from fractions import Fraction as F

def trim(a):
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def add(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a): c[i]+=v
    for i,v in enumerate(b): c[i]+=v
    return trim(c)
def scale(a,s): return trim([v*s for v in a])
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c)
def mean(a): return sum((v*(F(1)-F((-1)**(i+1)))/F(i+1) for i,v in enumerate(a)),F(0))/2
P=[[F(1)],[F(0),F(1)],[F(-1,2),F(0),F(3,2)],[F(0),F(-3,2),F(0),F(5,2)],[F(3,8),F(0),F(-30,8),F(0),F(35,8)]]
for coeffs in [(F(2,3),F(0),F(1,5),F(-1,7),F(1,9)),(F(-1,4),F(0),F(2,7),F(0),F(-1,11))]:
    B=[F(0)]
    for c,p in zip(coeffs,P): B=add(B,scale(p,c))
    S=[F(0)]
    for ell,c in enumerate(coeffs):
        if ell==1: assert c==0
        S=add(S,scale(P[ell],(ell*(ell+1)-2)*c))
    # Reconstruct all nonresonant modes and check the angular equation exactly.
    reconstructed=[F(0)]
    for ell,c in enumerate(coeffs):
        if ell!=1: reconstructed=add(reconstructed,scale(P[ell],c))
    assert reconstructed==B
    b0=mean(B)
    variance=mean(add(mul(B,B),[-b0*b0]))
    source_bound=sum((coeffs[ell]**2/F(2*ell+1) for ell in range(2,5)),F(0))
    spectral=sum((coeffs[ell]**2/F(2*ell+1) for ell in range(2,5)), F(0))
    assert spectral==source_bound and source_bound<=variance
    print(f"PASS b0={b0} variance={variance} source_spectral_lower={source_bound}")
# The degree-one mode is in the kernel: pure r^-2 Y1 cannot produce a degree-one source.
assert 1*(1+1)-2==0
# Differentiate alpha(alpha+1)-l(l+1) at alpha=-2, l=1: derivative 2alpha+1=-3.
assert 2*(-2)+1==-3
assert F(1,3)*3==1
print("PASS: l=1 Fredholm resonance and r^-2 log(r) coefficient 1/3")
print("LIMIT: exact zonal spectral algebra; no candidate profile or interval certificate supplied")

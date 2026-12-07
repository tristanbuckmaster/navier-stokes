#!/usr/bin/env python3
"""Dependency-free exact Fraction regression for zonal Legendre pressure tails."""
from fractions import Fraction as F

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
def trim(a):
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def deriv(a): return [F(i)*a[i] for i in range(1,len(a))] or [F(0)]
def integral_mean(a):
    # normalized sphere average of a(cos(theta)) is 1/2 integral_-1^1 a(x) dx
    return sum((v* (F(1)-F((-1)**(i+1)))/F(i+1) for i,v in enumerate(a)),F(0))/2
P=[[F(1)],[F(0),F(1)],[F(-1,2),F(0),F(3,2)],[F(0),F(-3,2),F(0),F(5,2)]]
for cs in [(F(2,3),F(1,5),F(0),F(0)),(F(-1,4),F(0),F(2,7),F(0)),(F(3,5),F(1,6),F(-2,9),F(1,11))]:
    B=[F(0)]
    for c,p in zip(cs,P): B=add(B,scale(p,c))
    b0=integral_mean(B)
    var=integral_mean(add(mul(B,B),[-b0*b0]))
    d=deriv(B)
    grad=integral_mean(add(mul(d,d),mul([F(0),F(0),F(-1)],mul(d,d))))
    energy=4*integral_mean(mul(B,B))+grad
    lower=4*b0*b0+6*var
    assert energy>=lower and grad>=2*var and lower>=4*b0*b0
    print(f"PASS mean={b0} variance={var} grad={grad} H1sq={energy} lower_sq={lower}")
# Sharp Poincare equality for B=b0+c*x (degree one).
B=add([F(2,5)],scale(P[1],F(3,7)))
d=deriv(B); grad=integral_mean(add(mul(d,d),mul([F(0),F(0),F(-1)],mul(d,d))))
b0=integral_mean(B); var=integral_mean(add(mul(B,B),[-b0*b0]))
assert grad==2*var
print("PASS: sharp Poincare equality for degree-one angular pressure mode")
print("LIMIT: exact zonal polynomial regression; analytic theorem uses full S2 spectral gap")

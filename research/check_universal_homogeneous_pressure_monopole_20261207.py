#!/usr/bin/env python3
"""Exact polynomial regression for the universal homogeneous pressure monopole."""
from fractions import Fraction as F
from math import prod

# Polynomial in x,y,z: {(i,j,k): Fraction}.
def clean(p): return {m:F(c) for m,c in p.items() if c}
def add(a,b):
    o=dict(a)
    for m,c in b.items(): o[m]=o.get(m,F(0))+c
    return clean(o)
def neg(a): return {m:-c for m,c in a.items()}
def sub(a,b): return add(a,neg(b))
def scale(a,c): return clean({m:F(c)*v for m,v in a.items()})
def mul(a,b):
    o={}
    for (i,j,k),u in a.items():
        for (p,q,r),v in b.items():
            m=(i+p,j+q,k+r); o[m]=o.get(m,F(0))+u*v
    return clean(o)
def deriv(a,n):
    out={}
    for m,c in a.items():
        if m[n]:
            mm=list(m); factor=mm[n]; mm[n]-=1
            key=tuple(mm); out[key]=out.get(key,F(0))+c*factor
    return clean(out)
def grad(a): return [deriv(a,n) for n in range(3)]
def dot(a,b):
    return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
def cross(a,b):
    return [sub(mul(a[1],b[2]),mul(a[2],b[1])),
            sub(mul(a[2],b[0]),mul(a[0],b[2])),
            sub(mul(a[0],b[1]),mul(a[1],b[0]))]
def vec_add(a,b): return [add(x,y) for x,y in zip(a,b)]
def vec_scale(a,c): return [scale(x,c) for x in a]
def vec_mul(a,p): return [mul(x,p) for x in a]
def euler(a):
    x,y,z=grad(a)
    return add(add(mul({(1,0,0):F(1)},x),
                   mul({(0,1,0):F(1)},y)),
               mul({(0,0,1):F(1)},z))
def lap(a): return add(add(deriv(deriv(a,0),0),
                           deriv(deriv(a,1),1)),
                       deriv(deriv(a,2),2))
def sphere_grad(a):
    w=[{(1,0,0):F(1)},{(0,1,0):F(1)},{(0,0,1):F(1)}]
    return vec_add(grad(a),vec_mul(w,neg(dot(w,grad(a)))))
def sphere_lap(a):
    # Delta_S = Delta - D^2 - D, with D=x.grad.
    D=euler(a)
    return sub(sub(lap(a),euler(D)),D)
def sphere_mean(p):
    total=F(0)
    for (i,j,k),c in p.items():
        if i%2 or j%2 or k%2: continue
        a,b,d=i//2,j//2,k//2
        odd=lambda n: prod(range(1,n+1,2)) if n>0 else 1
        numerator=odd(2*a-1)*odd(2*b-1)*odd(2*d-1)
        denominator=odd(2*(a+b+d)+1)
        total += c*F(numerator,denominator)
    return total

X={(1,0,0):F(1)}; Y={(0,1,0):F(1)}; Z={(0,0,1):F(1)}
XY=mul(X,Y); X2mY2=sub(mul(X,X),mul(Y,Y))
XZ=mul(X,Z); YZ=mul(Y,Z)
cases=[
    (X, {}, "degree-one poloidal"),
    ({}, Y, "degree-one toroidal"),
    (XY, X2mY2, "mixed degree-two"),
    (add(X2mY2,XZ), add(YZ,XY), "mixed degree-two combinations"),
    (mul(X,YZ), mul(Y,XZ), "degree-three combinations"),
]
for f,g,label in cases:
    # a_r=-Delta_S f, a_T=grad_S f + omega cross grad_S g.
    ar=neg(sphere_lap(f))
    w=[X,Y,Z]
    at=vec_add(sphere_grad(f),cross(w,grad(g)))
    # C_r=-a_r^2+a_T.grad_S(a_r)-|a_T|^2.
    grad_ar=sphere_grad(ar)
    cr=add(add(neg(mul(ar,ar)),dot(at,grad_ar)),neg(dot(at,at)))
    lhs=sphere_mean(cr)
    rhs=-sphere_mean(dot(at,at))
    assert lhs==rhs,(label,lhs,rhs)
    # If the field is nonzero, a_T energy is nonnegative; examples here are nonzero.
    assert sphere_mean(dot(at,at))>0,(label,at)
    b0=-F(1,2)*sphere_mean(dot(at,at))
    assert b0<0
print("PASS: exact sphere integration by parts for non-axisymmetric Hodge-polynomial fields")
print("PASS: integrated radial convective acceleration equals minus tangential angular energy")
print("PASS: homogeneous pressure monopole is strictly negative in every nonzero tested field")
print("PASS: formula uses no axisymmetry or D19 harmonic truncation")
print("LIMIT: polynomial regression of the homogeneous identity; no profile existence or canonical Riesz matching")

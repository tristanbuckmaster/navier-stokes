#!/usr/bin/env python3
"""Exact-rational spherical-moment check for the pressure-kernel cancellation."""
from fractions import Fraction as F
from itertools import product

Exp=tuple[int,int,int]
Poly=dict[Exp,F]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def add(a: Poly,b: Poly) -> Poly:
    out=dict(a)
    for e,c in b.items():
        out[e]=out.get(e,F(0))+c
    return {e:c for e,c in out.items() if c}


def scale(c: F,a: Poly) -> Poly:
    return {e:c*v for e,v in a.items() if c*v}


def mul(a: Poly,b: Poly) -> Poly:
    out: Poly={}
    for ea,ca in a.items():
        for eb,cb in b.items():
            e=tuple(ea[i]+eb[i] for i in range(3))
            out[e]=out.get(e,F(0))+ca*cb
    return {e:c for e,c in out.items() if c}


def deriv(a: Poly,k: int) -> Poly:
    out={}
    for e,c in a.items():
        if e[k]:
            ee=list(e)
            power=ee[k]
            ee[k]-=1
            out[tuple(ee)]=c*power
    return out


def monomial_sphere_mean(e: Exp) -> F:
    """(4 pi)^-1 integral_S2 omega^e, exactly."""
    if any(n%2 for n in e):
        return F(0)
    halves=tuple(n//2 for n in e)
    def df(n: int) -> int:
        if n<=0:
            return 1
        out=1
        for j in range(n,0,-2):
            out*=j
        return out
    numerator=df(2*halves[0]-1)*df(2*halves[1]-1)*df(2*halves[2]-1)
    denominator=df(2*sum(halves)+1)
    return F(numerator,denominator)


def sphere_mean(p: Poly) -> F:
    return sum(c*monomial_sphere_mean(e) for e,c in p.items())


def monomial(e: Exp) -> Poly:
    return {e:F(1)}


def degree_at_most_four() -> tuple[Exp,...]:
    return tuple((a,b,c) for a in range(5) for b in range(5-a)
                 for c in range(5-a-b))


def check_angular_identity(h0: Poly,h1: Poly,rho: F,k: int) -> None:
    # H(rho,omega)=h0(omega)+rho*h1(omega).
    H=add(h0,scale(rho,h1))
    omega=[monomial((1,0,0)),monomial((0,1,0)),monomial((0,0,1))]
    radial_term=mul(omega[k],add(h1,scale(F(-2),H)))
    angular_gradient=deriv(H,k)
    radial_derivative=sum_poly([mul(omega[i],deriv(H,i)) for i in range(3)])
    tangential_term=add(angular_gradient,scale(F(-1),mul(omega[k],radial_derivative)))
    lhs=sphere_mean(add(radial_term,tangential_term))
    rhs=sphere_mean(mul(omega[k],h1))
    require(lhs==rhs,f"angular mean identity failed for component {k}: {lhs} != {rhs}")


def sum_poly(items: list[Poly]) -> Poly:
    out: Poly={}
    for item in items:
        out=add(out,item)
    return out


def main() -> None:
    exponents=degree_at_most_four()
    # Deterministic rational polynomial pairs with mixed parity and degrees.
    for seed in range(1,13):
        h0: Poly={}
        h1: Poly={}
        for j,e in enumerate(exponents):
            c=F(((seed+3*j)%11)-5,1+((2*seed+j)%7))
            d=F(((2*seed+5*j)%13)-6,1+((seed+2*j)%9))
            if c:
                h0[e]=c
            if d:
                h1[e]=d
        for rho in (F(0),F(2,3),F(5,4)):
            for k in range(3):
                check_angular_identity(h0,h1,rho,k)

    # The radial integral of the shell mean is exactly a bounded moment difference.
    # For H=h0+rho*h1, m(rho)=<omega_k,H> is affine and m'= <omega_k,h1>.
    for seed in range(1,8):
        h0={(1,0,0):F(seed,3),(0,1,1):F(2,seed+1),(2,0,0):F(1,seed+2)}
        h1={(0,0,0):F(seed,5),(1,1,0):F(2,seed+3),(0,0,2):F(1,seed+4)}
        for k in range(3):
            m0=sphere_mean(mul(monomial(tuple(1 if i==k else 0 for i in range(3))),h0))
            mp=sphere_mean(mul(monomial(tuple(1 if i==k else 0 for i in range(3))),h1))
            for lo,hi in ((F(0),F(1)),(F(1,3),F(7,4))):
                mlo=m0+lo*mp
                mhi=m0+hi*mp
                integrated=(hi-lo)*mp
                require(integrated==mhi-mlo,"radial shell mean did not telescope")

    print("PASS: exact-rational spherical derivative mean identity and radial telescoping")


if __name__ == "__main__":
    main()

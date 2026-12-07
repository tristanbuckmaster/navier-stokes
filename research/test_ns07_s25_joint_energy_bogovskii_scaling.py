#!/usr/bin/env python3
"""Exact-rational scaling checks for the joint DSS energy/Bogovskii window."""
from fractions import Fraction as F


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def log_bounds(y: F, terms: int = 24) -> tuple[F, F]:
    """Atanh-series enclosure for log(y), y >= 1."""
    require(y >= 1 and terms >= 1, "log bounds require y>=1 and terms>=1")
    if y == 1:
        return F(0), F(0)
    z=(y-1)/(y+1)
    lo=2*sum((z**(2*j+1))/F(2*j+1) for j in range(terms))
    rem=2*z**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return lo,lo+rem


def energy_ratio_bounds(delta: F, k: int) -> tuple[F,F]:
    """Enclose sqrt(tau)*I_delta(L), with tau=L^-2 and L=k^2."""
    require(delta in (F(1,2),F(1),F(2)) and k>=2, "unsupported test parameters")
    L=F(k*k)
    if delta==1:
        log_lo,log_hi=log_bounds(L)
        # I_1(L;1,1)=L-L^-1-2 log L.
        return (L-1/L-2*log_hi)/L,(L-1/L-2*log_lo)/L
    if delta==F(1,2):
        log_lo,log_hi=log_bounds(L)
        # I_(1/2)(L;1,1)=L-4(sqrt(L)-1)+log L.
        return (L-4*k+4+log_lo)/L,(L-4*k+4+log_hi)/L
    # I_2(L;1,1)=L-8/3+2/L-1/(3L^3).
    value=(L-F(8,3)+2/L-F(1,3)/L**3)/L
    return value,value


def similarity_residual_upper(k: int, coefficient: F=F(1)) -> F:
    """For L=k^2, use log L <= L-1 to bound C L^-3/2(1+log L)."""
    require(k>=2 and coefficient>=0, "invalid residual parameters")
    L=F(k*k)
    return coefficient*(1+L-1)/(F(k**3))


def physical_l2_residual_envelope(k: int, coefficient: F=F(1)) -> tuple[F,F]:
    """The S4 bound scales to C(1+log L), not to a vanishing L2 bound."""
    L=F(k*k)
    lo,hi=log_bounds(L)
    return coefficient*(1+lo),coefficient*(1+hi)


def main() -> None:
    # The parabolic energy identity gives K_u = sqrt(tau) K_W.
    # Set ell=1, tau=L^-2, L=k^2, b=rc=1, a^2=1, E0=1.
    for delta in (F(1,2),F(1),F(2)):
        previous=F(0)
        for k in (2,4,8,16,32,64):
            lo,hi=energy_ratio_bounds(delta,k)
            require(lo<=hi, "invalid energy enclosure")
            require(lo>0 and hi<2, "fixed physical radius exceeds the sample energy budget")
            require(lo>previous, "scaled energy ratio failed monotonic sample check")
            previous=lo
        require(abs(1-previous)<F(1,8), "energy ratio did not approach the physical radius")

    # Nonempty physical annulus: sqrt(tau)*b = 1/L < ell=1.
    for k in (2,4,8,16,32,64):
        L=F(k*k)
        require(1/L < 1, "matching annulus is empty")
        sim=similarity_residual_upper(k)
        require(sim <= F(1, k), "similarity residual envelope does not decay")
        phys_lo,phys_hi=physical_l2_residual_envelope(k)
        require(phys_hi>=1, "unexpectedly claimed a vanishing physical L2 envelope")
        require(phys_hi>phys_lo, "logarithmic physical envelope enclosure collapsed")

    print("PASS: exact-rational joint energy/residual scaling; physical L2 closure remains open")


if __name__ == "__main__":
    main()

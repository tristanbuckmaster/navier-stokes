#!/usr/bin/env python3
"""Exact-rational algebra checks for the NS-11-S2 moving Q5 weight.

Checks scalar identities and sufficient-condition arithmetic only. It does not
validate the PDE integrations by parts, pressure bound, or trajectory closure.
"""
from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def exact_nth_root(n, k):
    """Return the exact nonnegative integer kth root, or None."""
    if n < 0 or k < 1:
        return None
    lo, hi = 0, max(2, n+1)
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo if lo**k == n else None


def power(x, q):
    """Exact rational x**q when the rational root exists."""
    require(x > 0, "positive base")
    q = F(q)
    rn = exact_nth_root(x.numerator, q.denominator)
    rd = exact_nth_root(x.denominator, q.denominator)
    require(rn is not None and rd is not None, "exact rational root")
    root = F(rn, rd)
    if q.numerator >= 0:
        return root**q.numerator
    return F(1, 1)/(root**(-q.numerator))


def weighted_reaction_original(p, x, b, bp, S):
    # S = eta^2 - Pi; A=x-b.
    A = x-b
    return -6*A*power(x,-p) + p*(A*A-S-bp)*power(x,-p-1)


def weighted_reaction_expanded(p, x, b, bp, S):
    return ((p-6)*power(x,1-p)
            +(6-2*p)*b*power(x,-p)
            +p*(b*b-bp-S)*power(x,-p-1))


def main():
    # Moving-weight reaction expansion, including the b' contribution.
    samples = [
        (F(1,4), F(16), F(2,5), F(9,7), F(-3,8)),
        (F(1),   F(16), F(3,4), F(8,5), F(2,7)),
        (F(2),   F(16), F(1,3), F(7,6), F(-5,9)),
        (F(3),   F(16), F(4,7), F(9,8), F(1,6)),
        (F(7,2), F(16), F(5,8), F(3,2), F(-2,9)),
    ]
    for p,x,b,bp,S in samples:
        lhs = weighted_reaction_original(p,x,b,bp,S)
        rhs = weighted_reaction_expanded(p,x,b,bp,S)
        require(lhs == rhs, f"weighted reaction expansion p={p}")

    # For f=x^-p, the PSD determinant is p(3-p)x^(-2p-2).
    for p in (F(1,4), F(1), F(2), F(3)):
        x = F(16)
        f = power(x, -p)
        fp = -p*power(x, -p-1)
        fpp = p*(p+1)*power(x, -p-2)
        det_factor = 3*f*fpp-4*fp*fp
        exact = p*(3-p)*power(x, -2*p-2)
        require(det_factor == exact, f"diffusion determinant p={p}")
        require(det_factor >= 0, f"diffusion PSD p={p}")
    require(F(4)*(3-F(4)) < 0, "p>3 loses sufficient PSD sign")

    # At p=3, Q is exactly a rank-one square.
    x = F(5,3)
    X1, X2 = F(7,5), F(-2,3)
    Y1, Y2 = F(1,4), F(3,7)
    q_original = (12*power(x,-5)*(X1*X1+X2*X2)
                  -24*power(x,-4)*(X1*Y1+X2*Y2)
                  +12*power(x,-3)*(Y1*Y1+Y2*Y2))
    q_square = 12*power(x,-5)*((X1-x*Y1)**2+(X2-x*Y2)**2)
    require(q_original == q_square and q_original >= 0,
            "p=3 diffusion square identity")

    # First-contact source/barrier signs.
    for b,B,eps,S in [
        (F(2,3),F(4,5),F(1,7),F(-4,5)),
        (F(5,4),F(2,7),F(1,9),F(-2,7)),
        (F(3,5),F(7,8),F(1,5),F(-3,4)),
    ]:
        bp = b*b+B+eps
        require(S >= -B, "source lower bound")
        require(b*b-bp-S <= -eps, "strict first-contact margin")

    # Co-moving barrier b=m+d: the variance surplus pays the barrier ODE.
    m, d = F(1,2), F(1,4)
    B, C, eps = F(1,8), F(1,10), F(1,20)
    required_surplus = 2*m*d+d*d+B+C+eps
    variance = required_surplus/F(7)+F(1,10)
    debt = -C
    mprime_lower = m*m+7*variance+debt
    require(mprime_lower >= (m+d)**2+B+eps,
            "quartic variance surplus pays co-moving barrier")

    # Jensen with weighted mean x=d: M2>=Z/d^2 and M3>=Z/d^3.
    weights = [F(1), F(1)]
    xs = [F(1,2), F(3,2)]
    Z = sum(weights)
    S1 = sum(w*x for w,x in zip(weights,xs))
    d_mean = S1/Z
    M2 = sum(w*power(x,-2) for w,x in zip(weights,xs))
    M3 = sum(w*power(x,-3) for w,x in zip(weights,xs))
    require(d_mean == 1, "co-moving mean sample")
    require(M2 >= Z/d_mean**2, "co-moving Jensen M2")
    require(M3 >= Z/d_mean**3, "co-moving Jensen M3")

    # Exact extinction-time budget for a positive lower mass Z_*.
    Zstar = F(1)
    Tc = M3*d_mean**2/(3*Zstar)
    require(Tc > 0 and 3*Zstar*Tc/d_mean**2 == M3,
            "conditional extinction-time identity")

    print("PASS: moving-weight reaction expansion (5 exact-rational cases)")
    print("PASS: diffusion determinant for 0<p<=3 and failure for p>3")
    print("PASS: p=3 diffusion form is 12*x^-5*|X-xY|^2")
    print("PASS: strict first-contact barrier sign (3 cases)")
    print("PASS: quartic variance surplus pays the co-moving barrier")
    print("PASS: co-moving Jensen bounds and extinction-time identity")
    print("LIMIT: algebra only; PDE pressure/debt/mass bounds remain open.")


if __name__ == "__main__":
    main()

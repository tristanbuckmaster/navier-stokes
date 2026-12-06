#!/usr/bin/env python3
"""Always-on exact-rational audit of the Q5 degree-10 seed optimum.

This verifies radial polynomial integrals, positivity, the elliptic response,
and a rational bracket for the unique minimizer of CD(c)/Csigma(c).  It does
not certify repeated source production or finite-time blow-up.
"""
from fractions import Fraction as Q
from math import factorial


def require(condition, label):
    # Deliberately not Python's assert: checks remain active under -O and -OO.
    if not condition:
        raise RuntimeError(f"FAIL {label}")
    print(f"PASS {label}")


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(*polys):
    n = max(len(p) for p in polys)
    out = [Q(0) for _ in range(n)]
    for p in polys:
        for i, c in enumerate(p):
            out[i] += c
    return trim(out)


def scale(p, c):
    return trim([Q(c) * x for x in p])


def mul(p, q):
    out = [Q(0) for _ in range(len(p) + len(q) - 1)]
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def xmul(p, power=1):
    return [Q(0)] * power + list(p)


def deriv(p):
    if len(p) <= 1:
        return [Q(0)]
    return trim([Q(i) * p[i] for i in range(1, len(p))])


def integral_exp(poly, rate):
    rate = Q(rate)
    return sum(c * Q(factorial(i), 1) / rate ** (i + 1)
               for i, c in enumerate(poly))


def constants(m, c):
    # P0 = 4x^2 + 25x + 27 + c*x^m; P1 = -4x^2 + 25x - 26.
    P0 = add([Q(27), Q(25), Q(4)], scale(xmul([Q(1)], m), c))
    P1 = [Q(-26), Q(25), Q(-4)]
    w1 = [Q(-2), Q(1)]  # (x - 2)

    # Q_i = (1-x) P_i + x P_i'.
    Q0 = add(P0, scale(xmul(P0), -1), xmul(deriv(P0)))
    Q1 = add(P1, scale(xmul(P1), -1), xmul(deriv(P1)))
    p0sq, p1sq = mul(P0, P0), mul(P1, P1)

    cv_poly = xmul(add(p0sq, scale(p1sq, Q(1, 2))), 2)
    CV = Q(1, 2) * integral_exp(cv_poly, 2)

    d_inner = add(
        scale(add(mul(Q0, Q0), scale(mul(Q1, Q1), Q(1, 2)),
                  scale(xmul(p1sq), Q(1, 8))), 3),
        p0sq, scale(p1sq, Q(1, 2)))
    CD = Q(1, 2) * integral_exp(xmul(d_inner), 2)

    source_poly = xmul(mul(mul(P0, P1), w1), 2)
    Csigma = -Q(1, 2) * integral_exp(source_poly, 3)
    return P0, P1, CV, CD, Csigma


def reaction_ratio(c):
    return constants(10, c)[3] / constants(10, c)[4]

def main():
    paper = constants(9, Q(1))
    c64 = constants(10, Q(1, 64))
    c61 = constants(10, Q(1, 61))

    require(add(paper[0], paper[1]) == [Q(1), Q(50)] +
            [Q(0)] * 7 + [Q(1)], "paper seed positivity: P0+P1")
    require(add(paper[0], scale(paper[1], -1)) ==
            [Q(53), Q(0), Q(8)] + [Q(0)] * 6 + [Q(1)],
            "paper seed positivity: P0-P1")

    P0, P1 = c61[0], c61[1]
    require(all(v >= 0 for v in add(P0, P1)),
            "c=1/61 positivity: P0+P1")
    require(all(v >= 0 for v in add(P0, scale(P1, -1))),
            "c=1/61 positivity: P0-P1")

    # For w1=(x-2)e^-x and Delta_4 f=4x f''+8f', check
    # (-Delta_4+1)w1=e^-x(-4x^2+25x-26) exactly.
    w1 = [Q(-2), Q(1)]
    p1 = [Q(-26), Q(25), Q(-4)]
    first_factor = add(deriv(w1), scale(w1, -1))
    second_factor = add(deriv(first_factor), scale(first_factor, -1))
    lap_factor = add(scale(xmul(second_factor), 4),
                     scale(first_factor, 8))
    response = add(scale(lap_factor, -1), w1)
    require(response == p1, "elliptic response identity")

    require(paper[2] == Q(9280836575509, 16) and
            paper[3] == Q(59395882399455, 64) and
            paper[4] == Q(6839252, 59049),
            "paper seed exact constants")
    require(c64[2] == Q(2143905856309403, 131072) and
            c64[3] == Q(6820780410386355, 262144) and
            c64[4] == Q(956452, 59049),
            "merged c=1/64 exact constants")
    require(c61[2] == Q(2143903760199203, 119072) and
            c61[3] == Q(3410404171613565, 119072) and
            c61[4] == Q(64349572, 3601989),
            "improved c=1/61 exact constants")

    # D(c)=D0+D1*c+D2*c^2; S(c)=S0+S1*c.  The degree bounds
    # follow directly from P0 being affine in c and the integrands.
    S0 = constants(10, Q(0))[4]
    S1 = constants(10, Q(1))[4] - S0
    D0 = constants(10, Q(0))[3]
    Dp = constants(10, Q(1))[3]
    Dm = constants(10, Q(-1))[3]
    D1 = (Dp - Dm) / 2
    D2 = (Dp + Dm) / 2 - D0
    A = S1 * D0 - S0 * D1

    def N(c):
        return D2 * S1 * c * c + 2 * D2 * S0 * c - A

    c_min = -S0 / S1
    lo, hi = Q(16319, 1000000), Q(16320, 1000000)
    require(c_min == Q(37341, 4576000), "exact source-positivity threshold")
    require(D2 == Q(6821376709021875, 64) and
            S0 == Q(-12908, 729) and
            S1 == Q(128128000, 59049),
            "exact derivative coefficients")
    require(c_min < lo < hi < Q(1, 61),
            "optimizer bracket lies in admissible region")
    require(N(lo) == Q(-16273426784607394787, 6298560000) and
            N(hi) == Q(4686022620300637, 3936600),
            "exact opposite signs at optimizer bracket")
    require(N(Q(1, 64)) < 0 < N(Q(1, 61)),
            "rational candidates straddle unique minimizer")
    require(D2 > 0 and S1 > 0 and S0 + S1 * c_min == 0,
            "N'(c)=2 D2 S(c)>0 for c>c_min")

    Rpaper = paper[3] / paper[4]
    R64 = c64[3] / c64[4]
    R61 = c61[3] / c61[4]
    improvement = Rpaper / R61
    require(R61 == Q(28768707989944199955, 17944337792),
            "c=1/61 exact debit/source ratio")
    require(R61 < R64 < Rpaper, "strict improvement over both prior seeds")
    require(Q(499, 100) < improvement < Q(5),
            "paper-to-c=1/61 improvement lies between 4.99 and 5")

    print(f"c_min={c_min}")
    print(f"unique minimizer c_* in [{lo}, {hi}]")
    print(f"R(1/64)={float(R64):.12g}")
    print(f"R(1/61)={float(R61):.12g}")
    print(f"paper/R(1/61)={float(improvement):.12g}")
    print("ALL ALWAYS-ON EXACT-RATIONAL CHECKS PASSED")


if __name__ == "__main__":
    main()

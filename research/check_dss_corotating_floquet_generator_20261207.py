#!/usr/bin/env python3
"""Exact-rational formal-series checks for the co-rotating Floquet identity."""
from fractions import Fraction as F

A = ((F(0), F(-1), F(0)),
     (F(1), F(0), F(0)),
     (F(0), F(0), F(0)))


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def mv(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3)) for i in range(3))


def addv(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scalev(c, v):
    return tuple(c*x for x in v)


def matpow(a, n):
    out = tuple(tuple(F(i == j) for j in range(3)) for i in range(3))
    for _ in range(n):
        out = mm(out, a)
    return out


def main():
    # A is skew; the series coefficients of exp(s A) are A^k/k!.
    assert all(A[j][i] == -A[i][j] for i in range(3) for j in range(3))
    order = 9
    E = [tuple(tuple(F(i == j) for j in range(3)) for i in range(3))]
    for k in range(1, order + 1):
        prevA = mm(E[k-1], A)
        E.append(tuple(tuple(x/F(k) for x in row) for row in prevA))

    # Generic polynomial h(s), with exact rational vector coefficients.
    h = [
        (F(1, 3), F(-2, 5), F(7, 4)),
        (F(2, 7), F(1, 6), F(-3, 8)),
        (F(-5, 9), F(4, 11), F(1, 2)),
        (F(3, 10), F(-1, 7), F(2, 9)),
    ]
    # f=E h. Compare f' with E(h' + A h) coefficientwise.
    f = []
    for n in range(order + 1):
        v = (F(0), F(0), F(0))
        for k in range(n + 1):
            if n-k < len(h):
                v = addv(v, mv(E[k], h[n-k]))
        f.append(v)

    lhs = [scalev(F(n+1), f[n+1]) for n in range(order)]
    rhs = []
    for n in range(order):
        v = (F(0), F(0), F(0))
        for k in range(n + 1):
            j = n-k
            hp = scalev(F(j+1), h[j+1]) if j+1 < len(h) else (F(0),)*3
            source = addv(hp, mv(A, h[j]) if j < len(h) else (F(0),)*3)
            v = addv(v, mv(E[k], source))
        rhs.append(v)
    assert lhs == rhs

    # L_1 = d_rr + 4/r d_r acts on r^m by m(m+3)r^(m-2);
    # a constant matrix commutes with this scalar radial operator.
    B = ((F(1), F(2), F(0)), (F(-1), F(3), F(1)), (F(4), F(0), F(2)))
    for m in range(1, 9):
        coeff = F(m*(m+3))
        for v in ((F(1), F(2), F(3)), (F(-2, 7), F(5, 9), F(4, 3))):
            assert scalev(coeff, mv(B, v)) == mv(B, scalev(coeff, v))

    print("PASS: exact-rational formal-series co-rotating derivative identity")
    print("PASS: exact-rational skew-generator and radial-operator commutation checks")
    print("SCOPE: algebraic identities only; no profile, certificate, or blow-up theorem verified")


if __name__ == "__main__":
    main()

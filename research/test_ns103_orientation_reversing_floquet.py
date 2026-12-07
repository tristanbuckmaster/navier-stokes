#!/usr/bin/env python3
"""Exact-rational checks for the corrected anti-Floquet one-period identity."""
from fractions import Fraction as F

I = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))
MINUS_I = tuple(tuple(-x for x in row) for row in I)
Q = ((F(0), F(-1), F(0)), (F(1), F(0), F(0)), (F(0), F(0), F(-1)))
R = tuple(tuple(-x for x in row) for row in Q)


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def mt(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def mv(a, v):
    return tuple(sum(a[i][j]*v[j] for j in range(3)) for i in range(3))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(c, v):
    return tuple(c*x for x in v)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def main():
    # Exact improper monodromy and its proper-rotation factor.
    assert mm(mt(Q), Q) == I
    assert det3(Q) == -1
    assert mm(mt(R), R) == I
    assert det3(R) == 1
    assert mm(mt(R), Q) == MINUS_I  # R^{-1}Q=-I

    # Anti-periodicity forces the unweighted 2P mean to vanish.
    one_period_integral = (F(2, 7), F(-3, 5), F(4, 9))
    two_period_integral = add(one_period_integral, scale(F(-1), one_period_integral))
    assert two_period_integral == (F(0), F(0), F(0))

    # Fundamental theorem boundary term for c(P)=-c(0).
    P = F(3, 2)
    c0 = (F(2, 3), F(-5, 7), F(4, 9))
    cP = scale(F(-1), c0)
    derivative_average = scale(F(1, P), add(cP, scale(F(-1), c0)))
    assert derivative_average == scale(F(-2, P), c0)

    # Check the exact rearrangement of the averaged projected equation:
    # D = 2 nu L fbar - 2(nbar + qbar_r) - 2 A fbar + 4 c0/P.
    A = ((F(0), F(-1, 4), F(0)),
         (F(1, 4), F(0), F(0)),
         (F(0), F(0), F(0)))
    fbar = (F(1, 3), F(-2, 5), F(3, 7))
    Lfbar = (F(2, 9), F(1, 8), F(-1, 6))
    nbar = (F(1, 11), F(-2, 13), F(3, 17))
    qbar_r = (F(-1, 7), F(2, 15), F(1, 10))
    nu = F(2, 5)
    D = add(
        add(scale(2*nu, Lfbar), scale(-2, add(nbar, qbar_r))),
        add(scale(-2, mv(A, fbar)), scale(F(4, P), c0)),
    )
    residual = add(
        add(scale(F(-2, P), c0), mv(A, fbar)),
        add(scale(-nu, Lfbar),
            add(nbar, add(scale(F(1, 2), D), qbar_r))),
    )
    assert residual == (F(0), F(0), F(0))

    # Orthogonal covariance of pressure-gradient norms.
    grad_p = (F(3, 8), F(-2, 7), F(5, 6))
    assert dot(mv(Q, grad_p), mv(Q, grad_p)) == dot(grad_p, grad_p)

    print("PASS: improper O(3) monodromy factors through R=-Q in SO(3)")
    print("PASS: anti-periodic coefficients have zero unweighted 2P mean")
    print("PASS: one-period derivative average equals -2*c(0)/P")
    print("PASS: exact-rational one-period anti-Floquet identity signs")
    print("SCOPE: coefficient algebra only; no profile or blow-up theorem verified")


if __name__ == "__main__":
    main()

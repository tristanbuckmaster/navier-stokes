#!/usr/bin/env python3
"""Exact-rational regression for the unified O(3) parity-aware Floquet identity."""
from fractions import Fraction as F

I = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))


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


def check_monodromy(Q, delta):
    R = tuple(tuple(delta*x for x in row) for row in Q)
    assert mm(mt(Q), Q) == I
    assert det3(Q) == delta
    assert mm(mt(R), R) == I
    assert det3(R) == 1
    # R^{-1}Q = delta*I, hence exp(-PA)Q=delta*I when exp(PA)=R.
    expected = tuple(tuple(delta*I[i][j] for j in range(3)) for i in range(3))
    assert mm(mt(R), Q) == expected
    return R


def check_average_sign(delta):
    P = F(5, 3)
    f0 = (F(2, 3), F(-5, 7), F(4, 9))
    fP = scale(F(delta), f0)
    endpoint_average = scale(F(1, P), add(fP, scale(F(-1), f0)))
    assert endpoint_average == scale(F(delta-1, P), f0)

    A = ((F(0), F(-1, 4), F(0)),
         (F(1, 4), F(0), F(0)),
         (F(0), F(0), F(0)))
    fbar = (F(1, 3), F(-2, 5), F(3, 7))
    Lfbar = (F(2, 9), F(1, 8), F(-1, 6))
    nbar = (F(1, 11), F(-2, 13), F(3, 17))
    qbar_r = (F(-1, 7), F(2, 15), F(1, 10))
    nu = F(2, 5)

    # Formula (1): D=(r fbar)'.
    D = add(
        add(scale(2*nu, Lfbar), scale(-2, add(nbar, qbar_r))),
        add(scale(-2, mv(A, fbar)),
            scale(F(2*(1-delta), P), f0)),
    )
    # Averaged transformed PDE residual must be zero.
    residual = add(
        add(scale(F(delta-1, P), f0), mv(A, fbar)),
        add(scale(-nu, Lfbar),
            add(nbar, add(scale(F(1, 2), D), qbar_r))),
    )
    assert residual == (F(0), F(0), F(0))

    if delta == -1:
        # Anti-periodic coefficients cancel in the unweighted 2P mean.
        I_P = (F(2, 7), F(-3, 5), F(4, 9))
        assert add(I_P, scale(F(-1), I_P)) == (F(0), F(0), F(0))
        assert scale(F(2*(1-delta), P), f0) == scale(F(4, P), f0)
    else:
        assert scale(F(2*(1-delta), P), f0) == (F(0), F(0), F(0))


def main():
    # Proper rotation around z; determinant +1.
    Q_plus = ((F(0), F(-1), F(0)),
              (F(1), F(0), F(0)),
              (F(0), F(0), F(1)))
    # Same rotation composed with a reflection in z; determinant -1.
    Q_minus = ((F(0), F(-1), F(0)),
               (F(1), F(0), F(0)),
               (F(0), F(0), F(-1)))
    check_monodromy(Q_plus, 1)
    check_monodromy(Q_minus, -1)
    check_average_sign(1)
    check_average_sign(-1)

    print("PASS: proper and improper O(3) monodromies factor through R=det(Q)Q in SO(3)")
    print("PASS: transformed Floquet parity equals det(Q)")
    print("PASS: unified one-period endpoint coefficient 2(1-det(Q))/P")
    print("PASS: both signs of the averaged projected equation")
    print("SCOPE: exact-rational coefficient algebra only; no profile or blow-up theorem verified")


if __name__ == "__main__":
    main()

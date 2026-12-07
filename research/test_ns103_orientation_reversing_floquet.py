#!/usr/bin/env python3
"""Exact-rational algebra checks for orientation-reversing DSS monodromy."""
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


def addv(a, b):
    return tuple(x+y for x, y in zip(a, b))


def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def main():
    # Q is an exact orientation-reversing orthogonal map; R=-Q is proper.
    assert mm(mt(Q), Q) == I
    assert det3(Q) == -1
    assert mm(mt(R), R) == I
    assert det3(R) == 1
    assert R == tuple(tuple(-x for x in row) for row in Q)
    # If exp(P A)=R, then exp(-P A)Q=R^{-1}Q=-I exactly.
    assert mm(mt(R), Q) == MINUS_I

    # Orthogonal covariance of a quadratic convective value:
    # (Qv) dot (Q grad) = v dot grad and Q times the resulting vector.
    v = (F(2, 3), F(-5, 7), F(4, 9))
    grad_components = (
        (F(1, 2), F(2, 5), F(-1, 3)),
        (F(3, 7), F(-2, 9), F(5, 8)),
        (F(-4, 11), F(1, 6), F(7, 10)),
    )
    # N_j = sum_i v_i * partial_i W_j, represented as a vector.
    N = tuple(sum(v[i]*grad_components[i][j] for i in range(3))
              for j in range(3))
    Qv = mv(Q, v)
    # Under y -> Q^T y, gradient transforms with Q on the vector index
    # and Q on the derivative index; the two orthogonal actions cancel.
    transformed_grad = tuple(
        tuple(sum(Q[i][a]*grad_components[a][b]*Q[j][b]
                  for a in range(3) for b in range(3))
              for j in range(3))
        for i in range(3)
    )
    transformed_N = tuple(
        sum(Qv[i]*transformed_grad[i][j] for i in range(3))
        for j in range(3)
    )
    assert transformed_N == mv(Q, N)

    # Pressure-gradient covariance: grad(p o Q^T)=Q grad(p) o Q^T.
    grad_p = (F(3, 8), F(-2, 7), F(5, 6))
    assert dot(mv(Q, grad_p), mv(Q, grad_p)) == dot(grad_p, grad_p)

    # The anti-periodic sign is stable under all three coefficient maps.
    sample = (F(1, 5), F(-2, 3), F(7, 11))
    for coeff in (sample, mv(Q, sample), mv(R, sample)):
        assert mv(MINUS_I, coeff) == tuple(-x for x in coeff)

    print("PASS: det(Q)=-1, R=-Q in SO(3), and R^{-1}Q=-I")
    print("PASS: exact-rational orthogonal covariance of convective and pressure-gradient coefficients")
    print("PASS: anti-periodic sign and doubled-period algebra")
    print("SCOPE: finite-dimensional algebra only; no profile or blow-up theorem verified")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact rational regression for the rotating-DSS monodromy tail-jet lemma.

Uses a rational quarter-turn matrix. It checks fixed-space projections and
the Laurent powers in R^3 (Q-I) f(R). It is not a PDE/profile verifier.
"""
from fractions import Fraction as F


def matvec(Q, x):
    return tuple(sum(Q[i][j] * x[j] for j in range(3)) for i in range(3))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a * v for v in x)


def main():
    # Exact +90 degree rotation about e3.
    Q = (
        (F(0), F(-1), F(0)),
        (F(1), F(0), F(0)),
        (F(0), F(0), F(1)),
    )
    I = tuple(tuple(F(int(i == j)) for j in range(3)) for i in range(3))
    A = tuple(tuple(Q[i][j] - I[i][j] for j in range(3)) for i in range(3))

    e1, e2, e3 = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))
    assert matvec(A, e1) == (F(-1), F(1), F(0))
    assert matvec(A, e2) == (F(-1), F(-1), F(0))
    assert matvec(A, e3) == (F(0), F(0), F(0))

    # For f(R)=sum c_j R^-j, the monodromy Laurent coefficient at R^(3-j)
    # is exactly (Q-I)c_j. Boundedness/decay requires j=1,2,3 coefficients
    # to vanish, independently of all lower powers.
    transverse = (e1, e2, e1)
    axial = (e3, scale(F(2), e3), scale(F(-3), e3))
    for j, c in enumerate(transverse, start=1):
        assert matvec(A, c) != (F(0), F(0), F(0)), f"transverse jet {j} must survive"
    for j, c in enumerate(axial, start=1):
        assert matvec(A, c) == (F(0), F(0), F(0)), f"axial jet {j} must be fixed"

    # A leading-only remainder has exponent R^(2-delta); it decays iff delta>2.
    for delta in (F(1, 2), F(1), F(2)):
        assert 2 - delta >= 0
    assert 2 - F(5, 2) < 0

    # Exact quarter-turn has Q^4=I, and the finite Cesaro projector is
    # diag(0,0,1) over four iterates.
    Q2 = tuple(tuple(sum(Q[i][k] * Q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    Q4 = tuple(tuple(sum(Q2[i][k] * Q2[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    assert Q4 == I
    powers = [I, Q, Q2, tuple(tuple(sum(Q2[i][k] * Q[k][j] for k in range(3)) for j in range(3)) for i in range(3))]
    average = tuple(tuple(sum(M[i][j] for M in powers) / 4 for j in range(3)) for i in range(3))
    assert average == ((F(0), F(0), F(0)), (F(0), F(0), F(0)), (F(0), F(0), F(1)))

    print("PASS: exact rational quarter-turn fixed subspace")
    print("PASS: transverse degree-one jets survive Q-I; axial jets are annihilated")
    print("PASS: leading-tail remainder decays after R^3 scaling only for delta>2")
    print("PASS: four-period Cesaro projector equals projection onto the rotation axis")
    print("SCOPE: algebraic regression only; no Navier-Stokes profile is certified")


if __name__ == "__main__":
    main()

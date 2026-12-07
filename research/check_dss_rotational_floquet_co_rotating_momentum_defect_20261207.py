#!/usr/bin/env python3
"""Exact-rational regression for discrete-rotation Floquet averaging."""
from fractions import Fraction as F


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def matvec(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(3)) for i in range(3))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def power(a, n):
    out = tuple(tuple(F(int(i == j)) for j in range(3)) for i in range(3))
    for _ in range(n):
        out = matmul(out, a)
    return out


def main():
    # Exact quarter-turn about z. Its fixed subspace is span(e3).
    q = ((F(0), F(-1), F(0)),
         (F(1), F(0), F(0)),
         (F(0), F(0), F(1)))
    qt = tuple(zip(*q))
    assert matmul(q, qt) == tuple(
        tuple(F(int(i == j)) for j in range(3)) for i in range(3))

    c0 = (F(3, 7), F(-5, 9), F(11, 13))
    c = c0
    for n in range(16):
        assert dot(c, c) == dot(c0, c0)  # norm is invariant
        assert matvec(power(qt, n), c) == c0  # co-rotating recovery
        c = matvec(q, c)

    # Four-step Cesaro mean is exactly the fixed-axis projection.
    orbit = [matvec(power(q, n), c0) for n in range(4)]
    avg = scale(F(1, 4), tuple(map(sum, zip(*orbit))))
    fixed_projection = (F(0), F(0), c0[2])
    assert avg == fixed_projection
    transverse = (c0[0], c0[1], F(0))
    assert transverse != (F(0), F(0), F(0))
    assert dot(transverse, transverse) > 0

    # A nonzero transverse defect averages to zero but never vanishes.
    for n in range(4):
        cn = matvec(power(q, n), transverse)
        assert dot(cn, cn) == dot(transverse, transverse)
    assert tuple(map(sum, zip(*[
        matvec(power(q, n), transverse) for n in range(4)
    ]))) == (F(0), F(0), F(0))

    # Identity action: laboratory and co-rotating averages agree.
    ident = tuple(tuple(F(int(i == j)) for j in range(3)) for i in range(3))
    assert matvec(ident, c0) == c0
    print("PASS: exact orthogonality and norm preservation")
    print("PASS: co-rotating pullback recovers the full vector coefficient")
    print("PASS: laboratory Cesaro average projects onto Fix(Q)")
    print("PASS: transverse nonzero defect can average to zero without vanishing")


if __name__ == "__main__":
    main()

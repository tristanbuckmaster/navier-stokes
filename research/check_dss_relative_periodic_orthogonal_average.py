#!/usr/bin/env python3
"""Exact-rational checks for twisted-DSS l=1 orthogonal averaging."""
from fractions import Fraction as F


def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def matadd(a, b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def projector_cycle(q, order):
    total = [[F(0) for _ in range(3)] for _ in range(3)]
    power = eye(3)
    for _ in range(order):
        total = matadd(total, power)
        power = matmul(power, q)
    assert power == eye(3)
    return scale(total, F(1, order))


def main() -> None:
    qz = [[F(0), F(-1), F(0)], [F(1), F(0), F(0)], [F(0), F(0), F(1)]]
    pz = projector_cycle(qz, 4)
    assert pz == [[F(0), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(1)]]
    v = [F(3, 2), F(-7, 4), F(5, 3)]
    pv = [sum(pz[i][j]*v[j] for j in range(3)) for i in range(3)]
    assert pv == [F(0), F(0), F(5, 3)]

    rx = [[F(1), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]]
    rz = [[F(-1), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(1)]]
    ry = matmul(rx, rz)
    group_sum = matadd(matadd(matadd(eye(3), rx), rz), ry)
    assert group_sum == [[F(0)]*3 for _ in range(3)]

    assert matmul(pz, qz) == matmul(qz, pz)
    print("PASS: quarter-turn recurrence projects l=1 coefficient onto its axis")
    print("PASS: Klein-four orthogonal symmetry annihilates every l=1 vector")
    print("PASS: finite-cycle average is the exact Reynolds projector")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-rational regression for arbitrary orthogonal twist averaging."""
from fractions import Fraction as F


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def madd(a, b):
    return [[a[i][j]+b[i][j] for j in range(3)] for i in range(3)]


def eye():
    return [[F(int(i == j)) for j in range(3)] for i in range(3)]


def cesaro_apply(q, n, v):
    total = [[F(0) for _ in range(3)] for _ in range(3)]
    power = eye()
    for _ in range(n):
        total = madd(total, power)
        power = mm(power, q)
    avg = [[x/n for x in row] for row in total]
    return [sum(avg[i][j]*v[j] for j in range(3)) for i in range(3)]


def main() -> None:
    q = [[F(3, 5), F(-4, 5), F(0)], [F(4, 5), F(3, 5), F(0)], [F(0), F(0), F(1)]]
    assert mm(q, [[q[j][i] for j in range(3)] for i in range(3)]) == eye()
    assert q[0][0] + q[1][1] + q[2][2] == F(11, 5)
    v = [F(1), F(-2), F(5)]
    out = cesaro_apply(q, 100, v)
    assert out[2] == F(5)
    assert out[0]*out[0] + out[1]*out[1] < F(1, 100)

    minus_i = [[F(-1), F(0), F(0)], [F(0), F(-1), F(0)], [F(0), F(0), F(-1)]]
    assert cesaro_apply(minus_i, 100, v) == [F(0), F(0), F(0)]

    print("PASS: infinite-order rational rotation projects onto its fixed axis")
    print("PASS: exact Cesaro average removes transverse components")
    print("PASS: no-fixed-vector twist Q=-I has zero long-cycle average")


if __name__ == "__main__":
    main()

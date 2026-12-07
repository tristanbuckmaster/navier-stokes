#!/usr/bin/env python3
"""Exact rational regression for Cesaro means with summable recurrence defects."""
from fractions import Fraction as F


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def mv(a, x):
    return tuple(sum(a[i][j] * x[j] for j in range(len(x)))
                 for i in range(len(a)))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def cesaro(a, n):
    dim = len(a)
    total = tuple(tuple(F(0) for _ in range(dim)) for _ in range(dim))
    power = tuple(tuple(F(int(i == j)) for j in range(dim)) for i in range(dim))
    for _ in range(n):
        total = tuple(tuple(total[i][j] + power[i][j] for j in range(dim))
                      for i in range(dim))
        power = mm(power, a)
    return tuple(tuple(x / n for x in row) for row in total)


def main():
    # Quarter-turn on the transverse plane, identity on the third axis.
    q = ((F(0), F(-1), F(0)),
         (F(1), F(0), F(0)),
         (F(0), F(0), F(1)))
    b0 = (F(2, 3), F(-5, 7), F(11, 13))
    errors = [
        (F(1, 5), F(2, 7), F(1, 3)),
        (F(-2, 9), F(1, 11), F(-1, 6)),
        (F(3, 13), F(-2, 17), F(1, 12)),
        (F(-1, 19), F(1, 23), F(1, 15)),
    ]

    states = [b0]
    b = b0
    for e in errors:
        b = add(mv(q, b), e)
        states.append(b)
    terminal = states[-1]
    prefix_sum = tuple(sum((states[k][i] for k in range(4)), F(0))
                       for i in range(3))

    for n in (100, 400, 1600, 6400):
        b = b0
        total = (F(0), F(0), F(0))
        for k in range(n):
            total = add(total, b)
            b = add(mv(q, b), errors[k]) if k < len(errors) else mv(q, b)
        mean = tuple(x / n for x in total)
        # For n-4 divisible by four, the transverse tail sums to zero;
        # the axial tail is constant because Q fixes the third axis.
        assert n * mean[0] == prefix_sum[0]
        assert n * mean[1] == prefix_sum[1]
        assert n * mean[2] == prefix_sum[2] + (n - 4) * terminal[2]

    # A quarter-turn on the whole plane has no fixed subspace.
    r = ((F(0), F(-1)), (F(1), F(0)))
    assert cesaro(r, 4) == ((F(0), F(0)), (F(0), F(0)))
    assert cesaro(r, 40) == ((F(0), F(0)), (F(0), F(0)))
    print("PASS: summable defects leave accumulated fixed-axis drift; transverse mean decays")


if __name__ == "__main__":
    main()

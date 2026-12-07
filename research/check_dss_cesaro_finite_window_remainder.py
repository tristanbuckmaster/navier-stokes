#!/usr/bin/env python3
"""Exact-rational finite-window remainder identity on the invariant subspace."""
from fractions import Fraction as F


def main():
    b0 = F(2, 7)
    errors = [F(1, 3), F(-1, 5), F(1, 11), F(1, 13), F(-1, 17)]
    limit = b0 + sum(errors, F(0))
    for n in (2, 4, 8, 16, 64):
        states = []
        b = b0
        for k in range(n):
            states.append(b)
            if k < len(errors):
                b += errors[k]
        mean = sum(states, F(0)) / n
        prefix = sum((F(k + 1, n) * errors[k]
                      for k in range(min(n - 1, len(errors)))), F(0))
        tail = sum(errors[max(0, n - 1):], F(0))
        assert mean - limit == -prefix - tail
        assert abs(mean - limit) <= abs(prefix) + abs(tail)
    print("PASS: exact finite-window invariant-mode remainder identity")


if __name__ == "__main__":
    main()

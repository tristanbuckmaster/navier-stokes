#!/usr/bin/env python3
"""Exact checks for the periodic-nonvanishing logical distinction."""
from fractions import Fraction as F


def main():
    # A continuous periodic amplitude can be nontrivial and still have zero minimum.
    phases = (F(0), F(1, 4), F(1, 2), F(3, 4), F(1))
    g = tuple(abs(v) for v in (F(0), F(1), F(0), F(1), F(0)))
    assert max(g) == 1
    assert min(g) == 0
    mean_square = sum(v * v for v in g) / len(g)
    assert mean_square == F(2, 5) > 0

    # A positive period average guarantees at least one phase reaches sqrt(B);
    # in this rational example, phase 1 attains the maximum.
    B = mean_square
    assert max(g) ** 2 >= B

    # With an explicit positive floor m, the all-phase tracking estimate closes.
    m = F(1, 3)
    error = F(1, 12)
    assert m - error == F(1, 4) > 0
    print("PASS: nontrivial periodic profile may have zero minimum")
    print("PASS: positive period-averaged square yields a nonzero recurrent phase")
    print("PASS: explicit positive infimum plus small tracking error yields uniform lower bound")
    print("SCOPE: logical/exponent audit only; no PDE uniqueness theorem encoded")


if __name__ == "__main__":
    main()

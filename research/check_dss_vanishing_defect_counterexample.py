#!/usr/bin/env python3
"""Exact rational counterexample: vanishing DSS defects need not give a Cesaro limit."""
from fractions import Fraction as F


def harmonic(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def axial_mean(n):
    # b_0=0, b_{k+1}=b_k+1/(k+1), so b_k=H_k.
    states = [F(0)]
    for k in range(n - 1):
        states.append(states[-1] + F(1, k + 1))
    return sum(states, F(0)) / n


def main():
    for n in (4, 16, 64, 256, 1024):
        observed = axial_mean(n)
        exact = harmonic(n - 1) - F(n - 1, n)
        assert observed == exact
        assert observed > harmonic(n - 1) - 1
    # The exact expression grows without bound with H_{N-1}.
    assert axial_mean(1024) > F(5, 1)
    print("PASS: e_k=1/(k+1) tends to zero but the fixed-axis Cesaro mean diverges")


if __name__ == "__main__":
    main()

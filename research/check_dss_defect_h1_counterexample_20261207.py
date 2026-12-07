#!/usr/bin/env python3
"""Exact-rational scaling checks for the H1/defect counterexample."""
from fractions import Fraction as Q


def main():
    for n in range(1, 20):
        R = Q(4**n)
        A = Q(1, 2**n) / R**2
        assert A * R**4 == Q(8**n)
        assert A**2 * R**4 == Q(1, 4**n)
    partial = sum((Q(1, 4**n) for n in range(1, 20)), Q(0))
    assert partial < Q(1, 3)
    print("PASS: bounded H1 scaling with diverging boundary defect")


if __name__ == "__main__":
    main()

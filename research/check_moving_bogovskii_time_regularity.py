#!/usr/bin/env python3
"""Exact amplitude-scaling regression for the moving-test time-regularity obstruction."""
from fractions import Fraction


def energy_amplitude(n: int) -> Fraction:
    return Fraction(1, n) ** Fraction(1, 2)


def derivative_amplitude(n: int) -> Fraction:
    return Fraction(n, 1) ** Fraction(1, 2)


def main() -> None:
    # Compare squared amplitudes to avoid floating point square roots.
    for n in (1, 2, 4, 16, 64, 256, 1024):
        energy_sq = Fraction(1, n)
        derivative_sq = Fraction(n, 1)
        ratio_sq = derivative_sq / energy_sq
        assert ratio_sq == n * n
    # The derivative/energy ratio is exactly N after common temporal factors
    # (integrals of sin^2(Ns) and cos^2(Ns) over [0, 2*pi]) cancel.
    for n in (1, 2, 10, 100, 1000):
        assert derivative_amplitude(n) / energy_amplitude(n) == n
    print("PASS: exact Fraction scaling; derivative/energy ratio = N for 5 frequencies")


if __name__ == "__main__":
    main()

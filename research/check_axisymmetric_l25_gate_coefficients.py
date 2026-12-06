#!/usr/bin/env python3
"""Exact-rational audit of the 5D critical-strain absorption margins."""
from fractions import Fraction as F


def margins(p: int, nu: F, sobolev: F):
    if type(p) is not int or p < 2:
        raise ValueError("p must be an integer >= 2")
    if nu <= 0 or sobolev <= 0:
        raise ValueError("nu and Sobolev constant must be positive")
    diffusion = F(4) * nu * (p - 1) / p
    monotone_threshold = 2 * nu / (p * sobolev)
    half_dissipation_threshold = nu / (p * sobolev)

    def residual(strain_norm: F) -> F:
        production = 2 * (p - 1) * sobolev * strain_norm
        return diffusion - production

    return diffusion, monotone_threshold, half_dissipation_threshold, residual


def main():
    parameter_pairs = [(F(1), F(1)), (F(3, 2), F(7, 5)), (F(5, 3), F(11, 4))]
    for p in range(2, 65):
        for nu, sobolev in parameter_pairs:
            diffusion, mono, half, residual = margins(p, nu, sobolev)
            assert mono == 2 * half
            assert residual(mono) == 0
            assert residual(half) == diffusion / 2
            assert residual(0) == diffusion
            assert residual(mono * 2) < 0
    print("PASS: exact residual coefficient for p=2..64")
    print("PASS: 2 nu/(p C5) is the zero-margin monotonicity threshold")
    print("PASS: nu/(p C5) retains exactly half the original diffusion")
    print("PASS: thresholds differ by exactly a factor of two")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact-index regression for the infinite DSS pressure-parity lemma.

This checks the integer homogeneity/parity selection rule and Laplacian
indicial coefficients. It does not check convergence of a candidate profile.
"""
from fractions import Fraction


def laplace_coefficient(alpha: int, ell: int) -> int:
    return alpha * (alpha + 1) - ell * (ell + 1)


def main() -> None:
    pairs = 0
    for j in range(1, 513):
        for k in range(1, 513):
            ell = j + k - 1
            source_degree = -(j + k + 2)
            resonant_source_degree = -(ell + 3)
            assert source_degree == resonant_source_degree
            source_parity = (-1) ** (j + k)
            harmonic_parity = (-1) ** ell
            assert source_parity == -harmonic_parity
            # The resonant pressure homogeneity is alpha=-(ell+1).
            assert laplace_coefficient(-(ell + 1), ell) == 0
            pairs += 1

    log_checks = 0
    for ell in range(0, 1024):
        alpha = -(ell + 1)
        # Differentiate alpha(alpha+1)-ell(ell+1): 2 alpha + 1.
        derivative = 2 * alpha + 1
        assert derivative == -(2 * ell + 1)
        # Delta(r^alpha log(r) Y_l) has this coefficient at resonance.
        log_laplacian_coefficient = derivative
        assert log_laplacian_coefficient == -(2 * ell + 1)
        log_checks += 1

    # For each truncation N, every pair in its triangular degree-N shell
    # has the same parity mismatch. Check all shells exactly.
    truncations = 512
    shell_terms = 0
    for total in range(2, truncations + 2):
        ell = total - 1
        for j in range(1, total):
            k = total - j
            assert (-1) ** (j + k) == -((-1) ** ell)
            shell_terms += 1

    print(f"PASS: {pairs} homogeneous pairs; {log_checks} indicial log coefficients; "
          f"{truncations} finite truncation bounds (exact integer arithmetic).")
    print("Scope: algebraic regression only; no profile, remainder, pressure, or PDE certificate verified.")


if __name__ == "__main__":
    main()

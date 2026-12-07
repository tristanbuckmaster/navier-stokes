#!/usr/bin/env python3
"""Exact parity/indicial checks for homogeneous DSS pressure resonances.

Checks the algebra over a broad finite index range. This does not establish
that any candidate profile has the assumed expansion or remainder bounds.
"""
from fractions import Fraction as Q


def parity(order: int) -> int:
    return -1 if order % 2 else 1


def laplace_indicial(alpha: Q, ell: int) -> Q:
    return alpha * (alpha + 1) - ell * (ell + 1)


def main() -> None:
    checked = 0
    # Every pair contributes a source of degree -(j+k+2). Its only
    # possible decaying harmonic resonance has ell=j+k-1.
    for j in range(1, 257):
        for k in range(1, 257):
            ell = j + k - 1
            alpha = Q(-(j + k))
            assert laplace_indicial(alpha, ell) == 0
            source_parity = parity(j) * parity(k)
            harmonic_parity = parity(ell)
            assert source_parity == -harmonic_parity
            checked += 1

    assert checked == 256 * 256

    # Check all decaying harmonic indicial roots through degree 256 and
    # their logarithmic Laplacian coefficients.
    for ell in range(257):
        alpha = Q(-ell - 1)
        assert laplace_indicial(alpha, ell) == 0
        assert 2 * alpha + 1 == -(2 * ell + 1)

    # Leading U_1 x U_1 term: even source cannot project onto odd Y_1.
    assert parity(1) * parity(1) == 1
    assert parity(1) == -1

    print(f"PASS: {checked} homogeneous-pair resonance parity selections")
    print("PASS: 257 decaying spherical indicial/logarithm coefficients")
    print("SCOPE: finite-index algebra only; no profile or pressure remainder is certified")


if __name__ == "__main__":
    main()

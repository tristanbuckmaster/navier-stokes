#!/usr/bin/env python3
"""Exhaustive exact-integer check of finite-order DSS pressure parity selection.

For U_j(-x)=(-1)^j U_j(x), the resonant pressure degree is ell=j+k-1.
The double-divergence source has parity (-1)^(j+k), opposite to Y_ell.
This verifies the index/parity algebra for a finite exhaustive range; it does
not establish that any candidate profile has this expansion or remainder.
"""


def sign_parity(n: int) -> int:
    return -1 if n & 1 else 1


def main() -> None:
    checked_pairs = 0
    for j in range(1, 257):
        for k in range(1, 257):
            ell = j + k - 1
            source_parity = sign_parity(j) * sign_parity(k)
            harmonic_parity = sign_parity(ell)
            assert source_parity == -harmonic_parity, (j, k, ell)
            # Pressure homogeneity -(j+k) equals the decaying harmonic root.
            alpha = -(j + k)
            assert alpha == -(ell + 1)
            # The resonant source degree is two below the pressure degree.
            assert alpha - 2 == -(ell + 3)
            checked_pairs += 1

    checked_indicial = 0
    for ell in range(257):
        alpha = -(ell + 1)
        laplace_indicial = alpha * (alpha + 1) - ell * (ell + 1)
        assert laplace_indicial == 0
        log_coefficient = 2 * alpha + 1
        assert log_coefficient == -(2 * ell + 1)
        assert log_coefficient != 0
        checked_indicial += 1

    assert checked_pairs == 65_536
    assert checked_indicial == 257
    print(f"PASS: {checked_pairs} homogeneous cross-source pairs")
    print(f"PASS: {checked_indicial} decaying harmonic indicial/log coefficients")
    print("SCOPE: finite-order algebraic parity obstruction only; no PDE profile or blow-up is certified")


if __name__ == "__main__":
    main()

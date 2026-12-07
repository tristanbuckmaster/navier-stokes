#!/usr/bin/env python3
"""Exact-index regression for rotating-DSS parity selection."""
def main() -> None:
    pairs = 0
    for j in range(1, 513):
        for k in range(1, 513):
            ell = j + k - 1
            assert -(j + k + 2) == -(ell + 3)
            assert (-1) ** (j + k) == -((-1) ** ell)
            # Orthogonal coordinate changes commute with inversion:
            # Q^T(-omega) = -(Q^T omega); this sign identity is exact.
            pairs += 1
    print(f"PASS: {pairs} rotating-DSS homogeneous pairs; parity and resonance indices exact.")
    print("Scope: algebraic regression only; no Q, profile, summability bound, or PDE verified.")

if __name__ == "__main__":
    main()

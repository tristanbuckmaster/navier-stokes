#!/usr/bin/env python3
"""Exact index/parity and remainder-order regression for finite-jet DSS pressure."""
from fractions import Fraction


def parity(n: int) -> int:
    return -1 if n & 1 else 1


def main() -> None:
    checked = 0
    for N in range(1, 65):
        for j in range(1, N + 1):
            for k in range(1, N + 1):
                if j + k > N + 1:
                    continue
                ell = j + k - 1
                source = parity(j) * parity(k)
                harmonic = parity(ell)
                assert source == -harmonic
                # Every U_a * R_N cross term, including the slowest a=1,
                # is at least one radial power smaller than this resonance.
                resonant_exponent = j + k + 2
                for a in range(1, N + 1):
                    remainder_exponent = a + N + 3
                    assert remainder_exponent >= resonant_exponent + 1
                # R_N squared is also strictly beyond all listed orders.
                square_exponent = 2 * N + 4
                assert square_exponent >= resonant_exponent + 1
                checked += 1

    # Verify the borderline total-order gate: j+k=N+1 is still separated
    # by exactly one power for the worst cross term a=1.
    for N in range(1, 65):
        assert (1 + N + 3) - ((N + 1) + 2) == 1

    print(f"PASS: {checked} finite-jet resonant pairs through N=64")
    print("PASS: all retained-remainder terms are at least one power lower")
    print("SCOPE: algebraic scaling/parity regression only; no PDE profile is certified")


if __name__ == "__main__":
    main()

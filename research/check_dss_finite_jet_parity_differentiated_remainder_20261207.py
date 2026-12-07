#!/usr/bin/env python3
"""Exact exponent/parity regression for the finite-jet pressure lemma.

This checks index arithmetic and the worst-case differentiated remainder
orders. It is not a numerical PDE or profile verification.
"""

def parity(n: int) -> int:
    return -1 if n & 1 else 1


def main() -> None:
    pairs = 0
    remainder_checks = 0
    for N in range(1, 129):
        for j in range(1, N + 1):
            for k in range(1, N + 1):
                ell = j + k - 1
                assert parity(j) * parity(k) == -parity(ell)
                source_power = j + k + 2
                resonance_power = ell + 3
                assert source_power == resonance_power
                pairs += 1

                # U_j * R_N after two derivatives.
                cross_power = j + N + 3
                assert cross_power >= N + 4
                # R_N squared after two derivatives.
                square_power = 2 * N + 4
                assert square_power >= N + 4
                # First omitted homogeneous pair has j+k=N+2.
                omitted_power = N + 4
                assert omitted_power >= N + 4
                remainder_checks += 3

    print(f"PASS: {pairs} retained homogeneous pairs through N=128")
    print(f"PASS: {remainder_checks} differentiated-remainder exponent checks")
    print("SCOPE: algebraic asymptotic bookkeeping only; no profile is certified")


if __name__ == "__main__":
    main()

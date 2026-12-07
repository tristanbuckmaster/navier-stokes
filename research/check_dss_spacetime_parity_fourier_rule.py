#!/usr/bin/env python3
"""Exact integer check for the DSS space-time parity resonance rule.

This checks the parity bookkeeping only. It does not verify a profile,
Fourier convergence, pressure reconstruction, or a Navier-Stokes solution.
"""
from __future__ import annotations


def source_parity(m: int, n: int) -> int:
    """Parity sign of the double-divergence quadratic source."""
    return -1 if (m + n) % 2 else 1


def resonant_harmonic_parity(j: int, k: int) -> int:
    """Parity sign of the degree ell=j+k-1 spherical harmonic."""
    ell = j + k - 1
    return -1 if ell % 2 else 1


def resonance_forced_to_vanish(j: int, k: int, m: int, n: int) -> bool:
    return source_parity(m, n) != resonant_harmonic_parity(j, k)


def main() -> None:
    checked = 0
    vanished = 0
    allowed = 0
    for j in range(1, 17):
        for k in range(1, 17):
            for m in range(-4, 5):
                for n in range(-4, 5):
                    got = resonance_forced_to_vanish(j, k, m, n)
                    expected = ((m + n) - (j + k - 1)) % 2 != 0
                    assert got == expected
                    checked += 1
                    vanished += int(got)
                    allowed += int(not got)
    # Time-average m+n=0: leading (j,k)=(1,1) is excluded.
    assert resonance_forced_to_vanish(1, 1, 0, 0)
    # A parity-allowed example exists: (j,k,m,n)=(1,2,0,0).
    assert not resonance_forced_to_vanish(1, 2, 0, 0)
    print(f"PASS: {checked} exact parity cases; vanish={vanished}; allowed={allowed}")


if __name__ == "__main__":
    main()

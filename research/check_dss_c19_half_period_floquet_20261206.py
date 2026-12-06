#!/usr/bin/env python3
"""Exact integer regression for the C19/half-period DSS Floquet reduction.

This checks symmetry congruences and the diagonal multiplier only. It does
not validate an upstream profile, certificate, or full linearized operator.
"""
from math import gcd


def main() -> None:
    # Full S-periodicity plus two relative half-period returns gives
    # U_(2*pi/19) W = W. On angular weight n this is exp(2*pi*i*n/19)=1,
    # hence n is a multiple of 19. Check the exact integer congruence.
    for n in range(-1000, 1001):
        c19_allowed = (n % 19 == 0)
        full_period_compatible = ((2 * n) % 38 == 0)
        assert c19_allowed == full_period_compatible
        assert c19_allowed == (n == 19 * (n // 19))
    print("PASS: full-period/relative-return compatibility forces n=19*j")

    # Let q be the co-moving half-period temporal index and j the C19
    # angular index. The fixed-frame full-period index is m=2*q+j.
    # The half-period condition m == j (mod 2) is automatic; it does not
    # impose the spurious additional restriction q == j (mod 2).
    for j in range(-100, 101):
        for q in range(-100, 101):
            m = 2 * q + j
            assert (m - j) % 2 == 0
            assert (-1) ** m == (-1) ** j
    assert (0 - 1) % 2 != 0
    assert (2 * 0 + 1 - 1) % 2 == 0
    assert (2 * 1 + 0 - 0) % 2 == 0
    print("PASS: m=2*q+j gives the exact half-period parity")

    # D=partial_s+Omega*A has multiplier i*(2*pi/S)*(2*q+j).
    # Its resonances are exactly j even and q=-j/2.
    for j in range(-200, 201):
        for q in range(-200, 201):
            numerator = 2 * q + j
            resonant = (numerator == 0)
            expected = (j % 2 == 0 and q == -(j // 2))
            assert resonant == expected
            if not resonant:
                assert abs(numerator) >= 1
    print("PASS: exact resonant set and global nonresonant gap 2*pi/S")

    # For a stationary fixed-frame leading coefficient m=0, the relative
    # half-period return requires j even, hence n=19*j is divisible by 38.
    for j in range(-200, 201):
        stationary_allowed = (j % 2 == 0)
        assert stationary_allowed == ((19 * j) % 38 == 0)
    print("PASS: stationary leading sector has angular weights n in 38*Z")

    # Formal multiplier comparison only: if arbitrary n were allowed,
    # the integer numerator would be 38*q+n. Under the exact profile
    # symmetries, however, n=19*j is already forced by the previous test.
    # These gcds are algebraic diagnostics, not two admissible profile spaces.
    unrestricted_formal_gap = gcd(38, 1)
    compatible_gap_numerator = gcd(38, 19)
    assert unrestricted_formal_gap == 1
    assert compatible_gap_numerator == 19
    print("PASS: formal unrestricted/compatible integer-lattice gcds")

    # Resolve the nonresonant gap by angular parity. Odd j gives odd m,
    # so min |m|=1. Even j gives even m; after removing m=0, min |m|=2.
    for j in range(-200, 201):
        values = [2 * q + j for q in range(-200, 201)]
        nonzero = [abs(value) for value in values if value != 0]
        if j % 2:
            assert min(nonzero) == 1
        else:
            assert min(nonzero) == 2
    print("PASS: sharp parity-sector gaps: odd j -> 2*pi/S; even j -> 4*pi/S")

    # The co-moving reflection is (q,j)->(q+j,-j). It preserves m and
    # is an involution; it therefore preserves the resonant set and gap.
    for j in range(-100, 101):
        for q in range(-100, 101):
            m = 2 * q + j
            q_reflected, j_reflected = q + j, -j
            m_reflected = 2 * q_reflected + j_reflected
            assert m_reflected == m
            assert (m == 0) == (m_reflected == 0)
            assert (q_reflected + j_reflected, -j_reflected) == (q, j)
            assert (m_reflected - j_reflected) % 2 == 0
    print("PASS: reflection pairing preserves fixed-frame Floquet index")

    # Exact integer minima give the sharp L2 inverse multiplier constants
    # S/(2*pi) on odd j and S/(4*pi) on even nonresonant j.
    odd_sector_min = min(
        abs(2 * q + j)
        for j in range(-101, 102, 2)
        for q in range(-101, 102)
        if 2 * q + j != 0
    )
    even_sector_min = min(
        abs(2 * q + j)
        for j in range(-100, 101, 2)
        for q in range(-101, 102)
        if 2 * q + j != 0
    )
    assert odd_sector_min == 1
    assert even_sector_min == 2
    print("PASS: sharp parity-sector inverse denominator bounds")


if __name__ == "__main__":
    main()

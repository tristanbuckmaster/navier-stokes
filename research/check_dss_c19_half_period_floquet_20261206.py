#!/usr/bin/env python3
"""Exact integer regression for the C19/half-period DSS Floquet reduction."""
from math import gcd


def main() -> None:
    # C19 invariance permits exactly the angular weights n=19*j.
    for n in range(-1000, 1001):
        c19_allowed = (n % 19 == 0)
        assert c19_allowed == (n == 19 * (n // 19))
    print("PASS: C19 angular selection n=19*j")

    # Let q be the co-moving half-period temporal index and j the C19
    # angular index. The fixed-frame full-period index is m = 2*q + j.
    # Half-period return requires m == j (mod 2), which is automatic;
    # it does NOT impose q == j (mod 2).
    for j in range(-100, 101):
        for q in range(-100, 101):
            m = 2 * q + j
            assert (m - j) % 2 == 0
    # Explicitly reject the spurious q == j parity restriction:
    # (q,j)=(0,1) and (1,0) are both valid half-period modes.
    assert (2 * 0 + 1 - 1) % 2 == 0
    assert (2 * 1 + 0 - 0) % 2 == 0
    assert (0 - 1) % 2 != 0
    print("PASS: half-period return m=2*q+j; no extra q-j parity restriction")

    # In the S/2 co-moving frame, omega = (2*pi/S)*(2*q+j).
    # Its only resonances are j even, q=-j/2; all other modes
    # have |omega| >= 2*pi/S.
    for j in range(-200, 201):
        for q in range(-200, 201):
            numerator = 2 * q + j
            resonant = (numerator == 0)
            expected = (j % 2 == 0 and q == -(j // 2))
            assert resonant == expected
            if not resonant:
                assert abs(numerator) >= 1
    print("PASS: exact resonant set and nonresonant gap 2*pi/S")

    # For a stationary fixed-frame leading coefficient m=0, compatibility
    # forces j even, hence n=19*j is divisible by 38.
    for j in range(-200, 201):
        stationary_allowed = (j % 2 == 0)
        assert stationary_allowed == (19 * j % 38 == 0)
    print("PASS: stationary leading tail lies in weights n=38*m")

    # Without C19, the half-period return has frequencies
    # (2*pi/(19*S))*(38*q+n), n in Z. With C19, n=19*j and
    # the numerator is 19*(2*q+j); gcds give the exact gap ratio.
    unrestricted_min_numerator = gcd(38, 1)
    restricted_min_numerator = gcd(38, 19)
    assert unrestricted_min_numerator == 1
    assert restricted_min_numerator == 19
    assert restricted_min_numerator == 19 * unrestricted_min_numerator
    print("PASS: C19 restriction sharpens the reduced Floquet gap by 19")

    # Resolve the nonresonant gap by angular parity.
    for j in range(-200, 201):
        values = [2 * q + j for q in range(-200, 201)]
        nonzero = [abs(value) for value in values if value != 0]
        if j % 2:
            assert min(nonzero) == 1
        else:
            assert min(nonzero) == 2
    print("PASS: parity-resolved gaps: odd j -> 2*pi/S; even j -> 4*pi/S")

    # The reflection involution in the co-moving frame is
    # (q,j) -> (q+j,-j). It preserves the fixed-frame index m.
    for j in range(-100, 101):
        for q in range(-100, 101):
            m = 2 * q + j
            q_reflected, j_reflected = q + j, -j
            m_reflected = 2 * q_reflected + j_reflected
            assert m_reflected == m
            assert (m == 0) == (m_reflected == 0)
            assert (q_reflected + j_reflected, -j_reflected) == (q, j)
            assert (m - j) % 2 == 0
    print("PASS: co-moving reflection is an involution and preserves Floquet index")

    # Check the sharp inverse multiplier denominators on both nonresonant
    # parity sectors, normalized by 2*pi/S.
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

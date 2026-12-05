#!/usr/bin/env python3
"""Exact-rational checks for the Betchov compressive-strain peak floor."""

from fractions import Fraction as F


def check_spectrum(a: int, b: int) -> None:
    c = -a - b
    assert a >= b >= c
    trace_cube = a**3 + b**3 + c**3
    norm_sq = a*a + b*b + c*c
    compression = max(0, -c)
    gap = F(compression * norm_sq, 2) + trace_cube
    assert gap >= 0
    if b > 0:
        assert compression == a + b
        assert gap == (a + b) * (a - b) ** 2
    else:
        assert -trace_cube <= 0


def main() -> None:
    # Exhaust a finite exact-rational family of ordered trace-free spectra.
    for a in range(1, 80):
        for b in range(-(a // 2), a + 1):
            check_spectrum(a, b)

    # Equality at the sharp spectrum (a,a,-2a).
    for a in range(1, 80):
        check_spectrum(a, a)
        c = -2 * a
        trace_cube = a**3 + a**3 + c**3
        norm_sq = a*a + a*a + c*c
        compression = -c
        assert F(compression * norm_sq, 2) + trace_cube == 0

    # The profile coefficient is 3/4 + 3 nu A/B, exactly twice
    # the existing positive-principal-strain numerical floor.
    for ratio in (F(0), F(1, 100), F(1, 4), F(1, 2), F(1), F(10)):
        compression_floor = F(3, 4) + 3 * ratio
        positive_strain_floor = F(3, 8) + F(3, 2) * ratio
        assert compression_floor == 2 * positive_strain_floor
        assert compression_floor >= F(3, 4)

    print(
        "PASS: exact trace-free eigenvalue inequality, sharp equality family, "
        "and compressive-strain profile constants"
    )


if __name__ == "__main__":
    main()

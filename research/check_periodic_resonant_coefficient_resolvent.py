#!/usr/bin/env python3
"""Exact-rational Fourier checks for the periodic resonant resolvent.

Checks (d/ds - 1)^(-1) on integer Fourier modes. This is algebraic
verification only; it does not test a Navier-Stokes profile.
"""
from fractions import Fraction as F


def cmul(z: tuple[F, F], w: tuple[F, F]) -> tuple[F, F]:
    return (z[0] * w[0] - z[1] * w[1],
            z[0] * w[1] + z[1] * w[0])


for mode in range(33):
    denominator = 1 + mode * mode
    # 1 / (i*mode - 1) = (-1 - i*mode) / (1 + mode^2).
    multiplier = (F(-1, denominator), F(-mode, denominator))
    lhs = cmul((F(-1), F(mode)), multiplier)
    assert lhs == (F(1), F(0))

    norm_squared = multiplier[0] ** 2 + multiplier[1] ** 2
    assert norm_squared == F(1, denominator)
    assert norm_squared <= 1

    if mode == 0:
        assert multiplier == (F(-1), F(0))

print("PASS: (i*n - 1)^(-1) exact for Fourier modes n=0..32")
print("PASS: resolvent multiplier norm is 1/sqrt(1+n^2) <= 1")
print("PASS: zero mode gives mean(C) = -mean(F)")
print("SCOPE: Fourier multiplier algebra only; no PDE or profile certificate")

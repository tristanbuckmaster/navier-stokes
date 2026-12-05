#!/usr/bin/env python3
"""Exact-rational checks for the higher-order periodic coefficient resolvent."""
from fractions import Fraction as F


def cmul(z: tuple[F, F], w: tuple[F, F]) -> tuple[F, F]:
    return (z[0] * w[0] - z[1] * w[1],
            z[0] * w[1] + z[1] * w[0])


for order in range(2, 17):
    lam = F(order - 1, 2)
    for mode in range(33):
        denominator = lam * lam + mode * mode
        multiplier = (-lam / denominator, F(-mode) / denominator)
        lhs = cmul((-lam, F(mode)), multiplier)
        assert lhs == (F(1), F(0))

        norm_squared = multiplier[0] ** 2 + multiplier[1] ** 2
        assert norm_squared == 1 / denominator
        assert norm_squared <= 1 / (lam * lam)

        if mode == 0:
            assert multiplier == (-1 / lam, F(0))

print("PASS: exact Fourier resolvents for orders m=2..16 and modes n=0..32")
print("PASS: multiplier norm <= 2/(m-1)")
print("SCOPE: scalar periodic-resolvent algebra only; no PDE/profile certificate")

#!/usr/bin/env python3
"""Numerical regression illustration for an unbounded o(R) energy remainder.

Uses the divergence-free tail g(r) = r^-1(1 + 1/log(r)).
The angular integral is an irrelevant positive constant, so only the radial
factor is evaluated. This script illustrates, but does not prove, the asymptotic.
"""
from math import log


def radial_energy(R: float, n: int = 1_000_000) -> float:
    if R <= 3.0 or n <= 0:
        raise ValueError("R must exceed 3 and n must be positive")
    # Midpoint quadrature for r^2*g(r)^2 = (1 + 1/log r)^2.
    lo, hi = 3.0, R
    h = (hi - lo) / n
    return h * sum((1.0 + 1.0 / log(lo + (i + 0.5) * h)) ** 2
                   for i in range(n))


def main() -> None:
    values = []
    for radius in (1e3, 1e4, 1e5):
        total = radial_energy(radius, n=200_000)
        leading = radius - 3.0
        excess = total - leading
        values.append((radius, total, excess, excess / radius))
    for radius, total, excess, ratio in values:
        print(f"R={radius:.0f} energy={total:.8g} excess={excess:.8g} excess/R={ratio:.8g}")
    assert values[-1][2] > values[0][2]
    assert values[-1][3] < values[0][3]


if __name__ == "__main__":
    main()

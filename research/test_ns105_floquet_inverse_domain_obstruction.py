#!/usr/bin/env python3
"""Exact-rational finite truncations for the NS-105 Floquet inverse obstruction."""
from fractions import Fraction as F


def verify(max_n: int = 256) -> None:
    for n in (1, 2, 4, 8, 16, 32, 64, 128, 256):
        h2 = sum((F(1, 4**j) for j in range(1, n + 1)), F(0))
        q2 = sum((F(1, 1) / (1 + F(1, 4**j)) for j in range(1, n + 1)), F(0))
        q1_2 = sum((F(1, 4**j) / (1 + F(1, 4**j)) for j in range(1, n + 1)), F(0))
        q2_2 = sum((F(1, 16**j) / (1 + F(1, 4**j)) for j in range(1, n + 1)), F(0))
        assert h2 < F(1, 3)
        assert q2 >= F(n, 2)
        assert q1_2 < F(1, 3)
        assert q2_2 < F(1, 15)
    # Monotone lower bound demonstrates divergence of ||Q_N||^2.
    q2_256 = sum((F(1, 1) / (1 + F(1, 4**j)) for j in range(1, max_n + 1)), F(0))
    assert q2_256 >= F(max_n, 2)
    print("PASS: forcing L2 norms uniformly bounded by 1/sqrt(3)")
    print("PASS: inverse L2 squared norm grows at least N/2")
    print("PASS: first- and second-derivative norms uniformly bounded")
    print("Scope: exact rational finite truncations; infinite divergence follows from the analytic lower bound")


if __name__ == "__main__":
    verify()

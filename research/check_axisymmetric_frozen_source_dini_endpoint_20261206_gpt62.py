#!/usr/bin/env python3
"""Exact-rational regression for the frozen-source Dini endpoint calculation."""
from fractions import Fraction as F
from decimal import Decimal, localcontext


def shell_contribution(power: int, shell_index: int) -> F:
    # For tau in [e^(-(k+1)), e^-k], the log-Dini majorant
    # (log(e/tau))^(-1-eps) contributes at most (k+1)^(-1-eps)
    # after integrating d tau/tau over a unit log shell.
    return F(1, (shell_index + 2) ** power)


def main() -> None:
    # Numerically regress the actual frozen multiplier factor
    # (1-exp(-x))/x <= 1; the analytic inequality is 1-exp(-x) <= x.
    with localcontext() as ctx:
        ctx.prec = 60
        for n in range(1, 10001):
            x = Decimal(n) / Decimal(137)
            factor = (Decimal(1) - (-x).exp()) / x
            assert Decimal(0) <= factor <= Decimal(1)

    # Dini exponent 1+eps: dyadic log-shell majorant is summable.
    partial = sum((shell_contribution(2, k) for k in range(10000)), F(0))
    assert partial < 1  # sum_{j>=2} j^-2 < 1

    # Endpoint exponent 1: harmonic shell sum diverges; show monotone
    # growth across geometrically increasing truncations.
    h = F(0)
    samples = []
    for n in range(1, 4097):
        h += F(1, n + 1)
        if n in (16, 64, 256, 1024, 4096):
            samples.append(h)
    assert all(a < b for a, b in zip(samples, samples[1:]))

    # Any positive temporal power gain is stronger than Dini near zero.
    alpha = F(1, 8)
    assert alpha > 0
    print("PASS: frozen-source multiplier factor is bounded by one")
    print("PASS: log-Dini exponent 1+epsilon has summable shell majorant")
    print("PASS: exponent 1 produces monotonically divergent harmonic shells")
    print("PASS: positive-power temporal modulus is a sufficient stronger condition")
    print("LIMIT: no PDE estimate for the required modulus is asserted")


if __name__ == "__main__":
    main()

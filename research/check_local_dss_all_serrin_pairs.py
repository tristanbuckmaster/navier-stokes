#!/usr/bin/env python3
"""Exact-rational exponent checks for the DSS Serrin-ray corollary.

The input is the conditional local L6 lower bound on repeated logarithmic
time bands. This checks exponents only; it does not verify the profile,
transfer estimate, or PDE solution.
"""
from fractions import Fraction as F


def serrin_exponents(p: F) -> tuple[F, F, F]:
    if p < 6:
        raise ValueError("this L6-to-Lp lower-bound argument requires p >= 6")
    q = 2 * p / (p - 3)
    lp_amplitude = -F(1, 2) + F(3, 2) / p
    integral_exponent = q * lp_amplitude + 1
    return q, lp_amplitude, integral_exponent


def main() -> None:
    cases = (F(6), F(8), F(12), F(24), F(100), F(1000))
    for p in cases:
        q, amplitude, exponent = serrin_exponents(p)
        assert 2 / q + 3 / p == 1
        assert exponent == 0
        print(f"p={p}, q={q}, Lp amplitude={amplitude}, band exponent={exponent}")

    # Endpoint p=infinity: L-infinity amplitude is tau^(-1/2),
    # and q=2 makes q*amplitude_exponent + dt_exponent = 0.
    assert 2 * F(-1, 2) + 1 == 0

    try:
        serrin_exponents(F(5))
    except ValueError:
        pass
    else:
        raise AssertionError("p<6 must be rejected: Holder gives no Lp lower bound")

    print("PASS: every tested finite Serrin exponent p>=6 has a scale-invariant band integral")
    print("PASS: endpoint L-infinity time exponent is scale-invariant (no endpoint criterion asserted)")


if __name__ == "__main__":
    main()

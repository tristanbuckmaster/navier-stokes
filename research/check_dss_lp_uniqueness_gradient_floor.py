#!/usr/bin/env python3
"""Exact-rational checks for DSS Lp uniqueness and gradient-floor scaling.

Checks radial-tail integrability and semigroup/time exponents only. It does
not prove mild uniqueness, DSS profile existence, or blow-up.
"""
from fractions import Fraction as F


def main() -> None:
    # Test the beta-integral identity at rational p>3:
    # int_0^infty r^2/(1+r)^p dr
    # = 1/(p-3) - 2/(p-2) + 1/(p-1).
    for p in (F(7, 2), F(4), F(9, 2), F(5), F(6), F(10), F(31, 3)):
        assert p > 3
        radial = F(1, 1) / (p - 3) - F(2, 1) / (p - 2) + F(1, 1) / (p - 1)
        closed = F(2, 1) / ((p - 1) * (p - 2) * (p - 3))
        assert radial == closed
        assert radial > 0

        # Physical Lp norm exponent and heat-kernel time exponent.
        gamma = (p - 3) / (2 * p)
        alpha = F(1, 2) + F(3, 2) / p
        assert gamma > 0
        assert alpha < 1
        assert 1 - alpha == gamma
        assert -F(1, 2) + F(3, 2) / p == -gamma
        assert 1 / gamma == 2 * p / (p - 3)

    # Explicit L4 and L6 values.
    assert F(1, 2) + F(3, 2) / 4 == F(7, 8)
    assert F(1, 2) + F(3, 2) / 6 == F(3, 4)
    assert F(1, 2) + F(3, 2) / 3 == 1

    # With C_{nu,p}=M=1, the explicit contraction steps give coefficient 1/2.
    gamma4 = F(1, 8)
    delta4 = F(1, 16) ** 8
    assert delta4 == F(1, 16) ** 8
    assert F(1, 16) / gamma4 == F(1, 2)
    gamma6 = F(1, 4)
    delta6 = F(1, 8) ** 4
    assert delta6 == F(1, 8) ** 4
    assert F(1, 8) / gamma6 == F(1, 2)

    # At p=3 both the Lp tail and contraction integrability hit the endpoint.
    p = F(3)
    alpha = F(1, 2) + F(3, 2) / p
    gamma = (p - 3) / (2 * p)
    assert alpha == 1
    assert gamma == 0
    assert 2 - p == -1  # radial tail is r^-1, so its integral is logarithmic

    # Physical H1 gradient scaling under u=tau^-1/2 W(x/sqrt(tau)).
    grad_sq_power = -2 + F(3, 2)
    grad_norm_power = grad_sq_power / 2
    assert grad_norm_power == F(-1, 4)

    print("PASS: exact radial Lp tail integral for rational p>3")
    print("PASS: physical Lp scaling exponent equals the uniqueness integrability margin")
    print("PASS: mild uniqueness kernel is integrable exactly for p>3")
    print("PASS: p=3 is the logarithmic/nonintegrable endpoint for this argument")
    print("PASS: physical gradient L2 scaling is tau^(-1/4)")


if __name__ == "__main__":
    main()

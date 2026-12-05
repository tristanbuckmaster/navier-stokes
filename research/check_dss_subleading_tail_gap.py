#!/usr/bin/env python3
"""Exact-rational scaling checks for the DSS subleading-tail exponent gap."""

from fractions import Fraction as F


def drift_coefficient(beta: F) -> F:
    """Coefficient of B in the profile drift at spatial order r**(-beta)."""
    return (F(1) - beta) / 2


def amplitude_growth_rate(beta: F) -> F:
    """Growth rate in B_s = growth_rate(beta) * B."""
    return -drift_coefficient(beta)


def leading_residual_relative_power(beta: F) -> F:
    """R**(beta-3): leading r**(-3) residual relative to r**(-beta)."""
    return beta - 3


def classify(beta: F) -> str:
    if beta <= 1:
        return "not a subleading exponent"
    if beta < 3:
        return "homogeneous mode grows; leading residual is lower order"
    if beta == 3:
        return "resonant forced correction"
    return "leading r^-3 residual dominates proposed correction"


def main() -> None:
    for beta in (F(5, 4), F(3, 2), F(2), F(5, 2), F(11, 4)):
        growth = amplitude_growth_rate(beta)
        residual_power = leading_residual_relative_power(beta)
        assert growth > 0
        assert residual_power < 0
        assert classify(beta) == (
            "homogeneous mode grows; leading residual is lower order"
        )
        print(
            f"beta={beta}: growth={growth}, "
            f"relative_residual_power={residual_power}"
        )

    assert amplitude_growth_rate(F(1)) == 0
    assert amplitude_growth_rate(F(3)) == 1
    assert drift_coefficient(F(3)) == -1
    assert leading_residual_relative_power(F(3)) == 0
    assert classify(F(3)) == "resonant forced correction"

    for beta in (F(13, 4), F(7, 2), F(4)):
        assert amplitude_growth_rate(beta) > 0
        assert leading_residual_relative_power(beta) > 0
        assert classify(beta) == (
            "leading r^-3 residual dominates proposed correction"
        )

    # Constant forcing F has the constant relative-periodic solution B=F
    # of B_s - B + F = 0.
    for forcing in (F(-3), F(0), F(1, 2), F(7)):
        B = forcing
        assert F(0) - B + forcing == 0

    print("PASS: exact-rational subleading-tail gap and r^-3 resonance checks")


if __name__ == "__main__":
    main()

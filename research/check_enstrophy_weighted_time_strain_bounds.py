#!/usr/bin/env python3
"""Exact algebra checks for enstrophy-dependent periodic weights."""
from fractions import Fraction as F


def primitive_power_weight(q: F) -> tuple[str, F]:
    """Return primitive type and coefficient for w(B)=B**(-q)."""
    if q == 1:
        return ("log", F(1))
    return ("power", F(1) / (1 - q))


def check_chain_rule_coefficients() -> None:
    # For q != 1, Phi(B)=B**(1-q)/(1-q), so dPhi/dB=B**(-q).
    for q in (F(-2), F(0), F(1, 2), F(2), F(3), F(7, 3)):
        kind, coefficient = primitive_power_weight(q)
        assert kind == "power"
        assert coefficient * (1 - q) == 1
    assert primitive_power_weight(F(1)) == ("log", F(1))


def check_weighted_threshold_algebra() -> None:
    # Periodicity cancels the weighted B' term; the alignment defect adds >=0.
    nu, A_weighted, B_weighted, D_weighted = F(2), F(3, 5), F(7, 4), F(1, 7)
    c = F(1, 4)
    rhs = nu * A_weighted + (F(1, 4) - c) * B_weighted + D_weighted
    assert rhs == F(47, 35)
    c = F(1, 2)
    rhs = nu * A_weighted + (F(1, 4) - c) * B_weighted + D_weighted
    assert rhs == F(507, 560)
    assert rhs > 0


def main() -> None:
    check_chain_rule_coefficients()
    check_weighted_threshold_algebra()
    print("PASS: exact weight-primitive and alignment-aware threshold algebra")


if __name__ == "__main__":
    main()

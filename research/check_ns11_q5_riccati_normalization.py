#!/usr/bin/env python3
"""Exact-rational checks for the Q5 Riccati/Picone master audit."""
from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    # Correct Riccati normalization, checked exactly for two powers.
    for p in (4, 365):
        lam = F(2 * (p - 1), p)
        a, b, source = F(2), F(1, 3), F(1, 5)
        a_prime = a * a + 2 * b * a + source
        L = lam * a
        L_prime = lam * a_prime
        require(
            L_prime - L * L / lam - 2 * b * L == lam * source,
            "Riccati normalization failed",
        )

    # Conditional ODE comparison: exact blow-up-time denominator.
    p = 365
    lam = F(2 * (p - 1), p)
    L0 = F(3, 2)
    horizon = lam / L0
    require(horizon == F(1456, 1095), "Riccati blow-up horizon")

    # A negative source floor gives the threshold L0 > lambda*sqrt(epsilon).
    # Use epsilon=1/16, so its square root is rational.
    epsilon = F(1, 16)
    threshold = lam * F(1, 4)
    require(threshold == F(182, 365), "negative-source threshold")

    # First-passage direction: D' >= 2(p-1)b >= 0 means D(T)-D(s) >= 0.
    p = 365
    b = F(1, 1000)
    dt = F(1, 100)
    increment_lower = 2 * (p - 1) * b * dt
    require(increment_lower > 0, "positive deficit increment")
    require(F(0) + increment_lower > F(0),
            "increasing-deficit endpoint orientation")
    require(not (F(0) - F(253, 20000) >= 0),
            "reversed positive-to-zero endpoints must fail")

    # Exact p=365 Fisher receipt and integrating-factor lower bound.
    D0 = F(253, 20000)
    ell = 1 - D0 / (p - 1)
    require(ell == F(7279747, 7280000), "p365 integrating-factor lower bound")

    # Optimal linear-test energy and exact required signed-source mass.
    interval = F(103, 62500)
    energy = 1 / interval
    require(energy == F(62500, 103), "optimal linear-test energy")
    a_start = F(4, 5)
    negative_mass = F(1, 10)
    source_required = (energy - a_start + negative_mass) / ell - negative_mass
    require(
        source_required == F(4544001306059, 7498139410),
        "p365 required signed-source mass",
    )

    # Picone identity in an exact rational fixture:
    # a(t)=1/(2-t), b=F=0, psi(t)=1-2t on [0,1/2].
    a_start = F(1, 2)
    square_integral = F(9) * (F(2, 3) - F(1, 2))
    test_energy = F(4) * F(1, 2)
    require(square_integral == F(3, 2), "Picone square integral")
    require(a_start + square_integral == test_energy,
            "exact Picone identity")

    # Sharp signed-source lower bound and strict synthetic threshold.
    source_mass = F(3, 10)
    Dminus = F(1, 10)
    weighted_lower = ell * max(F(0), source_mass + Dminus) - Dminus
    require(weighted_lower == ell * F(2, 5) - F(1, 10),
            "signed-source lower bound")
    require(F(4, 5) + weighted_lower > F(1),
            "synthetic E=1 threshold")

    print("PASS: Riccati normalization, first-passage orientation, "
          "p365 exact threshold, Picone identity and signed-source bound")


if __name__ == "__main__":
    main()

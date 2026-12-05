#!/usr/bin/env python3
"""Exact-rational checks for Betchov strain-weighted peak/superlevel bounds.

The continuum Betchov identity and profile integrations by parts are proved
analytically in the companion note; this script checks finite-dimensional
algebra and probability inequalities only.
"""
from fractions import Fraction as F
from itertools import product


def pointwise_cubic_inequality(eigs: tuple[int, int, int]) -> bool:
    if sum(eigs) != 0:
        raise ValueError("eigenvalues must sum to zero")
    lam = max(eigs)
    lhs = -sum(x**3 for x in eigs)
    rhs = lam * sum(x**2 for x in eigs)
    return lhs <= rhs


def strain_weighted_peak_floor(a: F) -> F:
    """m_S = 3/8 + 3a/2, where a=nu*A/B."""
    if not isinstance(a, F) or a <= 0:
        raise ValueError("a must be a positive exact Fraction")
    return F(3, 8) + F(3, 2) * a


def rayleigh_peak_floor(a: F) -> F:
    if not isinstance(a, F) or a <= 0:
        raise ValueError("a must be a positive exact Fraction")
    return F(1, 4) + a


def strain_superlevel_mass_floor(a: F, cap: F, threshold: F) -> F:
    """Lower bound mu_S{lambda>threshold} from mean >= m_S and lambda<=cap."""
    if not isinstance(cap, F) or not isinstance(threshold, F):
        raise ValueError("cap and threshold must be exact Fractions")
    mean_floor = strain_weighted_peak_floor(a)
    if cap < mean_floor:
        raise ValueError("cap contradicts the Betchov strain-weighted mean")
    if threshold < 0 or threshold >= cap:
        raise ValueError("threshold must lie in [0, cap)")
    if threshold >= mean_floor:
        return F(0)
    return (mean_floor - threshold) / (cap - threshold)


def check_superlevel_extremizer(a: F, cap: F, threshold: F) -> None:
    mean_floor = strain_weighted_peak_floor(a)
    p = strain_superlevel_mass_floor(a, cap, threshold)
    mean = p * cap + (1 - p) * threshold
    assert mean == mean_floor
    assert F(0) <= p <= F(1)


def main() -> None:
    checked = 0
    for a, b, c in product(range(-12, 13), repeat=3):
        if a + b + c == 0:
            assert pointwise_cubic_inequality((a, b, c))
            checked += 1

    # Sharp pointwise equality at eigenvalues (1,1,-2).
    assert pointwise_cubic_inequality((1, 1, -2))
    assert -sum(x**3 for x in (1, 1, -2)) == 1 * sum(x**2 for x in (1, 1, -2)) == 6

    for a in (F(1, 10), F(1, 2), F(1), F(7, 3), F(10)):
        new = strain_weighted_peak_floor(a)
        old = rayleigh_peak_floor(a)
        assert new - old == F(1, 8) + a / 2
        assert new > old

    # Example: nu*A/B=1/2 gives new floor 9/8 vs old floor 3/4.
    assert strain_weighted_peak_floor(F(1, 2)) == F(9, 8)
    assert rayleigh_peak_floor(F(1, 2)) == F(3, 4)

    # Exact sharp superlevel extremizers and monotonicity grid.
    for an in range(1, 9):
        aa = F(an, 4)
        mean = strain_weighted_peak_floor(aa)
        for extra in (F(1, 4), F(1), F(3, 2)):
            cap = mean + extra
            for cn in range(0, 9):
                threshold = mean * F(cn, 10)
                if threshold < mean:
                    check_superlevel_extremizer(aa, cap, threshold)
                    p = strain_superlevel_mass_floor(aa, cap, threshold)
                    assert F(0) < p <= F(1)

    # Equality case cap=mean forces all strain-energy measure to the cap.
    m = strain_weighted_peak_floor(F(2, 3))
    assert strain_superlevel_mass_floor(F(2, 3), m, F(0)) == 1

    # A cap below the derived mean is an immediate contradiction.
    try:
        strain_superlevel_mass_floor(F(1, 2), F(1), F(0))
    except ValueError:
        pass
    else:
        raise AssertionError("incompatible strain cap accepted")

    for bad in (F(0), F(-1), F(-1, 2)):
        try:
            strain_weighted_peak_floor(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("nonpositive a accepted")

    print(f"PASS: {checked} exact trace-free eigenvalue triples")
    print("PASS: sharp equality at eigenvalues (1,1,-2)")
    print("PASS: Betchov strain-weighted peak floor strictly improves Rayleigh floor")
    print("PASS: exact-rational strain-energy superlevel bound and extremizer")


if __name__ == "__main__":
    main()

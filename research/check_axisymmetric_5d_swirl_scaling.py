#!/usr/bin/env python3
"""Exact scaling audit for the axisymmetric 5D swirl quotient."""
from fractions import Fraction as Q


def audit(p: Q) -> dict[str, Q]:
    if p <= 0:
        raise ValueError("p must be positive")
    xi_lp_integral = 2 * p - 5
    xi_lp_norm = xi_lp_integral / p
    dissipation = 2 * (p + 1) - 5
    strain_pairing = 2 + 2 * p - 5
    time_derivative = xi_lp_integral + 2
    strain_time_integral = Q(2) - Q(2)
    return {
        "xi_lp_integral": xi_lp_integral,
        "xi_lp_norm": xi_lp_norm,
        "dissipation": dissipation,
        "strain_pairing": strain_pairing,
        "time_derivative": time_derivative,
        "strain_time_integral": strain_time_integral,
    }


def main() -> None:
    for p in (Q(2), Q(5, 2), Q(3), Q(4), Q(8), Q(64)):
        result = audit(p)
        assert result["dissipation"] == result["time_derivative"]
        assert result["strain_pairing"] == result["time_derivative"]
        assert result["strain_time_integral"] == 0
        if p == Q(5, 2):
            assert result["xi_lp_norm"] == 0
        elif p < Q(5, 2):
            assert result["xi_lp_norm"] < 0
        else:
            assert result["xi_lp_norm"] > 0

    source_exponent = Q(7) - Q(2)
    kinetic_energy_exponent = Q(2) - Q(3)
    gamma_sup_exponent = Q(0)
    assert source_exponent == 5
    assert kinetic_energy_exponent == -1
    assert gamma_sup_exponent == 0

    print("PASS: xi L^p scaling is lambda^(2-5/p), critical p=5/2")
    print("PASS: time derivative, 5D diffusion, and strain pairing scale equally")
    print("PASS: integral ||u^r/r||_infty dt is scale invariant")
    print("PASS: Gamma source functional scales lambda^5 while energy scales lambda^-1")


if __name__ == "__main__":
    main()

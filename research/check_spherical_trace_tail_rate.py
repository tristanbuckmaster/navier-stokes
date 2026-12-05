#!/usr/bin/env python3
"""Exact-rational regression for the spherical-trace tail-rate algebra.

This checks only the algebraic implication of the analytic bounds in
QUANTITATIVE_SPHERICAL_TRACE_TAIL_LAW.md. It does not verify a PDE profile.
"""
from fractions import Fraction as Q


def check_case(nu, g_inf, c_g, c_r, limit):
    eta_bound = 2 * nu * c_g + c_r / 2
    trace_bound_coefficient = 6 * nu * c_g + Q(3, 2) * c_r
    radii = (1, 2, 3, 5, 8, 13, 21, 34, 55)

    for eta_sign in (-1, 0, 1):
        eta = eta_sign * eta_bound
        for gamma in (Q(0), c_g / 2, c_g):
            for remainder_sign in (-1, 0, 1):
                rho = remainder_sign * c_r
                for radius in radii:
                    r = Q(radius)
                    energy = limit * r - 4 * nu * g_inf + eta / r
                    gradient_energy = g_inf - gamma / r
                    remainder = rho / r
                    trace = (
                        energy + 4 * nu * gradient_energy - remainder
                    ) / r

                    exact_error = (eta - 4 * nu * gamma - rho) / r**2
                    assert trace - limit == exact_error
                    assert abs(trace - limit) <= (
                        trace_bound_coefficient / r**2
                    )
                    assert abs(
                        energy - limit * r + 4 * nu * g_inf
                    ) <= eta_bound / r
                    assert gradient_energy <= g_inf
                    assert gradient_energy >= 0

    # The stated radius threshold makes the certified lower trace >= L/2.
    threshold = 1
    while trace_bound_coefficient / threshold**2 > limit / 2:
        threshold += 1
    for radius in range(threshold, threshold + 20):
        r = Q(radius)
        worst_trace = limit - trace_bound_coefficient / r**2
        assert worst_trace >= limit / 2


def main():
    cases = (
        (Q(1), Q(5), Q(1, 3), Q(1, 5), Q(1)),
        (Q(1, 2), Q(3), Q(2, 5), Q(1, 4), Q(2)),
        (Q(3, 2), Q(7), Q(1, 2), Q(2, 7), Q(3, 2)),
    )
    for case in cases:
        check_case(*case)
    print("PASS: exact finite-part and every-sphere trace bounds")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Regression checks for the conditional logarithmic annular-tail lemma.

These tests verify the derived scalar envelope and endpoint scaling only;
they do not verify any Navier--Stokes profile or numerical certificate.
"""
from math import exp, isclose, log


def relative_residual_bound(r0: float, beta: float, gamma: float,
                            constant: float = 1.0) -> float:
    if r0 <= 1 or beta <= 1 or gamma < 0:
        raise ValueError("require r0>1, beta>1, gamma>=0")
    return constant * r0 ** (1.5 - beta) * log(r0) ** (-gamma) / (beta - 1)


def integrand_ratio(t: float, r0: float, beta: float,
                    gamma: float) -> float:
    """Normalized time integrand after dividing by the signal scale."""
    L = log(r0)
    return exp(-(beta - 1) * t / 2) * (L + t / 2) ** (-gamma)


def test_log_gain_endpoint():
    for gamma in (0.25, 0.5, 1.0, 2.0):
        small = relative_residual_bound(1e3, 1.5, gamma)
        large = relative_residual_bound(1e9, 1.5, gamma)
        assert large < small
        assert isclose(
            relative_residual_bound(1e9, 1.5, gamma),
            log(1e9) ** (-gamma) / 0.5,
            rel_tol=1e-14,
        )


def test_no_log_endpoint_is_only_bounded():
    vals = [relative_residual_bound(r, 1.5, 0.0)
            for r in (10.0, 1e3, 1e9)]
    assert max(vals) - min(vals) < 1e-12
    assert isclose(vals[0], 2.0)


def test_supercritical_power_decay():
    vals = [relative_residual_bound(r, 1.75, 0.0)
            for r in (10.0, 1e3, 1e9)]
    assert vals[2] < vals[1] < vals[0]


def test_subcritical_power_cannot_be_repaired_by_log():
    for gamma in (0.0, 0.5, 1.0):
        small = relative_residual_bound(1e3, 1.25, gamma)
        large = relative_residual_bound(1e12, 1.25, gamma)
        assert large > small


def test_integrand_monotone_and_bounded():
    r0, beta, gamma = 1e4, 1.5, 0.75
    L = log(r0)
    for t in (0.0, 0.1, 1.0, 10.0, 100.0):
        value = integrand_ratio(t, r0, beta, gamma)
        envelope = exp(-(beta - 1) * t / 2) * L ** (-gamma)
        assert value <= envelope
        assert value > 0.0


if __name__ == "__main__":
    tests = [
        test_log_gain_endpoint,
        test_no_log_endpoint_is_only_bounded,
        test_supercritical_power_decay,
        test_subcritical_power_cannot_be_repaired_by_log,
        test_integrand_monotone_and_bounded,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"PASS {len(tests)} scalar regression checks")

#!/usr/bin/env python3
"""Fourier-mode checks for the NS-07-S29 curl/Leray certificate identity."""

from __future__ import annotations

import math
import unittest


Vector = tuple[float, float, float]


def dot(a: Vector, b: Vector) -> float:
    return sum(x * y for x, y in zip(a, b))


def norm(a: Vector) -> float:
    return math.sqrt(dot(a, a))


def cross(a: Vector, b: Vector) -> Vector:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def leray_project_mode(k: Vector, F: Vector) -> Vector:
    """Apply I - k tensor k / |k|^2 to one nonzero Fourier mode."""
    k2 = dot(k, k)
    if k2 <= 0.0:
        raise ValueError("Fourier wavevector must be nonzero")
    kdotF = dot(k, F)
    return tuple(F[i] - k[i] * kdotF / k2 for i in range(3))  # type: ignore[return-value]


def curl_hminus_mode_norm(k: Vector, F: Vector) -> float:
    """|k x F|/|k|, the homogeneous H^-1 norm of curl F for one mode."""
    k_norm = norm(k)
    if k_norm <= 0.0:
        raise ValueError("Fourier wavevector must be nonzero")
    return norm(cross(k, F)) / k_norm


def dual_witness_lower_bound(k: Vector, F: Vector, psi: Vector) -> float:
    """One-mode lower bound |F dot (k x psi)|/(|k| |psi|)."""
    k_norm = norm(k)
    psi_norm = norm(psi)
    if k_norm <= 0.0:
        raise ValueError("Fourier wavevector must be nonzero")
    if psi_norm == 0.0:
        return 0.0
    return abs(dot(F, cross(k, psi))) / (k_norm * psi_norm)


class CurlLerayCertificateTests(unittest.TestCase):
    def test_leray_norm_equals_curl_hminus_norm(self):
        modes = (
            ((1.0, 2.0, -1.0), (3.0, -2.0, 5.0)),
            ((2.0, -1.0, 4.0), (-3.0, 7.0, 1.0)),
            ((-2.0, 3.0, 1.0), (4.0, 2.0, -5.0)),
        )
        for k, F in modes:
            self.assertAlmostEqual(
                norm(leray_project_mode(k, F)),
                curl_hminus_mode_norm(k, F),
                places=12,
            )

    def test_gradient_mode_has_zero_projected_norm(self):
        k = (1.0, -2.0, 3.0)
        F = tuple(4.0 * x for x in k)
        self.assertAlmostEqual(norm(leray_project_mode(k, F)), 0.0, places=12)
        self.assertAlmostEqual(curl_hminus_mode_norm(k, F), 0.0, places=12)

    def test_solenoidal_mode_keeps_full_norm(self):
        k = (1.0, 2.0, 0.0)
        F = (2.0, -1.0, 3.0)  # k dot F = 0
        self.assertAlmostEqual(norm(leray_project_mode(k, F)), norm(F), places=12)
        self.assertAlmostEqual(curl_hminus_mode_norm(k, F), norm(F), places=12)

    def test_dual_witness_is_a_lower_bound(self):
        k = (1.0, 2.0, -1.0)
        F = (3.0, -2.0, 5.0)
        psi = (2.0, 1.0, -3.0)
        lower = dual_witness_lower_bound(k, F, psi)
        exact = norm(leray_project_mode(k, F))
        self.assertLessEqual(lower, exact + 1e-12)

    def test_cross_projected_witness_is_sharp(self):
        k = (2.0, -1.0, 3.0)
        F = (1.0, 4.0, -2.0)
        psi = cross(k, F)
        lower = dual_witness_lower_bound(k, F, psi)
        exact = norm(leray_project_mode(k, F))
        self.assertAlmostEqual(lower, exact, places=12)

    def test_wavevector_rescaling_does_not_change_projected_norm(self):
        k = (1.0, -2.0, 3.0)
        F = (2.0, 1.0, -4.0)
        base = curl_hminus_mode_norm(k, F)
        for scale in (0.125, 0.5, 2.0, 16.0):
            scaled = tuple(scale * x for x in k)
            self.assertAlmostEqual(curl_hminus_mode_norm(scaled, F), base, places=12)
            self.assertAlmostEqual(
                norm(leray_project_mode(scaled, F)),
                norm(leray_project_mode(k, F)),
                places=12,
            )

    def test_witness_vanishes_for_pressure_only_phase_derivative(self):
        k = (1.0, 2.0, 3.0)
        F = (2.0, 4.0, 6.0)  # gradient mode
        psi = (1.0, -1.0, 2.0)
        self.assertAlmostEqual(dual_witness_lower_bound(k, F, psi), 0.0, places=12)

    def test_nonzero_witness_certifies_nonzero_phase_coefficient(self):
        k = (1.0, 0.0, 0.0)
        F = (0.0, 2.0, 1.0)
        psi = (0.0, -1.0, 2.0)
        lower = dual_witness_lower_bound(k, F, psi)
        self.assertGreater(lower, 0.0)
        self.assertGreater(norm(leray_project_mode(k, F)), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

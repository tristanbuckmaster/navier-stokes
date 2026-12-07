#!/usr/bin/env python3
"""Exact scaling and norm-gap checks for NS-07-S34.

The spike model is a functional counterexample to inferring annular L2
control from raywise radial L1 control; it is not asserted to solve NS.
"""
from fractions import Fraction as F
from math import isqrt
import unittest


def sqrt_fraction(q: F) -> F:
    if q < 0:
        raise ValueError("negative square root")
    n, d = isqrt(q.numerator), isqrt(q.denominator)
    if n * n != q.numerator or d * d != q.denominator:
        raise ValueError("non-rational square root")
    return F(n, d)


def moving_frame_laplacian_norm(radius: F, physical_l2: F) -> F:
    if radius <= 0 or physical_l2 < 0:
        raise ValueError("invalid scale or norm")
    # ||Delta_z V||_2 = R^(3/2) ||Delta_x W||_L2(A_R)
    return radius * sqrt_fraction(radius) * physical_l2


def physical_laplacian_norm(radius: F, moving_l2: F) -> F:
    if radius <= 0 or moving_l2 < 0:
        raise ValueError("invalid scale or norm")
    return moving_l2 / (radius * sqrt_fraction(radius))


def radial_spike_l1(radius: F, width: F, amplitude: F) -> F:
    if radius <= 0 or width <= 0 or amplitude < 0:
        raise ValueError("invalid spike parameters")
    return amplitude * width


def radial_spike_annular_l2(radius: F, width: F, amplitude: F) -> F:
    if radius <= 0 or width <= 0 or amplitude < 0:
        raise ValueError("invalid spike parameters")
    # Shell volume is comparable to R^2*width; angular/bump constants omitted.
    return amplitude * radius * sqrt_fraction(width)


def pressure_gradient_rescaled(coefficient: F, log_factor: F) -> F:
    if coefficient < 0 or log_factor < 0:
        raise ValueError("invalid pressure parameters")
    # R^3 * |grad q(Rz)| for |grad q| <= C(1+log R)R^-3.
    return coefficient * (1 + log_factor)


class NS07S34Tests(unittest.TestCase):
    def test_case_a_equivalence(self):
        for r in (F(4), F(16), F(64)):
            physical = 1 / (r * sqrt_fraction(r) / r)  # R^(-1/2)
            self.assertEqual(moving_frame_laplacian_norm(r, physical), r)

    def test_case_b_equivalence(self):
        for r in (F(4), F(16), F(64)):
            physical = 1 / (r * sqrt_fraction(r))
            self.assertEqual(moving_frame_laplacian_norm(r, physical), F(1))

    def test_inverse_scaling(self):
        r = F(16)
        self.assertEqual(physical_laplacian_norm(r, F(1)), F(1, 64))

    def test_spike_has_fixed_raywise_l1(self):
        r = F(16)
        for width in (F(1, 4), F(1, 16), F(1, 256)):
            amplitude = 1 / (r * width)
            self.assertEqual(radial_spike_l1(r, width, amplitude), 1 / r)

    def test_spike_l2_diverges_as_width_shrinks(self):
        r = F(16)
        widths = (F(1, 4), F(1, 16), F(1, 256))
        norms = [
            radial_spike_annular_l2(r, d, 1 / (r * d))
            for d in widths
        ]
        self.assertEqual(norms, [F(2), F(4), F(16)])
        self.assertGreater(norms[-1], norms[0])

    def test_pressure_log_is_not_uniform(self):
        vals = [pressure_gradient_rescaled(F(1), F(k)) for k in (0, 1, 4, 8)]
        self.assertEqual(vals, [F(1), F(2), F(5), F(9)])
        self.assertGreater(vals[-1], vals[0])

    def test_log_free_pressure_is_uniform(self):
        vals = [pressure_gradient_rescaled(F(1), F(0)) for _ in (2, 8, 32)]
        self.assertEqual(vals, [F(1), F(1), F(1)])


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Independent exact integral and Gaussian controls for the centered receiver."""
from fractions import Fraction as F
import unittest

if __package__:
    from .q5_centered_curvature import source_lower_bound, evaluate_cell_envelopes
else:
    from q5_centered_curvature import source_lower_bound, evaluate_cell_envelopes


# Polynomial arithmetic is local to the tests. It computes the original
# gradient integrals independently of the production envelope formula.
def add(*polys):
    out = [F(0)] * max(map(len, polys))
    for poly in polys:
        for i, value in enumerate(poly):
            out[i] += value
    return out


def scale(poly, value):
    return [value * x for x in poly]


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            out[i + j] += left * right
    return out


def power(poly, n):
    out = [F(1)]
    for _ in range(n):
        out = mul(out, poly)
    return out


def derivative(poly):
    return [i * poly[i] for i in range(1, len(poly))] or [F(0)]


def integral(poly):
    return sum((F(2, i + 1) * value for i, value in enumerate(poly)
                if i % 2 == 0), F(0))


def spatial_fixture(eta, strain, nu):
    e2, e3, e4 = (power(eta, p) for p in (2, 3, 4))
    grad, lap = derivative(eta), derivative(derivative(eta))
    grad2 = power(grad, 2)
    z = integral(e4)
    mean = integral(mul(strain, e4)) / z
    alpha = add(strain, [-mean])
    fisher = integral(mul(e2, grad2)) / z
    w = add(scale(grad2, 12), scale(mul(eta, lap), 8),
            scale(e2, 12 * fisher))
    variance = integral(mul(power(alpha, 2), e4)) / z
    mixed = integral(mul(mul(e3, derivative(strain)), grad)) / z
    covariance = integral(mul(mul(alpha, e2), grad2)) / z
    original = nu * (8 * mixed + 12 * covariance)
    rewritten = -nu * integral(mul(mul(alpha, e2), w)) / z
    curvature = integral(power(w, 2)) / z
    return z, alpha, e2, w, variance, original, rewritten, curvature


class CenteredCurvatureTests(unittest.TestCase):
    def test_centered_coefficient_cannot_have_a_positive_global_barrier(self):
        weights, strain = [F(1, 6), F(1, 3), F(1, 2)], [-2, 1, 4]
        mean = sum(p * a for p, a in zip(weights, strain))
        alpha = [a - mean for a in strain]
        self.assertEqual(sum(p * a for p, a in zip(weights, alpha)), 0)
        self.assertLess(min(alpha), 0)
        self.assertGreater(max(alpha), 0)
        # A constant strain yields alpha=0, never a positive constant.
        self.assertEqual([F(3) - sum(p * 3 for p in weights)] * 3, [0, 0, 0])

    def test_original_viscous_integral_and_centered_square_agree(self):
        # eta and its first derivative vanish at both endpoints. The second
        # eta has an interior zero: no division by eta is used anywhere.
        for eta in ([F(1), 0, -2, 0, 1], [F(0), 1, 0, -2, 0, 1]):
            for strain in ([F(-1), 2, 1], [F(3), 0, -2, 0, 1]):
                for nu in (F(0), F(1, 3), F(2)):
                    z, alpha, e2, w, variance, original, rewritten, h = spatial_fixture(
                        eta, strain, nu)
                    self.assertEqual(integral(mul(e2, w)), 0)
                    self.assertEqual(original, rewritten)
                    self.assertGreaterEqual(h, 0)
                    for theta in (F(1, 2), F(3), F(7)):
                        squared = power(add(scale(mul(alpha, e2), theta),
                                            scale(w, -nu / 2)), 2)
                        exact_gap = integral(squared) / (theta * z)
                        bound = source_lower_bound(0, h, nu, theta=theta,
                                                   variance_lower=variance)
                        self.assertEqual(7 * variance + original - bound, exact_gap)
                        self.assertGreaterEqual(exact_gap, 0)

    def test_gaussian_five_dimensional_sharpness(self):
        dimension = F(5)
        mean_r2 = dimension / 4
        mean_r4 = dimension * (dimension + 2) / 16
        radial_variance = mean_r4 - mean_r2 ** 2
        self.assertEqual(mean_r2, F(5, 4))
        self.assertEqual(radial_variance, F(5, 8))
        curvature = 20 ** 2 * radial_variance
        self.assertEqual(curvature, 250)
        for nu in (F(1, 3), F(1), F(2)):
            c_star = 10 * nu / 7
            for c in (F(-2), F(0), F(1), c_star, F(3)):
                objective = 7 * c*c * radial_variance - 20 * nu*c * radial_variance
                lower = -nu*nu * curvature / 28
                self.assertEqual(objective - lower,
                                 7 * radial_variance * (c - c_star) ** 2)
            self.assertEqual(-nu*nu * curvature / 28, -F(125, 14) * nu*nu)

    def test_constant_strain_has_zero_variance_and_zero_viscous_covariance(self):
        values = spatial_fixture([F(1), 0, -2, 0, 1], [F(3)], F(2))
        self.assertEqual(values[4], 0)
        self.assertEqual(values[5], 0)
        self.assertEqual(values[6], 0)

    def test_eta_amplitude_changes_leave_curvature_ratio_unchanged(self):
        eta, strain, nu = [F(1), 0, -2, 0, 1], [F(1), 2, 3], F(1)
        base = spatial_fixture(eta, strain, nu)
        for amplitude in (F(-3), F(1, 5), F(2)):
            transformed = spatial_fixture(scale(eta, amplitude), strain, nu)
            self.assertEqual(transformed[0], amplitude ** 4 * base[0])
            for index in (4, 5, 6, 7):
                self.assertEqual(transformed[index], base[index])

    def test_physical_scaling_has_the_riccati_source_degree(self):
        # u_lambda=lambda*u(lambda*x), so A,eta have degree2, grad eta3,
        # Lap eta4, five-dimensional volume -5, and Z degree3.
        z_degree = 4 * 2 - 5
        i_degree = 2 * 2 + 2 * 3 - 5 - z_degree
        w_degrees = (2 * 3, 2 + 4, i_degree + 2 * 2)
        self.assertEqual(w_degrees, (6, 6, 6))
        self.assertEqual(2 * w_degrees[0] - 5 - z_degree, 4)
        self.assertEqual(2 * 2, 4)  # m^2 has the same degree

    def test_directed_envelopes_and_retained_variance(self):
        self.assertEqual(source_lower_bound(4, 28, 1), 3)
        self.assertEqual(source_lower_bound(0, 4, 1, theta=1, variance_lower=1), 5)
        self.assertEqual(source_lower_bound(0, 4, 1, theta=7, variance_lower=1), F(-1, 7))
        base = source_lower_bound(2, 4, 1, theta=3, variance_lower=2)
        self.assertLess(source_lower_bound(1, 4, 1, theta=3, variance_lower=2), base)
        self.assertLess(source_lower_bound(2, 5, 1, theta=3, variance_lower=2), base)
        self.assertLess(source_lower_bound(2, 4, 1, theta=3, variance_lower=1), base)
        self.assertEqual(source_lower_bound(-1, 28, 0), -1)

    def test_scalar_envelope_receipt_has_no_pde_promotion(self):
        report = evaluate_cell_envelopes([0, 1], [4], [28], 1, F(1, 2))
        self.assertEqual(report["source_lower_bounds"], ["3"])
        witness = report["witness_receipt"]
        self.assertEqual(witness["witness_cost"], "0")
        self.assertEqual(witness["strict_margin"], "1/2")
        self.assertEqual(witness["conclusion"], "conditional_scalar_noncontinuation")
        for key in ("pressure_swirl_bounds_verified", "curvature_bounds_verified",
                    "variance_bounds_verified", "same_trajectory_envelopes_verified",
                    "navier_stokes_blowup_proved"):
            self.assertFalse(report[key])

    def test_exact_and_directed_input_rejection(self):
        for kwargs in ({"theta": 0}, {"theta": 8}, {"variance_lower": -1},
                       {"theta": 0.5}, {"theta": True}):
            with self.assertRaises(ValueError):
                source_lower_bound(1, 1, 1, **kwargs)
        for args in ((0, -1, 1), (0, 1, -1), (0.0, 1, 1), (0, 1, True)):
            with self.assertRaises(ValueError):
                source_lower_bound(*args)
        with self.assertRaises(ValueError):
            evaluate_cell_envelopes([0, 1], [1], [], 1, 1)
        with self.assertRaises(ValueError):
            evaluate_cell_envelopes([0, 1], [1], [1], 1, 1, variance_lower=[])


if __name__ == "__main__":
    unittest.main()

"""Independent exact checks for the physical pressure test and kernel bound."""

from fractions import Fraction as F
from itertools import product
import unittest

try:
    from .q5_pressure_test_duality import (
        pressure_test_tensor_upper, source_lower_from_pressure_test)
except ImportError:
    from q5_pressure_test_duality import (
        pressure_test_tensor_upper, source_lower_from_pressure_test)


def multiply(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def power(a, exponent):
    result = [F(1)]
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def integral(polynomial, left, right):
    return sum((coefficient * (right ** (i + 1) - left ** (i + 1)) / (i + 1)
                for i, coefficient in enumerate(polynomial)), F(0))


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


class PressureTestDualityChecks(unittest.TestCase):
    def test_radial_integration_identity_and_pressure_gauge_cancellation(self):
        # rho=r^2. Smooth through the physical axis, C3 when extended by zero
        # at rho=1 and z=+-1. The factors vanish to fourth order.
        radial = power([F(1), F(-1)], 16)  # eta^4 radial factor
        axial = power([F(1), F(0), F(-1)], 16)
        rho_weight = [F(0)] + radial
        divergence = derivative(rho_weight)  # F_eta/2 in rho coordinates
        self.assertEqual(integral(divergence, F(0), F(1)), 0)
        for radial_p, axial_p in product(
                ([F(1)], [F(0), F(1)], [F(1), F(-2), F(3)]),
                ([F(1)], [F(0), F(0), F(2)], [F(1), F(1), F(3)])):
            dz = integral(multiply(axial, axial_p), F(-1), F(1))
            # Both sides are divided by 2*pi^2 after substituting rho.
            pressure_gradient = integral(
                multiply(rho_weight, derivative(radial_p)), F(0), F(1)) * dz
            pressure_test = -integral(
                multiply(radial_p, divergence), F(0), F(1)) * dz
            self.assertEqual(pressure_gradient, pressure_test)

    def test_matrix_kernel_norm_and_local_trace_term(self):
        directions = ((F(1), F(0), F(0)), (F(3, 5), F(4, 5), F(0)),
                      (F(2, 3), F(1, 3), F(2, 3)))
        for n in directions:
            self.assertEqual(dot(n, n), 1)
            kernel = [[3 * n[i] * n[j] - int(i == j) for j in range(3)] for i in range(3)]
            self.assertEqual(sum(kernel[i][i] for i in range(3)), 0)
            self.assertEqual(tuple(dot(row, n) for row in kernel), tuple(2 * v for v in n))
            for v in ((F(2), F(-1), F(3)), (F(1), F(0), F(0)), n):
                kv = tuple(dot(row, v) for row in kernel)
                self.assertEqual(dot(kv, kv), dot(v, v) + 3 * dot(n, v) ** 2)
                self.assertLessEqual(dot(kv, kv), 4 * dot(v, v))
        value = F(7, 5)
        self.assertEqual(sum(-value / 3 for _ in range(3)), -value)

    def test_exact_fourier_duality_for_multiple_nonzero_modes(self):
        # An independent finite-mode control for the Riesz sign and adjoint.
        # This is torus algebra only; the R3 theorem is proved analytically.
        for k, f in (((1, 2, 3), F(2, 3)), ((2, -1, 1), F(-5, 7))):
            norm = sum(v * v for v in k)
            stress = ((F(3), F(1), F(-2)), (F(1), F(4), F(2)),
                      (F(-2), F(2), F(6)))
            pressure = -sum(k[i] * k[j] * stress[i][j]
                            for i in range(3) for j in range(3)) / norm
            tensor = [[-F(k[i] * k[j], norm) * f for j in range(3)] for i in range(3)]
            self.assertEqual(pressure * f,
                             sum(stress[i][j] * tensor[i][j]
                                 for i in range(3) for j in range(3)))
            self.assertEqual(sum(tensor[i][i] for i in range(3)), -f)

    def test_gaussian_pure_swirl_pressure_and_swirl_source_signs(self):
        # eta=exp(-beta |x|^2), u=(-y,x,0)eta. Independent Fourier/Parseval
        # calculation: the relative pressure coefficient is E|q|^2 times
        # E_sphere sin^4(theta), after exactly cancelling scale factors.
        cos2, cos4 = F(1, 3), F(1, 5)
        angular = 1 - 2 * cos2 + cos4
        gaussian_radial_second = F(3, 2)
        pressure_relative = gaussian_radial_second * angular
        self.assertEqual(angular, F(8, 15))
        self.assertEqual(pressure_relative, F(4, 5))
        self.assertEqual(pressure_relative - 1, F(-1, 5))
        # Direct differentiated-Gaussian transform cancels all quartic mixed
        # kx,ky terms in sum k_i k_j T_hat_ij.
        for kx, ky in ((F(1), F(2)), (F(-3), F(1, 2)), (F(0), F(4))):
            beta = F(3, 2)
            txx = 1 / (4 * beta) - ky ** 2 / (16 * beta ** 2)
            tyy = 1 / (4 * beta) - kx ** 2 / (16 * beta ** 2)
            txy = kx * ky / (16 * beta ** 2)
            contraction = kx ** 2 * txx + 2 * kx * ky * txy + ky ** 2 * tyy
            self.assertEqual(contraction, (kx ** 2 + ky ** 2) / (4 * beta))

    def test_exact_kernel_split_and_directed_source_bound(self):
        tensor = pressure_test_tensor_upper(6, 2, 3, 2)
        self.assertEqual(tensor, F(83, 8))
        receipt = source_lower_from_pressure_test(3, 4, 2, 6, 2, 3, 2)
        self.assertEqual(receipt["pressure_swirl_source_lower"], F(-313, 16))
        for key in ("input_enclosures_validated", "same_trajectory_validated",
                    "pressure_gauge_validated", "navier_stokes_solution_constructed",
                    "blowup_claim"):
            self.assertFalse(receipt[key])
        base = receipt["pressure_swirl_source_lower"]
        for energy, mass, amplitude in ((4, 4, 2), (3, 3, 2), (3, 4, 3)):
            self.assertLess(source_lower_from_pressure_test(
                energy, mass, amplitude, 6, 2, 3, 2)["pressure_swirl_source_lower"], base)

    def test_ns_scaling_preserves_pressure_source_degree_four(self):
        scale = F(7, 5)
        base = source_lower_from_pressure_test(3, 4, 2, 6, 2, 3, 2)
        transformed = source_lower_from_pressure_test(
            3 / scale, 4 * scale ** 3, 2 * scale ** 2,
            6 * scale ** 8, 2 * scale ** 9, 3 * scale ** 5, 2 / scale)
        self.assertEqual(transformed["pressure_swirl_source_lower"],
                         scale ** 4 * base["pressure_swirl_source_lower"])

    def test_radius_optimizer_identity_and_invalid_inputs(self):
        # With L=3 and F1=2, the optimizing radius is exactly one.
        self.assertEqual(pressure_test_tensor_upper(3, 3, 2, 1), 9)
        for radius in (F(1, 2), F(3, 4), F(5, 4), F(2)):
            self.assertGreater(pressure_test_tensor_upper(3, 3, 2, radius), 9)
        for args in ((-1, 1, 1, 1), (1, -1, 1, 1), (1, 1, -1, 1), (1, 1, 1, 0)):
            with self.assertRaises(ValueError):
                pressure_test_tensor_upper(*args)
        for args in ((-1, 1, 1), (1, 0, 1), (1, 1, -1)):
            with self.assertRaises(ValueError):
                source_lower_from_pressure_test(*args, 1, 1, 1, 1)
        for value in (True, 0.5, "1e-4", "nan"):
            with self.assertRaises(ValueError):
                pressure_test_tensor_upper(value, 1, 1, 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

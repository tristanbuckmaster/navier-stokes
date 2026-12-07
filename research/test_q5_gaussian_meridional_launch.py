"""Original-stress Fourier and direct moment controls for the launch datum."""

from fractions import Fraction as F
from itertools import product
from math import prod
import unittest

try:
    from .q5_gaussian_meridional_launch import gaussian_launch_receipt
except ImportError:
    from q5_gaussian_meridional_launch import gaussian_launch_receipt


def clean(poly):
    return {powers: coefficient for powers, coefficient in poly.items() if coefficient}


def add(*polys):
    result = {}
    for poly in polys:
        for powers, coefficient in poly.items():
            result[powers] = result.get(powers, F(0)) + coefficient
    return clean(result)


def scale(poly, coefficient):
    return clean({powers: coefficient * value for powers, value in poly.items()})


def mul(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            powers = tuple(i + j for i, j in zip(a, b))
            result[powers] = result.get(powers, F(0)) + x * y
    return clean(result)


def derivative(poly, coordinate):
    result = {}
    for powers, value in poly.items():
        if powers[coordinate]:
            new = list(powers)
            new[coordinate] -= 1
            result[tuple(new)] = value * powers[coordinate]
    return clean(result)


ONE = {(0, 0, 0): F(1)}
X = tuple({tuple(int(i == j) for i in range(3)): F(1)} for j in range(3))


def basis_fields(beta=F(1)):
    x, y, z = X
    radial = add(mul(x, x), mul(y, y))
    strain = add(scale(ONE, F(-1, 2)), scale(mul(z, z), beta))
    meridional = (mul(x, strain), mul(y, strain),
                  mul(z, add(ONE, scale(radial, -beta))))
    swirl = (scale(y, -1), x, {})
    return meridional, swirl


def gaussian_derivative_polynomial(degree, rate):
    # exp(-rate*k^2)^(-1) d_k^degree exp(-rate*k^2), univariate.
    result = [F(1)]
    for _ in range(degree):
        next_poly = [F(0)] * (len(result) + 1)
        for i, value in enumerate(result):
            if i:
                next_poly[i - 1] += i * value
            next_poly[i + 1] -= 2 * rate * value
        result = next_poly
    return result


def stress_fourier(poly):
    # Transform P(x)e^(-2|x|^2), divided by (pi/2)^(3/2)e^(-|k|^2/8).
    # The original stresses have even total degree; i^degree is real.
    result = {}
    for powers, coefficient in poly.items():
        degree = sum(powers)
        if degree % 2:
            raise ValueError("this checker expects even-total-degree stresses")
        derivatives = [gaussian_derivative_polynomial(n, F(1, 8)) for n in powers]
        for indices in product(*(range(len(p)) for p in derivatives)):
            value = coefficient * (-1) ** (degree // 2)
            value *= prod(p[i] for p, i in zip(derivatives, indices))
            result[indices] = result.get(indices, F(0)) + value
    return clean(result)


def contracted_stress_fourier(left, right):
    result = {}
    for i in range(3):
        for j in range(3):
            result = add(result, mul(mul(X[i], X[j]), stress_fourier(mul(left[i], right[j]))))
    return result


def odd_double_factorial(integer):
    return prod(range(integer, 0, -2))


def isotropic_gaussian_inverse_radius_moment(poly, variance=F(8, 3)):
    # E[k1^(2a)k2^(2b)k3^(2c)/|k|^2] =
    # variance^(a+b+c-1) prod(2a-1)!! / (2(a+b+c)+1).
    value = F(0)
    for powers, coefficient in poly.items():
        if any(n % 2 for n in powers):
            continue
        half = tuple(n // 2 for n in powers)
        total = sum(half)
        value += coefficient * variance ** (total - 1) * prod(
            odd_double_factorial(2 * n - 1) for n in half) / (2 * total + 1)
    return value


def gaussian_monomial_moment(powers, variance):
    if any(n % 2 for n in powers):
        return F(0)
    return prod(variance ** (n // 2) * odd_double_factorial(n - 1) for n in powers)


def expectation(poly, variance):
    return sum((coefficient * gaussian_monomial_moment(powers, variance)
                for powers, coefficient in poly.items()), F(0))


class GaussianLaunchChecks(unittest.TestCase):
    def test_original_cartesian_velocity_is_divergence_free(self):
        for beta in (F(1), F(3, 2), F(2, 7)):
            meridional, swirl = basis_fields(beta)
            for velocity in (meridional, swirl):
                divergence = add(*(add(derivative(v, j), scale(mul(X[j], v), -2 * beta))
                                   for j, v in enumerate(velocity)))
                self.assertEqual(divergence, {})

    def test_canonical_pressure_from_original_stress_not_prefilled_constants(self):
        meridional, swirl = basis_fields()
        qm = contracted_stress_fourier(meridional, meridional)
        qs = contracted_stress_fourier(swirl, swirl)
        cross = add(contracted_stress_fourier(meridional, swirl),
                    contracted_stress_fourier(swirl, meridional))
        rho = add(mul(X[0], X[0]), mul(X[1], X[1]))
        axial = mul(X[2], X[2])
        displayed = scale(add(mul(mul(rho, rho), axial), scale(mul(rho, rho), -12),
                              mul(rho, mul(axial, axial)), scale(mul(rho, axial), -8),
                              scale(rho, 48), scale(mul(axial, axial), -32),
                              scale(axial, 128)), F(1, 1024))
        self.assertEqual(qm, displayed)
        self.assertEqual(qs, scale(rho, F(1, 4)))
        self.assertEqual(cross, {})
        meridional_moment = isotropic_gaussian_inverse_radius_moment(mul(qm, rho))
        swirl_moment = isotropic_gaussian_inverse_radius_moment(mul(qs, rho))
        self.assertEqual(meridional_moment, F(-65, 189))
        self.assertEqual(swirl_moment, F(16, 15))
        # The exact Fourier normalization relative to kappa=(2/3)^(5/2)
        # is 3/4, derived explicitly in the note.
        self.assertEqual(F(3, 4) * meridional_moment, F(-65, 252))
        self.assertEqual(F(3, 4) * swirl_moment, F(4, 5))

    def test_exact_kinetic_energy_of_original_fields(self):
        meridional, swirl = basis_fields()
        self.assertEqual(sum(expectation(mul(v, v), F(1, 4)) for v in meridional), F(7, 32))
        self.assertEqual(sum(expectation(mul(v, v), F(1, 4)) for v in swirl), F(1, 2))
        self.assertEqual(add(*(mul(v, w) for v, w in zip(meridional, swirl))), {})

    def test_lifted_moments_and_direct_normalized_time_derivative(self):
        # Normalize every expectation below by the Gaussian at its actual
        # combined rate. Remaining rate ratios are tracked symbolically.
        # Five-dimensional Gaussian variance at rates 5 and 6 is 1/10,1/12.
        z2, z4, r2, z2r2 = F(1, 10), F(3, 100), F(1, 2), F(7, 100)
        a_mean_relative_chi = -F(1, 2) + z2
        a_laplacian_eta_relative_chi = 4 * (-r2 / 2 + z2r2) - 10 * a_mean_relative_chi
        delta_a_relative_chi = 2 - 8 * z2 + a_laplacian_eta_relative_chi
        self.assertEqual(a_mean_relative_chi, F(-2, 5))
        self.assertEqual(a_laplacian_eta_relative_chi, F(82, 25))
        self.assertEqual(delta_a_relative_chi, F(112, 25))
        second_relative_kappa = F(1, 4) * (1 - 4 * F(1, 12) + 4 * F(1, 48))
        self.assertEqual(second_relative_kappa, F(3, 16))
        # N'/Z contains nu*c*beta*(delta_A+4 A Delta_eta/eta)*chi.
        # m'=-N'/Z - m*(6m-30nu beta), m=(2c/5)*chi.
        direct_viscous_relative_chi = -(delta_a_relative_chi + 4 * a_laplacian_eta_relative_chi) + 30 * F(2, 5)
        self.assertEqual(direct_viscous_relative_chi, F(-28, 5))
        self.assertEqual(direct_viscous_relative_chi, -14 * F(2, 5))
        self.assertEqual(7 * F(3, 16) - F(65, 252), F(1063, 1008))

    def test_exact_radical_enclosures_prove_positive_riccati_excess(self):
        result = gaussian_launch_receipt(1, 1, 128, 512)
        for radicand in (5, 6):
            bracket = result[f"sqrt{radicand}_bracket"]
            self.assertLessEqual(F(bracket["lower"]) ** 2, radicand)
            self.assertGreaterEqual(F(bracket["upper"]) ** 2, radicand)
        for key, lower, upper in (("mean_compression", 117, 118),
                                  ("mean_compression_derivative", 15025, 15026),
                                  ("riccati_excess_derivative_minus_mean_square", 1281, 1282)):
            self.assertGreater(F(result[key]["lower"]), lower)
            self.assertLess(F(result[key]["upper"]), upper)
        self.assertTrue(result["positive_riccati_excess_from_formula"])
        self.assertGreater(F(result["quartic_log_mass_derivative"]["lower"]), 0)
        self.assertEqual(F(result["kinetic_energy_over_pi_over_2beta_to_3halves"]), 32768)
        self.assertFalse(result["quantitative_persistence_time_verified"])
        self.assertFalse(result["global_gaussian_ansatz_asserted"])
        self.assertFalse(result["navier_stokes_blowup_proved"])

    def test_launch_threshold_and_pure_swirl_controls(self):
        positive = gaussian_launch_receipt(1, 1, 72, 288)
        negative = gaussian_launch_receipt(1, 1, F(287, 4), 287)
        self.assertGreater(F(positive["riccati_excess_derivative_minus_mean_square"]["lower"]), 0)
        self.assertLess(F(negative["riccati_excess_derivative_minus_mean_square"]["upper"]), 0)
        pure = gaussian_launch_receipt(1, 1, 2, 0)
        self.assertEqual(F(pure["mean_compression"]["lower"]), 0)
        self.assertLess(F(pure["mean_compression_derivative"]["upper"]), 0)
        small = gaussian_launch_receipt(1, 1, 16, 64)
        self.assertTrue(small["positive_growth_from_formula"])
        self.assertFalse(small["positive_riccati_excess_from_formula"])

    def test_conditional_persistence_target_has_strict_picone_margin(self):
        # This is a future proof target; the launch receipt certifies no duration.
        horizon, source_floor, initial_floor = F(1, 120), F(1281), F(117)
        linear_cost = 1 / horizon - source_floor * horizon / 3
        self.assertEqual(linear_cost, F(13973, 120))
        self.assertEqual(initial_floor - linear_cost, F(67, 120))
        self.assertFalse(gaussian_launch_receipt(1, 1, 128, 512)
                         ["quantitative_persistence_time_verified"])

    def test_ns_scaling_of_launch_and_energy(self):
        scale = F(3, 2)
        base = gaussian_launch_receipt(1, 1, 128, 512)
        changed = gaussian_launch_receipt(1, scale ** 2, 128 * scale ** 2, 512 * scale ** 2)
        for key, degree in (("mean_compression", 2), ("mean_compression_derivative", 4),
                            ("riccati_excess_derivative_minus_mean_square", 4)):
            for endpoint in ("lower", "upper"):
                self.assertEqual(F(changed[key][endpoint]), scale ** degree * F(base[key][endpoint]))
        # The rational energy prefactor scales lambda^2; beta^(-3/2)
        # scales lambda^(-3), so full physical energy scales lambda^(-1).
        name = "kinetic_energy_over_pi_over_2beta_to_3halves"
        self.assertEqual(F(changed[name]), scale ** 2 * F(base[name]))

    def test_zero_swirl_and_invalid_inputs_are_rejected(self):
        for args in ((0, 1, 1, 1), (1, 0, 1, 1), (1, 1, 0, 1), (1, 1, -1, 1)):
            with self.assertRaises(ValueError):
                gaussian_launch_receipt(*args)
        for invalid in (True, 0.5, "1e-4"):
            with self.assertRaises(ValueError):
                gaussian_launch_receipt(1, 1, invalid, 1)
        for digits in (True, 1, 51, 3.5):
            with self.assertRaises(ValueError):
                gaussian_launch_receipt(1, 1, 1, 1, digits=digits)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Exact spatial integrations and directed time-budget checks for NS-11-POWERFIELD."""

from fractions import Fraction as F
import unittest

from q5_power_curvature import gaussian_power_curvature, power_source_mass_inputs
from q5_powerfield_budget import (
    powerfield_coefficients, powerfield_snapshot_bound, powerfield_time_budget,
    powerfield_time_budget_from_fisher_mass,
)


# Independent finite polynomial operations; no numerical quadrature or symbolic
# identity under test is used to generate the spatial integrals.
def add(*polys):
    result = {}
    for poly in polys:
        for degree, value in poly.items():
            result[degree] = result.get(degree, F(0)) + value
    return {degree: value for degree, value in result.items() if value}


def scale(poly, factor):
    return {degree: value*factor for degree, value in poly.items() if value*factor}


def multiply(left, right):
    result = {}
    for a, x in left.items():
        for b, y in right.items():
            degree = tuple(i+j for i, j in zip(a, b))
            result[degree] = result.get(degree, F(0)) + x*y
    return {degree: value for degree, value in result.items() if value}


def power(poly, exponent):
    result = {(0,)*len(next(iter(poly))): F(1)}
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


def derivative(poly):
    return {(degree[0]-1,): value*degree[0]
            for degree, value in poly.items() if degree[0]}


def interval_integral(poly):
    return sum((2*value/F(degree[0]+1) for degree, value in poly.items()
                if degree[0] % 2 == 0), F(0))


def gaussian_mean(poly, rates):
    """Expectation under the product density proportional to exp(-sum beta x²)."""
    result = F(0)
    for degree, value in poly.items():
        term = value
        for exponent, beta in zip(degree, rates):
            if exponent % 2:
                term = F(0)
                break
            for odd in range(1, exponent, 2):
                term *= F(odd)/(2*beta)
        result += term
    return result


class PowerfieldBudgetTests(unittest.TestCase):
    def test_coefficients_and_p365(self):
        for p in (F(2), F(4), F(19, 2), F(365)):
            c = powerfield_coefficients(p)
            theta = c["young_parameter"]
            self.assertEqual(c["normalized_h2_coefficient"],
                             1+theta+9*(1+1/theta)/p**2)
            self.assertEqual(c["fisher_square_subtraction"],
                             1+theta+(1+1/theta)/p**2)
            self.assertGreater(c["normalized_h2_coefficient"],
                               c["fisher_square_subtraction"])
        c = powerfield_coefficients(365)
        self.assertEqual(c["normalized_h2_coefficient"], F(135424, 133225))
        self.assertEqual(c["fisher_square_subtraction"], F(403328, 399675))
        self.assertEqual(c["variance_debt_denominator"], 2916)

    def test_independent_anisotropic_gaussian_spatial_identities(self):
        # eta=exp(-sum alpha*x²/2), psi=eta**(p/2), beta=p*alpha/2.
        axes = (F(1, 3), F(2, 5), F(3, 2), F(4), F(1, 7))
        d = len(axes)
        unit = {(0,)*d: F(1)}
        x = [{tuple(int(i == j) for i in range(d)): F(1)} for j in range(d)]
        nu = F(1, 20)
        for p in (F(2), F(4), F(19, 2), F(365)):
            beta = tuple(p*a/2 for a in axes)
            gradient = [scale(x[j], -beta[j]) for j in range(d)]
            hessian = [[add(multiply(gradient[i], gradient[j]),
                            scale(unit, -beta[i]) if i == j else {})
                        for j in range(d)] for i in range(d)]
            r = add(*(hessian[i][i] for i in range(d)))
            g = add(*(power(v, 2) for v in gradient))
            hessian_square = add(*(power(hessian[i][j], 2)
                                   for i in range(d) for j in range(d)))
            hessian_contraction = add(*(multiply(hessian[i][j],
                                                 multiply(gradient[i], gradient[j]))
                                        for i in range(d) for j in range(d)))
            mean = lambda polynomial: gaussian_mean(polynomial, beta)
            i, q, s = mean(g), mean(power(r, 2)), mean(power(g, 2))
            self.assertEqual(mean(r), -i)
            self.assertEqual(q, mean(hessian_square))
            self.assertEqual(s, mean(multiply(r, g))+2*mean(hessian_contraction))
            self.assertLessEqual(s, 9*q)
            self.assertEqual(q-i*i, p*p*sum(a*a for a in axes)/8)
            eta_g = [scale(x[j], -axes[j]) for j in range(d)]
            eta_gradient_square = add(*(power(v, 2) for v in eta_g))
            eta_laplacian = add(eta_gradient_square, scale(unit, -sum(axes)))
            direct_b = scale(add(scale(eta_laplacian, 2*p),
                                 scale(eta_gradient_square, p*(p-1))), -nu)
            powerfield_b = scale(add(r, scale(g, 1/p)), -4*nu)
            self.assertEqual(direct_b, powerfield_b)
            exact_variance = mean(power(direct_b, 2))-mean(direct_b)**2
            gaussian = gaussian_power_curvature(p, nu, axes)
            self.assertEqual(exact_variance, gaussian["curvature_variance"])
            bound = powerfield_snapshot_bound(p, nu, 1, i, q)
            self.assertLessEqual(exact_variance, bound["curvature_variance_upper"])
            self.assertLess(bound["curvature_variance_upper"],
                            bound["curvature_uncentered_upper"])

    def test_independent_factored_polynomial_bumps(self):
        # psi=(1-x²)^m inside [-1,1], zero outside, m>=4. It is C³, H²,
        # positive only in the interior. Direct flux cancellation is checked;
        # this finite diagnostic does not extend the positive-field PDE theorem.
        h = {(0,): F(1), (2,): F(-1)}
        hp = derivative(h)
        for m in (4, 5):
            psi = power(h, m)
            first, second = derivative(psi), derivative(derivative(psi))
            gradient_over_psi = scale(multiply(power(h, m-2), power(hp, 2)), m*m)
            z = interval_integral(power(psi, 2))
            k = interval_integral(power(first, 2))
            h2 = interval_integral(power(second, 2))
            s = interval_integral(power(gradient_over_psi, 2))
            t = interval_integral(multiply(second, gradient_over_psi))
            self.assertEqual(interval_integral(multiply(psi, second)), -k)
            self.assertEqual(s, 3*t)
            self.assertLessEqual(s, 9*h2)
            # psi^-1*(psi')³ = m³*h^(2m-3)*(h')³ tends to zero at both ends.
            flux = scale(multiply(power(h, 2*m-3), power(hp, 3)), m**3)
            self.assertEqual(sum(flux.values()), 0)
            self.assertEqual(sum(value*(-1)**degree[0] for degree, value in flux.items()), 0)
            for p in (F(2), F(4), F(365)):
                nu = F(3, 7)
                b_times_psi = scale(add(second, scale(gradient_over_psi, 1/p)), -4*nu)
                b_mean = interval_integral(multiply(psi, b_times_psi))/z
                variance = interval_integral(power(b_times_psi, 2))/z-b_mean*b_mean
                self.assertEqual(b_mean, 4*nu*(1-1/p)*k/z)
                bound = powerfield_snapshot_bound(p, nu, z, k, h2)
                self.assertLessEqual(variance, bound["curvature_variance_upper"])

    def test_common_time_budget_and_width_direction(self):
        p, nu = 365, F(1, 20)
        widths, q, i = (F(1), F(3)), (F(2), F(11)), (F(1), F(3))
        q_mass = sum(w*x for w, x in zip(widths, q))
        i_square_mass = sum(w*x*x for w, x in zip(widths, i))
        i_mass, width = sum(w*x for w, x in zip(widths, i)), sum(widths)
        direct = powerfield_time_budget(p, nu, q_mass, i_square_mass)
        snapshots = [powerfield_snapshot_bound(p, nu, 1, first, second)
                     for first, second in zip(i, q)]
        self.assertEqual(direct["curvature_variance_mass_upper"],
                         sum(w*s["curvature_variance_upper"]
                             for w, s in zip(widths, snapshots)))
        jensen = powerfield_time_budget_from_fisher_mass(p, nu, q_mass, i_mass, width)
        self.assertEqual(jensen["normalized_fisher_square_mass_lower"], F(25))
        self.assertEqual(i_square_mass, 28)
        self.assertGreater(jensen["curvature_variance_mass_upper"],
                           direct["curvature_variance_mass_upper"])
        with self.assertRaises(ValueError):
            powerfield_time_budget(p, nu, q_mass, i_mass*i_mass)
        source = power_source_mass_inputs(p, 2, 1, direct["curvature_variance_mass_upper"])
        self.assertEqual(source["signed_source_mass_lower"],
                         2-direct["curvature_debt_mass_upper"])
        self.assertEqual(source["negative_source_mass_upper"],
                         1+direct["curvature_debt_mass_upper"])

    def test_spatial_normalization_scaling_and_false_flags(self):
        receipt = powerfield_snapshot_bound(365, 2, 3, 5, 11)
        amplitude, lam, p, d = F(2, 3), F(3), 365, 5
        rescaled = powerfield_snapshot_bound(365, 2, 3*amplitude**2,
                                             5*amplitude**2, 11*amplitude**2)
        self.assertEqual(receipt["curvature_variance_upper"],
                         rescaled["curvature_variance_upper"])
        spatial = powerfield_snapshot_bound(
            p, 2, 3*lam**(2*p-d), 5*lam**(2*p+2-d), 11*lam**(2*p+4-d))
        self.assertEqual(spatial["curvature_variance_upper"],
                         lam**4*receipt["curvature_variance_upper"])
        # With two unit time cells, pooling the raw numerator/normalizer can
        # severely understate integral Q. The time API requires normalized data.
        cells = [powerfield_snapshot_bound(4, 1, 100, 100, 200),
                 powerfield_snapshot_bound(4, 1, 1, 10, 200)]
        self.assertEqual(sum(c["normalized_h2"] for c in cells), 202)
        self.assertLess(F(2*(200+200), 100+1), 202)
        for r in (receipt, powerfield_time_budget(365, 2, 5, 3)):
            for flag in ("spatial_integrals_verified", "same_trajectory_time_budget_verified",
                         "canonical_seed_identity_verified", "navier_stokes_blowup_proved"):
                self.assertIs(r[flag], False)

    def test_reject_inconsistent_and_inexact_inputs(self):
        for p in (1, True, 2.0, "2e0"):
            with self.assertRaises(ValueError):
                powerfield_coefficients(p)
        for args in ((4, -1, 1, 1, 1), (4, 1, 0, 1, 1),
                     (4, 1, 1, -1, 1), (4, 1, 1, 2, 1), (4, 1, 1, 1, -1)):
            with self.assertRaises(ValueError):
                powerfield_snapshot_bound(*args)
        for args in ((4, -1, 1, 0), (4, 1, -1, 0),
                     (4, 1, 1, -1), (4, 1, 1, 2)):
            with self.assertRaises(ValueError):
                powerfield_time_budget(*args)
        for width in (0, -1, True, 1.0):
            with self.assertRaises(ValueError):
                powerfield_time_budget_from_fisher_mass(4, 1, 1, 0, width)
        self.assertEqual(powerfield_time_budget(4, 0, 1, 1)["curvature_debt_mass_upper"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

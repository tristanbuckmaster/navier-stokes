"""Exact compact-polynomial integration controls for the Hessian identity."""
from fractions import Fraction as F
import unittest

from q5_curvature_hessian import (
    hessian_variance_upper, sobolev_debt_upper, swirl_gradient_action_upper,
)


def mul(a, b):
    result = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] or [F(0)]


def integral_product(*polynomials):
    product = [F(1)]
    for polynomial in polynomials:
        product = mul(product, polynomial)
    return sum((2 * value / (index + 1)
                for index, value in enumerate(product) if index % 2 == 0), F(0))


def separable_integrals(f, g):
    # eta=f(x)g(y) on [-1,1]^2, with f,g and first derivatives zero at boundaries.
    # Compute each integral directly from partial derivatives, without the identity.
    fx, gx = derivative(f), derivative(g)
    fxx, gxx = derivative(fx), derivative(gx)
    f4, g4 = integral_product(f, f, f, f), integral_product(g, g, g, g)
    fh = integral_product(f, f, fxx, fxx)
    gh = integral_product(g, g, gxx, gxx)
    fi = integral_product(f, f, fx, fx)
    gi = integral_product(g, g, gx, gx)
    fl = integral_product(f, f, f, fxx)
    gl = integral_product(g, g, g, gxx)
    i1 = fh * g4 + 2 * fl * gl + f4 * gh
    i2 = integral_product(f, fxx, fx, fx) * g4 + fl * gi + fi * gl
    i2 += f4 * integral_product(g, gxx, gx, gx)
    i3 = integral_product(fx, fx, fx, fx) * g4 + 2 * fi * gi
    i3 += f4 * integral_product(gx, gx, gx, gx)
    h = fh * g4 + 2 * fi * gi + f4 * gh
    return i1, i2, i3, h


def time_integral(poly):
    return sum((value / (k + 1) for k, value in enumerate(poly)), F(0))


def add_poly(*polys):
    out = [F(0)] * max(map(len, polys))
    for poly in polys:
        for k, value in enumerate(poly):
            out[k] += value
    return out


class HessianDebtTests(unittest.TestCase):
    def test_independent_two_dimensional_compact_integrals(self):
        bump = [F(1), F(0), F(-3), F(0), F(3), F(0), F(-1)]
        for f_factor, g_factor in [([1], [1]), ([1, 1], [2, -1]), ([0, 1], [1, 0, 2])]:
            f, g = mul(bump, f_factor), mul(bump, g_factor)
            i1, i2, i3, h = separable_integrals(f, g)
            self.assertEqual(h, i1 + 3 * i2 + i3)
            self.assertEqual(64 * i1 + 192 * i2 + 144 * i3, 64 * h + 80 * i3)
            self.assertGreater(h, 0)
            self.assertGreater(i3, 0)

    def test_gaussian_exact_variance(self):
        self.assertEqual(hessian_variance_upper(1, 1, 1, F(75, 16), F(35, 16), F(5, 4)), 250)

    def test_directed_enclosures_and_monotonicity(self):
        exact = hessian_variance_upper(1, 1, 1, F(75, 16), F(35, 16), F(5, 4))
        loose = hessian_variance_upper(1, F(19, 20), F(21, 20), 5, F(9, 4), 1)
        no_fisher = hessian_variance_upper(1, F(19, 20), F(21, 20), 5, F(9, 4))
        self.assertGreater(loose, exact)
        self.assertGreater(no_fisher, loose)

    def test_sobolev_constant_and_scaling(self):
        self.assertEqual(sobolev_debt_upper(1, 2, 3, 5), 630)
        # Under NS spatial scaling in R5: Z->lambda^3 Z, M->lambda^2 M, H2->lambda^3 H2.
        base = sobolev_debt_upper(F(2, 3), 2, 3, 5)
        scale = F(7, 5)
        transformed = sobolev_debt_upper(F(2, 3), 2 * scale**3, 3 * scale**2, 5 * scale**3)
        self.assertEqual(transformed, scale**4 * base)
        self.assertEqual(sobolev_debt_upper(0, 1, 2, 3), 0)

    def test_invalid_or_inconsistent_enclosures(self):
        for values in [(1, 0, 1, 1, 1, 0), (1, 2, 1, 1, 1, 0),
                       (1, 1, 1, -1, 1, 0), (1, 1, 1, 1, 1, 2)]:
            with self.assertRaises(ValueError):
                hessian_variance_upper(*values)
        for bad in [0.1, True, "1e-4"]:
            with self.assertRaises(ValueError):
                sobolev_debt_upper(bad, 1, 1, 1)

    def test_action_matches_independent_polynomial_energy_history(self):
        # D=3-t+t²/4; j=1+t; k=1/3. Set H2=(2j+4k-D')/(2nu).
        # These are explicit nonnegative scalar energy histories, not NS fields.
        d = [F(3), F(-1), F(1, 4)]
        j, k = [F(1), F(1)], [F(1, 3)]
        for nu in (F(1, 5), F(1, 2), F(2, 3)):
            numerator = add_poly([2 * x for x in j], [4 * x for x in k],
                                 [-x for x in derivative(d)])
            h2 = [x / (2 * nu) for x in numerator]
            self.assertTrue(all(x >= 0 for x in h2))
            receipt = swirl_gradient_action_upper(nu, 2, 3, d[0], sum(d),
                                                   time_integral(j), time_integral(k), 1)
            self.assertEqual(receipt["swirl_laplacian_action_upper"], time_integral(h2))
            expected = 28 * nu ** 2 * F(9, 2) * time_integral(h2)
            self.assertEqual(receipt["curvature_debt_action_upper"], expected)
            self.assertEqual(receipt["curvature_variance_action_upper"], 28 * expected)
            self.assertFalse(receipt["same_trajectory_bounds_verified"])
            self.assertFalse(receipt["navier_stokes_blowup_proved"])

    def test_weighted_energy_boundary_and_derivative_signs(self):
        d, h2, nu = [F(2), F(-1), F(1)], [F(1), F(1)], F(3, 5)
        production = add_poly(derivative(d), [2 * nu * x for x in h2])
        for w in ([F(1), F(-2), F(1)], [F(1), F(-4), F(4)], [F(0), F(1), F(-1)]):
            weighted_dissipation = 2 * nu * time_integral(mul(w, h2))
            endpoint = w[0] * d[0] - sum(w) * sum(d)
            rhs = endpoint + time_integral(mul(derivative(w), d)) + time_integral(mul(w, production))
            self.assertEqual(weighted_dissipation, rhs)

    def test_action_bound_directions_and_mean_subtraction(self):
        data = dict(nu=F(1, 2), mass_lower=2, amplitude_upper=3,
                    initial_gradient_upper=5, terminal_gradient_lower=1,
                    drift_work_upper=1, reaction_gradient_work_upper=F(1, 2),
                    duration=2, fisher_action_lower=1)
        baseline = swirl_gradient_action_upper(**data)
        self.assertEqual(baseline["swirl_gradient_energy_budget_upper"], 8)
        self.assertEqual(baseline["curvature_mean_credit_lower"], F(9, 224))
        self.assertEqual(baseline["curvature_debt_action_upper"], 252 - F(9, 224))
        for update in ({"mass_lower": 1}, {"amplitude_upper": 4},
                       {"initial_gradient_upper": 6}, {"terminal_gradient_lower": 0},
                       {"drift_work_upper": 2}, {"reaction_gradient_work_upper": 1},
                       {"duration": 4}, {"fisher_action_lower": 0}):
            weaker = swirl_gradient_action_upper(**(data | update))
            self.assertGreater(weaker["curvature_debt_action_upper"], baseline["curvature_debt_action_upper"])

    def test_action_common_measure_and_navier_stokes_scaling(self):
        data = dict(nu=F(2, 3), mass_lower=2, amplitude_upper=3,
                    initial_gradient_upper=5, terminal_gradient_lower=1,
                    drift_work_upper=1, reaction_gradient_work_upper=F(1, 2),
                    duration=2, fisher_action_lower=1)
        baseline = swirl_gradient_action_upper(**data)
        measure_scale = F(7, 3)
        changed = dict(data)
        for key in ("mass_lower", "initial_gradient_upper", "terminal_gradient_lower",
                    "drift_work_upper", "reaction_gradient_work_upper"):
            changed[key] *= measure_scale
        self.assertEqual(swirl_gradient_action_upper(**changed)["curvature_debt_action_upper"],
                         baseline["curvature_debt_action_upper"])
        lam = F(3, 2)
        changed = dict(data, mass_lower=data["mass_lower"] * lam ** 3,
                       amplitude_upper=data["amplitude_upper"] * lam ** 2,
                       duration=data["duration"] / lam ** 2)
        for key in ("initial_gradient_upper", "terminal_gradient_lower", "drift_work_upper",
                    "reaction_gradient_work_upper"):
            changed[key] *= lam
        self.assertEqual(swirl_gradient_action_upper(**changed)["curvature_debt_action_upper"],
                         lam ** 2 * baseline["curvature_debt_action_upper"])

    def test_action_rejects_inconsistent_or_inexact_proposals(self):
        data = dict(nu=1, mass_lower=1, amplitude_upper=1,
                    initial_gradient_upper=1, terminal_gradient_lower=0,
                    drift_work_upper=0, reaction_gradient_work_upper=0,
                    duration=1, fisher_action_lower=0)
        for change in ({"nu": 0}, {"mass_lower": 0}, {"duration": 0},
                       {"initial_gradient_upper": -1}, {"terminal_gradient_lower": 2},
                       {"drift_work_upper": -1}, {"reaction_gradient_work_upper": -1},
                       {"fisher_action_lower": -1}, {"initial_gradient_upper": 0,
                                                          "fisher_action_lower": 1},
                       {"nu": 0.1}, {"duration": True}):
            with self.assertRaises(ValueError):
                swirl_gradient_action_upper(**(data | change))


if __name__ == "__main__":
    unittest.main()

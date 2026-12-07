"""Independent exact integration and budget controls for Q5 Bochner bounds."""

from fractions import Fraction as F
import unittest

from q5_bochner_budget import log_hessian_budget, log_hessian_only_budget, raw_hessian_budget
from q5_power_curvature import gaussian_power_curvature, power_source_mass_inputs


def mul(a, b):
    result = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def power(poly, p):
    result = [F(1)]
    for _ in range(p):
        result = mul(result, poly)
    return result


def derivative(poly):
    return [i*poly[i] for i in range(1, len(poly))] or [F(0)]


def integral(*polys):
    product = [F(1)]
    for poly in polys:
        product = mul(product, poly)
    return sum((2*a/F(i+1) for i, a in enumerate(product) if i % 2 == 0), F(0))


def one_dimensional_moments(eta, p):
    first = derivative(eta)
    second = derivative(first)
    z = integral(power(eta, p))
    # Derivatives are integrated directly, without Bochner identities.
    return {
        "g": integral(power(eta, p-2), first, first)/z,
        "g2": integral(power(eta, p-4), first, first, first, first)/z,
        "x": integral(power(eta, p-1), second)/z,
        "x2": integral(power(eta, p-2), second, second)/z,
        "xg": integral(power(eta, p-3), second, first, first)/z,
    }


def separable_moments(f, g, p):
    a, b = one_dimensional_moments(f, p), one_dimensional_moments(g, p)
    mean_g = a["g"]+b["g"]
    g2 = a["g2"]+b["g2"]+2*a["g"]*b["g"]
    mean_d = a["x"]-a["g"]+b["x"]-b["g"]
    h = a["x2"]-2*a["xg"]+a["g2"] + b["x2"]-2*b["xg"]+b["g2"]
    d2 = h + 2*(a["x"]-a["g"])*(b["x"]-b["g"])
    dg = a["xg"]-a["g2"] + b["xg"]-b["g2"]
    dg += (a["x"]-a["g"])*b["g"] + (b["x"]-b["g"])*a["g"]
    x2 = a["x2"]+b["x2"]+2*a["x"]*b["x"]
    xg = a["xg"]+b["xg"]+a["x"]*b["g"]+b["x"]*a["g"]
    q = a["x2"]+b["x2"]+2*a["g"]*b["g"]
    return mean_g, g2, mean_d, d2, dg, h, x2, xg, q


class BochnerBudgetTests(unittest.TestCase):
    def test_independent_two_dimensional_polynomial_identities(self):
        bump = power([F(1), F(0), F(-1)], 3)
        for p in (4, 5, 6, 8):
            pairs = [(bump, bump), (mul(bump, [F(2), F(1)]), mul(bump, [F(3), F(-1)]))]
            if p % 2 == 0:
                pairs.append((mul(bump, [F(0), F(1)]), bump))
            for f, g in pairs:
                with self.subTest(p=p, f=f, g=g):
                    mean_g, s, mean_d, d2, dg, h, x2, xg, q = separable_moments(f, g, p)
                    self.assertEqual(mean_d, -p*mean_g)
                    self.assertEqual(d2 + F(3*p, 2)*dg + F(p*p, 2)*s, h)
                    j = s-mean_g**2
                    shifted_var = d2 + F(3*p, 2)*dg + F(9*p*p, 16)*s - (mean_d+F(3*p, 4)*mean_g)**2
                    self.assertEqual(shifted_var, h+F(p*p, 16)*j)
                    self.assertEqual(x2+F(3*(p-2), 2)*xg+F((p-2)*(p-3), 2)*s, q)
                    raw_square = x2+F(3*(p-2), 2)*xg+F(9*(p-2)**2, 16)*s
                    self.assertEqual(raw_square, q+F((p-2)*(p+6), 16)*s)
                    self.assertLessEqual(s, F(10, p*p)*h)
                    self.assertLessEqual(s, F(10, (p-3)**2)*q)
                    actual = p*p*(4*x2+4*(p-1)*xg+(p-1)**2*s)-p*p*(p-1)**2*mean_g**2
                    self.assertGreaterEqual(actual, 0)
                    self.assertLessEqual(actual, log_hessian_budget(p, 1, h, j, F(2, 3))["curvature_variance_mass_upper"])
                    self.assertLessEqual(actual, raw_hessian_budget(p, 1, q, F(2, 3), dimension=2)["curvature_variance_mass_upper"])

    def test_anisotropic_gaussian_and_p2_exact_identity(self):
        for rates in ([F(1)], [F(1), F(2), F(3)], [F(1, 10000)]*4+[F(1)]):
            for p in (F(2), F(7, 2), F(4), F(365)):
                nu = F(1, 20)
                h = sum((a*a for a in rates), F(0))
                i = sum(rates, F(0))/p
                j, s = 2*h/(p*p), i*i+2*h/(p*p)
                q = h*(1-2/p)+s
                actual = gaussian_power_curvature(p, nu, rates)["curvature_variance"]
                bound = log_hessian_budget(p, nu, h, j, F(2, 3))["curvature_variance_mass_upper"]
                if p == 2:
                    self.assertEqual(actual, bound)
                else:
                    self.assertLessEqual(actual, bound)
                self.assertLessEqual(actual, log_hessian_only_budget(p, nu, h, F(2, 3), dimension=len(rates))["curvature_variance_mass_upper"])
                if p > 3:
                    self.assertLessEqual(actual, raw_hessian_budget(p, nu, q, F(2, 3), dimension=len(rates))["curvature_variance_mass_upper"])

    def test_explicit_five_dimensional_coefficients(self):
        quartic = raw_hessian_budget(4, 1, 1, 1, dimension=5)
        self.assertEqual(quartic["raw_hessian_coefficient"], 1104)
        log_quartic = log_hessian_only_budget(4, 1, 1, F(1, 3), dimension=5)
        self.assertEqual(log_quartic["curvature_variance_mass_upper"], F(620, 3))
        high = raw_hessian_budget(365, 1, 1, F(2, 3), dimension=5)
        self.assertEqual(high["raw_hessian_coefficient"], F(8511362228125, 3145056))
        # A bound is not an assertion that the input budget was established.
        self.assertFalse(high["same_trajectory_input_bounds_verified"])
        self.assertFalse(high["navier_stokes_blowup_proved"])

    def test_time_aggregation_viscosity_and_source_interface(self):
        first = raw_hessian_budget(365, F(1, 20), F(1, 30), F(2, 3))
        second = raw_hessian_budget(365, F(1, 20), F(2, 30), F(2, 3))
        joint = raw_hessian_budget(365, F(1, 20), F(3, 30), F(2, 3))
        key = "curvature_variance_mass_upper"
        self.assertEqual(first[key]+second[key], joint[key])
        doubled_nu = raw_hessian_budget(365, F(1, 10), F(3, 30), F(2, 3))
        self.assertEqual(doubled_nu[key], 4*joint[key])
        source = power_source_mass_inputs(365, 2, 3, joint[key])
        self.assertEqual(source["signed_source_mass_lower"], 2-joint["curvature_debt_mass_upper"])
        self.assertEqual(source["negative_source_mass_upper"], 3+joint["curvature_debt_mass_upper"])

    def test_degeneracies_and_invalid_inputs(self):
        self.assertEqual(log_hessian_budget(4, 0, 1, 2, 1)["curvature_variance_mass_upper"], 0)
        self.assertEqual(raw_hessian_budget(365, 1, 0, 1)["curvature_variance_mass_upper"], 0)
        for bad in (True, 0.1, "1e-3"):
            with self.assertRaises(ValueError):
                log_hessian_budget(4, bad, 1, 1, 1)
        for p, nu, h, j, theta in ((1, 1, 1, 1, 1), (4, -1, 1, 1, 1),
                                    (4, 1, -1, 1, 1), (4, 1, 1, -1, 1),
                                    (4, 1, 1, 1, 0)):
            with self.assertRaises(ValueError):
                log_hessian_budget(p, nu, h, j, theta)
        for p in (2, 3):
            with self.assertRaises(ValueError):
                raw_hessian_budget(p, 1, 1, 1)
        for dimension in (0, -1, True, F(5), 5.0):
            with self.assertRaises(ValueError):
                raw_hessian_budget(365, 1, 1, 1, dimension=dimension)


if __name__ == "__main__":
    unittest.main()

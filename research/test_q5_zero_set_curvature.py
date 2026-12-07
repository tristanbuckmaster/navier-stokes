"""Independent signed-swirl and zero-set curvature regressions; no PDE claim."""
from fractions import Fraction as F
import unittest
from q5_power_curvature import power_variance_from_integrals

def curvature_variance_from_integrals(nu, mass, gradient, square, *, p):
    return power_variance_from_integrals(p, nu, mass, gradient, square)["curvature_variance"]

def add(*polys):
    result = [F(0)] * max(map(len, polys))
    for poly in polys:
        for i, value in enumerate(poly):
            result[i] += value
    return result

def scale(poly, value):
    return [value * coefficient for coefficient in poly]

def mul(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result

def power(poly, exponent):
    result = [F(1)]
    for _ in range(exponent):
        result = mul(result, poly)
    return result

def derivative(poly):
    return [i * poly[i] for i in range(1, len(poly))] or [F(0)]

def integral(poly):
    """Exact integral on [-1,1], independent of the receiver."""
    return sum((2 * value / F(i + 1) for i, value in enumerate(poly) if i % 2 == 0), F(0))


class ZeroSetCurvatureTests(unittest.TestCase):
    def test_polynomial_original_gradients_and_curvature_moments(self):
            # Zero extension is C2 and has vanishing IBP boundary terms. These
            # are snapshot identities, not smooth finite-energy NS trajectories.
            bump = power([F(1), F(0), F(-1)], 3)
            for p in (4, 5, 6, 8):
                profiles = [bump]
                if p % 2 == 0:
                    profiles.append(mul(bump, [F(0), F(1)]))  # interior zero
                for eta in profiles:
                    for strain in ([F(7)], [F(0), F(0), F(1)], [F(2), F(-3), F(1), F(2)]):
                        with self.subTest(p=p, eta=eta, strain=strain):
                            nu = F(2, 3)
                            eta_x, eta_xx = derivative(eta), derivative(derivative(eta))
                            strain_x = derivative(strain)
                            grad2 = power(eta_x, 2)
                            mass = integral(power(eta, p))
                            mean_a = integral(mul(strain, power(eta, p))) / mass
                            ac = add(strain, [-mean_a])
                            c = add(scale(mul(eta, eta_xx), 2*p), scale(grad2, p*(p-1)))
                            gradient_integral = integral(mul(power(eta, p-2), grad2))
                            curvature_square = integral(mul(power(eta, p-4), power(c, 2)))
                            mean_b = -nu * integral(mul(power(eta, p-2), c)) / mass
                            self.assertEqual(mean_b, p*(p-1)*nu*gradient_integral/mass)
                            variance_b = curvature_variance_from_integrals(
                                nu, mass, gradient_integral, curvature_square, p=p)
                            self.assertEqual(variance_b, nu**2*curvature_square/mass-mean_b**2)
                            original = 2*p*nu*integral(mul(mul(power(eta, p-1), strain_x), eta_x))/mass
                            original += p*(p-1)*nu*integral(mul(mul(ac, power(eta, p-2)), grad2))/mass
                            covariance = -nu*integral(mul(mul(ac, power(eta, p-2)), c))/mass
                            self.assertEqual(original, covariance)
                            var_a = integral(mul(power(ac, 2), power(eta, p))) / mass
                            self.assertGreaterEqual((2*p-1)*var_a + original + variance_b/(4*(2*p-1)), 0)

    def test_full_moment_derivative_from_polynomial_lifted_equations(self):
            # In one dimension choose U'=2A exactly. This checks the lifted
            # transport/product algebra with boundary fluxes zero, not a 3D lift.
            eta = power([F(1), F(0), F(-1)], 3)
            strain = [F(2), F(-3), F(1), F(2)]
            pressure = [F(1, 7), F(-2, 5), F(3, 11)]
            velocity = [F(0)] + [2*value/F(i+1) for i, value in enumerate(strain)]
            nu = F(3, 5)
            eta_x, a_x = derivative(eta), derivative(strain)
            eta_t = add(scale(mul(velocity, eta_x), -1), scale(mul(strain, eta), -2),
                        scale(derivative(eta_x), nu))
            a_t = add(scale(mul(velocity, a_x), -1), scale(power(strain, 2), -1),
                      power(eta, 2), scale(pressure, -1), scale(derivative(a_x), nu))
            for p in (2, 3, 4, 5, 8):
                with self.subTest(p=p):
                    weight = power(eta, p)
                    mass = integral(weight)
                    first = integral(mul(strain, weight))
                    z_dot = p * integral(mul(power(eta, p-1), eta_t))
                    n_dot = integral(mul(a_t, weight)) + p*integral(mul(mul(strain, power(eta, p-1)), eta_t))
                    m_dot = -n_dot/mass + first*z_dot/mass**2
                    m = -first/mass
                    ac = add(strain, [m])
                    var_a = integral(mul(power(ac, 2), weight))/mass
                    pressure_swirl = integral(mul(add(pressure, scale(power(eta, 2), -1)), weight))/mass
                    mixed = 2*p*nu*integral(mul(mul(power(eta, p-1), a_x), eta_x))/mass
                    fisher_cov = p*(p-1)*nu*integral(mul(mul(ac, power(eta, p-2)), power(eta_x, 2)))/mass
                    self.assertEqual(m_dot, m*m + (2*p-1)*var_a + pressure_swirl + mixed + fisher_cov)

    def test_odd_signed_density_cannot_be_used_as_a_probability(self):
        eta = mul(power([F(1), F(0), F(-1)], 3), [F(0), F(1)])
        for p in (3, 5, 7):
            self.assertEqual(integral(power(eta, p)), 0)
        for p in (4, 6, 8):
            self.assertGreater(integral(power(eta, p)), 0)

    def test_simple_zero_has_a_curvature_integrability_threshold(self):
        # eta=x locally, Delta eta=0, |grad eta|^2=1. These are local
        # integrability controls only; boundary IBP does not hold for x on [-1,1].
        for denominator in (2, 4, 8, 16):
            eps = F(1, denominator)
            p2_truncated = 8 * (1/eps - 1)
            self.assertEqual(p2_truncated, 8*(denominator-1))
        self.assertEqual(2*F(12*12), 288)  # p4: integral144
        self.assertEqual(2*F(30*30, 3), 600)  # p6: integral900*x^2


if __name__ == "__main__":
    unittest.main()

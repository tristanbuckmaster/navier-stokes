"""Exact analytic controls for the nonnegative H2 spatial extension."""

from fractions import Fraction as F
import unittest

from q5_powerfield_budget import powerfield_snapshot_bound


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for degree, value in polynomial.items():
            result[degree] = result.get(degree, F(0)) + value
    return {degree: value for degree, value in result.items() if value}


def scale(polynomial, value):
    return {degree: coefficient*value for degree, coefficient in polynomial.items()
            if coefficient*value}


def product(left, right):
    result = {}
    for i, x in left.items():
        for j, y in right.items():
            result[i+j] = result.get(i+j, F(0)) + x*y
    return {degree: value for degree, value in result.items() if value}


def derivative(polynomial):
    return {degree-1: value*degree for degree, value in polynomial.items() if degree}


def integral(polynomial):
    return sum((F(2)*value/(degree+1) for degree, value in polynomial.items()
                if degree % 2 == 0), F(0))


def evaluate(polynomial, point):
    return sum((value*point**degree for degree, value in polynomial.items()), F(0))


def compact_profile():
    psi = {0: F(1), 2: F(-2), 4: F(1)}  # (1-x²)^2 on [-1,1]
    first = derivative(psi)
    second = derivative(first)
    gradient_ratio = {2: F(16)}  # (psi')²/psi in the positive interior
    return psi, first, second, gradient_ratio


class WeakPowerfieldTests(unittest.TestCase):
    def test_compact_c1_h2_profile_and_exact_fourth_gradient_integral(self):
        psi, first, second, ratio = compact_profile()
        for endpoint in (F(-1), F(1)):
            self.assertEqual(evaluate(psi, endpoint), 0)
            self.assertEqual(evaluate(first, endpoint), 0)
            # Zero extension is C1/H2 but not C2: the exterior second derivative is zero.
            self.assertEqual(evaluate(second, endpoint), 8)
        self.assertEqual(product(psi, ratio), product(first, first))
        self.assertEqual(integral(product(psi, second)), -integral(product(first, first)))
        fourth = integral(product(ratio, ratio))
        h2 = integral(product(second, second))
        self.assertEqual(fourth, F(512, 5))
        self.assertEqual(h2, F(128, 5))
        self.assertEqual(fourth/h2, 4)
        self.assertLess(fourth, 9*h2)

    def test_tensor_products_include_five_dimensional_weak_fields(self):
        psi, first, second, ratio = compact_profile()
        z = integral(product(psi, psi))
        k = integral(product(first, first))
        h = integral(product(second, second))
        s = integral(product(ratio, ratio))
        mixed = integral(product(psi, second))
        for d in (1, 2, 5, 17):
            # These product integrals retain mixed derivatives, not only diagonal terms.
            diagonal = d*h*z**(d-1)
            cross = F(0) if d == 1 else d*(d-1)*k*k*z**(d-2)
            laplacian_cross = F(0) if d == 1 else d*(d-1)*mixed*mixed*z**(d-2)
            self.assertEqual(diagonal+cross, diagonal+laplacian_cross)
            fourth = d*s*z**(d-1)+cross
            self.assertLessEqual(fourth, 9*(diagonal+laplacian_cross))

    def test_near_critical_weak_family_approaches_constant_nine(self):
        previous_gap = None
        for denominator in (4, 16, 64, 256):
            a = F(3, 2)+F(1, denominator)
            beta = 2*a-4
            self.assertGreater(beta, -1)  # local second-derivative square is integrable
            # Normalize J0 to one. Integrating a total derivative yields these moments.
            j1 = F(1)/(2*beta+3)
            j2 = j1*F(3)/(2*beta+5)
            fourth = 16*a**4*j2
            h2 = 4*a*a*(1-2*(2*a-1)*j1+(2*a-1)**2*j2)
            self.assertGreater(h2, 0)
            ratio = fourth/h2
            self.assertEqual(ratio, a*a/(a-1)**2)
            gap = 9-ratio
            self.assertGreater(gap, 0)
            if previous_gap is not None:
                self.assertLess(gap, previous_gap)
            previous_gap = gap
        self.assertLess(previous_gap, F(1, 10))
        self.assertEqual(2*F(3, 2)-4, -1)  # critical endpoint has a logarithmic divergence

    def test_signed_h2_field_has_a_nonintegrable_simple_zero(self):
        psi, _, _, _ = compact_profile()
        signed = {degree+1: value for degree, value in psi.items()}
        first, second = derivative(signed), derivative(derivative(signed))
        for endpoint in (F(-1), F(1)):
            self.assertEqual(evaluate(signed, endpoint), 0)
            self.assertEqual(evaluate(first, endpoint), 0)
        self.assertGreater(integral(product(second, second)), 0)
        self.assertEqual(evaluate(first, 0), 1)
        # On |x|<=1/4: f' >=1-6/16>=1/2 and |f|<=|x|.
        self.assertGreaterEqual(1-6*F(1, 4)**2, F(1, 2))
        for x in (F(1, 4), F(1, 8), F(1, 16)):
            self.assertLessEqual(abs(evaluate(signed, x)), x)
            self.assertGreaterEqual(evaluate(first, x), F(1, 2))
        # The rigorous lower integral on epsilon<|x|<1/4 is (1/8)(1/epsilon-4).
        lower_integrals = [F(1, 8)*(1/F(1, n)-4) for n in (8, 16, 32, 64)]
        self.assertTrue(all(a < b for a, b in zip(lower_integrals, lower_integrals[1:])))
        self.assertEqual(lower_integrals[-1], F(15, 2))

    def test_centered_spatial_receiver_on_a_weak_field_with_open_zero_region(self):
        psi, first, second, ratio = compact_profile()
        z = integral(product(psi, psi))
        gradient = integral(product(first, first))
        h2 = integral(product(second, second))
        for p in (F(2), F(4), F(365)):
            nu = F(3, 7)
            b_times_psi = scale(add(second, scale(ratio, 1/p)), -4*nu)
            mean = integral(product(psi, b_times_psi))/z
            variance = integral(product(b_times_psi, b_times_psi))/z-mean*mean
            self.assertEqual(mean, 4*nu*(1-1/p)*gradient/z)
            bound = powerfield_snapshot_bound(p, nu, z, gradient, h2)
            self.assertLessEqual(variance, bound['curvature_variance_upper'])
            self.assertFalse(bound['spatial_integrals_verified'])
            self.assertFalse(bound['same_trajectory_time_budget_verified'])
            self.assertFalse(bound['navier_stokes_blowup_proved'])


if __name__ == '__main__':
    unittest.main(verbosity=2)

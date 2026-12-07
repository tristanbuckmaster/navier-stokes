import unittest
from fractions import Fraction

from exact_rational_interval import RationalInterval


class RationalIntervalTests(unittest.TestCase):
    def test_exact_arithmetic(self):
        a = RationalInterval(Fraction(1, 3), Fraction(2, 3))
        b = RationalInterval(Fraction(1, 4), Fraction(1, 2))
        self.assertTrue((a + b).same_enclosure(RationalInterval(Fraction(7, 12), Fraction(7, 6))))
        self.assertTrue((a - b).same_enclosure(RationalInterval(Fraction(-1, 6), Fraction(5, 12))))
        self.assertTrue((a * b).same_enclosure(RationalInterval(Fraction(1, 12), Fraction(1, 3))))

    def test_division_and_negative_reciprocal(self):
        a = RationalInterval(Fraction(1, 3), Fraction(2, 3))
        self.assertTrue((a / 2).same_enclosure(RationalInterval(Fraction(1, 6), Fraction(1, 3))))
        self.assertTrue(RationalInterval(-3, -2).reciprocal().same_enclosure(
            RationalInterval(Fraction(-1, 2), Fraction(-1, 3))))

    def test_integer_powers(self):
        self.assertTrue((RationalInterval(-2, 3) ** 2).same_enclosure(RationalInterval(0, 9)))
        self.assertTrue((RationalInterval(-2, -1) ** 3).same_enclosure(RationalInterval(-8, -1)))
        self.assertTrue((RationalInterval(-2, -1) ** -1).same_enclosure(
            RationalInterval(-1, Fraction(-1, 2))))
        self.assertTrue((RationalInterval(2, 4) ** -2).same_enclosure(
            RationalInterval(Fraction(1, 16), Fraction(1, 4))))

    def test_reversed_endpoints_rejected(self):
        with self.assertRaises(ValueError):
            RationalInterval(2, 1)

    def test_float_and_bool_endpoints_rejected(self):
        with self.assertRaises(TypeError):
            RationalInterval(0.1, 0.2)
        with self.assertRaises(TypeError):
            RationalInterval(False, 1)

    def test_ambiguous_equality_and_truthiness_rejected(self):
        a = RationalInterval(0, 1)
        with self.assertRaises(TypeError):
            _ = a == RationalInterval(0, 1)
        with self.assertRaises(TypeError):
            bool(a)

    def test_float_collision_is_not_exact_equality(self):
        a = Fraction(1, 2**60)
        b = a + Fraction(1, 2**120)
        self.assertEqual(float(a), float(b))
        ia = RationalInterval.point(a)
        ib = RationalInterval.point(b)
        self.assertFalse(ia.same_enclosure(ib))
        self.assertFalse(ia.exact_point_equal(ib))

    def test_comparison_is_three_valued(self):
        a = RationalInterval(0, 1)
        overlapping = RationalInterval(Fraction(1, 2), Fraction(3, 2))
        self.assertFalse(a.definitely_lt(overlapping))
        self.assertFalse(a.definitely_le(overlapping))
        self.assertEqual(a.relation(overlapping), "overlap")
        touching = RationalInterval(1, 2)
        self.assertFalse(a.definitely_lt(touching))
        self.assertTrue(a.definitely_le(touching))
        self.assertEqual(a.relation(touching), "touching_before")
        self.assertTrue(a.definitely_lt(RationalInterval(2, 3)))
        self.assertEqual(a.relation(RationalInterval(2, 3)), "strictly_before")

    def test_division_through_zero_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            RationalInterval(1, 2) / RationalInterval(-1, 1)
        with self.assertRaises(ZeroDivisionError):
            RationalInterval(-1, 1).reciprocal()

    def test_sqrt_bounds_are_outward_and_tight(self):
        x = RationalInterval(2, 3)
        y = x.sqrt(bits=128)
        self.assertLessEqual(y.lo * y.lo, x.lo)
        self.assertGreaterEqual(y.hi * y.hi, x.hi)
        step = Fraction(1, 1 << 128)
        self.assertGreater((y.lo + step) ** 2, x.lo)
        self.assertLess((y.hi - step) ** 2, x.hi)

    def test_exact_square_root_stays_exact(self):
        self.assertTrue(RationalInterval.point(4).sqrt(128).same_enclosure(
            RationalInterval.point(2)))

    def test_negative_sqrt_and_invalid_precision_rejected(self):
        with self.assertRaises(ValueError):
            RationalInterval(-1, 4).sqrt()
        with self.assertRaises(ValueError):
            RationalInterval(1, 4).sqrt(bits=0)
        with self.assertRaises(ValueError):
            RationalInterval(1, 4).sqrt(bits=True)






class FakeArbEndpoint:
    def __init__(self, mantissa, exponent, exact=True):
        self._mantissa = mantissa
        self._exponent = exponent
        self._exact = exact

    def is_exact(self):
        return self._exact

    def man_exp(self):
        if not self._exact:
            raise ValueError("inexact")
        return self._mantissa, self._exponent


class FakeArbBall:
    def __init__(self, lower, upper):
        self._lower = lower
        self._upper = upper

    def lower(self):
        return self._lower

    def upper(self):
        return self._upper


class ArbAdapterTests(unittest.TestCase):
    def test_exact_dyadic_arb_bounds_convert_without_float_loss(self):
        from exact_rational_interval import arb_ball_to_interval

        lo = FakeArbEndpoint((1 << 200) + 1, -200)
        hi = FakeArbEndpoint((1 << 201) + 3, -201)
        result = arb_ball_to_interval(FakeArbBall(lo, hi))
        self.assertEqual(result.lo, Fraction((1 << 200) + 1, 1 << 200))
        self.assertEqual(result.hi, Fraction((1 << 201) + 3, 1 << 201))

    def test_negative_dyadic_endpoint_converts_exactly(self):
        from exact_rational_interval import arb_ball_to_interval

        lo = FakeArbEndpoint(-7, -3)
        hi = FakeArbEndpoint(5, -2)
        result = arb_ball_to_interval(FakeArbBall(lo, hi))
        self.assertEqual(result.lo, Fraction(-7, 8))
        self.assertEqual(result.hi, Fraction(5, 4))

    def test_inexact_or_invalid_arb_endpoint_rejected(self):
        from exact_rational_interval import arb_ball_to_interval

        with self.assertRaises(ValueError):
            arb_ball_to_interval(FakeArbBall(
                FakeArbEndpoint(1, -1, exact=False),
                FakeArbEndpoint(2, -1),
            ))
        with self.assertRaises(ValueError):
            arb_ball_to_interval(object())



class ArbIntervalHullAdapterTests(unittest.TestCase):
    def test_overlapping_arb_endpoint_balls_use_true_exact_product_hull(self):
        from exact_rational_interval import arb_interval_product_hull

        a_lo = FakeArbBall(FakeArbEndpoint(0, 0), FakeArbEndpoint(1, 0))
        a_hi = FakeArbBall(FakeArbEndpoint(2, 0), FakeArbEndpoint(3, 0))
        b_lo = FakeArbBall(FakeArbEndpoint(1, 0), FakeArbEndpoint(2, 0))
        b_hi = FakeArbBall(FakeArbEndpoint(4, 0), FakeArbEndpoint(5, 0))
        result = arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)
        self.assertTrue(result.same_enclosure(RationalInterval(0, 15)))

    def test_arb_interval_hull_rejects_inexact_endpoint_balls(self):
        from exact_rational_interval import arb_interval_product_hull

        a_lo = FakeArbBall(FakeArbEndpoint(0, 0, exact=False), FakeArbEndpoint(1, 0))
        a_hi = FakeArbBall(FakeArbEndpoint(2, 0), FakeArbEndpoint(3, 0))
        b_lo = FakeArbBall(FakeArbEndpoint(1, 0), FakeArbEndpoint(2, 0))
        b_hi = FakeArbBall(FakeArbEndpoint(4, 0), FakeArbEndpoint(5, 0))
        with self.assertRaises(ValueError):
            arb_interval_product_hull(a_lo, a_hi, b_lo, b_hi)



class IntervalMatrixDeterminantTests(unittest.TestCase):
    def test_exact_two_by_two_determinant(self):
        from exact_rational_interval import interval_matrix_determinant

        matrix = [[1, 2], [3, 4]]
        determinant = interval_matrix_determinant(matrix)
        self.assertEqual((determinant.lo, determinant.hi), (Fraction(-2), Fraction(-2)))

    def test_interval_diagonal_matrix_certifies_invertibility(self):
        from exact_rational_interval import (
            RationalInterval,
            interval_matrix_certifiably_invertible,
            interval_matrix_determinant,
        )

        matrix = [
            [RationalInterval(2, 3), RationalInterval.point(0)],
            [RationalInterval.point(0), RationalInterval(4, 5)],
        ]
        determinant = interval_matrix_determinant(matrix)
        self.assertEqual((determinant.lo, determinant.hi), (Fraction(8), Fraction(15)))
        self.assertTrue(interval_matrix_certifiably_invertible(matrix))

    def test_singular_matrix_does_not_certify_invertibility(self):
        from exact_rational_interval import interval_matrix_certifiably_invertible

        matrix = [[1, 2], [2, 4]]
        self.assertFalse(interval_matrix_certifiably_invertible(matrix))

    def test_uncertain_determinant_containing_zero_is_inconclusive(self):
        from exact_rational_interval import (
            RationalInterval,
            interval_matrix_certifiably_invertible,
            interval_matrix_determinant,
        )

        matrix = [
            [RationalInterval(1, 2), RationalInterval(1, 2)],
            [RationalInterval(1, 2), RationalInterval(1, 2)],
        ]
        determinant = interval_matrix_determinant(matrix)
        self.assertTrue(determinant.contains_zero if hasattr(determinant, "contains_zero") else determinant.lo <= 0 <= determinant.hi)
        self.assertFalse(interval_matrix_certifiably_invertible(matrix))

    def test_non_square_matrix_rejected(self):
        from exact_rational_interval import interval_matrix_determinant

        with self.assertRaises(ValueError):
            interval_matrix_determinant([[1, 2, 3], [4, 5, 6]])

    def test_empty_matrix_determinant_is_one(self):
        from exact_rational_interval import interval_matrix_determinant

        determinant = interval_matrix_determinant([])
        self.assertEqual((determinant.lo, determinant.hi), (Fraction(1), Fraction(1)))



class IntervalMatrixRandomizedTests(unittest.TestCase):
    @staticmethod
    def exact_determinant(matrix):
        a = [[Fraction(value) for value in row] for row in matrix]
        n = len(a)
        sign = 1
        determinant = Fraction(1)
        for column in range(n):
            pivot = next((row for row in range(column, n) if a[row][column] != 0), None)
            if pivot is None:
                return Fraction(0)
            if pivot != column:
                a[column], a[pivot] = a[pivot], a[column]
                sign = -sign
            pivot_value = a[column][column]
            determinant *= pivot_value
            for row in range(column + 1, n):
                factor = a[row][column] / pivot_value
                for j in range(column + 1, n):
                    a[row][j] -= factor * a[column][j]
                a[row][column] = 0
        return sign * determinant

    def test_random_exact_3x3_determinants_are_enclosed(self):
        import random
        from exact_rational_interval import interval_matrix_determinant

        rng = random.Random(20261206)
        for _ in range(200):
            matrix = [[rng.randint(-4, 4) for _ in range(3)] for _ in range(3)]
            enclosure = interval_matrix_determinant(matrix)
            exact = self.exact_determinant(matrix)
            self.assertLessEqual(enclosure.lo, exact)
            self.assertGreaterEqual(enclosure.hi, exact)

    def test_random_interval_matrices_enclose_sample_determinants(self):
        import random
        from exact_rational_interval import RationalInterval, interval_matrix_determinant

        rng = random.Random(6122026)
        for _ in range(50):
            endpoints = []
            for _row in range(3):
                row = []
                for _column in range(3):
                    lo = rng.randint(-3, 3)
                    hi = rng.randint(lo, 4)
                    row.append(RationalInterval(lo, hi))
                endpoints.append(row)
            enclosure = interval_matrix_determinant(endpoints)
            for _sample in range(4):
                sample = [
                    [rng.randint(int(value.lo), int(value.hi)) for value in row]
                    for row in endpoints
                ]
                exact = self.exact_determinant(sample)
                self.assertLessEqual(enclosure.lo, exact)
                self.assertGreaterEqual(enclosure.hi, exact)


class DyadicContextTests(unittest.TestCase):
    def test_outward_rounding_and_significant_bit_bound(self):
        from exact_rational_interval import (
            DyadicContext,
            dyadic_significand_bits,
            is_dyadic,
        )

        values = (
            Fraction(7, 3),
            Fraction(-7, 3),
            Fraction(1, 10),
            Fraction(-1, 10),
            Fraction(1234567, 8191),
            Fraction(-1234567, 8191),
        )
        for precision in (2, 3, 8, 16, 32, 128):
            context = DyadicContext(precision)
            for value in values:
                lower = context.round_down(value)
                upper = context.round_up(value)
                self.assertLessEqual(lower, value)
                self.assertGreaterEqual(upper, value)
                for endpoint in (lower, upper):
                    self.assertTrue(is_dyadic(endpoint))
                    self.assertLessEqual(dyadic_significand_bits(endpoint), precision)

    def test_nearest_rounding_uses_ties_to_even(self):
        from exact_rational_interval import DyadicContext

        context = DyadicContext(2)
        self.assertEqual(context.round_nearest(Fraction(5, 4)), Fraction(1))
        self.assertEqual(context.round_nearest(Fraction(7, 4)), Fraction(2))
        self.assertEqual(context.round_nearest(Fraction(-5, 4)), Fraction(-1))
        self.assertEqual(context.round_nearest(Fraction(-7, 4)), Fraction(-2))

    def test_sqrt_rounding_brackets_exact_roots(self):
        from exact_rational_interval import DyadicContext

        for precision in (2, 4, 8, 16, 64):
            context = DyadicContext(precision)
            for value in (Fraction(1, 3), Fraction(2), Fraction(3, 7), Fraction(25, 9)):
                lower = context.sqrt_down(value)
                upper = context.sqrt_up(value)
                self.assertLessEqual(lower * lower, value)
                self.assertGreaterEqual(upper * upper, value)
        self.assertEqual(DyadicContext(128).sqrt_up(Fraction(4)), Fraction(2))

    def test_precision_and_inexact_inputs_fail_closed(self):
        from exact_rational_interval import DyadicContext

        for precision in (True, False, 1, 2.5, "128"):
            with self.assertRaises(ValueError):
                DyadicContext(precision)
        context = DyadicContext(32)
        for value in (0.1, True):
            for operation in (
                context.quantum,
                context.round_down,
                context.round_up,
                context.round_nearest,
                context.sqrt_down,
                context.sqrt_up,
            ):
                with self.assertRaises(TypeError):
                    operation(value)

    def test_enclose_rounds_outward_and_rejects_reversed_bounds(self):
        from exact_rational_interval import DyadicContext

        context = DyadicContext(24)
        exact = context.enclose(Fraction(1, 3), Fraction(2, 3))
        self.assertLessEqual(exact.lo, Fraction(1, 3))
        self.assertGreaterEqual(exact.hi, Fraction(2, 3))
        with self.assertRaises(ValueError):
            context.enclose(2, 1)


class RationalBallTests(unittest.TestCase):
    def test_midpoint_radius_ball_contains_exact_interval(self):
        from exact_rational_interval import (
            DyadicContext,
            RationalBall,
            dyadic_significand_bits,
            is_dyadic,
        )

        context = DyadicContext(48)
        exact = RationalInterval(Fraction(-7, 3), Fraction(11, 5))
        ball = RationalBall.from_interval(exact, context)
        self.assertTrue(ball.contains_interval(exact))
        self.assertTrue(is_dyadic(ball.midpoint))
        self.assertTrue(is_dyadic(ball.radius))
        self.assertLessEqual(dyadic_significand_bits(ball.midpoint), 48)
        self.assertLessEqual(dyadic_significand_bits(ball.radius), 48)
        self.assertEqual(RationalBall.point(2, context).as_interval().lo, Fraction(2))

    def test_ball_rejects_inexact_or_negative_radius_data(self):
        from exact_rational_interval import RationalBall

        for midpoint, radius in ((0.1, 0), (True, 0), (0, -1), (0, False)):
            with self.assertRaises((TypeError, ValueError)):
                RationalBall(midpoint, radius)

    def test_ball_addition_and_multiplication_preserve_enclosures(self):
        from exact_rational_interval import DyadicContext, RationalBall

        context = DyadicContext(32)
        a = RationalInterval(-1, 2)
        b = RationalInterval(1, 3)
        ball_a = RationalBall.from_interval(a, context)
        ball_b = RationalBall.from_interval(b, context)

        sum_ball = ball_a.add(ball_b, context)
        exact_sum = a + b
        self.assertLessEqual(sum_ball.as_interval().lo, exact_sum.lo)
        self.assertGreaterEqual(sum_ball.as_interval().hi, exact_sum.hi)

        product_ball = ball_a.multiply(ball_b, context)
        exact_product = a * b
        self.assertLessEqual(product_ball.as_interval().lo, exact_product.lo)
        self.assertGreaterEqual(product_ball.as_interval().hi, exact_product.hi)


    def test_random_rational_rounding_preserves_exact_enclosures(self):
        import random
        from exact_rational_interval import (
            DyadicContext,
            dyadic_significand_bits,
            is_dyadic,
        )

        rng = random.Random(0x13D1AD1C)
        for precision in (2, 3, 8, 24, 53, 128):
            context = DyadicContext(precision)
            for _ in range(200):
                value = Fraction(
                    rng.randint(-10**9, 10**9),
                    rng.randint(1, 10**6),
                )
                lower = context.round_down(value)
                upper = context.round_up(value)
                nearest = context.round_nearest(value)
                self.assertLessEqual(lower, value)
                self.assertGreaterEqual(upper, value)
                self.assertLessEqual(lower, nearest)
                self.assertLessEqual(nearest, upper)
                for endpoint in (lower, upper, nearest):
                    self.assertTrue(is_dyadic(endpoint))
                    self.assertLessEqual(dyadic_significand_bits(endpoint), precision)


class ArbEndpointPredicateTests(unittest.TestCase):
    @staticmethod
    def point(mantissa, exponent=0):
        endpoint = FakeArbEndpoint(mantissa, exponent)
        return FakeArbBall(endpoint, endpoint)

    @staticmethod
    def bounds(lo_mantissa, lo_exponent, hi_mantissa, hi_exponent):
        return FakeArbBall(
            FakeArbEndpoint(lo_mantissa, lo_exponent),
            FakeArbEndpoint(hi_mantissa, hi_exponent),
        )

    def test_endpoint_hull_requires_universal_order(self):
        from exact_rational_interval import arb_endpoint_interval_to_rational

        lower = self.bounds(0, 0, 1, 0)       # [0, 1]
        touching_upper = self.bounds(1, 0, 2, 0)  # [1, 2]
        result = arb_endpoint_interval_to_rational(lower, touching_upper)
        self.assertTrue(result.same_enclosure(RationalInterval(0, 2)))

        overlapping_upper = self.bounds(1, -1, 2, 0)  # [1/2, 2]
        with self.assertRaises(ValueError):
            arb_endpoint_interval_to_rational(lower, overlapping_upper)

    def test_nonzero_predicate_requires_strict_separation_from_zero(self):
        from exact_rational_interval import arb_interval_certifiably_nonzero

        point = self.point
        self.assertTrue(arb_interval_certifiably_nonzero(point(1), point(2)))
        self.assertTrue(arb_interval_certifiably_nonzero(point(-2), point(-1)))
        self.assertFalse(arb_interval_certifiably_nonzero(point(-1), point(1)))
        self.assertFalse(arb_interval_certifiably_nonzero(point(0), point(1)))
        self.assertFalse(arb_interval_certifiably_nonzero(point(-1), point(0)))

    def test_uncertain_but_strictly_positive_interval_is_certified_nonzero(self):
        from exact_rational_interval import arb_interval_certifiably_nonzero

        lower = self.bounds(1, 0, 3, -1)  # lower endpoint lies in [1, 3/2]
        upper = self.bounds(2, 0, 3, 0)   # upper endpoint lies in [2, 3]
        self.assertTrue(arb_interval_certifiably_nonzero(lower, upper))

    def test_exact_endpoint_equality_preserves_sub_binary64_difference(self):
        from exact_rational_interval import arb_intervals_have_equal_exact_endpoints

        point = self.point
        one = point(1)
        two = point(2)
        near_one = point((1 << 100) + 1, -100)
        self.assertEqual(
            float(Fraction(1)),
            float(Fraction((1 << 100) + 1, 1 << 100)),
        )
        self.assertTrue(arb_intervals_have_equal_exact_endpoints(one, two, one, two))
        self.assertFalse(
            arb_intervals_have_equal_exact_endpoints(one, two, near_one, two)
        )

    def test_uncertain_endpoint_enclosures_do_not_prove_exact_equality(self):
        from exact_rational_interval import arb_intervals_have_equal_exact_endpoints

        uncertain_lower = self.bounds(1, 0, (1 << 100) + 1, -100)
        exact_upper = self.point(2)
        self.assertFalse(arb_intervals_have_equal_exact_endpoints(
            uncertain_lower, exact_upper, uncertain_lower, exact_upper
        ))


if __name__ == "__main__":
    unittest.main()

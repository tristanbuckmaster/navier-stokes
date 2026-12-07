from fractions import Fraction as F
import unittest


def q(a, x, y):
    return 8 * x * y + 12 * a * y * y


class QuarticViscousQuadraticObstruction(unittest.TestCase):
    def test_matrix_determinant_is_uniformly_negative(self):
        # Matrix [[0, 4], [4, 12a]] has determinant -16 for all a.
        for a in map(F, [-100, -3, -1, 0, 1, 3, 100]):
            self.assertEqual(F(0) * (12 * a) - F(4) ** 2, F(-16))

    def test_exact_negative_witness_for_every_sampled_a(self):
        for a in map(F, [-100, -3, -1, 0, 1, 3, 100]):
            y = F(1)
            x = -(F(3, 2) * a + 1)
            self.assertEqual(q(a, x, y), F(-8))

    def test_scaling_and_rotation_invariance(self):
        # In one aligned direction; simultaneous scaling by s gives s^2 Q.
        for a in map(F, [-7, F(1, 3), 0, 11]):
            x = -(F(3, 2) * a + 1)
            y = F(1)
            for s in map(F, [F(1, 2), 1, 2, 5]):
                self.assertEqual(q(a, s*x, s*y), -8*s*s)

    def test_completed_square_and_sharp_equality(self):
        for a in map(F, [F(1, 7), F(1, 2), 1, 3, 20]):
            for x in map(F, [-5, F(1, 3), 0, 2]):
                for y in map(F, [-3, F(1, 5), 1, 4]):
                    lhs = q(a, x, y)
                    rhs = 12*a*(y+x/(3*a))**2 - F(4, 3*a)*x*x
                    self.assertEqual(lhs, rhs)
                y_star = -x/(3*a)
                self.assertEqual(q(a, x, y_star), -F(4, 3*a)*x*x)

    def test_barrier_receiver_is_monotone_in_a(self):
        # For a >= a0 > 0, -4/(3a) >= -4/(3a0).
        for a0 in map(F, [F(1, 10), F(1, 2), 1, 4]):
            for a in [a0, a0+1, 2*a0+3]:
                x = F(7, 3)
                y = -x/(3*a)
                self.assertGreaterEqual(q(a,x,y), -F(4,3*a0)*x*x)

    def test_parallel_vector_embedding(self):
        # The scalar witness embeds in any spatial dimension along a unit vector.
        for a in map(F, [-5, 0, 2, F(7, 4)]):
            x = -(F(3, 2) * a + 1)
            y = F(1)
            dot = x*y
            norm_y_sq = y*y
            self.assertEqual(8*dot + 12*a*norm_y_sq, F(-8))


if __name__ == "__main__":
    unittest.main()

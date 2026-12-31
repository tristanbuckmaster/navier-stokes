












from fractions import Fraction

import numpy as np
from flint import arb, arb_mat, fmpq, fmpq_poly

from ..arith.checks import require
from ..arith.precision import working_precision

PRECISION = 320
Z_DEGREE = 6


def rational(value):

    exact = Fraction(value)
    return fmpq(exact.numerator, exact.denominator)


def legendre(degree, y):

    polynomials = [fmpq_poly([1]), y]
    for j in range(1, degree):

        polynomials.append(((2 * j + 1) * y * polynomials[j] - j * polynomials[j - 1]) / (j + 1))
    return polynomials[: degree + 1]


def integral(polynomial, start, end):

    antiderivative = polynomial.integral()
    return antiderivative(end) - antiderivative(start)


def midpoints(M):

    return np.array(
        [[float(M[i, j].mid()) for j in range(M.ncols())] for i in range(M.nrows())],
        dtype=np.float64,
    )


def exact_midpoints(M):

    return arb_mat([[M[i, j].mid() for j in range(M.ncols())] for i in range(M.nrows())])


def positive_definite(G, G_mid, scale):






    try:
        L_c = np.linalg.inv(np.linalg.cholesky(G_mid * scale[:, None] * scale)) * scale
    except np.linalg.LinAlgError:
        return False
    if not np.all(np.isfinite(L_c)):
        return False
    F = arb_mat(L_c.tolist())
    P = (F * G) * F.transpose()
    n = P.nrows()
    return all(sum(abs(P[i, j] - (1 if i == j else 0)).upper() for j in range(n)) < 1 for i in range(n))


def check_patch(segments, layers, H, k, q, upper, lower):









    with working_precision(PRECISION):
        t = fmpq_poly([0, 1])
        segment_count = len(segments)
        require(k > 0 and segments[0][0] > 0, "k > 0 and the patch lies in r > 0")

        P_z = legendre(Z_DEGREE, 2 * t / rational(H) - 1)
        g = [P_z[j] - P_z[j + 1] for j in range(Z_DEGREE)]
        g_at_plane = [g_j(0) for g_j in g]
        require(all(g_j(rational(H)) == 0 for g_j in g), "the z-factors vanish at z = H")
        g_prime = [g_j.derivative() for g_j in g]


        radial_count = segment_count - 1 + segment_count * (q - 1)
        dimension = Z_DEGREE * radial_count
        moments_per_segment = q + 2
        gram = [[arb(0) for _ in range(dimension)] for _ in range(dimension)]
        T = arb_mat(dimension, segment_count * moments_per_segment)

        for s, (r_1, r_2) in enumerate(segments):
            strips = layers[s]
            require(strips[0][0] == 0 and strips[-1][1] == H, "the layers of a segment tile [0, H]")
            require(
                all(strips[i][1] == strips[i + 1][0] for i in range(len(strips) - 1)),
                "the layers are adjacent",
            )
            require(all(z_1 < z_2 and b > 0 for z_1, z_2, b in strips), "each layer has z1 < z2 and b > 0")


            mass_z = [
                [
                    arb(sum(integral(g[u] * g[v], rational(z_1), rational(z_2)) / rational(b) for z_1, z_2, b in strips))
                    for v in range(Z_DEGREE)
                ]
                for u in range(Z_DEGREE)
            ]
            stiffness_z = [
                [
                    arb(
                        sum(
                            integral(g_prime[u] * g_prime[v], rational(z_1), rational(z_2)) / rational(b)
                            for z_1, z_2, b in strips
                        )
                    )
                    for v in range(Z_DEGREE)
                ]
                for u in range(Z_DEGREE)
            ]

            left, right = rational(r_1), rational(r_2)
            width = right - left
            P_r = legendre(q + 1, (2 * t - left - right) / width)
            radial = []
            if s > 0:
                radial.append((s - 1, (right - t) / width))
            if s < segment_count - 1:
                radial.append((s, (t - left) / width))
            for i in range(q - 1):
                radial.append((segment_count - 1 + s * (q - 1) + i, P_r[i + 2] - P_r[i]))


            log_ratio = (arb(right) / arb(left)).log()

            for row, f_row in radial:
                f_row_prime = f_row.derivative()

                for j in range(moments_per_segment):
                    moment = arb(integral(f_row * t * P_r[j], left, right)) * arb((2 * j + 1) / width).sqrt()
                    for u in range(Z_DEGREE):
                        T[Z_DEGREE * row + u, s * moments_per_segment + j] = moment * g_at_plane[u]
                for column, f_column in radial:
                    product = f_row * f_column
                    product_at_zero = product(0)

                    radial_stiffness = arb(integral(f_row_prime * f_column.derivative() * t, left, right)) + k * k * (
                        arb(integral((product - product_at_zero) // t, left, right)) + arb(product_at_zero) * log_ratio
                    )

                    radial_mass = arb(integral(product * t, left, right))
                    for u in range(Z_DEGREE):
                        for v in range(Z_DEGREE):
                            gram[Z_DEGREE * row + u][Z_DEGREE * column + v] += (
                                radial_stiffness * mass_z[u][v] + radial_mass * stiffness_z[u][v]
                            )

        G = arb_mat(gram)
        G_mid = midpoints(G)
        scale = np.diag(G_mid) ** -0.5
        require(positive_definite(G, G_mid, scale), "the Gram matrix G is positive definite")
        G_inverse = np.linalg.inv(G_mid * scale[:, None] * scale) * scale[:, None] * scale

        X = arb_mat((G_inverse @ midpoints(T)).tolist())
        for _ in range(2):
            X = exact_midpoints(X + arb_mat((G_inverse @ midpoints(T - G * X)).tolist()))

        TX = T.transpose() * X
        margin = TX + TX.transpose() - X.transpose() * (G * X) - arb_mat(upper.tolist()) - arb_mat(lower.tolist())
        n = margin.nrows()
        require(
            upper.shape == (n, n) and np.array_equal(upper, upper.T) and np.array_equal(lower, lower.T),
            "H and L are symmetric of the order of the moments",
        )


        W = np.empty((n, n), dtype=object)
        R = np.empty((n, n), dtype=object)
        for i in range(n):
            for j in range(n):
                W[i, j] = margin[i, j].mid()
                R[i, j] = arb(1) if i == j else arb(0)
        for j in range(n):
            if not W[j, j] > 0:
                return False, j
            multipliers = np.empty(n - j - 1, dtype=object)
            for i in range(j + 1, n):
                multipliers[i - j - 1] = (W[i, j] / W[j, j]).mid()
            W[j + 1 :, j + 1 :] -= np.outer(multipliers, W[j, j + 1 :])
            R[j + 1 :, : j + 1] -= np.outer(multipliers, R[j, : j + 1])
            if j % 16 == 0 and j < n - 1:
                for i in range(j + 1, n):
                    for c in range(j + 1, n):
                        W[i, c] = W[i, c].mid()

        pivot_roots = [W[i, i].mid().sqrt() for i in range(n)]
        R_scaled = exact_midpoints(arb_mat([[R[i, c] / pivot_roots[i] for c in range(n)] for i in range(n)]))

        E = (R_scaled * margin) * R_scaled.transpose()
        for i in range(n):
            off_diagonal = sum(abs(E[i, c]) for c in range(n) if c != i)
            if not E[i, i] > off_diagonal:
                return False, n
            if not R_scaled[i, i] > 0 or any(R_scaled[i, c] != 0 for c in range(i + 1, n)):
                return False, n
        return True, n

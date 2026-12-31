









from math import comb

from flint import arb, arb_mat, fmpq, fmpq_mat, fmpq_poly

from ..arith.checks import require
from ..arith.precision import working_precision

PRECISION = 320
Z_DEGREE = 6


def exact(value):

    return fmpq(*float(value).as_integer_ratio())


def bernstein(degree, a, c):

    x = fmpq_poly([0, 1])
    rising = (x - a) / (c - a)
    falling = (c - x) / (c - a)
    return [comb(degree, i) * rising ** i * falling ** (degree - i) for i in range(degree + 1)]


def integral(polynomial, a, c):

    primitive = polynomial.integral()
    return primitive(c) - primitive(a)


def check_patch(segments, layers, H, k, q, upper, lower):









    with working_precision(PRECISION):
        x = fmpq_poly([0, 1])
        segment_count = len(segments)
        require(segments[0][0] > 0, "the patch lies in r > 0")
        require(all(segments[s][1] == segments[s + 1][0] for s in range(segment_count - 1)),
                "the segments are adjacent")

        z_basis = bernstein(Z_DEGREE, fmpq(0), exact(H))[:Z_DEGREE]
        radial_count = segment_count * q - 1
        G = fmpq_mat(Z_DEGREE * radial_count, Z_DEGREE * radial_count)
        Y = arb_mat(Z_DEGREE * radial_count, segment_count * (q + 2))

        for s, (a, c) in enumerate(segments):
            segment_layers = layers[s]
            require(segment_layers[0][0] == 0 and segment_layers[-1][1] == H,
                    "the layers of a segment tile [0, H]")
            require(all(segment_layers[i][1] == segment_layers[i + 1][0]
                        for i in range(len(segment_layers) - 1)),
                    "the layers are adjacent")
            require(all(z1 < z2 and b > 0 for z1, z2, b in segment_layers),
                    "each layer has z1 < z2 and b > 0")


            mass_z = [[sum(integral(z_basis[v] * z_basis[w], exact(z1), exact(z2)) / exact(b)
                           for z1, z2, b in segment_layers)
                       for w in range(Z_DEGREE)] for v in range(Z_DEGREE)]
            stiffness_z = [[sum(integral(z_basis[v].derivative() * z_basis[w].derivative(),
                                         exact(z1), exact(z2)) / exact(b)
                                for z1, z2, b in segment_layers)
                            for w in range(Z_DEGREE)] for v in range(Z_DEGREE)]


            radial = [(s * q + j - 1, f) for j, f in enumerate(bernstein(q, a, c))
                      if 0 < s * q + j < segment_count * q]

            t = (2 * x - a - c) / (c - a)
            for i1, f in radial:

                for j in range(q + 2):
                    legendre = fmpq_poly.legendre_p(j)(t)
                    Y[Z_DEGREE * i1, s * (q + 2) + j] = (arb(integral(x * f * legendre, a, c))
                                                        * arb((2 * j + 1) / (c - a)).sqrt())
                for i2, g in radial:
                    radial_stiffness = (integral(x * f.derivative() * g.derivative(), a, c)
                                        + k * k * integral(f * g, a, c) / a)
                    radial_mass = integral(x * f * g, a, c)
                    for v in range(Z_DEGREE):
                        for w in range(Z_DEGREE):
                            row, column = Z_DEGREE * i1 + v, Z_DEGREE * i2 + w
                            G[row, column] = G[row, column] + (radial_stiffness * mass_z[v][w]
                                                               + radial_mass * stiffness_z[v][w])

        A = Y.transpose() * arb_mat(G).solve(Y, algorithm="precond")

        n = A.nrows()
        require(upper.shape == lower.shape == (n, n), "H and L have the order of the moments")
        require(bool((upper == upper.T).all()) and bool((lower == lower.T).all()),
                "H and L are symmetric")


        W = [[A[row, column] - arb(upper[row, column]) - arb(lower[row, column])
              for column in range(row + 1)] for row in range(n)]


        for j in range(n):
            pivot = W[j][j]
            if not (pivot > 0):
                return (False, j)
            column_below = [W[row][j] for row in range(j + 1, n)]
            quotients = [value / pivot for value in column_below]
            for row in range(j + 1, n):
                offset = row - j - 1
                for column in range(j + 1, row + 1):
                    W[row][column] = W[row][column] - column_below[offset] * quotients[column - j - 1]

        return (True, n)

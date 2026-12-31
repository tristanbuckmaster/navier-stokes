


















import numpy as np
from flint import arb, arb_mat, fmpq, fmpq_mat, fmpq_poly

from ..arith.checks import require
from ..arith.precision import working_precision

PRECISION = 200
Z_DEGREE = 6


def exact(v):

    p, d = float(v).as_integer_ratio()
    return fmpq(p, d)


def check_layers(layers, H):

    require(len(layers) > 0 and layers[0][0] == 0 and layers[-1][1] == H,
            "the layers of a segment tile [0, H]")
    require(all(below[1] == above[0] for below, above in zip(layers, layers[1:])),
            "the layers are adjacent")
    require(all(z1 < z2 and b > 0 for z1, z2, b in layers),
            "each layer has z1 < z2 and b > 0")


def plane_segments(cells, rho1, rho2, n):




    plane = sorted((cell for cell in cells
                    if cell[0][2] == 0 and cell[0][0] >= rho1 and cell[0][1] <= rho2),
                   key=lambda cell: cell[0][0])
    require(all(J >= abs(n) > 0 for _, J in plane), "0 < |n| <= J on every plane cell")
    segments = [(box[0], box[1]) for box, _ in plane]
    require(len(segments) > 0 and segments[0][0] == rho1 and segments[-1][1] == rho2,
            "the plane cells span [rho1, rho2]")
    require(all(left[1] == right[0] for left, right in zip(segments, segments[1:])),
            "the plane cells are adjacent")
    return segments


def _definite(poly, a, c):

    F = poly.integral()
    return F(c) - F(a)


def _layer_table(table, layers):

    return [[sum((P(exact(z2)) - P(exact(z1))) / exact(b) for z1, z2, b in layers) for P in row]
            for row in table]


def patch_matrices(segments, layers, H, k, q):







    with working_precision(PRECISION):
        X = fmpq_poly([0, 1])
        n_seg = len(segments)
        n_rad = (n_seg - 1) + n_seg * (q - 1)
        top = exact(H)


        psi = [(1 - X / top) ** j for j in range(1, Z_DEGREE + 1)]
        dpsi = [p.derivative() for p in psi]
        M = [[(pu * pv).integral() for pv in psi] for pu in psi]
        K = [[(du * dv).integral() for dv in dpsi] for du in dpsi]

        gram = fmpq_mat(Z_DEGREE * n_rad, Z_DEGREE * n_rad)
        moments = arb_mat(n_rad, n_seg * (q + 2))

        for s, (r1, r2) in enumerate(segments):
            a, c = exact(r1), exact(r2)
            h = c - a
            y = (2 * X - a - c) / (c - a)


            radial = []
            if s > 0:
                radial.append((s - 1, (1 - y) / 2))
            if s < n_seg - 1:
                radial.append((s, (1 + y) / 2))
            base = n_seg - 1 + s * (q - 1)
            for i in range(q - 1):
                radial.append((base + i, (1 - y * y) * fmpq_poly.legendre_p(i)(y)))

            check_layers(layers[s], H)
            require(a > 0, "the patch lies in r > 0")
            require(all(f.degree() <= q for _, f in radial), "radial functions of degree <= q")


            mz = _layer_table(M, layers[s])
            kz = _layer_table(K, layers[s])

            legendre = [fmpq_poly.legendre_p(j)(y) for j in range(q + 2)]
            for i, f in radial:

                for j in range(q + 2):
                    R = _definite(f * X * legendre[j], a, c)
                    moments[i, s * (q + 2) + j] = arb(R) * arb(fmpq(2 * j + 1) / h).sqrt()
                df = f.derivative()
                for i2, g in radial:
                    S = _definite(df * g.derivative() * X, a, c) + k * k * _definite(f * g, a, c) / a
                    Mr = _definite(f * g * X, a, c)
                    for u in range(Z_DEGREE):
                        for v in range(Z_DEGREE):
                            row, col = Z_DEGREE * i + u, Z_DEGREE * i2 + v
                            gram[row, col] = gram[row, col] + S * mz[u][v] + Mr * kz[u][v]

        return _lower_form(gram, moments, n_rad)


def _lower_form(gram, moments, n_rad):

    Gb = arb_mat(gram)
    n = Gb.nrows()
    gm = np.array([[float(Gb[i, j].mid()) for j in range(n)] for i in range(n)], dtype=np.float64)
    dd = np.diagonal(gm) ** -0.5
    Lc = np.linalg.inv(np.linalg.cholesky(gm * dd[:, None] * dd[None])) * dd[None]

    Fb = arb_mat(Lc.tolist())
    P = (Fb * Gb) * Fb.transpose()
    eps = max(sum(abs(P[i, j] - (1 if i == j else 0)).upper() for j in range(n)) for i in range(n))
    require(eps < 1e-6, "|L_c G L_c^* - 1| < 1e-6")


    Fsum = arb_mat(n, n_rad)
    for r in range(n):
        for i in range(n_rad):
            Fsum[r, i] = sum(Fb[r, Z_DEGREE * i + u] for u in range(Z_DEGREE))
    folded = Fsum * moments
    form = (folded.transpose() * folded) * (1 / (1 + eps))


    m = form.nrows()
    upper = np.empty((m, m), dtype=np.float64)
    for i in range(m):
        for j in range(m):
            upper[i, j] = float(form[max(i, j), min(i, j)].mid())
    lower = np.zeros((m, m), dtype=np.float64)
    for i in range(m):
        w = sum(abs(form[i, j] - upper[i, j]).upper() for j in range(m))
        lower[i, i] = -float(w.upper()) * (1 + 2.0 ** -40) - 1e-300
    return upper, lower, float(eps)












import numpy as np
from flint import arb, fmpq, fmpq_mat, fmpq_poly

from nsorbit.arith.precision import working_precision
from nsorbit.data import require


X = fmpq_poly([0, 1])

STRONG_FORM_FACTORS = (fmpq(1, 2), fmpq(1, 2))

SPLIT = 134217729.0


def _moment(p, a):

    antiderivative = (p * X ** a).integral()
    return antiderivative(1) - antiderivative(-1)


class Tables:


    def __init__(self, qm):
        self.N = qm + 12
        N = self.N

        self.D = self.mat(lambda r, c: c if c == r + 1 else 0)
        self.Xmul = self.mat(lambda r, c: 1 if r == c + 1 else 0)
        self.Id = self.mat(lambda r, c: 1 if r == c else 0)
        legendre = [fmpq_poly.legendre_p(c) for c in range(N)]

        self.to_monomial = self.mat(lambda r, c: legendre[c][r])

        self.jacobi = [(legendre[c] + legendre[c + 1]) // (1 + X)
                       for c in range(qm + 2)]
        self.leg_moments = self.mat(lambda c, r: _moment(legendre[c], r), qm + 2, N)
        self.jac_moments = self.mat(lambda c, r: _moment(self.jacobi[c], r), qm + 2, N)
        self.jac_norms = [_moment(p * p * (1 + X), 0) for p in self.jacobi]

        self.ends = self.mat(lambda r, c: fmpq(2 * r - 1) ** c, 2, N)
        self.nodes, self.weights = np.polynomial.legendre.leggauss(qm + 34)
        self.vander = np.polynomial.legendre.legvander(self.nodes, N - 1)
        self.to_legendre = self.to_monomial.inv()

    def mat(self, fn, n_rows=None, n_cols=None):

        n_rows = self.N if n_rows is None else n_rows
        n_cols = self.N if n_cols is None else n_cols
        return fmpq_mat(n_rows, n_cols,
                        [fn(r, c) for r in range(n_rows) for c in range(n_cols)])


_tables_by_degree = {}


def tables_of(qm):

    if qm not in _tables_by_degree:
        _tables_by_degree[qm] = Tables(qm)
    return _tables_by_degree[qm]


class Poly2:


    def __init__(self, a, b=None):
        self.a = a
        self.b = a * 0 if b is None else b

    def __add__(self, other):
        return Poly2(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Poly2(self.a - other.a, self.b - other.b)

    def __mul__(self, f):
        return Poly2(self.a * f, self.b * f)

    def times_i(self, f):

        return Poly2(self.b * (-f), self.a * f)

    def left(self, M):

        return Poly2(M * self.a, M * self.b)

    def right(self, M):

        Mt = M.transpose()
        return Poly2(self.a * Mt, self.b * Mt)

    def legendre_values(self, tb):

        converted = self.left(tb.to_legendre).right(tb.to_legendre)
        N = tb.N
        real = np.array([float(e) for e in converted.a.entries()]).reshape(N, N)
        imag = np.array([float(e) for e in converted.b.entries()]).reshape(N, N)
        return real + 1j * imag


def below_top_degree(p, N):

    for part in (p.a, p.b):
        for j in range(N):
            if part[N - 1, j] or part[j, N - 1]:
                return False
    return True


class _CellField:


    def __init__(self, tb, r1, r2, hz, k, deg, rng):
        self.tb = tb
        self.k = k
        self.axis = (r1 == 0)
        self.h = r2 - r1
        self.hz = hz
        h = self.h

        self.r_mul = tb.Id * ((r1 + r2) / 2) + tb.Xmul * (h / 2)

        def draw():
            def coefficient(i, j):
                if i <= deg and j <= deg:
                    n = rng.randint(300, 999)
                    sign = rng.choice((1, -1))
                    return fmpq(n * sign, 1000)
                return 0
            return Poly2(tb.mat(coefficient)).left(tb.to_monomial).right(tb.to_monomial)

        A = draw()
        B = draw()
        P0 = draw()
        zero = A * 0
        self.P = P0 * (1 / h)
        r, dr, dz = self.r, self.dr, self.dz

        if k != 0:
            t = [A, (A * 2 + r(dr(A)) + r(dz(B))).times_i(fmpq(1, k)), B]
            self.v = [r(t[0]), r(t[1]), r(t[2])]
            self.psi = draw()

            def spin(w):

                return [w[0].times_i(k) - w[1], w[1].times_i(k) + w[0], w[2].times_i(k)]
            theta = spin(t)
            angular_laplacian = spin(theta)
        else:
            t0 = dz(A) * (-h)
            t1 = B
            self.v = [r(t0), r(t1), (A * 2 + r(dr(A))) * h]
            self.psi = r(r(A)) * h
            theta = [t1 * (-1), t0, zero]
            angular_laplacian = [t0 * (-1), t1 * (-1), zero]

        v = self.v

        self.s = [[dr(v[a]), theta[a], dz(v[a])] for a in range(3)]
        s = self.s
        divergence = s[0][0] + s[1][1] + s[2][2]
        require(divergence.a == zero.a and divergence.b == zero.a,
                'the test field is divergence free')

        g0, g1 = STRONG_FORM_FACTORS
        P = self.P
        pressure = [r(dr(P)), P.times_i(k), r(dz(P))]
        self.strong = []
        for a in range(3):
            viscous = (r(dr(dr(v[a]))) + dr(v[a]) + angular_laplacian[a]
                       + r(dz(dz(v[a])))) * (-1)
            self.strong.append(viscous + r(r(s[a][0]) + self.z(s[a][2])) * g0
                               + r(v[a]) * g1 + pressure[a])
        require(all(below_top_degree(p, tb.N) for p in self.strong),
                'the strong form stays below the table degree')

    def r(self, p):
        return p.left(self.r_mul)

    def dr(self, p):

        return p.left(self.tb.D * (2 / self.h))

    def dz(self, p):

        return p.right(self.tb.D * (2 / self.hz))

    def z(self, p):
        return p.right((self.tb.Id + self.tb.Xmul) * (self.hz / 2))


def _pair_of_balls(balls):

    upper = [float(b.mid()) for b in balls]
    lower = [float((b - u).mid()) for b, u in zip(balls, upper)]
    return np.array(upper), np.array(lower)


def ball_vector(pairs):

    re_upper, re_lower = _pair_of_balls([p[0] for p in pairs])
    im_upper, im_lower = _pair_of_balls([p[1] for p in pairs])
    return re_upper + 1j * im_upper, re_lower + 1j * im_lower, np.zeros(len(pairs))


def cell_field_data(r1, r2, hz, k, deg, rng, Q, q):



    tables = tables_of(max(14, Q))
    n_q = Q + 1
    n_t = q + 1
    field = _CellField(tables, r1, r2, hz, k, deg, rng)
    on_axis = field.axis
    h, v, s, P = field.h, field.v, field.s, field.P

    def root(x):
        return arb(x).sqrt()


    norm_z = [root((2 * j + 1) * hz) / 2 for j in range(Q + 2)]
    norm_l = [root((2 * j + 1) * h) / 2 for j in range(Q + 2)]
    norm_r = [1 / root(x) for x in tables.jac_norms[0:Q + 2]] if on_axis else norm_l
    radial_basis = tables.jac_moments if on_axis else tables.leg_moments
    norm_rz = [[a * b for b in norm_z] for a in norm_r]

    def coefficients(p, n, weighted=True):
        p_weighted = field.r(p) if on_axis and weighted else p
        e = p_weighted.left(radial_basis).right(tables.leg_moments)
        return [[(norm_rz[j][l] * e.a[j, l], norm_rz[j][l] * e.b[j, l]) for l in range(n)] for j in range(n)]

    def r_side(p, i):
        e = p.left(tables.ends).right(tables.leg_moments)
        return [(norm_z[l] * e.a[i, l], norm_z[l] * e.b[i, l]) for l in range(Q + 2)]

    def z_side(p, j, moments=tables.leg_moments, norms=norm_l):
        e = p.left(moments).right(tables.ends)
        return [(norms[l] * e.a[l, j], norms[l] * e.b[l, j]) for l in range(Q + 2)]

    grads = [[coefficients(s[a][b], n_q) for b in range(3)] for a in range(3)]
    velocity = [coefficients(v[a], Q) for a in range(3)]


    known, empty = [], []
    for side, i in (('L', 0), ('R', 1), ('B', 0), ('T', 1)):
        n0 = len(known)
        if side in ('L', 'R'):
            known += [x for a in range(3) for x in r_side(v[a], i)[0:n_t]]
            known += r_side(s[1][0], i)[0:n_t] + r_side(s[2][0], i)[0:n_t] + r_side(P, i)[0:q]
            if on_axis and side == 'L':
                empty += list(range(n0, len(known)))
            elif k == 0:
                empty += [n0]
        else:
            known += [x for a in range(3) for x in z_side(v[a], i)[0:q + 2]]
            known += (z_side(field.r(s[0][2]), i)[0:n_t] + z_side(field.r(s[1][2]), i)[0:n_t]
                      + z_side(field.r(P), i)[0:q])
            if k == 0:
                empty += [n0 + 2 * (q + 2)]


    corners = [e.left(tables.ends).right(tables.ends) for e in list(v) + [field.psi]]
    for j in (0, 1):
        for i in (0, 1):
            n0 = len(known)
            known += [(arb(e.a[i, j]), arb(e.b[i, j])) for e in corners]
            if on_axis and i == 0:
                empty += [n0, n0 + 1, n0 + 2, n0 + 3]
            elif k != 0:
                empty += [n0 + 3]


    for index in empty:
        known[index] = (arb(rng.randint(10 ** 5, 10 ** 6)), arb(rng.randint(10 ** 5, 10 ** 6)))

    free = [[], []]
    n_zt = q + 1 if on_axis else q + 2

    def collect(c, n_rows, n_cols, split=(0, 0), skip=None):
        for j in range(n_rows):
            for l in range(n_cols):
                if skip is not None and skip(j, l):
                    continue
                free[1 if j < split[0] and l < split[1] else 0].append(c[j][l])

    if k != 0:
        collect(velocity[0], Q, Q, (n_t, n_t))
        collect(velocity[2], Q, Q, (n_t, n_t))
    else:
        collect(grads[1][1], n_q, n_q, (n_t, q + 2),
                skip=lambda j, l: l == 0 and (1 <= j <= q if on_axis else j <= q))
        collect(grads[0][1], n_q, n_q, (n_t, n_t))
    for a in range(3):
        whole_r = on_axis and a < 2
        for i in ((1,) if on_axis else (0, 1)):
            collect([r_side(v[a], i)], 1, n_q if whole_r else Q, (1, n_t), skip=lambda j, l: l <= q)
        for end in (0, 1):
            trace = z_side(field.r(v[a]), end, tables.jac_moments, norm_r) if on_axis else z_side(v[a], end)
            collect([[x] for x in trace], Q, 1, (n_t, 1),
                    skip=lambda j, l: j < n_zt or (k == 0 and a == 2 and end == 1))
        if not whole_r:
            collect(grads[a][0], n_q, n_q, skip=lambda j, l: l < Q and not (on_axis and j == Q))
        if k != 0 or a != 2:
            collect(grads[a][2], n_q, n_q, skip=lambda j, l: j < Q)
        if k != 0 and a != 1:
            collect(grads[a][1], n_q, n_q, skip=lambda j, l: j < Q and l < Q)

    return field, tables, free, known, empty, grads, velocity, coefficients, root


def field_vectors(r1, r2, hz, k, deg, rng, Q, q):


    field, tables, free, known, empty, grads, velocity, coefficients, root = cell_field_data(
        r1, r2, hz, k, deg, rng, Q, q)
    n_q = Q + 1
    on_axis = field.axis
    h, v, s = field.h, field.v, field.s

    def flatten(c):
        return [x for row in c for x in row]

    def difference(A, B):
        return [(x[0] - y[0], x[1] - y[1]) for x, y in zip(flatten(A), flatten(B))]


    band = [(arb(0 if on_axis else h / 2) * (j + 1)) / root((2 * j + 1) * (2 * j + 3)) for j in range(n_q)]
    mid = arb(1 if on_axis else (r1 + r2) / 2)

    def times_r(c, size):
        product = []
        for j in range(size):
            for l in range(size):
                product.append(tuple(
                    (mid * c[j * size + l][part]
                     + (band[j - 1] * c[(j - 1) * size + l][part] if j > 0 else 0))
                    + (band[j] * c[(j + 1) * size + l][part] if j < size - 1 else 0)
                    for part in (0, 1)))
        return product

    S = [flatten(grads[a][b]) for a in range(3) for b in range(3)]
    V = [flatten(x) for x in velocity]
    Omega = [difference(grads[2][1], grads[1][2]), difference(grads[0][2], grads[2][0]),
             difference(grads[1][0], grads[0][1])]


    eig_r = arb(fmpq(Q * (Q + 1 + (1 if on_axis else 0)) * 4) / h ** 2)
    eig_z = arb(fmpq(Q * (Q + 1) * 4) / hz ** 2)

    def top_weight(b, j, l):
        if b == 0 and j >= Q - 1:
            return 1 / eig_r
        if b == 2 and j < Q and l >= Q - 1:
            return 1 / eig_z
        return arb(0)

    def balls_of(lists):
        return ball_vector([x for part in lists for x in part])

    def top_terms(i):
        terms = []
        for p, x in enumerate(S[i]):
            weight = top_weight(i % 3, p // n_q, p % n_q)
            terms.append((weight * x[0], weight * x[1]))
        return terms

    out = {
        "sizes": (len(free[0]), len(free[1]), len(known)),
        "unused": empty,
        "w": ball_vector(free[0] + free[1] + known),
        "S": balls_of(S),
        "V": balls_of(V),
        "Omega": balls_of(Omega),
    }
    out["rows"] = balls_of([flatten(coefficients(x, n_q, False)) for x in field.strong])
    out["rows_V"] = balls_of([flatten(coefficients(field.r(x), n_q, False)) for x in v])
    out["rows_Z"] = balls_of([flatten(coefficients(field.r(s[a][2]) * STRONG_FORM_FACTORS[0], n_q, False))
                              for a in range(3)])
    out["rhat_S"] = balls_of([times_r(x, n_q) for x in S])
    out["rhat_V"] = balls_of([times_r(x, Q) for x in V])
    out["rhat_Omega"] = balls_of([times_r(x, n_q) for x in Omega])
    out["top_S"] = balls_of([top_terms(i) for i in range(9)])
    out["times_r"] = times_r
    out.update(_energies(field, tables, Q, q, r1, r2, hz, k))
    return out


def _energies(field, tables, Q, q, r1, r2, hz, k):

    n_q = Q + 1
    n_t = q + 1
    n_tab = tables.N
    on_axis = field.axis
    h, s = field.h, field.s
    nodes, weights, vander = tables.nodes, tables.weights, tables.vander

    def at_nodes(p):
        return (vander @ p.legendre_values(tables)) @ vander.T

    radius = (float(r1 + r2) / 2 + float(h) / 2 * nodes)[:, None]

    def quad(y):
        return float((((y * weights[:, None]) * weights).sum()) * float(h * hz) / 4)


    turn = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]

    strain = [[at_nodes(s[a][b]) for b in range(3)] for a in range(3)]
    grads = [[(at_nodes(field.dr(s[a][b])), at_nodes(field.dz(s[a][b]))) for b in range(3)] for a in range(3)]

    def curl(M):
        return [M[b][a] - M[a][b] for (a, b) in ((1, 2), (2, 0), (0, 1))]

    vort = curl(strain)

    r_nodes = radius[:, 0]
    width = float(h)
    height = float(hz)
    r_in = float(r1)
    r_out = float(r2)
    w_r = weights * width / 2
    w_z = weights * height / 2
    leg_z = vander * np.sqrt((2 * np.arange(n_tab) + 1) / height)
    leg_r = vander * np.sqrt((2 * np.arange(n_tab) + 1) / width)
    if on_axis:
        basis_r = np.stack([(vander[:, j] + vander[:, j + 1]) / (1 + nodes) * 2 / width
                            / float(tables.jac_norms[j]) ** 0.5 for j in range(n_q)], axis=1)
    else:
        basis_r = leg_r[:, 0:n_q]
    modes = np.arange(n_q)
    eig = (modes * (modes + 1 + on_axis) * 4 / width ** 2)[:, None] + (modes * (modes + 1) * 4 / height ** 2)[None, :]

    def best(basis, weight, gram_weight):

        G = basis.T @ (basis * gram_weight[:, None])
        return np.linalg.solve(np.linalg.cholesky(G), (basis * weight[:, None]).T)

    proj_z = (leg_z[:, 0:n_q] * w_z[:, None]).T
    proj_r = (basis_r * (w_r * (r_nodes if on_axis else 1))[:, None]).T
    to_in = r_nodes - r_in
    bubble = 1 - nodes * nodes
    to_out = r_out - r_nodes

    def sq_norm(A, F, B):
        return float((abs((A @ F) @ B.T) ** 2).sum())

    if on_axis:
        fit_r = best(basis_r[:, 0:Q] * r_nodes[:, None], w_r * r_nodes * nodes, w_r * r_nodes)
    else:
        fit_r = best(leg_r[:, 0:Q], w_r * r_nodes * nodes, w_r * r_nodes)
    fit_z = best(basis_r[:, 0:n_t], w_r * r_nodes, w_r * r_nodes)
    mom_z = (leg_z[:, 0:n_q] * (w_z * nodes)[:, None]).T
    if on_axis:
        fit_n = best(basis_r, w_r * r_nodes, w_r * r_nodes ** 3)
    else:
        fit_rb = best(leg_r[:, 0:Q - 1], w_r * to_in * bubble, w_r * to_in * bubble)
        fit_zr = best(leg_r[:, 0:Q], w_r * to_in, w_r * to_in)
        fit_zb = best(leg_z[:, 0:Q], w_z * bubble, w_z * bubble)
        fit_n = best(leg_r[:, 0:Q], w_r * to_out, w_r * r_nodes * to_out)

    def bessel(F, Fr, Fz, Nf):
        first = (1.0 if on_axis else r_in) * float((eig * abs((proj_r @ F) @ proj_z.T) ** 2).sum())
        total = (first + sq_norm(fit_r, Fr, proj_z[0:n_t])) + sq_norm(fit_z, Fz, mom_z)
        if on_axis:
            return total + sq_norm(fit_n, Nf, proj_z)
        return total + ((sq_norm(fit_rb, Fr, proj_z) + sq_norm(fit_zr, Fz, fit_zb))
                        + (sq_norm(proj_r, Nf, proj_z) + sq_norm(fit_n, Nf, proj_z)) / r_out)

    curl_r, curl_z = [curl([[t[e] for t in row] for row in grads]) for e in (0, 1)]

    def spin_strain(a, b):

        return 1j * k * strain[a][b] + sum(turn[a][c] * strain[c][b] + turn[b][c] * strain[a][c] for c in range(3))

    def spin_vort(a):
        return 1j * k * vort[a] + sum(turn[a][c] * vort[c] for c in range(3))

    pairs = [(a, b) for a in range(3) for b in range(3)]
    return {
        "E_bessel": sum(bessel(strain[a][b], grads[a][b][0], grads[a][b][1], spin_strain(a, b)) for a, b in pairs),
        "E_omega_bessel": sum(bessel(vort[a], curl_r[a], curl_z[a], spin_vort(a)) for a in range(3)),
        "E": sum(quad(radius * (abs(grads[a][b][0]) ** 2 + abs(grads[a][b][1]) ** 2)
                      + abs(spin_strain(a, b)) ** 2 / radius) for a, b in pairs),
        "E_omega": sum(quad(radius * sum((abs(curl_r[a]) ** 2, abs(curl_z[a]) ** 2))
                            + abs(spin_vort(a)) ** 2 / radius) for a in range(3)),
    }




DIRECT = ("S", "V", "Omega")
ROWS = (("y0", "rows"), ("yV", "rows_V"), ("yZ", "rows_Z"))
WEIGHTED = (("gram_S", "S", "rhat_S"), ("gram_V", "V", "rhat_V"), ("gram_Om", "Omega", "rhat_Omega"),
            ("top", "S", "top_S"))
PRODUCTS = (("yy_S", "S"), ("yy_V", "V"), ("yy_Om", "Omega"))
NOT_MAPS = ("Gamma", "phi")


def pair_matvec(h, l, wh, wl):

    p = h * wh
    t = h * SPLIT
    ah = t - (t - h)
    al = h - ah
    t = wh * SPLIT
    xh = t - (t - wh)
    xl = wh - xh

    e = (((((ah * xh - p) + ah * xl) + al * xh) + al * xl) + (h * wl + l * wh)).sum(1)

    while p.shape[1] > 1:
        m = p.shape[1] // 2
        u = p[:, 0:m]
        v = p[:, m:2 * m]
        s = u + v
        t = s - u
        e = e + ((u - (s - t)) + (v - t)).sum(1)
        p = np.c_[s, p[:, 2 * m:]]
    p = p[:, 0]
    s = p + e
    return s, e - (s - p)


def ball_matvec(A, w, adjoint=False):

    h, l, r = A
    if adjoint:
        h, l, r = h.conj().T, l.conj().T, r.conj().T
    wh, wl, wr = w
    real_columns = np.flatnonzero((wh.real != 0) | (wl.real != 0))
    imaginary_columns = np.flatnonzero((wh.imag != 0) | (wl.imag != 0))
    size = abs(h)
    zeros = np.zeros(h.shape[0])
    if len(real_columns) == 0 and len(imaginary_columns) == 0:
        re = im = (zeros, zeros)
    else:
        v = np.concatenate([wh.real[real_columns], wh.imag[imaginary_columns]])
        t = np.concatenate([wl.real[real_columns], wl.imag[imaginary_columns]])
        re = pair_matvec(np.c_[h.real[:, real_columns], -h.imag[:, imaginary_columns]],
                         np.c_[l.real[:, real_columns], -l.imag[:, imaginary_columns]], v, t)
        im = pair_matvec(np.c_[h.imag[:, real_columns], h.real[:, imaginary_columns]],
                         np.c_[l.imag[:, real_columns], l.real[:, imaginary_columns]], v, t)
    radius = (r @ (abs(wh) + wr) + size @ (wr + 2.0 ** -96 * abs(wh))) * (1 + 1e-9)
    return (re[0] + 1j * im[0], re[1] + 1j * im[1], radius)


def exact(v):

    numerator, denominator = float(v).as_integer_ratio()
    return fmpq(numerator, denominator)


def as_arb_pairs(hi, lo):

    return [(arb(x.real) + arb(y.real), arb(x.imag) + arb(y.imag)) for x, y in zip(hi, lo)]


def quadratic_form(v, p):

    x = v[0].astype(np.clongdouble) + v[1]
    y = p[0].astype(np.clongdouble) + p[1]
    return float((np.conj(x) * y).sum().real)


def hermitian(A):

    mid, rad = A[0], A[2]
    return bool(np.all(abs(mid - mid.conj().T) <= rad + rad.T + 1e-15 * abs(mid)))


def _null_vectors(g, f, r1, r2, hz, q, failed):

    n_t = q + 1
    first = f['sizes'][0] + f['sizes'][1]
    size_r = 6 * q + 5
    size_z = 6 * q + 8
    h = exact(r2) - exact(r1)

    def legendre(l):

        return fmpq_poly.legendre_p(l)((2 * X - exact(r1) - exact(r2)) / h)

    kernel = []
    for at_left, at_right in ((1, 0), (0, 1)):
        v = [(arb(0), arb(0)) for _ in range(first + f['sizes'][2])]
        v[first + 5 * n_t] = (arb(at_left * exact(hz) * (1 if r1 > 0 else 0)).sqrt(), arb(0))
        v[first + size_r + 5 * n_t] = (arb(at_right * exact(hz)).sqrt(), arb(0))
        for l in range(q):
            F = (X * legendre(l)).integral()
            y = (arb((F(exact(r2)) - F(0)) * at_right - (F(exact(r1)) - F(0)) * at_left)
                 * arb(fmpq(2 * l + 1) / h).sqrt(), arb(0))
            v[first + 2 * size_r + 5 * q + 8 + l] = y
            v[first + 2 * size_r + size_z + 5 * q + 8 + l] = y
        kernel.append(ball_vector(v))
    if r1 > 0:
        v = np.zeros(first + f['sizes'][2], complex)
        v[first + 2 * size_r + 2 * size_z + 3::4] = 1
        kernel.append((v, 0 * v, 0 * v.real))
    for v in kernel:
        for name, A in g.items():
            if name in NOT_MAPS:
                continue
            image = ball_matvec(A, v)
            scale = abs(A[0])
            tolerance = 1e-9 * (scale @ abs(v[0])).max() + 1e-20 * scale.max() * abs(v[0]).max()
            if not (np.all(abs(image[0] + image[1]) <= image[2]) and image[2].max() <= tolerance):
                failed.append('null ' + name)


def _random_ball_vector(rng, n):

    c = np.array([rng.randint(1, 99) + 1j * rng.randint(1, 99) for _ in range(n)], complex)
    return (c, 0 * c, 0 * c.real)


def check_geometry(key, g, g2, sizes, q, rng):





    r1, r2, hz, k, Q = key
    with working_precision(200):
        n_q = Q + 1
        n_t = q + 1
        failed = []
        radius = [0.0]

        def same(name, got, want):
            diff = abs((got[0] - want[0]) + (got[1] - want[1]))
            allow = got[2] + want[2] + 2.0 ** -96 * (abs(got[0]) + abs(want[0]))
            require(all(np.all(np.isfinite(v)) for v in (got[2], want[2], allow, diff)),
                    'geometry %s: radii, allowance and deviation finite' % name)
            if np.any(want[0] != 0):
                radius[0] = max(radius[0], float(allow.max() / abs(want[0]).max()))
            if not (np.all(np.isfinite(diff)) and np.all(diff <= allow)):
                failed.append(name)

        f = field_vectors(exact(r1), exact(r2), exact(hz), k, Q + 3, rng, Q, q)
        w = f['w']
        if tuple(sizes) != f['sizes']:
            return (key, ['sizes'], 0.0, 1.0)

        for name in DIRECT:
            same(name, ball_matvec(g[name], w), f[name])
        for name, rows in ROWS:
            same(name, ball_matvec(g[name], w), ball_matvec(g['phi'], f[rows], adjoint=True))
        for name, of, weighted in WEIGHTED:
            same(name, ball_matvec(g[name], w), ball_matvec(g[of], f[weighted], adjoint=True))


        n_y = f['sizes'][0]
        coef = _random_ball_vector(rng, n_y)
        for name, of in PRODUCTS:
            band = [x[:, 0:n_y] for x in g[of]]
            same(name, ball_matvec(g2[name], coef), ball_matvec(band, ball_matvec(band, coef), adjoint=True))

        if k == 0:
            _null_vectors(g, f, r1, r2, hz, q, failed)


        n_tests = g['Gamma'][0].shape[0]
        c = _random_ball_vector(rng, n_tests)
        tests = ball_matvec(g['phi'], c)
        pairs = as_arb_pairs(tests[0], tests[1])
        block = n_q * n_q
        shifted = ball_vector([x for a in range(3) for x in f['times_r'](pairs[a * block:(a + 1) * block], n_q)])
        widened = shifted[2] + tests[2].max() * (2 if r1 == 0 else 2 * r2)
        same('Gamma', ball_matvec(g['Gamma'], c), ball_matvec(g['phi'], (shifted[0], shifted[1], widened), adjoint=True))


        low = np.array([j <= q and l <= q for a in range(3) for j in range(n_q) for l in range(n_q)])
        if k != 0:
            expected = 2 * q * n_t
        else:
            expected = q * q + q + (q * n_t if r1 == 0 else n_t * n_t)
        phi_mid = g['phi'][0]
        if not (n_tests == expected and not np.any(phi_mid[~low] != 0)
                and np.linalg.matrix_rank(phi_mid / abs(phi_mid).max(0)) == n_tests):
            failed.append('tests')


        empty = np.array(f['unused'], int) + f['sizes'][0] + f['sizes'][1]
        if empty.size:
            for name, A in g.items():
                if name in NOT_MAPS:
                    continue
                if (np.any(A[0][:, empty] != 0) or np.any(A[1][:, empty] != 0)
                        or A[2][:, empty].max() > 1e-18 * abs(A[0]).max()):
                    failed.append('unused ' + name)

        f_low = field_vectors(exact(r1), exact(r2), exact(hz), k, q - 3, rng, Q, q)
        f_mid = field_vectors(exact(r1), exact(r2), exact(hz), k, q + 1, rng, Q, q)



        ratio = 1.0
        for name in ('E', 'E_omega'):
            if not hermitian(g[name]):
                failed.append('herm ' + name)
            for fv, two in ((f, 0), (f_mid, 0), (f_low, 1)):
                vec = [x.copy() for x in fv['w']]
                vec[0][empty] = 0
                vec[1][empty] = 0
                img = ball_matvec(g[name], vec)
                got = quadratic_form(vec, img)
                allowance = float(abs(vec[0]) @ (img[2] + 1e-17 * abs(img[0])))
                two = two and r1 > 0
                exact_value = fv[name]
                bessel = fv[name + '_bessel']
                good = abs(got - bessel) <= 1e-11 * got + allowance and got <= exact_value * (1 + 1e-11) + allowance
                if not (good and (not two or got >= exact_value * (1 - 1e-6) - allowance)):
                    failed.append(name + str(two))
                if two:
                    ratio = min(ratio, got / exact_value)
                radius.append(max(allowance, abs(got - bessel)) / got)
        return (key, failed, radius[0], ratio, max(radius[1:]))

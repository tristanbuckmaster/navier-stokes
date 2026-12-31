import functools
from fractions import Fraction
from itertools import permutations

import numpy as np
import torch
from flint import arb, arb_mat, fmpq, fmpq_poly

from ..arith.balls import Exact
from ..arith.checks import require
from ..arith.precision import working_precision

EXACT_BITS = 256

X_POLY = fmpq_poly([0, 1])


J_ROT = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]


LEVI_CIVITA = {p: (p[1] - p[0]) * (p[2] - p[0]) * (p[2] - p[1]) // 2
               for p in permutations(range(3))}

CACHE_SIZE = {False: 70, True: 36}
CACHE_GEOM = {}

_CONJUGATED = ('E', 'E_omega', 'top', 'gram_S', 'gram_Om', 'gram_V',
               'yy_S', 'yy_V', 'yy_Om', 'S', 'V', 'Omega')


def table_of(ar, A):

    if ar.is_ball:
        return ar.table(A, precision=EXACT_BITS)
    return ar.table(A)


def exact_float(v):

    return arb(fmpq(*float(v).as_integer_ratio()))


def _integral(f):

    F = f.integral()
    return arb(F(1) - F(-1))


def _square(N, entry, nonzero):
    return arb_mat(N, N, [entry(i, j) if nonzero(i, j) else 0
                          for i in range(N) for j in range(N)])


@functools.lru_cache(maxsize=None)
def _reference_tables(axis, N):



    P = [fmpq_poly.legendre_p(j) for j in range(N + 1)]
    if axis:
        w = fmpq_poly([1, 1])
        b = [divmod(P[j] + P[j + 1], w)[0] for j in range(N)]
    else:
        w = fmpq_poly([1])
        b = P[:N]
    scale = [1 / _integral(b[j] * b[j] * w).sqrt() for j in range(N)]
    scale_L = [(arb(2 * j + 1) / 2).sqrt() for j in range(N)]
    X = _square(N, lambda i, j: (_integral(X_POLY * b[j] * b[i] * w) * scale[i]) * scale[j],
                lambda i, j: abs(i - j) <= 1)
    D = _square(N, lambda i, j: (_integral(b[j].derivative() * b[i] * w) * scale[i]) * scale[j],
                lambda i, j: i < j)
    at_minus = [arb(b[j](-1)) * scale[j] for j in range(N)]
    at_plus = [arb(b[j](1)) * scale[j] for j in range(N)]
    C = _square(N, lambda i, j: (_integral(b[j] * P[i]) * scale[j]) * scale_L[i],
                lambda i, j: i <= j)
    return X, D, at_minus, at_plus, C


def reference_tables(axis, N):
    with working_precision(EXACT_BITS):
        return _reference_tables(axis, N)


def block(A, m, n, i0=0, j0=0):

    return arb_mat(m, n, [A[i0 + i, j0 + j] for i in range(m) for j in range(n)])


def identity(n):
    return arb_mat(n, n, [int(i == j) for i in range(n) for j in range(n)])


def tr(A):
    return A.transpose()


def column(v):
    return arb_mat(len(v), 1, list(v))


class IntervalBasis:




    def __init__(self, a, b, N, axis=0):
        with working_precision(EXACT_BITS):
            self.a, self.b = exact_float(a), exact_float(b)
            self.axis, self.N = axis, N
            h = self.h = self.b - self.a
            X, D, at_minus, at_plus, C = reference_tables(axis, N)
            self.X = X
            self.I = identity(N)
            self.D = D * (2 / h)
            self.R = self.I * ((self.a + self.b) / 2) + X * (h / 2)
            unit = (2 / h) if axis else (2 / h).sqrt()
            self.val_lo = [v * unit for v in at_minus]
            self.val_hi = [v * unit for v in at_plus]
            self.C = C * (unit / (2 / h).sqrt())
            self.lam = [arb(j * (j + 1 + axis)) * (2 / h) ** 2 for j in range(N)]


def curl_of(settle, M):

    return [settle(M[(c + 2) % 3][(c + 1) % 3] - M[(c + 1) % 3][(c + 2) % 3])
            for c in range(3)]


def skeleton_layout(q):


    faces = {}
    o = 0
    for face, n_vel in (('L', q + 1), ('R', q + 1), ('B', q + 2), ('T', q + 2)):
        faces[face] = dict(
            vel=o + np.arange(3 * n_vel).reshape(3, n_vel),
            grad=o + 3 * n_vel + np.arange(2 * (q + 1)).reshape(2, q + 1),
            pres=o + 3 * n_vel + 2 * q + 2 + np.arange(q))
        o += 3 * n_vel + 3 * q + 2
    return faces, o + np.arange(16).reshape(2, 2, 4), o + 16


def product_rule(ar):

    return (ar.is_ball,) + ((ar.bits, ar.smw, ar.dispatch, ar.summation, ar.sharp)
                            if ar.is_ball else ())


def set_cache_size(n):
    CACHE_SIZE[False] = CACHE_SIZE[True] = n


class ConjugateGeometry:


    def __init__(self, ar, g):
        self.base = g
        if ar.is_ball:
            self.conj = lambda x: ar.evaluate(x.conj())
        else:
            self.conj = lambda x: x.conj().resolve_conj()
        self.k = -g.k
        conj = self.conj

        class Rows(dict):
            def __missing__(rows, key):
                if key == 'phi':
                    value = [conj(y) for y in g.rows['phi']]
                else:
                    value = conj(g.rows[key])
                rows[key] = value
                return value

        self.rows = Rows()

    def __getattr__(self, name):
        if name in ('closing_basis', 'conj_view'):
            raise AttributeError(name)
        value = getattr(self.base, name)
        if name in _CONJUGATED:
            value = self.conj(value)
            setattr(self, name, value)
        return value


def geometry(ar, box, k, q, Q, xq=0):


    if k < 0:
        g = geometry(ar, box, -k, q, Q, xq)
        if ar.is_ball:
            return ConjugateGeometry(ar, g)
        if not hasattr(g, 'conj_view'):
            g.conj_view = ConjugateGeometry(ar, g)
        return g.conj_view
    r_1, r_2, z_1, z_2 = box
    rule = product_rule(ar)
    key = (rule, r_1, r_2, z_2 - z_1, k, q, Q, xq)
    if key in CACHE_GEOM:
        CACHE_GEOM[key] = CACHE_GEOM.pop(key)
    else:


        while sum(1 for c in CACHE_GEOM if c[0][0] == ar.is_ball) >= CACHE_SIZE[ar.is_ball]:
            del CACHE_GEOM[next(c for c in CACHE_GEOM if c[0][0] == ar.is_ball)]
        with working_precision(EXACT_BITS):
            CACHE_GEOM[key] = _new_geometry(ar, box, k, q, Q, xq)
    require(float(z_2 - z_1) == z_2 - z_1
            and Fraction(z_2) - Fraction(z_1) == Fraction(z_2 - z_1),
            'the height z_2 - z_1 of the cell is exact in binary64')
    return CACHE_GEOM[key]


def _new_geometry(ar, box, k, q, Q, xq):


    r_1, r_2, z_1, z_2 = box
    g = CellGeometry(ar, (r_1, r_2, 0., z_2 - z_1), k, q, Q, xq=xq)
    g.E, g.E_omega, g.top = g.energies()
    g.rows = g.own_rows()
    rho = g.R.I if g.axis else g.R.R

    def weighted(n, X):

        def r_first(u):
            rows, width = u.shape
            return u.reshape(rows // (n * n), n, n * width).transpose(0, 1).reshape(rows, width)

        def r_back(u):
            rows, width = u.shape
            return u.reshape(n, rows // (n * n), n * width).transpose(0, 1).reshape(rows, width)

        return ar.view(g.on_r(block(rho, n, n), ar.view(X, r_first)), r_back)

    def y_part(X):
        return ar.view(X, lambda u: u[:, :g.n_y])

    g.gram_S = ar.hm(g.S, weighted(Q + 1, g.S))
    g.gram_Om = ar.hm(g.Omega, weighted(Q + 1, g.Omega))
    g.gram_V = ar.hm(g.V, weighted(Q, g.V))
    g.yy_S = ar.hm(y_part(g.S), y_part(g.S))
    g.yy_V = ar.hm(y_part(g.V), y_part(g.V))
    g.yy_Om = ar.hm(y_part(g.Omega), y_part(g.Omega))
    g.strain = g.vel = g.face_strain = g.pres_cols = g.omega = None
    return g


class CellGeometry:






    def __init__(self, ar, box, k, q, Q, xq=0):
        with working_precision(EXACT_BITS):
            self._construct_theta(ar, box, k, q, Q, xq)

    def _tab(self, A):
        with working_precision(EXACT_BITS):
            return table_of(self.ar, A)

    def on_r(self, M, B):

        ar = self.ar
        n_in, width = M.ncols(), B.shape[1]
        return ar.view(ar.mm(self._tab(M), ar.view(B, lambda u: u.reshape(n_in, -1))),
                       lambda u: u.reshape(-1, width))

    def on_z(self, M, B):

        ar = self.ar
        n_out, n_in, width = M.nrows(), M.ncols(), B.shape[1]
        return ar.view(
            ar.mm(self._tab(M), ar.view(
                B, lambda u: u.reshape(-1, n_in, width).transpose(0, 1).reshape(n_in, -1))),
            lambda u: u.reshape(n_out, -1, width).transpose(0, 1).reshape(-1, width))

    def resize(self, B, n0, n1, m0, m1):

        if (n0, n1) == (m0, m1):
            return B
        with working_precision(EXACT_BITS):
            in_z = block(self.Z.I, m1, n1)
            in_r = block(self.R.I, m0, n0)
        return self.on_z(in_z, self.on_r(in_r, B))

    def _construct_theta(self, ar, box, k, q, Q, xq):
        ev, view, mm, cat, scale, tab = ar.evaluate, ar.view, ar.mm, ar.cat, ar.scale, self._tab
        on_r, on_z, resize = self.on_r, self.on_z, self.resize

        def act(A, X):

            return mm(tab(A), X)

        r_1, r_2, z_1, z_2 = box
        self.ar, self.k, self.q, self.Q = ar, k, q, Q
        axis = self.axis = int(r_1 == 0)
        require(Q >= q + 2 and q >= 2 and (k == 0 or not axis),
                'degrees q >= 2, Q >= q + 2, and k = 0 on the axis')
        N = Q + 4
        RB = self.R = IntervalBasis(r_1, r_2, N, axis)
        ZB = self.Z = IntervalBasis(z_1, z_2, N)
        Qn = Q + 1
        ik = Exact(0, k)
        faces, corners, n_x = skeleton_layout(q)


        counts = [0, 0]

        def free(nj, nl, interior=(0, 0), fixed=None):
            table = np.empty((nj, nl), dtype=object)
            for j in range(nj):
                for l in range(nl):
                    if fixed is not None and fixed(j, l):
                        table[j, l] = None
                    else:
                        kind = 1 if j < interior[0] and l < interior[1] else 0
                        table[j, l] = (kind, counts[kind])
                        counts[kind] += 1
            return table

        q_z = q + 1 if axis else q + 2
        low = (q + 1 + xq, q + 1 + xq)
        coeff = {}
        if k != 0:
            coeff['vel', 0] = free(Q, Q, low)
            coeff['vel', 2] = free(Q, Q, low)
        else:
            coeff['strain', 1, 1] = free(
                Qn, Qn, (q + 1 + xq, q + 2 + xq),
                fixed=lambda j, l: l == 0 and (1 <= j <= q if axis else j <= q))
            coeff['strain', 0, 1] = free(Qn, Qn, low)
        for a in range(3):
            whole = axis and a < 2
            n_trace = Qn if whole else Q
            for f in (('R',) if axis else ('L', 'R')):
                coeff[f, a] = free(1, n_trace, (1, q + 1 + xq), fixed=lambda j, l: l <= q)
            for f in ('B', 'T'):
                coeff[f, a] = free(
                    Q, 1, (q + 1 + xq, 1),
                    fixed=lambda j, l: j < q_z or (k == 0 and a == 2 and f == 'T'))
            if not whole:
                coeff['s_r', a] = free(Qn, Qn, fixed=lambda j, l: l < Q and not (axis and j == Q))
            if not (k == 0 and a == 2):
                coeff['s_z', a] = free(Qn, Qn, fixed=lambda j, l: j < Q)
            if k != 0 and a != 1:
                coeff['s_theta', a] = free(Qn, Qn, fixed=lambda j, l: j < Q and l < Q)

        n_y, n_xi = counts
        self.n_y, self.n_xi, self.n_x = n_y, n_xi, n_x
        n_vars = self.n_vars = n_y + n_xi + n_x
        x_start = n_y + n_xi

        def selector(variable_indices):
            unit_rows = torch.zeros(len(variable_indices), n_vars, dtype=torch.complex128)
            for i, c in enumerate(variable_indices):
                if c is not None:
                    unit_rows[i, c] = 1
            return ar.data(unit_rows)

        def var(key):
            return selector([None if e is None else e[1] + n_y * e[0] for e in coeff[key].flat])

        def x_var(positions):
            return selector([x_start + int(p) for p in np.asarray(positions).flat])

        def zero(n):
            return ar.zeros(n, n_vars)

        def corner(i, j, a):

            return zero(1) if axis and i == 0 else x_var([corners[j, i, a]])

        moment = {f: [x_var(faces[f]['vel'][a]) for a in range(3)] for f in faces}

        RW = IntervalBasis(r_1, r_2, N)

        r_in_Rw = block(RW.R, 2, 1) * (1 / RW.val_hi[0])

        if k == 0:

            for f, i, r_side in (('L', 0, RB.a), ('R', 1, RB.b)):
                if axis and i == 0:
                    continue
                moment[f][0] = cat([
                    act(column([ZB.val_hi[0] / r_side]), ev(corner(i, 0, 3) - corner(i, 1, 3))),
                    view(moment[f][0], lambda u: u[1:])])
            for f, j in (('B', 0), ('T', 1)):
                lead = arb_mat(1, 2, [1 / r_in_Rw[0, 0], -r_in_Rw[1, 0] / r_in_Rw[0, 0]])
                moment[f][2] = cat([
                    act(lead, cat([ev(corner(1, j, 3) - corner(0, j, 3)),
                                       view(moment[f][2], lambda u: u[1:2])])),
                    view(moment[f][2], lambda u: u[1:])])

        to_p = block(RB.I, Q, q_z) * (
            tr(block(RW.R * RB.C, q + 2, q + 1)) if axis else identity(q + 2))

        def z_face(f, a):

            return ev(act(to_p, moment[f][a]) + var((f, a)))

        def r_face(f, a, n_trace):

            return ev(act(block(ZB.I, n_trace, q + 1), moment[f][a]) + var((f, a)))

        R_low = block(RB.R, Q, Qn)
        Dz_adj = tr(block(ZB.D, Q, Qn))

        def times_r(B):
            return on_r(R_low, resize(B, Qn, Qn, Qn, Q))

        R_inv = block(RB.R, Q, Q).inv()
        pad_r = block(RB.I, Qn, Q)
        last_col = R_inv * block(RB.R, Q, 1, 0, Q)
        fill_Q = arb_mat(Qn, Qn, [(-last_col[i, 0] if i < Q else 1) if j == Q else 0
                                  for i in range(Qn) for j in range(Qn)])

        def solve_r(rhs, key):

            extra = var(key)
            corner_Q = arb_mat(Qn, Qn, [int(i == Q and j == Q) for i in range(Qn) for j in range(Qn)])
            rest = identity(Qn) - corner_Q
            return ev(resize(on_r(pad_r * R_inv, rhs), Qn, Q, Qn, Qn)
                      + on_z(rest, on_r(fill_Q, extra))
                      + on_z(corner_Q, extra))

        s = [[None] * 3 for _ in range(3)]
        v = [None] * 3

        def strain_r(a, sigma=None):

            if axis and a < 2:
                return ev(on_r(column(RB.val_hi[:Qn]) * RB.b, r_face('R', a, Qn))
                          - on_r(tr(block(RB.I + RB.R * RB.D, Qn, Qn)), sigma))
            if axis:
                return solve_r(
                    ev(on_r(column(RB.val_hi[:Q]) * RB.b ** 2, r_face('R', a, Q))
                       - on_r(tr(block(2 * RB.I + RB.R * RB.D, Q, Q)), v[a])),
                    ('s_r', a))
            return ev(resize(
                ev(on_r(column(RB.val_hi[:Qn]), r_face('R', a, Q))
                   - on_r(column(RB.val_lo[:Qn]), r_face('L', a, Q))
                   - on_r(tr(block(RB.D, Q, Qn)), v[a])),
                Qn, Q, Qn, Qn) + var(('s_r', a)))

        def strain_z(a):

            return ev(resize(
                ev(on_z(column(ZB.val_hi[:Qn]), z_face('T', a))
                   - on_z(column(ZB.val_lo[:Qn]), z_face('B', a))
                   - on_z(Dz_adj, v[a])),
                Q, Qn, Qn, Qn) + var(('s_z', a)))

        if k != 0:
            v[0] = var(('vel', 0))
            v[2] = var(('vel', 2))
            s[0][0] = strain_r(0)
            s[2][2] = strain_z(2)

            s[1][1] = ev(-s[0][0] - s[2][2])

            v[1] = ev(scale(1 / ik, ev(times_r(s[1][1]) - v[0])))
            s[0][1] = solve_r(ev(scale(ik, v[0]) - v[1]), ('s_theta', 0))
            s[2][1] = solve_r(ev(scale(ik, v[2])), ('s_theta', 2))
            s[1][0] = strain_r(1)
            s[2][0] = strain_r(2)
            s[0][2] = strain_z(0)
            s[1][2] = strain_z(1)
        else:
            s[0][1] = var(('strain', 0, 1))
            v[1] = ev(-times_r(s[0][1]))
            s[2][1] = zero(Qn * Qn)
            T0 = var(('strain', 1, 1))
            p0 = ZB.val_hi[0]

            def lowest_l(B, nl):
                return view(B, lambda u: u[0::nl])

            dz_low = ev(act(block(RB.I, q_z, Q) * p0, ev(z_face('T', 2) - z_face('B', 2))))
            if axis:
                F = -tr(block(RB.R * RB.D, Qn, q_z))
                flux = act(column(RB.val_hi[:q_z]) * RB.b, view(moment['R'][0], lambda u: u[:1]))
                rows = column_indices = list(range(1, q + 1))
            else:
                F = block(RB.I, q_z, Qn) - tr(block(RB.D, Q, q_z)) * R_low
                flux = ev(act(column(RB.val_hi[:q_z]), view(moment['R'][0], lambda u: u[:1]))
                          - act(column(RB.val_lo[:q_z]), view(moment['L'][0], lambda u: u[:1])))
                rows, column_indices = list(range(1, q + 2)), list(range(q + 1))

            F_inv = arb_mat(len(rows), len(column_indices),
                            [F[j, i] for j in rows for i in column_indices]).inv()
            pick = arb_mat(len(rows), q_z, [int(j == c) for j in rows for c in range(q_z)])
            solved = act(-F_inv * pick, ev(act(F, lowest_l(T0, Qn)) + flux + dz_low))
            into_l0 = arb_mat(Qn * Qn, len(column_indices),
                              [int(row == column_indices[i] * Qn)
                               for row in range(Qn * Qn) for i in range(len(column_indices))])
            T1 = s[1][1] = ev(T0 + act(into_l0, solved))
            v[0] = times_r(T1)
            s[0][0] = strain_r(0, T1)
            s[2][2] = ev(-s[0][0] - T1)
            high = arb_mat(Q, Qn, [int(i == j and i >= q_z) for i in range(Q) for j in range(Qn)])
            top_face = ev(z_face('T', 2) + act(high * (1 / p0), lowest_l(s[2][2], Qn))
                          + act(block(high, Q, Q), z_face('B', 2)))

            Dz_inv = block(Dz_adj, Q, Q, 1, 0).inv()
            v[2] = on_z(Dz_inv * block(ZB.I, Q, Qn, 1, 0),
                        ev(on_z(column(ZB.val_hi[:Qn]), top_face)
                           - on_z(column(ZB.val_lo[:Qn]), z_face('B', 2))
                           - resize(s[2][2], Qn, Qn, Q, Qn)))
            s[1][0] = strain_r(1, ev(-s[0][1]))
            s[2][0] = strain_r(2)
            s[0][2] = strain_z(0)
            s[1][2] = strain_z(1)

        self.strain, self.vel = s, v

        def N_of(w, a):

            if a == 2:
                return ev(scale(ik, w[2]))
            return ev(scale(ik, w[a]) + (-w[1] if a == 0 else w[0]))

        qn = q + 1
        face_strain = {}
        for i, f in ((0, 'L'), (1, 'R')):
            r_side = RB.b if i else RB.a
            M = [[zero(qn)] * 3 for _ in range(3)]
            if not (axis and i == 0):
                for a in range(3):
                    M[a][2] = ev(act(column(ZB.val_hi[:qn]), corner(i, 1, a))
                                 - act(column(ZB.val_lo[:qn]), corner(i, 0, a))
                                 - act(tr(block(ZB.D, qn, qn)), moment[f][a]))
                    M[a][1] = act(identity(qn) * (1 / r_side), N_of(moment[f], a))
                M[1][0] = x_var(faces[f]['grad'][0])
                M[2][0] = x_var(faces[f]['grad'][1])
                M[0][0] = ev(-M[1][1] - M[2][2])
            face_strain[f] = M

        def radial_moment(j, f, a):

            return ev(act(column(RW.val_hi[:qn]) * RB.b, corner(1, j, a))
                      - act(column(RW.val_lo[:qn]) * RB.a, corner(0, j, a))
                      - act(tr(block(RW.I + RW.R * RW.D, q + 2, qn)), moment[f][a]))

        for j, f in ((0, 'B'), (1, 'T')):
            M = [[radial_moment(j, f, a), view(N_of(moment[f], a), lambda u: u[:qn]), None]
                 for a in range(3)]
            M[0][2] = x_var(faces[f]['grad'][0])
            M[1][2] = x_var(faces[f]['grad'][1])
            M[2][2] = ev(-M[0][0] - M[1][1])
            face_strain[f] = M

        self.face_strain = face_strain
        self.pres_cols = {f: x_var(faces[f]['pres']) for f in faces}
        self.Rw = RW
        self.S = cat([s[a][b] for a in range(3) for b in range(3)])
        self.V = cat(v)
        self.omega = curl_of(ev, s)
        self.Omega = cat(self.omega)

    def scalar_forms(self):



        with working_precision(EXACT_BITS):
            return self._scalar_forms()

    def _scalar_forms(self):
        ar, RB, ZB, q, Q, axis = self.ar, self.R, self.Z, self.q, self.Q, self.axis
        Qn, qn = Q + 1, q + 1
        n = Qn * Qn

        def kron(A, B):
            return ar.kron(table_of(ar, A), table_of(ar, B))

        def quad(b, A):

            return tr(b) * A.solve(b)

        def diag(values):
            m = len(values)
            return arb_mat(m, m, [values[i] if i == j else 0
                                  for i in range(m) for j in range(m)])

        rho = RB.I if axis else RB.R
        r_low = arb(1) if axis else RB.a
        one_minus_x2 = RB.I - RB.X * RB.X
        one_minus_z2 = ZB.I - ZB.X * ZB.X

        lam_r = diag(RB.lam[:Qn]) * r_low
        lam_z = diag(ZB.lam[:Qn]) * r_low
        G = kron(lam_r, identity(Qn)) + kron(identity(Qn), lam_z)
        if not axis:
            W = RB.R - RB.I * RB.a
            G = (G
                 + kron(quad(tr(block(RB.D * W * one_minus_x2, Qn, Q - 1)),
                             block(W * one_minus_x2, Q - 1, Q - 1)),
                        identity(Qn))
                 + kron(quad(tr(block(W, Qn, Q)), block(W, Q, Q)),
                        quad(tr(block(ZB.D * one_minus_z2, Qn, Q)), block(one_minus_z2, Q, Q))))

        M = ar.zeros(n + 4 * qn, n + 4 * qn, False)
        ar.add_into(M, slice(0, n), slice(0, n), G)


        if axis:
            b = tr(block(RB.X * (2 * RB.I + RB.R * RB.D) + RB.R * (2 / RB.h), Qn, Q))
            end_lo = column([arb(0)] * Q)
            end_hi = column(RB.val_hi[:Q]) * RB.b ** 2
            M_r = block(RB.R * RB.R, Q, Q)
        else:
            b = tr(block(RB.D * RB.R * RB.X, Qn, Q))
            end_lo = column(RB.val_lo[:Q]) * RB.a
            end_hi = column(RB.val_hi[:Q]) * RB.b
            M_r = block(RB.R, Q, Q)
        P_q = block(ZB.I, qn, Qn)
        by_r = ar.cat([kron(-b, P_q),
                       kron(end_lo, identity(qn)),
                       kron(end_hi, identity(qn)),
                       ar.zeros(Q * qn, 2 * qn, False)], 1)


        C_z = tr(block(RB.C, qn, qn))
        by_z = ar.cat([kron(-tr(block(rho, Qn, qn)), tr(block(ZB.D * ZB.X, Qn, Qn))),
                       ar.zeros(qn * Qn, 2 * qn, False),
                       kron(C_z, column(ZB.val_lo[:Qn])),
                       kron(C_z, column(ZB.val_hi[:Qn]))], 1)

        M = ar.evaluate(M
                        + ar.hm(by_r, ar.mm(kron(M_r.inv(), identity(qn)), by_r))
                        + ar.hm(by_z, ar.mm(kron(block(rho, qn, qn).inv(), identity(Qn)), by_z)))

        if axis:
            G_theta = block(RB.R * RB.R, Qn, Qn).inv()
        else:
            W = RB.I * RB.b - RB.R
            G_theta = (identity(Qn) * (1 / RB.b)
                       + quad(tr(block(W, Qn, Q)), block(RB.R * W, Q, Q)) * (1 / RB.b))
        return M, G_theta

    def energies(self):


        with working_precision(EXACT_BITS):
            return self._energies()

    def _energies(self):
        ar, RB, ZB, Q = self.ar, self.R, self.Z, self.Q
        ev, cat = ar.evaluate, ar.cat
        Qn = Q + 1
        s, fs = self.strain, self.face_strain
        M, G_theta = self.scalar_forms()
        ik = Exact(0, self.k)
        faces = ('L', 'R', 'B', 'T')

        def form(parts, theta_parts):
            A = [cat(x) for x in parts]
            return ev(ar.hm(cat(A), cat([ar.mm(M, a) for a in A]))
                      + ar.hm(cat(theta_parts), cat([self.on_r(G_theta, x) for x in theta_parts])))

        def combine(c, w):

            if any(c_a != 0 for c_a in c):
                return ev(sum(ar.scale(c_a, w_a) for c_a, w_a in zip(c, w) if c_a != 0))
            return ar.zeros(*w[0].shape)


        N_s = [ev(ar.scale(ik, s[a][b])
                  + combine(J_ROT[a], [s[c][b] for c in range(3)])
                  + combine(J_ROT[b], s[a]))
               for a in range(3) for b in range(3)]
        E = form([[s[a][b]] + [fs[f][a][b] for f in faces]
                  for a in range(3) for b in range(3)], N_s)

        face_omega = {f: curl_of(ev, fs[f]) for f in fs}
        E_omega = form([[self.omega[a]] + [face_omega[f][a] for f in faces] for a in range(3)],
                       [ev(ar.scale(ik, self.omega[a]) + combine(J_ROT[a], self.omega))
                        for a in range(3)])


        last_two_r = (Q - 1) * Qn

        def last_two_z(u):
            return u.reshape(Qn, Qn, -1)[:Q, Q - 1:].reshape(2 * Q, -1)

        t_r = cat([ar.view(s[a][0], lambda u: u[last_two_r:]) for a in range(3)])
        t_z = cat([ar.view(s[a][2], last_two_z) for a in range(3)])
        top = ev(ar.hm(t_r, ar.mm(table_of(ar, identity(6 * Qn) * (1 / RB.lam[Q])), t_r))
                 + ar.hm(t_z, ar.mm(table_of(ar, identity(6 * Q) * (1 / ZB.lam[Q])), t_z)))
        return E, E_omega, top

    def tests(self):


        with working_precision(EXACT_BITS):
            return self._tests()

    def _tests(self):
        ar, RB, ZB, q, k = self.ar, self.R, self.Z, self.q, self.k
        qn = q + 1

        def kron(A, B):
            return ar.kron(table_of(ar, A), table_of(ar, B))

        def side_by_side(parts):
            return ar.cat(parts, 1)

        def nil(m):
            return ar.zeros(qn * qn, m, False)

        def I_r(m):
            return block(RB.I, qn, m)

        def I_z(m):
            return block(ZB.I, qn, m)

        if k != 0:
            a = kron(I_r(qn), I_z(q))
            b = kron(I_r(q), I_z(qn))

            th = side_by_side([kron(block(RB.I + RB.R * RB.D, qn, qn), I_z(q)),
                               kron(block(RB.R, qn, q), block(ZB.D, qn, qn))])
            return [side_by_side([a, nil(q * qn)]),
                    ar.evaluate(ar.scale(Exact(0, Fraction(1, k)), th)),
                    side_by_side([nil(q * qn), b])]


        D_inv = block(ZB.D, q, q, 0, 1).inv()
        antideriv = arb_mat(qn, q, [D_inv[i - 1, j] if i else 0
                                    for i in range(qn) for j in range(q)])
        n_theta = q * qn if self.axis else qn * qn
        theta = kron(block(RB.R, qn, q), I_z(qn)) if self.axis else kron(I_r(qn), I_z(qn))
        return [side_by_side([kron(block(RB.R, qn, q), I_z(q)), nil(q + n_theta)]),
                side_by_side([nil(q * q + q), theta]),
                side_by_side([kron(-block(2 * RB.I + RB.R * RB.D, qn, q), antideriv),
                              kron(I_r(q), I_z(1)),
                              nil(n_theta)])]

    def own_rows(self):


        with working_precision(EXACT_BITS):
            return self._own_rows()

    def _own_rows(self):
        ar, RB, ZB, q, Q, axis = self.ar, self.R, self.Z, self.q, self.Q, self.axis
        ev, cat = ar.evaluate, ar.cat
        qn, Qn = q + 1, Q + 1
        ik = Exact(0, self.k)
        rho = RB.I if axis else RB.R

        def square(A):
            return block(A, Qn, Qn)

        phi0 = self.tests()
        phi = [self.resize(x, qn, qn, Qn, Qn) for x in phi0]


        if axis:
            R_0 = block(RB.R, Qn, Q)
            R_proj = block(RB.I, Qn, Q) * (tr(R_0) * R_0).solve(tr(R_0))
            N_phi = [ev(-self.on_r(R_proj, phi[1])),
                     self.on_r(R_proj, phi[0]),
                     ar.zeros(*phi[0].shape, False)]
        else:
            N_phi = [ev(ar.scale(ik, phi[0]) - phi[1]),
                     ev(ar.scale(ik, phi[1]) + phi[0]),
                     ev(ar.scale(ik, phi[2]))]

        rho_phi = [self.on_r(square(rho), x) for x in phi]
        yV = ar.hm(cat([self.resize(x, Qn, Qn, Q, Q) for x in rho_phi]), self.V)
        yZ = ev(ar.scale(.5, ar.hm(cat(rho_phi), cat([self.strain[a][2] for a in range(3)]))))

        d_r = square(rho * (RB.D + RB.R / 2))
        d_z = square(ZB.D + (ZB.R - ZB.I * ZB.a) / 2)
        X = cat([part for a in range(3)
                 for part in (self.on_r(d_r, phi[a]), N_phi[a], self.on_z(d_z, rho_phi[a]))])
        y = ar.hm(X, self.S) + ar.scale(.5, yV)


        C = block(RB.C, qn, qn)
        ends = (('L', column(RB.val_lo[:qn]) * RB.a, -1),
                ('R', column(RB.val_hi[:qn]) * RB.b, 1),
                ('B', column(ZB.val_lo[:qn]), -1),
                ('T', column(ZB.val_hi[:qn]), 1))
        for f, e, sign in ends:
            if axis and f == 'L':
                continue
            c = 0 if f in ('L', 'R') else 2
            trace = [self.on_r(tr(e), x) if c == 0
                     else ar.mm(table_of(ar, C), self.on_z(tr(e), x))
                     for x in phi0]
            y = (y
                 - ar.scale(sign, ar.hm(cat(trace), cat([self.face_strain[f][a][c] for a in range(3)])))
                 + ar.scale(sign, ar.hm(ar.view(trace[c], lambda u: u[:q]), self.pres_cols[f])))

        return dict(phi=phi, Gamma=ar.hm(cat(phi), cat(rho_phi)), y0=ev(y), yV=yV, yZ=yZ)

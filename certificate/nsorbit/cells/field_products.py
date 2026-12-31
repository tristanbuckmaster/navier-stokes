
import numpy as np
from flint import arb, arb_mat

from ..arith.backends import FloatBackend
from ..arith.precision import working_precision
from .cell_geometry import EXACT_BITS, IntervalBasis, LEVI_CIVITA, product_rule, table_of


FLOATS = FloatBackend()
MULT_CACHE = {}
MULT_CACHE_SIZE = 8


def triple_table(basis, weight, length, degree, n_in, n_out):


    with working_precision(EXACT_BITS):
        ident, xmul = basis.I, basis.X
        legendre = [ident, xmul]
        for n in range(2, degree + 1):

            legendre.append((xmul * legendre[n - 1] * (2 * n - 1) - legendre[n - 2] * (n - 1)) * (1 / arb(n)))
        scaled = [weight * legendre[n] * ((2 * n + 1) / length).sqrt() for n in range(degree + 1)]
        entries = [[scaled[n][row, col] for n in range(degree + 1)] for row in range(n_out) for col in range(n_in)]
        return arb_mat(entries)


class FieldMultiplier:



    def __init__(self, ar, box, d, Q):
        self.ar, self.d = ar, d
        size = Q + 2 * d + 6
        self.axis = int(box[0] == 0)
        self.R = IntervalBasis(box[0], box[1], size, self.axis)
        self.Z = IntervalBasis(0., box[3] - box[2], size)
        self.tables = {}

    def _tables(self, n_in, jr, jz, x):
        R, Z, ar = self.R, self.Z, self.ar
        with working_precision(EXACT_BITS):
            radial = (R.I if self.axis else R.R) * (R.R if x else R.I)
            return (table_of(ar, triple_table(R, radial, R.h, self.d, n_in, jr)),
                    table_of(ar, triple_table(Z, Z.I, Z.h, self.d, n_in, jz)))

    def __call__(self, f, n_in, jr, jz, x=0):
        ar, terms = self.ar, self.d + 1
        key = (n_in, jr, jz, x)
        if key not in self.tables:
            self.tables[key] = self._tables(n_in, jr, jz, x)
        on_r, on_z = self.tables[key]
        n_f = f.shape[0]
        by_r = ar.mm(on_r, ar.data(f.transpose(0, 1).reshape(terms, -1)))
        both = ar.mm(on_z, ar.view(by_r, lambda u: u.reshape(-1, terms).t()))

        def to_rows(u):
            return u.reshape(jz, n_in, jr, n_in, n_f).permute(4, 2, 0, 3, 1).reshape(n_f, jr * jz, n_in * n_in)

        return ar.view(both, to_rows)


def _cross_matrix(u):

    out = np.zeros((3, 3))
    for row in range(3):
        for col in range(3):
            out[row, col] = sum(LEVI_CIVITA.get((row, col, c), 0) * u[c] for c in range(3))
    return out


def _lg_table():


    out = np.zeros((9, 3, 9))
    units9, units3 = np.eye(9), np.eye(3)
    for g in range(9):
        unit_matrix = units9[g].reshape(3, 3)
        for c in range(3):
            out[g, c] = (-_cross_matrix(unit_matrix @ units3[c]) + .5 * _cross_matrix(units3[c]) @ unit_matrix.T).ravel()
    return out


LG_TABLE = _lg_table()


CURL = np.array([[LEVI_CIVITA.get((row, j, k), 0) for k in range(3) for j in range(3)] for row in range(3)], float)


def column_weights(diagonal, first, stop):

    weights = diagonal.real.abs().sqrt()
    floor = 2. ** -8
    weights[..., first:stop] = weights[..., first:stop].clamp(min=floor)
    return weights

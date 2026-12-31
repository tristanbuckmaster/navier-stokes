












import numpy as np
import scipy.sparse as sparse

from ..arith.balls import Ball, Exact
from ..arith.checks import require
from ..data.read import field_entries, field_index, flip_map, hs_direction, degree

FLIP_SIGN = {"u_r": 1, "u_theta": -1, "psi": -1, "omega": -1, "swirl": -1}
FIELDS_OF_KEY = {True: ("psi", "omega", "swirl"), False: ("u_r", "u_theta")}
CONSTANT_KNOTS = {"t": (0.0, 1.0), "x": (-1.0, 1.0)}


class Scalar:



    def __init__(self, e, kx, kq, degree, weight, t_space, x_space, matrix, vanishing_rows):
        self.e, self.kx, self.kq, self.degree, self.weight = e, kx, kq, degree, weight
        self.t_space, self.x_space = t_space, x_space
        self.matrix, self.shape, self.vanishing_rows = matrix, matrix.shape, vanishing_rows

    def coefficient_block(self, rows, cols):
        return Ball.from_data(np.ascontiguousarray(self.matrix[rows, cols].toarray()), None)

    def block_nonzero(self, rows, cols):
        return np.array([self.matrix[rows, cols].nnz > 0])


class SecondModelState:


    def __init__(self, m, beta_c, modes, guards):
        self.m_int, self.beta_c, self.modes, self.guards = m, beta_c, modes, guards
        self.m, self.a = Exact(m), Exact(1)
        self.programs = {}


def _direction(space, axis):

    if space[0] == "hs":
        _, breaks, nl, p, _ = space
        return hs_direction(space, 0.0 if axis == "t" else -1.0), degree(space), (len(breaks) - 1) * (p - 1) + nl
    require(space[1] == axis, "a constant space lies along its own axis")
    return CONSTANT_KNOTS[axis], 0, 1


def _vanishing_rows(matrix, t_space):
    nl = t_space[2] if t_space[0] == "hs" else 0
    v = 0
    while v < nl and matrix[v].nnz == 0:
        v += 1
    return v


def read_second_model(root, name="surrogate"):

    index = field_index(root, name)
    rows, cols, values = field_entries(root, name)
    by_key = {}
    for row in index["scalars"]:
        by_key.setdefault(row["key"], []).append(row)
    modes, lowest_order = {}, {}
    change = [0.0, 0.0]
    breaks_t, breaks_x = set(), set()

    def insert(key, field, e, kx, kq, deg, t_dir, x_dir, coo, weight):
        j, n = key[0] + key[1], key[1] - key[0]
        require(j >= 0, "a key with j1 + j2 >= 0")
        if j < 0 or (j == 0 and n < 0):
            j, n, coo, weight = -j, -n, coo.conj(), -weight
        matrix = coo.tocsr()
        matrix.eliminate_zeros()
        v = _vanishing_rows(matrix, t_dir)
        alpha = field == "psi" and kx == 1 and kq == 0 and x_dir[0] != "hs" and len(x_dir) == 2
        require(e[0] >= 1 if alpha else e[0] + v >= (1 if field == "omega" else 2),
                "origin guard: e0 + v on the first radial cell")
        label = field + (" (alpha)" if alpha else "")
        lowest_order[label] = min(lowest_order.get(label, 99), e[0] + v)
        modes.setdefault((j, n), {}).setdefault(field, []).append(
            Scalar(e, kx, kq, deg, weight, tuple(t_dir), tuple(x_dir), matrix, v))

    for (j1, j2) in sorted(by_key):
        require(j1 + j2 > 0 or (j1 + j2 == 0 and j1 >= 0), "a stored key")
        axisymmetric = j1 + j2 == 0
        self_paired = axisymmetric or j1 == j2
        if j1 < j2 and not axisymmetric:
            require((j2, j1) in by_key, "the partner of a stored member j1 < j2 is stored")
            continue
        for row in by_key[j1, j2]:
            field = row["name"]
            if field == "pressure":
                continue
            require(field in FIELDS_OF_KEY[axisymmetric], "the fields of a key")
            (t_dir, dt, nt), (x_dir, dx, nx) = _direction(index["spaces"][row["t_space"]], "t"), _direction(index["spaces"][row["x_space"]], "x")
            e, kx, kq, w = tuple(row["e"]), row["kx"], row["kq"], j1 - j2
            a, b = row["start"], row["start"] + row["count"]
            require(b <= len(values), "the entries of a scalar lie in the file")
            I, J = np.asarray(rows[a:b]).astype(np.int64), np.asarray(cols[a:b]).astype(np.int64)
            v = np.array(values[a:b], dtype=np.complex128)
            require(len(np.unique(I * nx + J)) == len(I), "an index of a scalar is repeated")
            require(not len(I) or (I.min() >= 0 and J.min() >= 0 and I.max() < nt and J.max() < nx), "the indices of a scalar")
            require(bool(np.isfinite(v).all()), "the values of a scalar are finite")
            breaks_t |= set(t_dir[1] if t_dir[0] == "hs" else t_dir)
            breaks_x |= set(x_dir[1] if x_dir[0] == "hs" else x_dir)
            sign = FLIP_SIGN[field] * (-1) ** kx
            image, flip_sign = flip_map(x_dir if x_dir[0] == "hs" else ("const", "x"), nx)
            coo = lambda I, J, v: sparse.coo_matrix((v, (I, J)), shape=(nt, nx))
            if (j1, j2) == (0, 0):
                change[0] = max(change[0], float(np.abs(v.imag).max(initial=0)))
                v = v.real + 0j
            if self_paired:
                keep = image[J] <= J
                I, J, v = I[keep], J[keep], v[keep]
                fixed = image[J] == J
                even = (sign * flip_sign[J]) > 0
                projected = np.where(~fixed, v, np.where(even, v, 0) if axisymmetric else np.where(even, v.real + 0j, 1j * v.imag))
                change[1] = max(change[1], float(np.abs(projected - v).max(initial=0)))
                insert((j1, j2), field, e, kx, kq, (dt, dx), t_dir, x_dir, coo(I, J, projected), w)
            else:
                insert((j1, j2), field, e, kx, kq, (dt, dx), t_dir, x_dir, coo(I, J, v), w)
                insert((j2, j1), field, e, kx, kq, (dt, dx), t_dir, x_dir, coo(I, image[J], (sign * flip_sign[J]) * np.conj(v)), -w)
    guards = dict(lowest_e0_plus_v=lowest_order, projection_imaginary_00=change[0], projection_plane=change[1])
    state = SecondModelState(index["m"], index["beta_c"], modes, guards)
    return state, index["L0"], index["rc"], np.array(sorted(breaks_t)), np.array(sorted(breaks_x))


def radial_breaks(root, name="surrogate"):

    index = field_index(root, name)
    found = set()
    for row in index["scalars"]:
        if row["name"] == "pressure":
            continue
        space = index["spaces"][row["t_space"]]
        found |= set(space[1] if space[0] == "hs" else CONSTANT_KNOTS["t"])
    return np.array(sorted(found))

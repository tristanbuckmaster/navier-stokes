










import random

import numpy as np
from flint import arb, fmpq, fmpq_poly, nmod_mat

from nsorbit.arith.precision import working_precision
from nsorbit.count.conformity_maps import side_sizes
from nsorbit.data import require

X = fmpq_poly([0, 1])
PRIME = 2 ** 61 - 1

LEFT, RIGHT, BOTTOM, TOP = "L", "R", "B", "T"
FACES = (LEFT, RIGHT, BOTTOM, TOP)
RADIAL, AXIAL = "R", "Z"
PSI_SLOT = 3

KERNEL = "kernel of the local pressure maps"
ONE_VECTOR = "the kernel is one vector on the skeleton"
NOTHING_ADDED = "the deletions add no datum"
ONTO = "the node classes map onto the deleted pressure data"
PSI_ALONE = "every deleted psi alone in its component"
KERNEL_MAPS = "the trace maps keep the kernel and constant psi"
DELETIONS_ONLY = "deleting changes no other entry of the maps"

_moments = {}
_half_table = {}


def legendre(l, a, b):

    return fmpq_poly.legendre_p(l)((2 * X - (a + b)) / fmpq(b - a))


def radial_moments(a, b, q):

    if (a, b, q) not in _moments:
        antiderivatives = [(X * legendre(l, a, b)).integral() for l in range(q)]
        _moments[(a, b, q)] = tuple(
            [F(fmpq(e)) - F(fmpq(0)) for F in antiderivatives] for e in (a, b))
    return _moments[(a, b, q)]


def half_coefficients(h, q):

    if (h, q) not in _half_table:
        table = []
        for l in range(q):
            whole_side = legendre(l, 0, 2)
            row = []
            for k in range(q):
                G = (whole_side * legendre(k, h, h + 1)).integral()
                row.append((2 * k + 1) * (G(fmpq(h + 1)) - G(fmpq(h))))
            table.append(row)
        _half_table[(h, q)] = table
    return _half_table[(h, q)]


def is_side(key):
    return len(key) == 4


def pi_on_z_side(a, b, p_left, p_right, q):

    m_a, m_b = radial_moments(a, b, q)
    return [p_right * m_b[l] - p_left * m_a[l] for l in range(q)]


def kernel_identity(ranges, q):

    ok = True
    for a, b in ranges:
        for p_left, p_right in ((1, 0), (0, 1)):
            pi = pi_on_z_side(a, b, p_left, p_right, q)
            for j in range(q):
                c = []
                for l in range(q):
                    H = (X ** j * legendre(l, a, b)).integral()
                    c.append((H(fmpq(b)) - H(fmpq(a))) * (2 * l + 1) / (b - a))
                lhs = p_right * fmpq(b) ** (j + 2) - p_left * fmpq(a) ** (j + 2)
                ok = ok and (lhs - (2 + j) * sum(c[l] * pi[l] for l in range(q)) == 0)
    return ok


class Forest:


    def __init__(self):
        self.parent = {}

    def add(self, y):
        if y not in self.parent:
            self.parent[y] = y

    def __contains__(self, y):
        return y in self.parent

    def __iter__(self):
        return iter(list(self.parent))

    def root(self, y):
        parent = self.parent
        while parent[y] != y:
            parent[y] = parent[parent[y]]
            y = parent[y]
        return y

    def join(self, a, b):
        if a in self.parent and b in self.parent:
            self.parent[self.root(a)] = self.root(b)


def as_ball(T, B):

    if B is None:
        return np.stack([T, 0 * T, 0 * T])
    return B


def ball_row(B, row, index_set, values):

    total = arb(0)
    for i, y in zip(index_set, values):
        if B[0, row, i] != 0 or B[1, row, i] != 0 or B[2, row, i] != 0:
            entry = (arb(float(B[0, row, i])) + arb(float(B[1, row, i]))) + arb(0, float(B[2, row, i]))
            total = total + entry * y
    return total


def mode_map(numbering, K, j):
    return as_ball(numbering.selections[K][j], numbering.ball_maps[K][j])


def check_gauge(mesh, unit, cell_table, active, with_deletions, without_deletions, q):

    full, reduced = without_deletions, with_deletions
    q1 = q + 1
    n_r, n_z = side_sizes(q)

    def first_pressure(key):
        return 5 * q1 if key[0] == RADIAL else 5 * q + 8

    tests = {}
    tests[KERNEL] = kernel_identity(
        sorted({tuple(mesh.box_units(K)[0:2]) for K in active}), q)

    columns = {K: [full.slot_of[int(g)][0:2] for g in full.ids[K][0]] for K in active}


    sides = {}
    whole = {}
    for K in active:
        r0, r1, z0, z1 = mesh.box_units(K)
        used = {key for key, _ in columns[K] if is_side(key)}
        faces = {LEFT: (RADIAL, r0, z0, z1), RIGHT: (RADIAL, r1, z0, z1),
                 BOTTOM: (AXIAL, z0, r0, r1), TOP: (AXIAL, z1, r0, r1)}
        sides[K] = {}
        for face in FACES:
            kind, coordinate, lo, hi = faces[face]
            sides[K][face] = sorted(
                seg for seg in used
                if seg[0] == kind and seg[1] == coordinate and lo <= seg[2] and seg[3] <= hi)
        require(sum(len(sides[K][face]) for face in FACES) == len(used),
                "every side datum of a cell lies on one of its four sides")
        for face in FACES:
            count = len(sides[K][face])
            require(count in (1, 2) or (face == LEFT and r0 == 0 and count == 0),
                    "every side of a cell is one segment or two halves (none on the axis)")
        for face in FACES:
            if len(sides[K][face]) == 1:
                whole.setdefault(sides[K][face][0], []).append((K, face))


    nodes = Forest()
    for K in active:
        for face in (LEFT, RIGHT):
            if face == RIGHT or K[1]:
                nodes.add((K, face))
    for seg, owners in whole.items():
        require(len(owners) <= 2, "a whole segment is a side of at most two cells")
        if len(owners) == 2:
            first, second = owners
            if seg[0] == RADIAL:
                nodes.join(first, second)
            else:
                for end in (LEFT, RIGHT):
                    nodes.join((first[0], end), (second[0], end))
    for K in active:
        for face in FACES:
            segs = sides[K][face]
            if len(segs) == 2 and segs[0] in whole and segs[1] in whole:
                lower, lower_face = whole[segs[0]][0]
                upper, upper_face = whole[segs[1]][0]
                if face in (LEFT, RIGHT):
                    nodes.join((K, face), (lower, lower_face))
                    nodes.join((K, face), (upper, upper_face))
                else:
                    nodes.join((K, LEFT), (lower, LEFT))
                    nodes.join((lower, RIGHT), (upper, LEFT))
                    nodes.join((K, RIGHT), (upper, RIGHT))

    node_class = {y: nodes.root(y) for y in nodes}
    classes = sorted(set(node_class.values()), key=str)
    rng = random.Random(11)
    node_value = {}
    for cls in classes:
        node_value[cls] = rng.getrandbits(60) + 1

    def value(K, f, values):
        return values.get(node_class.get((K, f)), 0)

    def pi_local(K, f, values=node_value):

        r0, r1, z0, z1 = mesh.box_units(K)
        if f in (LEFT, RIGHT):
            return [fmpq(value(K, f, values) * (z1 - z0))] + [fmpq(0)] * (q - 1)
        return pi_on_z_side(r0, r1, value(K, LEFT, values), value(K, RIGHT, values), q)


    pi_side = {}
    agree = True
    for seg, owners in whole.items():
        local = [pi_local(*owner) for owner in owners]
        pi_side[seg] = local[0]
        agree = agree and all(data == local[0] for data in local)
    solved = 0
    for K in active:
        for face in FACES:
            v = sides[K][face]
            if len(v) != 2:
                continue
            local = pi_local(K, face)
            free = [h for h in (0, 1) if v[h] not in whole]
            require(len(free) <= 1, "at most one half of a side is seen by this cell alone")
            for h in free:
                require(v[h] not in pi_side, "a half side is solved for once")
                E = half_coefficients(h, q)
                E_other = half_coefficients(1 - h, q)
                solved += 1
                other = pi_side[v[1 - h]]
                half = []
                for l in range(q):
                    rest = local[l] - sum(E_other[l][k] * other[k] for k in range(q))
                    rest = rest - sum(E[l][k] * half[k] for k in range(l))
                    half.append(rest / E[l][l])
                pi_side[v[h]] = half
            agree = agree and (local == [
                sum(half_coefficients(h, q)[l][k] * pi_side[v[h]][k]
                    for h in (0, 1) for k in range(q))
                for l in range(q)])
    tests[ONE_VECTOR] = agree


    before = {c for K in active for c in columns[K]}
    after = {reduced.slot_of[int(g)][0:2] for K in active for g in reduced.ids[K][0]}
    deleted = before - after
    tests[NOTHING_ADDED] = after <= before
    deleted_pressure = sorted(c for c in deleted if is_side(c[0]))
    deleted_psi = sorted(c for c in deleted if not is_side(c[0]))
    ok = (all(s >= first_pressure(key) and key in whole for key, s in deleted_pressure)
          and all(s == PSI_SLOT for _, s in deleted_psi))
    rank = 0
    if ok and deleted_pressure:
        M = nmod_mat(len(deleted_pressure), len(classes), PRIME)
        position = {cls: i for i, cls in enumerate(classes)}
        for i, (key, s) in enumerate(deleted_pressure):
            K, f = whole[key][0]
            ends = {node_class[(K, e)] for e in (LEFT, RIGHT) if (K, e) in node_class}
            for cls in ends:
                y = pi_local(K, f, {cls: 1})[s - first_pressure(key)]
                M[i, position[cls]] = int(y.p) % PRIME * pow(int(y.q), -1, PRIME) % PRIME
        rank = M.rank()
    tests[ONTO] = ok and rank == len(deleted_pressure)


    corners = Forest()
    for K in active:
        r0, r1, z0, z1 = mesh.box_units(K)
        points = [key for key, s in columns[K] if not is_side(key) and s == PSI_SLOT]
        points += [(r0, z0), (r1, z0), (r0, z1), (r1, z1)]
        for point in points:
            corners.add(point)
        for point in points:
            corners.join(point, points[0])
    touching = {corners.root(k) for k in corners if 0 in k}
    pinned = {corners.root(k) for k, _ in deleted_psi}
    tests[PSI_ALONE] = len(pinned) == len(deleted_psi) and pinned.isdisjoint(touching)

    with working_precision(300):
        kernel_kept, maps_kept = _trace_maps(
            mesh, unit, cell_table, active, full, reduced, q, n_r, n_z, columns,
            deleted, first_pressure, pi_side, pi_local, corners, pinned)
    tests[KERNEL_MAPS] = bool(kernel_kept)
    tests[DELETIONS_ONLY] = bool(maps_kept)

    counts = {"classes": len(classes), "deleted": len(deleted_pressure),
              "psi": len(deleted_psi), "solved_halves": solved}
    return tests, counts


def _trace_maps(mesh, unit, cell_table, active, full, reduced, q, n_r, n_z, columns,
                deleted, first_pressure, pi_side, pi_local, corners, pinned):

    U = arb(unit)

    def normalised(radial, length, l, v):

        F = U if radial else U * U
        return (arb(v) * F) * (arb(2 * l + 1) / (length * U)).sqrt()

    start = {LEFT: 5 * (q + 1), RIGHT: n_r + 5 * (q + 1),
             BOTTOM: 2 * n_r + 5 * q + 8, TOP: 2 * n_r + n_z + 5 * q + 8}
    pressure_rows = [start[f] + l for f in FACES for l in range(q)]
    corner_psi_rows = [2 * n_r + 2 * n_z + 4 * a + 3 for a in range(4)]
    lowest_normal_rows = (0, n_r, 2 * n_r + 2 * (q + 2), 2 * n_r + n_z + 2 * (q + 2))

    ok = ok_maps = True
    for K in active:
        for j in range(1, cell_table[K]["J"] + 1):
            same_ids = ([full.slot_of[int(g)] for g in full.ids[K][j]]
                        == [reduced.slot_of[int(g)] for g in reduced.ids[K][j]])
            ok_maps = ok_maps and same_ids and np.array_equal(
                mode_map(full, K, j), mode_map(reduced, K, j))

        co = columns[K]
        kept_cols = [reduced.slot_of[int(g)][0:2] for g in reduced.ids[K][0]]
        B = mode_map(full, K, 0)
        Bq = mode_map(reduced, K, 0)
        kept = [i for i in range(len(co)) if co[i] not in deleted]
        ok_maps = ok_maps and len(kept) == len(kept_cols) and np.array_equal(
            B[:, :, kept], Bq[:, :, [kept_cols.index(co[i]) for i in kept]])

        p_cols = [i for i, (key, s) in enumerate(co) if is_side(key) and s >= first_pressure(key)]
        other_rows = np.setdiff1d(np.arange(B.shape[1]), pressure_rows)
        other_cols = [i for i in range(len(co)) if i not in p_cols]
        ok = (ok and not np.any(B[:, other_rows][:, :, p_cols] != 0)
              and not np.any(B[:, pressure_rows][:, :, other_cols] != 0))

        r0, r1, z0, _ = mesh.box_units(K)
        h = r1 - r0
        g = []
        for i in p_cols:
            key, s = co[i]
            l = s - first_pressure(key)
            g.append(normalised(key[0] == RADIAL, key[3] - key[2], l, pi_side[key][l]))
        w = [normalised(f in (LEFT, RIGHT), h, l, y)
             for f in FACES for l, y in enumerate(pi_local(K, f))]
        for row, target in zip(pressure_rows, w):
            ok = ok and (ball_row(B, row, p_cols, g) - target).contains(0)

        if corners.root((r0, z0)) in pinned:
            psi_cols = [i for i, (key, s) in enumerate(co) if not is_side(key) and s == PSI_SLOT]
            rows = np.nonzero(np.any(B[:, :, psi_cols] != 0, axis=(0, 2)))[0]
            for row in rows:
                row = int(row)
                ok = ok and ((ball_row(B, row, psi_cols, [1] * len(psi_cols))
                              - (1 if row in corner_psi_rows else 0)).contains(0)
                             or row in lowest_normal_rows)
            ok = ok and all(B[0, row, psi_cols].sum() == 1 for row in corner_psi_rows)
    return ok, ok_maps

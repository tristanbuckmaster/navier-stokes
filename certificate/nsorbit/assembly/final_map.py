







import numpy as np

from nsorbit.data import require

KAPPA = "kappa"
ZETA = "zeta"
ETA = "eta"
ETA_REAL = "eta_real"
ETA_COPY = "eta_copy"
CHI = "chi"
PLANE = "g"

PORT_KINDS = (ETA, ETA_REAL, ETA_COPY)
FREE_KINDS = (ZETA, ETA, ETA_REAL, ETA_COPY)


def representative(n, l):

    if l > 0 or (l == 0 and n >= 0):
        return n, l, 1
    return -n, -l, -1


def plane_sign(slot, on_segment, q):

    if not on_segment:
        return (1, -1, -1, 1)[slot]
    width = q + 2
    if slot < 3 * width:
        return (1, -1, -1)[slot // width]
    return -1 if slot < 3 * width + q + 1 else 1


def is_free(kind):
    return kind in FREE_KINDS


def _real_parts(key, s, c):

    if c == 0:
        return [(key, 0, 1) if s > 0 else None, (key, 1, 1) if s < 0 else None]
    return [(key, 0, s), (key, 1, s * c)]


def _named_column(name, u, ports, real_ports):
    if name in (KAPPA, ZETA):
        return (name, u), 0, 1
    part = {"eta_re": 0, "eta_im": 1}[name]
    port = ports[u]
    return (ETA_REAL if port in real_ports else ETA, port), part, 1


def _ints(row):
    return tuple(int(v) for v in row)


class Identification:






    def __init__(self, plane, q, group_bounds, L, groups, columns, glob):
        self.q, self.L = q, L
        self.bounds = list(group_bounds)
        self.stored = {}
        for l, rows in plane.items():
            pairs = {_ints(r[1:]) for r in rows}
            require(len(pairs) == len(rows) and all(d[0] != 0 for d in pairs),
                    "the plane list of block %d has a repeated datum or a datum with n = 0" % l)
            self.stored[l] = pairs
        require(sorted(plane) == list(range(L + 1)), "a plane list for every block 0..L")
        b = self.bounds
        require(b[0] == 0 and b == sorted(set(b)) and sorted(groups) == b[:-1] and b[-1] - 1 <= L,
                "group bounds 0 = a_0 < ... < a_r <= L+1, one real group per a_j")
        self.first_complex = b[-1]
        largest_n = max([abs(int(r[1])) for rows in plane.values() for r in rows] + [1])
        self.first_independent = max(self.first_complex, largest_n // 2 + 1)
        self.plane, self.groups, self.columns = plane, groups, columns
        self._complex_rows()
        self._real_rows()
        self._ties_and_passive(glob)
        self._complex_variables()

    def datum(self, n, l, slot, a, b):

        s = plane_sign(slot, b >= 0, self.q)
        n2, l2, c = representative(-n, l - n)
        if (n2, l2) == (n, l):
            return (PLANE, n, l, slot, a, b), s, 0
        if l2 > self.L or (n2, slot, a, b) not in self.stored[l2] or (l, n) < (l2, n2):
            return (PLANE, n, l, slot, a, b), 1, 1
        return (PLANE, n2, l2, slot, a, b), s, c

    def _copied_ports(self):

        seen = {1: set(), -1: set()}
        for block_columns in self.columns.values():
            for kind, name, c in block_columns:
                if kind == ETA:
                    seen[c].add(name)
        return sorted(seen[1] & seen[-1], key=repr)

    def _column_parts(self, kind, name, c):
        if kind == ETA and c < 0 and name in self.copied_set:
            return [((ETA_COPY, name), 0, 1), ((ETA_COPY, name), 1, 1)]
        return [((kind, name), 0, 1), ((kind, name), 1, c) if kind == ETA else None]

    def _complex_rows(self):
        self.copied = self._copied_ports()
        self.copied_set = set(self.copied)
        self.rows = {}
        for l in range(self.first_complex, self.L + 1):
            block_columns = self.columns[l]
            require(len(set(map(tuple, block_columns))) == len(block_columns)
                    and all(kind in (KAPPA, ZETA, ETA_REAL, ETA) and c in (1, -1) and (kind == ETA or c == 1)
                            for kind, _, c in block_columns),
                    "columns of block %d: known kinds, c = +-1 for eta only, each once" % l)
            data = [("d",) + self.datum(int(n), l, int(slot), int(a), int(b))
                    for _, n, slot, a, b in self.plane[l]]
            self.rows[l] = data + [("c", kind, name, c) for kind, name, c in block_columns]
        self.real_blocks = {}
        for l, rows in self.rows.items():
            if l < self.first_independent:
                parts = []
                for r in rows:
                    parts += _real_parts(*r[1:]) if r[0] == "d" else self._column_parts(*r[1:])
                self.real_blocks[l] = parts

    def _real_rows(self):

        self.real_groups = {}
        for a0, a1 in zip(self.bounds, self.bounds[1:]):
            kept, col_groups, ports, real_ports, width = self.groups[a0]
            first = self.plane[a0]
            by_id = {int(r[0]): _ints(r[1:]) for r in first}
            require(all(np.array_equal(self.plane[l], first) for l in range(a0, a1)),
                    "one plane list for all blocks of a real group")
            named = {}
            for grp in col_groups:
                numbers = grp[3] if len(grp) > 3 else range(len(grp[2]))
                for u, t in zip(numbers, grp[2]):
                    named[int(t)] = (grp[0], int(u))
            out = self.real_groups[a0] = []
            for t in kept:
                t = int(t)
                if t in named:
                    out.append(_named_column(*named[t], ports, real_ports))
                    continue
                block, g = divmod(t // 2, width)
                block += a0
                n, slot, a, b = by_id[g]
                require(a0 <= block < a1 and representative(n, block)[2] > 0,
                        "a kept datum of a real group is not a representative of the group")
                key, s, c = self.datum(n, block, slot, a, b)
                require(c != 0 and not a0 <= representative(-n, block - n)[1] < a1,
                        "a kept datum of a real group has its partner inside the group")
                out.append(_real_parts(key, s, c)[t % 2])
            parts = [x[:2] for x in out if x[0][0] in PORT_KINDS]
            require(set(parts) == {(k, p) for k, _ in parts for p in ((0, 1) if k[0] == ETA else (0,))},
                    "both parts of a complex port, one part of a real port, in the real root")
        kinds = {}
        keys = [x[0] for out in self.real_groups.values() for x in out if x[0][0] in PORT_KINDS]
        keys += [(kind, name) for block_columns in self.columns.values() for kind, name, _ in block_columns if kind in PORT_KINDS]
        for kind, name in keys:
            require(kinds.setdefault(name, kind) == kind,
                    "one port: a real variable in some root but complex elsewhere")

    def _ties_and_passive(self, glob):

        self.ties = [[((ETA, name), p, 1 - 2 * p), ((ETA_COPY, name), p, -1), ((CHI, name), p, 1)]
                     for name in self.copied for p in (0, 1)]
        require(all(kind in (KAPPA, ZETA) for kind, _ in glob), "the global leaf carries kappa and zeta only")
        self.glob = [((kind, name), 0, 1) for kind, name in glob]
        lists = list(self.real_blocks.values()) + list(self.real_groups.values()) + [self.glob] + self.ties
        self.passive = {x[0] for v in lists for x in v if x is not None}

    def _complex_variables(self):

        self.C, self.X = {}, {}
        for l, rows in self.rows.items():
            if l < self.first_independent:
                continue
            out = self.C[l] = []
            for r in rows:
                if r[0] == "d":
                    _, key, s, c = r
                    require(c != 0, "a datum with n = 2l in the complex stage")
                    if c > 0:
                        out.append((key, s))
                        self.X[key] = _real_parts(key, 1, 1) if key in self.passive else None
                    else:
                        require(key in self.passive and key[2] < self.first_independent,
                                "a conjugated datum of the complex stage is not passive")
                        ck = key + ("conj",)
                        out.append((ck, s))
                        self.X[ck] = _real_parts(key, 1, -1)
                else:
                    _, kind, name, c = r
                    ck = (kind, name, c)
                    out.append((ck, 1))
                    self.X[ck] = (self._column_parts(kind, name, c)
                                  if kind != ETA or (kind, name) in self.passive else None)

    def block_rows(self, l):

        if l in self.real_blocks:
            return self.real_blocks[l]
        out = []
        for key, s in self.C[l]:
            x = self.X[key]
            if x is None:
                out += [(key, 0, s), (key, 1, s)]
            else:
                out += [y and (y[0], y[1], y[2] * s) for y in x]
        return out


def check_identification(ident, plane, group_bounds, L, groups):







    lists = {}
    for rows in plane.values():
        lists.setdefault(rows.tobytes() + bytes(str(rows.shape), "ascii"), rows)
    U = np.unique(np.concatenate([np.asarray(r, np.int64).reshape(-1, 5)[:, 1:] for r in lists.values()]), axis=0)
    U = np.unique(np.r_[U, U * [-1, 1, 1, 1]], axis=0)
    m = len(U)
    row_of = {tuple(u): i for i, u in enumerate(U.tolist())}

    block_rows = {l: np.array([row_of[tuple(d)] for d in np.asarray(rows)[:, 1:].tolist()], np.int64)
                  for l, rows in plane.items()}
    stored = np.zeros((L + 1, m), bool)
    for l in plane:
        stored[l][block_rows[l]] = True
    minus = np.array([row_of[(-n, slot, a, b)] for n, slot, a, b in U.tolist()], np.int64)

    q = ident.q
    width = q + 2
    on_segment = np.r_[np.ones(width), -np.ones(2 * width), -np.ones(q + 1), np.ones(2 * q + 1)].astype(np.int64)
    at_vertex = np.array([1, -1, -1, 1])
    sigma = np.where(U[:, 3] >= 0, on_segment[U[:, 1]], at_vertex[np.minimum(U[:, 1], 3)])

    span = 2 * L + 1
    l = np.repeat(np.arange(-L, L + 1), 2 * m)
    r = np.tile(np.repeat(np.arange(m), 2), span)
    p = np.tile([0, 1], span * m)

    def node(l, r, p):
        return ((l + L) * m + r) * 2 + p

    me = node(l, r, p)
    l_star = l - U[r, 0]

    require((stored[0] == stored[0][minus]).all(), "the plane list of block 0 is closed under n -> -n")

    def present(l, r):
        return np.where(l >= 0, stored[abs(l), r], stored[abs(l), minus[r]])

    here = present(l, r)
    partner = abs(l_star) <= L
    partner &= here & present(np.where(partner, l_star, 0), minus[r])


    edges = [(node(-l, minus[r], p), 1 - 2 * p),
             (np.where(partner, node(np.where(partner, l_star, 0), minus[r], p), me),
              np.where(partner, sigma[r], 1))]
    label = me.copy()
    sign = np.ones(len(me), np.int64)
    for _ in range(8):
        for t, e in edges:
            lower = label[t] < label
            sign = np.where(lower, e * sign[t], sign)
            label = np.where(lower, label[t], label)
    require(all((label[t] == label).all() for t, _ in edges), "the label propagation has not converged")
    zero = np.zeros(len(me), bool)
    for t, e in edges:
        zero[label[sign != e * sign[t]]] = True

    var_to_class, class_to_var = {}, {}
    seen = np.zeros(len(me), np.int64)

    def tie(t, x):
        require((x is None) == bool(zero[label[t]]), "a part is deleted that is not zero, or a zero part is kept")
        if x is not None:
            y = (int(label[t]), int(sign[t]) * x[2])
            require(x[0][0] == PLANE and var_to_class.setdefault(x[:2], y) == y
                    and class_to_var.setdefault(y[0], x[:2]) == x[:2],
                    ("identification differs from the definitions", x))
            seen[label[t]] += 1

    for g in range(group_bounds[-1], L + 1):
        width_g = len(block_rows[g])
        rows = ident.block_rows(g)[:2 * width_g]
        require(len(rows) == 2 * width_g, "two real rows for every plane datum of a block")
        for t, x in enumerate(rows):
            tie(node(g, block_rows[g][t // 2], t % 2), x)
    for a0, (kept, _, _, _, width) in groups.items():
        pos = {int(y[0]): rr for y, rr in zip(plane[a0], block_rows[a0])}
        for t, x in zip((int(v) for v in kept), ident.real_groups[a0]):
            if x[0][0] == PLANE:
                g, a = divmod(t // 2, width)
                tie(node(g + a0, pos[a], t % 2), x)


    group_of = np.array([a if a >= group_bounds[-1] else -1 - max(x for x in group_bounds if x <= a)
                         for a in range(L + 1)])
    ga = group_of[abs(l)]
    gb = np.where(abs(l_star) <= L, group_of[np.minimum(abs(l_star), L)], L + 1)
    wanted = np.where((ga == gb) & (ga < 0), 0, 1 + (partner & (ga != gb))) * ~zero[label] * here
    require((seen[label] == wanted).all(), "number of groups that see a plane datum")
    return len(var_to_class)


def last_front_table(ident, real_roots, block_roots, with_glob):

    final = {}
    rows = [(-1 - a, int(t), 0, final.setdefault(x[:2], len(final)), x[2])
            for a in sorted(real_roots)
            for t, x in zip(real_roots[a]["kept"], ident.real_groups[a])]
    for l in sorted(block_roots):
        parts = ident.block_rows(l)
        kept = np.asarray(block_roots[l]["kept"])
        require(len(parts) == 2 * len(kept), "two real rows for every kept variable of block %d" % l)
        for t, x in enumerate(parts):
            rows.append((l, int(kept[t // 2]), t % 2,
                         final.setdefault(x[:2], len(final)) if x else -1, x[2] if x else 1))
    ties = [(final[a[:2]], a[2], final[b[:2]], b[2]) if a[:2] in final else (-1, 0, -1, 0)
            for a, b, _ in ident.ties]
    return dict(
        K=np.array(rows, np.int64),
        scale=np.array([(-1 - a, 1) for a in sorted(real_roots)] + [(l, 2) for l in sorted(block_roots)]),
        glob=np.array(int(with_glob)),
        tie=np.array(ties, np.int64).reshape(-1, 4),
        beta=np.array([(-1 - a, float(x.get("aid_beta") or 0)) for a, x in sorted(real_roots.items())]),
    )


def plane_credits(patches, q, L):

    out = {}
    for n, l, segments, H, Lo in patches:
        keys = [(PLANE, n, l, j, int(a), int(b)) for a, b in segments for j in range(2 * q + 4, 3 * q + 6)]
        s = -Lo.diagonal()
        require(n < 0 and l <= L < l - n and len(set(keys)) == len(keys) > 0,
                "a credit rectangle: n < 0, l <= L < l-n, distinct moments")
        size = len(keys)
        require(H.dtype == np.float64 and Lo.dtype == np.float64, "a credit matrix in binary64")
        require(H.shape == (size, size) and Lo.shape == (size, size), "a credit matrix on the moments of its patch")
        require(bool(np.isfinite(H).all() and (H.T == H).all()), "a credit matrix H is finite and symmetric")
        require(bool(np.isfinite(s).all() and (s >= 0).all() and not (np.diag(s) + Lo).any()),
                "the second part of a credit is -diag(s) with finite s >= 0")
        out.setdefault(l, []).append((keys, H, s.copy()))
    return out

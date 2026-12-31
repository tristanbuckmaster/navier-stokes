















from fractions import Fraction

import numpy as np

from nsorbit.assembly import label_cover
from nsorbit.assembly.skeleton_data import is_global_port
from nsorbit.assembly.skeleton import SkeletonBooking, InputMissing, run_check, flip_sign
from nsorbit.data import require
from nsorbit.elimination.symbolic import symbolic_fronts


def representative(n, l):

    if (l, n) >= (0, 0):
        return (n, l, 1)
    return (-n, -l, -1)


def resolved_l_max(mode_rule, cells, l_star):

    if mode_rule is None:
        return {K: l_star for K in cells}
    if "per_cell" in mode_rule:
        per_cell = mode_rule["per_cell"]
        return {K: min(l_star, int(per_cell[K])) for K in cells}
    position, values = mode_rule["index"], mode_rule["l_max"]
    out = {}
    for K in cells:
        L, i, j = K
        ancestors = ((L - k, i >> k, j >> k) for k in range(L + 1))
        anc = next(c for c in ancestors if c in position)
        out[K] = min(l_star, int(values[position[anc]]))
    return out


def negated(k):
    return tuple(-x for x in k)


def modes_of(layout):

    return [(key, pos) for key, pos in layout["positions"].items() if key != "c"]


def column_groups(b):

    out = []
    for entry in b["column_groups"]:
        name, kind, ids = entry[0], entry[1], entry[2]
        if len(ids) > 0:
            out.append((name, kind, np.asarray(ids, dtype=np.int64)))
    return out


class IndexState:






    def __init__(self, index):
        self.index = index
        self.l_star = int(index["l_star"])
        self.cells = index["cells"]
        self.q = int(index["q"])
        self.m = int(index["m"])
        self.l_max = resolved_l_max(index.get("mode_rule"), self.cells, self.l_star)
        require(min(self.l_max.values()) >= 0, "a negative l_max")

        needed = [0] + sorted({v + 1 for v in self.l_max.values() if v < self.l_star})
        skeletons = index["skeletons"]
        require(set(skeletons) >= set(needed) and max(skeletons) <= self.l_star,
                ("each range of active cells needs a skeleton", needed))
        self.starts = sorted(skeletons)
        self.level = {}
        for a in self.starts:
            sk = skeletons[a]
            self.level[a] = {
                "booking": SkeletonBooking(sk["index"], sk["data"], sk["plane"]),
                "index": sk["index"],
                "data": sk["data"],
                "plane_data": sk["plane"],
                "active": sorted(K for K in self.cells if self.l_max[K] >= a),
            }
        self.mesh_cells = [tuple(c) for c in skeletons[0]["index"]["mesh"]["cells"]]
        self.info = {}

    def at(self, l):

        return self.level[max(a for a in self.starts if a <= abs(l))]

    def each_level(self, test):
        results = [test(self.level[a]) for a in self.starts]
        return next((r for r in results if isinstance(r, InputMissing)), None)

    def options(self):
        return self.index["block0"]["options"]

    def near(self, K, L=None):

        D = {0} | set(self.shifts[K])
        both = self.options().get("band_ports", 1)
        if both:
            D = {x + y for x in D for y in D}

        def ok(y, x):
            return (y - x) in D and (both or self.within_reach(y, x))

        if L is None:
            return [(l, 1) for l in self.patterns[K] if ok(l, 0) or ok(-l, 0)]
        return [(l, g) for l in self.patterns[K] for g in ((1, -1) if l != 0 else (1,))
                if ok(g * l, L)]

    def within_reach(self, a, b):
        p = self.options()
        d = abs(a - b)
        return d <= p.get("port_reach", 99) or (
            d <= p.get("port_reach_low", 0) and max(abs(a), abs(b)) <= p.get("l_ports_low", -1))

    def far_rule_ok(self, l, x):
        y = (self.par.get("port_reach_low", 0), self.par.get("l_ports_low", -1))
        x = tuple(x)
        return x == y or (x[1] < l and (y[1] < l or not self.has_ports[l]))

    def carried_ports(self, K, L=None):

        S = tuple(sorted({(u, g) for l, g in self.near(K, L) for u in self.patterns[K][l]}))
        key = (self.port_table[K], S)
        if key not in self._carried:
            if len(self._carried) >= 4000:
                self._carried.clear()
            if S:
                p = np.asarray(self.tables[self.port_table[K]], dtype=np.int64)
                local = []
                for u, g in S:
                    t = np.asarray(self.tables[u], dtype=np.int64)
                    local.append(2 * t + ((g > 0) | self.is_global[p[t]]))
                codes = np.unique(np.concatenate(local))
                self._carried[key] = 2 * p[codes >> 1] + (codes & 1)
            else:
                self._carried[key] = np.zeros(0, dtype=np.int64)
        return self._carried[key]

    def families_needed(self, L):
        return max([0] + [self.last_family[K][l] + 1
                          for K in self.at(L)["active"] for l, g in self.near(K, L)])

    def band(self, K, l):

        J = self.cells[K]["J"]
        key = (J, frozenset(self.harm[K]), l, self.l_max[K])
        if key not in self._band:
            H = self.harm[K]
            if self.index.get("mode_rule") is not None:

                lm = self.l_max[K]
                modes = {(n - a, l - d) for n in range(-J, J + 1) for a, d in H
                         if abs(n - a) > J and abs(l - d) <= lm}
            else:
                modes = {(n - a, l - d) for n in range(-J, J + 1) for a, d in H
                         if abs(n - a) > J or abs(l - d) > self.l_star}
            self._band[key] = modes
        return self._band[key]

    def partner(self, lev, g, l):

        n = lev["data"]["datum_mode"][g]
        n2 = -n
        l2 = l - n
        neg = (l2 < 0) | ((l2 == 0) & (n2 < 0))
        return n, np.where(neg, -n2, n2), np.where(neg, -l2, l2), np.where(neg, -1, 1)

    def pairs(self, l):

        P = self.at(l)["plane"]
        P = P[(l > 0) | (P[:, 1] > 0)]
        n, n2, l2, c2 = self.partner(self.at(l), P[:, 0], l)
        look = {x: (self.at(x)["lookup"] if x <= self.l_star else {}) for x in set(l2.tolist())}
        rest = P[:, 2:].tolist()
        g2 = np.fromiter((look[x].get((y, s, a, b), -1)
                          for y, x, (s, a, b) in zip(n2.tolist(), l2.tolist(), rest)),
                         dtype=np.int64, count=len(rest))
        return P[:, 0], n, l2, g2, c2, n2

    def real_id(self, g, p):

        return 2 * g + p

    def block0(self):
        return self.index.get("block0")

    def blocks(self):
        return self.index.get("blocks", {})

    def summaries(self):
        return self.index.get("summaries", {})

    def check_skeleton_cells(self):
        return self.each_level(self._skeleton_cells)

    def _skeleton_cells(self, lev):
        S = lev["booking"]
        sk = lev["index"]
        data = lev["data"]
        L = int(sk["mesh"]["L_max"])
        require(sorted(self.cells) == self.mesh_cells
                and L == self.index["depth"]
                and Fraction(sk["mesh"]["H0"]) == Fraction(float(self.index["H0"]))
                and int(sk["m"]) == self.m,
                "skeleton disagrees with the cell list")
        unit = Fraction(sk["mesh"]["H0"]) / 2 ** L
        active = set(lev["active"])
        require([tuple(c) for c in sk["mesh"]["cells"]] == self.mesh_cells,
                "skeleton disagrees with the cell list")
        for K, d in zip(self.mesh_cells, sk["cells"]):
            if K not in active:
                ok = d.get("R") == []
            else:
                ok = ("R" not in d and d["J"] == self.cells[K]["J"]
                      and d["q"] == self.q and d["row"] == 1)

            require(ok and tuple(Fraction(x) for x in self.cells[K]["box"])
                    == tuple(unit * x for x in S.unit_box(K)),
                    ("a cell of the skeleton differs from the cells file", K))
        gauge = sk["gauge"]
        deleted = ({int(row[0]) for row in gauge["p"]} | {int(row[0]) for row in gauge["pz"]}
                   | {int(x) for x in gauge.get("psi", [])})
        off, gid, size = data["block_offset"], data["block_datum"], data["block_size"]
        maps = {}
        for t, (c, k) in enumerate(zip(data["block_cell"].tolist(), data["block_key"].tolist())):
            ids = gid[off[t]:off[t + 1]]
            n = int(size[t])
            require(all(int(x) in deleted for x in ids[n:])
                    and (k == 0 or n == len(ids))
                    and n == sk["cells"][c]["map_sizes"][abs(k)],
                    ("bad map columns", c, k))
            maps[(self.mesh_cells[c], k)] = ids[:n]
        lev["maps"] = maps
        lev["n"] = len(data["datum_mode"])
        removed = np.zeros(lev["n"], dtype=bool)
        removed[np.fromiter(deleted, dtype=np.int64, count=len(deleted))] = True
        require(not any(removed[ids].any() for ids in maps.values()),
                "a removed gauge coordinate appears")
        lev["deleted"] = removed
        p = lev["plane_data"]
        plane = np.c_[p["datum"], p["mode"], p["slot"], p["a"], p["b"]]
        lev["plane"] = plane
        lev["lookup"] = {(mode, slot, a, b): g for g, mode, slot, a, b in plane.tolist()}

        flip = np.zeros(lev["n"], dtype=np.int64)
        flip[p["datum"]] = [flip_sign(self.q, slot, b >= 0)
                            for slot, b in zip(p["slot"].tolist(), p["b"].tolist())]
        lev["flip"] = flip
        lev["on_plane"] = flip != 0

    def check_harmonics(self):
        sur = self.index.get("surrogate")
        if sur is None:
            return InputMissing("surrogate harmonics")
        X = sur["cells"]
        self.harm = {K: {tuple(h) for h in v["harmonics"]} for K, v in X.items()}
        require(set(self.harm) == set(self.mesh_cells), "harmonics do not match the cells")
        self.shifts = {}
        axis_band = 0
        for K, W in self.harm.items():
            require(W == {(-a, -b) for a, b in W}, ("asymmetric harmonics", K))
            self.shifts[K] = sorted({b for a, b in W} - {0})
            require(self.shifts[K] == sorted(self.cells[K]["shifts"]),
                    ("shifts disagree with the cell list", K))
            require(self.cells[K]["coupled"] or all(a == 0 for a, b in W),
                    ("n-coupling on an uncoupled cell", K))
            if K[1] == 0 and any(a != 0 for a, b in W):
                axis_band += 1
        self.info["axis_band_cells"] = axis_band

        self.holds = {K: {tuple(h) for h in X[K].get("hold_modes", [])} for K in self.mesh_cells}
        self.hold_blocks_of = {K: {} for K in self.mesh_cells}
        for K in self.mesh_cells:
            for n, l in self.holds[K]:
                self.hold_blocks_of[K].setdefault(l, set()).add(n)
        self.hold_blocks = {l for by_l in self.hold_blocks_of.values() for l in by_l}

        self.port_names = sur["port_names"]
        self.tables = sur["tables"]
        self.port_at = {name: i for i, name in enumerate(self.port_names)}
        require(len(self.port_at) == len(self.port_names), "duplicate port name")


        rows = {K: np.asarray(X[K].get("port_modes", np.zeros((0, 5), dtype=int)))
                .reshape(-1, 5).tolist() for K in self.mesh_cells}
        self.port_table = {K: X[K].get("port_table") for K in self.mesh_cells}
        self.port_pattern = {K: {(n, l): u for n, l, u, t, x in R} for K, R in rows.items()}
        self.port_modes = {K: set(self.port_pattern[K]) for K in self.mesh_cells}
        self.n_ports = {K: 0 if self.port_table[K] is None else len(self.tables[self.port_table[K]])
                        for K in self.mesh_cells}

        self.w_modes, self.last_family, self.patterns = {}, {}, {}
        for K, R in rows.items():
            W, F, B = {}, {}, {}
            require(len(self.port_pattern[K]) == len(R), ("duplicate port mode", K))
            for a, b, u, t, x in R:
                B.setdefault(b, set()).add(u)
                F[b] = max(F.get(b, 0), t)
                if x:
                    W.setdefault(b, []).append(a)
            self.w_modes[K] = W
            self.last_family[K] = F
            self.patterns[K] = {b: tuple(sorted(U)) for b, U in B.items()}

        require(all((0, 0) in W for W in self.harm.values()), "(0,0) missing from the harmonics")
        families = sur.get("families")
        require(families is not None, "the list of port families is missing")
        require(all(t < len(families) for F in self.last_family.values() for t in F.values()),
                "port field in an unlisted family")
        self.families = families

        self.is_global = np.array([is_global_port(name) for name in self.port_names], dtype=bool)
        in0 = np.zeros(len(self.port_names), dtype=bool)
        outside0 = np.zeros(len(self.port_names), dtype=bool)
        used = {(self.port_table[K], u, l == 0)
                for K in self.mesh_cells for l, U in self.patterns[K].items() for u in U}
        for p, u, zero in used:
            (in0 if zero else outside0)[self.tables[p][self.tables[u]]] = True
        self.global_ports = {self.port_names[i]
                             for i in np.flatnonzero(self.is_global & (in0 | outside0)).tolist()}
        self.real_ports = {self.port_names[i] for i in np.flatnonzero(in0).tolist()}
        self.is_real = in0 | self.is_global
        self._carried = {}
        self._band = {}


        require(not (in0 & outside0 & ~self.is_global).any()
                and all(l >= 0 for P in self.patterns.values() for l in P)
                and all(self.port_pattern[K].get((-n, 0)) == u
                        for K in self.mesh_cells
                        for (n, l), u in self.port_pattern[K].items() if l == 0),
                "block 0 ports must be real, sit at both n and -n, and belong to no other block")

        self.real_ports = self.real_ports | self.global_ports
        self.max_shift = max([0] + [max(v) for v in self.shifts.values() if v])
        self.info["max_shift"] = self.max_shift

    def check_block0_head(self):

        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        lev = self.at(0)
        require(b["gid_count"] == lev["n"] and b["q"] == self.q
                and b["options"]["l_star"] == self.l_star, "block 0 index header")
        plane = np.asarray(b["plane_list"]).view(np.int64).reshape(-1, 5)
        require(np.array_equal(np.sort(plane, axis=0), np.sort(lev["plane"], axis=0))
                and set(map(tuple, plane.tolist())) == set(map(tuple, np.asarray(lev["plane"]).tolist())),
                "list of plane data")
        require(b["cells_box"] == {K: self.cells[K]["box"] for K in self.cells}, "block 0 cells")
        self.b0 = b0 = {
            "leaves": [(K, key, np.asarray(ids, np.int64)) for K, key, ids in b["leaves"]],
            "n_x": 2 * lev["n"],
        }
        b0["col_ids"] = np.concatenate([ids for _, _, ids in column_groups(b)] + [np.zeros(0, np.int64)])
        b0["n_vars"] = 1 + max(int(ids.max()) for _, _, ids in b0["leaves"])
        b0["count"] = np.bincount(np.concatenate([ids for _, _, ids in b0["leaves"]]),
                                  minlength=b0["n_vars"])
        return None

    def check_block0_leaves(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        layouts = b["leaf_layout"]
        keys = [(K, key) for K, key, _ in self.b0["leaves"]]
        require(len(set(keys)) == len(keys) and set(keys) == set(layouts), "layout keys versus leaves")
        by = {}
        for K, key in keys:
            by.setdefault(K, []).append(key)
        require(set(by) == set(self.at(0)["active"]), "active cells lacking a leaf")
        for K, ks in by.items():
            J = self.cells[K]["J"]
            need = {(j, 0, p) for j in range(J + 1) for p in (0, 1) if not (j == 0 and p == 1)}
            where = {}
            for k in ks:
                for (j, l, kind, p), _ in modes_of(layouts[K, k]):
                    if kind != "x":
                        continue
                    require((j, l, p) not in where, ("mode occurs in more than one leaf", K, j, l))
                    where[(j, l, p)] = k
            require(set(where) == need,
                    ("leaf contents differ from the set of representatives", K, sorted(set(where) ^ need)[:4]))
            require("C" not in ks or ks == ["C"], ("coupled leaf is not alone in its cell", K))
            for (j, l, p), k in where.items():
                require(where[(j, l, 0)] == k
                        and (k == "C" or (k[0] == l and (len(k) == 1 or k[1] == j))), ("bad leaf key", K, k))
                if self.cells[K]["coupled"]:
                    require(k == "C" or len(k) == 1, ("coupled cell divided by harmonic", K))

    def check_block0_skeleton_ids(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        lev = self.at(0)
        for K, k, ids in self.b0["leaves"]:
            for (j, l, kind, p), a in modes_of(b["leaf_layout"][K, k]):
                if kind != "x":
                    continue
                g = lev["maps"][(K, j)]
                require(len(a) == len(g), ("length mismatch", K, j, l))
                unused = (lev["flip"][g] == (1 if p else -1)) & (j == 2 * l)
                require(np.array_equal(a < 0, unused),
                        ("vanishing parts disagree with the definition", K, j, l, p))
                require(np.array_equal(ids[a[~unused]], self.real_id(g[~unused], p)),
                        ("ids disagree with the real numbering", K, j, l, p))

    def check_block0_interior(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        b0 = self.b0
        kind = np.zeros(b0["n_vars"], np.int8)
        kind[b0["col_ids"]] = 5
        is_col = kind == 5
        n_x = b0["n_x"]
        for K, k, ids in b0["leaves"]:
            p = b["leaf_layout"][K, k]
            pos = p["positions"]
            n = p["size"]
            every = np.concatenate([a[a >= 0] for a in pos.values()])
            require(len(ids) == n + len(p["multipliers"]), ("leaf length mismatch", K, k))
            require(np.array_equal(np.sort(every), np.arange(n)), ("positions fail to split the leaf", K, k))
            require(np.array_equal(np.flatnonzero(is_col[ids]), pos.get("c", [])), ("column positions differ", K, k))
            for (j, l, kd, pp), a in modes_of(p):
                require(kd == "x", ("non-skeleton block in a cell that has no cross waves", K, kd))
                kind[ids[a[a >= 0]]] = 1
            v = ids[n:n + len(p["multipliers"])]
            require((v >= n_x).all() and np.isin(kind[v], (0, 4)).all(), ("bad id for a chi multiplier", K))
            kind[v] = 4
        require(np.array_equal(kind > 0, b0["count"] > 0)
                and (kind[:n_x] <= 1).all() and not (kind[n_x:] == 1).any(), "variable kinds inconsistent")
        b0["kind"] = kind

    def check_block0_cuts(self):

        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        for K, k, ids in self.b0["leaves"]:
            p = b["leaf_layout"][K, k]
            cut = p["cuts"]
            spans = [(x[0], x[1]) for x in cut]
            end = spans[-1][1]
            require([s for s, _ in spans] == [0] + [e for _, e in spans[:-1]]
                    and end == p["size"] and all(e > s for s, e in spans),
                    ("cuts leave gaps or overlaps in the leaf", K, k))
            starts = np.array([x[0] for x in cut])
            col_cuts = [x for x in cut if x[3] == "c"]
            pos = p["positions"]
            require(col_cuts == ([(int(pos["c"][0]), p["size"], -2, "c")] if "c" in pos else [])
                    and len(pos.get("c", [])) == sum(x[1] - x[0] for x in col_cuts), ("column cut wrong", K, k))
            for (j, l, kd, pp), a in modes_of(p):
                a = a[a >= 0]
                if not len(a):
                    continue
                t = int(np.searchsorted(starts, a.min(), side="right")) - 1
                hi, block, kinds = cut[t][1], cut[t][2], cut[t][3]
                require(a.max() < hi and block == l and kd in kinds and (kinds == "t") == (kd == "t"),
                        ("mode crosses or misses its cut", K, k, j, l, kd))

    def check_block0_pieces(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        for K, k, ids in self.b0["leaves"]:
            if k != "C":
                continue
            p = b["leaf_layout"][K, k]
            pieces = p["pieces"]
            cut = [x for x in p["cuts"] if x[3] != "c"]
            got = [tuple(x) for x in pieces if x[4] >= 0]
            require(len({tuple(x[:4]) for x in pieces}) == len(pieces), ("duplicate piece", K))
            block_of = {x[0]: x[2] for x in cut}
            owner = {}
            for x in got:
                if x[0] in block_of:
                    owner[(block_of[x[0]], block_of[x[2]])] = x[4]
            require(all(g == a if a == c else g >= 0 for (a, c), g in owner.items()), ("wrong piece owner", K))
            need = {(a[0], a[1], c[0], c[1], owner.get((a[2], c[2])))
                    for i, a in enumerate(cut) for c in cut[:i + 1] if a[2] == c[2]}
            pairs = {(a[0], a[1], c[0], c[1]) for i, a in enumerate(cut) for c in cut[:i + 1]}
            if "c" in p["positions"]:
                o = int(p["positions"]["c"][0])
                size = p["size"]
                col = {(o, size, a[0], a[1], a[2]) for a in cut} | {(o, size, o, size, 0)}
                need |= col
                pairs |= {x[:4] for x in col}
            require(need <= set(got), ("required piece absent or owned wrongly", K, sorted(need - set(got))[:2]))
            require(all(x[:4] in pairs for x in got), ("piece not matching any cut pair", K))
            require(all(cut[i][2] <= cut[i + 1][2] for i in range(len(cut) - 1)), ("cuts out of block order", K))
            n = p["size"]
            m = len(p["multipliers"])
            chi = [tuple(x) for x in pieces if x[4] < 0]
            require(all(x[:2] == (n, n + m) and x[2:4] in {y[:2] for y in cut} for x in chi), ("bad chi piece", K))
            for x in p["multipliers"]:
                if x:
                    require(all(any(y[2] <= i < y[3] for y in chi) for i in x[:2]),
                            ("chi entry lies outside all chi pieces", K))

    def check_block0_ties(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        b0 = self.b0
        g, n, l2, g2, c2, n2 = self.pairs(0)
        w = (l2 == 0) & ~((l2 == 0) & (n2 == n))
        require((g2[w] >= 0).all(), "block 0 partner missing")
        flip = self.at(0)["flip"]
        T = {}
        for p in (0, 1):
            T.update(zip(zip((2 * g[w] + p).tolist(), (2 * g2[w] + p).tolist()),
                         (flip[g[w]] * (c2[w] if p else 1)).tolist()))
        require(all(T[(c, a)] == v for (a, c), v in T.items()), "partner identities are not symmetric")
        tied = {}
        owner = {}
        for K, k, ids in b0["leaves"]:
            p = b["leaf_layout"][K, k]
            size = p["size"]
            for i, x in enumerate(p["multipliers"]):
                if not x:
                    continue
                require(k == "C" and 0 <= x[0] < size and 0 <= x[1] < size, ("multiplier not in a coupled leaf", K))
                a = int(ids[x[0]])
                c = int(ids[x[1]])
                chi = int(ids[size + i])
                require(T.get((a, c)) == x[2],
                        ("multiplier imposes an identity absent from the definition", K, a, c, x[2]))
                require(chi not in owner, ("chi has more than one entry", chi))
                owner[chi] = 1
                require((min(a, c), max(a, c)) not in tied, ("pair tied more than once", a, c))
                tied[(min(a, c), max(a, c))] = 1
        require(set(owner) == set(np.flatnonzero(b0["kind"] == 4).tolist()), "some chi has no entry")
        require(2 * len(tied) == len(T), ("untied pairs within block 0", len(T) // 2 - len(tied)))
        b0["n_chi"] = len(owner)

    def check_block0_kept(self):

        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        g, n, l2, g2, c2, n2 = self.pairs(0)
        w = l2 != 0
        kept = np.asarray(b["kept"], np.int64)
        want = np.concatenate([2 * g[w], 2 * g[w] + 1, self.b0["col_ids"]])
        require(len(np.unique(kept)) == len(kept) and np.array_equal(np.sort(kept), np.sort(want)),
                "kept set differs from plane data partnered beyond block 0 together with columns")

    def check_block0_free(self):

        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        b0 = self.b0
        kind = b0["kind"]
        count = b0["count"]
        total = 0
        for K, k, ids in b0["leaves"]:
            p = b["leaf_layout"][K, k]
            f = int(np.count_nonzero(kind[ids] == 3)) + sum(x is not None for x in p["multipliers"])
            require(p["free"] == f and (k == "C" or f == 0), ("free count of a leaf is wrong", K, k, p["free"], f))
            total += f
        stage = np.asarray(b["stage"])[:b0["n_vars"]]
        used = count > 0
        require(len(stage) == b0["n_vars"]
                and ((stage == 0) == (kind == 3))[used].all()
                and ((stage == 2) == (kind == 4))[used & (kind != 5)].all()
                and np.isin(stage, (0, 1, 2)).all(), "stage table inconsistent")
        require(total == int(np.count_nonzero(kind == 3) + np.count_nonzero(kind == 4)) == b["free"]
                and b["n_chi"] == b0["n_chi"], "free totals disagree")
        b0["free"] = total
        b0["slaved"] = int(np.count_nonzero(np.isin(kind, (1, 2))))
        n_chi = b0["n_chi"]
        self.info["group0"] = {"free": total, "u": total - n_chi, "chi": n_chi,
                               "slaved": b0["slaved"], "kept": len(b["kept"])}

    def check_block0_columns(self):


        b = self.block0()
        if b is None:
            return InputMissing("index of block 0")
        b0 = self.b0
        groups = {name: ids for name, _, ids in column_groups(b)}
        z = np.zeros(0, np.int64)
        kappa = groups.get("kappa", z)
        holds = np.r_[kappa, groups.get("zeta", z)]
        names = b["port_names"]
        b0["port_list"] = names
        b0["port_pos"] = port_pos = {x: i for i, x in enumerate(names)}
        complex_ = [i for i, x in enumerate(names) if x not in self.real_ports]
        carried = []
        for K in self.at(0)["active"]:
            a = self.carried_ports(K)
            if not any(a is y for y in carried):
                carried.append(a)
        require(len(port_pos) == len(names) == len(groups.get("eta_re", z))
                and len(complex_) == len(groups.get("eta_im", z))
                and set(port_pos) == {self.port_names[i] for i in np.unique(np.concatenate([z] + carried)) >> 1}
                and set(b["leaf_columns_real"]) == set(names) & self.real_ports, "port list inconsistent")
        im = np.full(len(names), -1)
        im[complex_] = groups.get("eta_im", z)
        opt = b["options"]
        where = np.full(len(self.port_names), -1)
        where[[self.port_at[x] for x in names]] = np.arange(len(names))
        require(bool(opt.get("holds")) == any(self.holds.values())
                and bool(len(holds)) == any(l == 0 for K in self.holds for n, l in self.holds[K])
                and all(np.array_equal(g[3], complex_ if g[0] == "eta_im" else np.arange(len(g[2])))
                        for g in b["column_groups"] if len(g) > 3)
                and bool(opt.get("port_families")) == any(self.n_ports.values()),
                "options for holds and ports disagree with the data read")
        for K in self.mesh_cells:
            J = self.cells[K]["J"]
            l_max_of_cell = self.l_max[K]
            require(all(abs(n) <= J and 0 <= l <= l_max_of_cell and (l != 0 or (-n, 0) in self.holds[K])
                        for n, l in self.holds[K]), ("bad hold-data mode", K))
            require(all(abs(n) <= J and 0 <= l <= l_max_of_cell for n, l in self.port_modes[K])
                    and (bool(self.shifts[K]) or self.n_ports[K] == 0)
                    and (self.n_ports[K] == 0
                         or len(np.unique(self.tables[self.port_table[K]])) == self.n_ports[K]),
                    ("bad port mode or port table", K))
        for K, k, ids in b0["leaves"]:
            p = b["leaf_layout"][K, k]
            modes = {(j, l) for (j, l, _, _), _ in modes_of(p)}
            e = where[self.carried_ports(K) >> 1]
            want = np.r_[holds if modes & self.holds[K] else z,
                         groups["eta_re"][e] if len(e) else z,
                         im[e][im[e] >= 0] if len(e) else z]
            pos = p["positions"]
            require(np.array_equal(ids[pos["c"]] if "c" in pos else z, want), ("column ids of a leaf", K, k))
            require("column_signs" not in p
                    or np.array_equal(p["column_signs"], np.where(np.isin(want, kappa), 1.0, -1.0)),
                    ("sign per column of the column balance", K, k))
        if b.get("balance") is not None:
            u = np.sort(b0["col_ids"])
            kept = np.asarray(b["kept"])
            require(np.array_equal(kept[len(kept) - len(u):], u)
                    and np.array_equal(b["balance"], np.where(np.isin(u, kappa), 1, -1) * b0["count"][u]),
                    "balance differs from the signed leaf count per column")

    def check_block0_tree(self):

        b = self.block0()
        tree = self.index.get("trees", {}).get(0)
        if b is None or tree is None:
            return InputMissing("block 0: tree")
        free = np.isin(self.b0["kind"], (3, 4))
        require(self.tree_pass("0", b, self.b0["leaves"], tree, free, stage=b["stage"]) == self.b0["free"],
                "number of free pivots")

    def tree_pass(self, name, b, leaves, tree, free, stage=None):

        kw = {}
        if stage is not None:
            kw["stage"] = stage
        if "small" in tree:
            kw["small"] = tree["small"]
        fronts, rank = symbolic_fronts(leaves, tree["tree"], np.asarray(b["kept"], np.int64), **kw)
        nf = check_elimination_order([x[2] for x in leaves], np.asarray(b["kept"], np.int64), fronts, rank, free)
        self.info["tree" + name] = {"fronts": len(fronts), "largest": max(len(x[0]) for x in fronts),
                                    "free_pivots": nf}
        return nf



    def check_blocks_complete(self):

        given = self.blocks()
        wanted = set(range(1, self.l_star + 1))
        require(set(given) <= wanted, "a block index lies outside 1 <= l <= l_star")
        missing = sorted(wanted - set(given))
        if missing:
            return InputMissing("missing blocks %s" % missing[:8])
        return None

    def check_block_options(self):



        opts = [(l, b["options"]) for l, b in self.blocks().items()]
        opts.append((0, self.index.get("block0")["options"]))

        def raise_of(x):
            dc = Fraction(x[0])
            return (dc, int(x[1])) if dc else (0, 0)

        raises = {}
        for l, p in opts:
            r = raise_of((p.get("c_raise", 0), p.get("l_raise", 0)))
            require(raises.setdefault(l, r) == r, ("dc", l))
        c = Fraction(opts[-1][1]["c"])
        require(all(0 <= dc < c and 0 <= last < self.l_star for dc, last in raises.values()), "dc")
        self.dc_ok = lambda l, x: raise_of(x) == raises[l]
        raised = {l: dc for l, (dc, last) in raises.items() if dc and l <= last}
        self.info.update(
            dc=str(max([0] + [dc for dc, _ in raises.values()])),
            dc_last_block=max([0] + list(raised)),
            raise_of_block={str(l): str(dc) for l, dc in sorted(raised.items())},
        )


        weight_text = {}
        for l, p in opts:
            t = p.get("row_weights", "")
            require(weight_text.setdefault(l, t) == t, ("weights of the rows", l))
        tables = []
        for t in dict.fromkeys(weight_text.values()):
            tables.append([(int(m), Fraction(w)) for m, w in (item.split(":") for item in t.split(",") if item)])
        require(all(tab == sorted(tab) and all(w >= 0 for _, w in tab) for tab in tables), "weights of the rows")
        self.tau_top = max([Fraction(self.index["tau_nominal"])] + [w for tab in tables for _, w in tab])
        require(self.tau_top <= Fraction(self.index.get("tau_max", self.tau_top)), "tau_max")
        self.row_weights_ok = lambda l, x: x == weight_text[l]
        self.info.update(
            row_weight_table=opts[-1][1].get("row_weights", ""),
            row_weight_tables=sorted(set(weight_text.values()) - {""}),
        )


        self.par = par = opts[-1][1]
        self.has_ports = {
            l: l < 1 or any(len(self.carried_ports(K, l)) > 0 for K in self.at(l)["active"])
            for l in range(self.l_star + 1)
        }
        require(all((p.get("port_reach"), p.get("band_ports")) == (par.get("port_reach"), par.get("band_ports"))
                    for l, p in opts if self.has_ports[l]), "port reach")
        require(all(self.far_rule_ok(l, (p.get("port_reach_low", 0), p.get("l_ports_low", -1))) for l, p in opts)
                and (par.get("l_ports_low", -1) < 0 or (not par.get("band_ports", 1) and opts[-1][0] == 0)),
                "rule for far blocks")
        self.info["far"] = [par.get("port_reach_low", 0), par.get("l_ports_low", -1)]


        self.l_b = max([0] + [l for modes in self.holds.values() for _, l in modes])
        if par.get("budgets"):
            budgets = self.index.get("budgets")
            if budgets is None:
                return InputMissing("budgets data")
            require(int(budgets["l_b"]) >= self.l_b, "budget l_b is smaller than some hold block")
            self.l_b = int(budgets["l_b"])
            require(all(budgets["hold_terms"].get(K, False) for K, modes in self.holds.items() if modes),
                    "hold terms are absent from the budgets for a cell with hold data")
        elif any(self.holds.values()) and "port_reach" in par:
            return InputMissing("budgets: hold data present but no budgets given")
        self.info.update(
            l_b=self.l_b,
            hold_degree_max=max([0] + [max(l, abs(l - n)) for modes in self.holds.values() for n, l in modes]),
        )
        self.reach = self.l_b + 2 * self.max_shift
        require(all(bool(p.get("budgets")) == bool(par.get("budgets")) for _, p in opts), "only some blocks use budgets")
        return None

    def check_block_leaves(self):



        given = self.blocks()
        if not given:
            return InputMissing("blocks") if self.l_star >= 1 else None
        self.hold_sizes = set()
        for l, b in given.items():
            lev = self.at(l)
            n = lev["n"]
            require(b["gid_count"] == n and b["q"] == self.q
                    and b["cells_box"] == {K: v["box"] for K, v in self.cells.items()},
                    ("block header", l))

            columns = b["columns"]
            col = n + np.arange(len(columns))
            position = {x: i for i, x in enumerate(columns)}
            has_hold = any(l in self.hold_blocks_of[K] for K in lev["active"])
            hz = [x for x in columns if x[0] in ("kappa", "zeta")]
            kh = len(hz) // 2
            hz_set = set(hz)
            hold_cols = col[[position[x] for x in hz]]


            where = np.full(2 * len(self.port_names), -1)
            codes = [(2 * self.port_at[x[1]] + (1 if x[2] > 0 else 0), t)
                     for t, x in enumerate(columns) if x not in hz_set and x[1] in self.port_at]
            where[[s for s, _ in codes]] = [n + t for _, t in codes]
            carried = [self.carried_ports(K, l) for K in lev["active"]]

            require(len(set(s for s, _ in codes)) == len(codes)
                    and hz == [(kind, i, 1) for kind in ("kappa", "zeta") for i in range(kh)]
                    and bool(kh) == has_hold
                    and len(position) == len(columns)
                    and all(x[0] == ("eta_real" if x[1] in self.real_ports else "eta")
                            and x[1] in self.port_at and x[2] in (1, -1)
                            for x in columns if x not in hz_set)
                    and np.array_equal(np.flatnonzero(where >= 0), np.unique(np.concatenate([col[:0]] + carried))),
                    ("column list", l))
            if has_hold:
                self.hold_sizes.add(kh)

            seen = set()
            active = set(lev["active"])
            for K, k, ids in b["leaves"]:
                J = self.cells[K]["J"]
                ids = np.asarray(ids)
                hold_here = l in self.hold_blocks_of[K] and (k == "C" or k in self.hold_blocks_of[K][l])
                tail = np.concatenate([hold_cols if hold_here else hold_cols[:0], where[self.carried_ports(K, l)]])
                require(K in active and np.array_equal(ids[int((ids < n).sum()):], tail),
                        ("column ids of a leaf", l, K, k))
                ids = ids[ids < n]
                require((K, k) not in seen, ("leaf appears twice", l, K, k))
                seen.add((K, k))
                if self.cells[K]["coupled"]:
                    require(k == "C" and np.array_equal(ids, np.concatenate([lev["maps"][K, j] for j in range(-J, J + 1)])),
                            ("leaf ids", l, K))
                else:
                    require(abs(k) <= J and np.array_equal(ids, lev["maps"][K, k]), ("leaf ids", l, K, k))
            require(len(seen) == sum(1 if self.cells[K]["coupled"] else 2 * self.cells[K]["J"] + 1 for K in active),
                    ("some leaves are absent", l))
        return None

    def check_block_kept(self):

        given = self.blocks()
        if not given:
            return InputMissing("blocks") if self.l_star >= 1 else None
        for l, b in given.items():
            lev = self.at(l)
            n = lev["n"]
            kept = np.asarray(b["kept"], np.int64)
            require(len(np.unique(kept)) == len(kept)
                    and lev["on_plane"][kept[kept < n]].all()
                    and np.array_equal(np.sort(kept[kept >= n]), n + np.arange(len(b["columns"]))),
                    ("kept", l))
        return None

    def check_block_trees(self):

        given = self.blocks()
        trees = self.index.get("trees", {})
        if (not given and self.l_star >= 1) or any(l not in trees for l in given):
            return InputMissing("trees per block")
        groups = {}
        for l, b in given.items():
            leaves = b["leaves"]
            leaf_bytes = repr([x[:2] for x in leaves]).encode() + b"".join(
                np.asarray(x[2], np.int64).tobytes() + b"|" for x in leaves)
            key = (repr(trees[l]["tree"]),
                   np.asarray(b["kept"], np.int64).tobytes(),
                   max(a for a in self.starts if a <= l),
                   leaf_bytes)
            groups.setdefault(key, []).append(l)
        for ls in groups.values():
            l = ls[0]
            leaves = [(K, k, np.asarray(ids, np.int64)) for K, k, ids in given[l]["leaves"]]
            self.tree_pass(str(l), given[l], leaves, trees[l], None)
            for x in ls:
                self.info["tree%d" % x] = self.info["tree%d" % l]
        return None



    def books_complete(self):
        entries = self.summaries()
        return bool(entries) and all(v["book"] is not None for v in entries.values())

    def check_summaries_complete(self):

        entries = self.summaries()
        require(all(x == 0 for x in self.index["block0"].get("negative_leaves", {}).values()),
                "block 0 has a leaf with a negative column")
        require(all(K in self.cells and 0 <= l <= self.l_max[K] for K, l in entries),
                "an entry belongs to a job beyond the resolved blocks")
        missing = sum(m + 1 for m in self.l_max.values()) - len(entries)
        if missing or not self.books_complete():
            return InputMissing("entries (%d leaf jobs lack one, %d lack a book)"
                                % (missing, sum(1 for v in entries.values() if v["book"] is None)))
        return None

    def check_summaries_harmonics(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")
        for (K, l), v in self.summaries().items():
            b = v["book"]
            require(b["block"] == l
                    and {tuple(a) for a in b["harmonics"]} == self.harm[K]
                    and len(b["harmonics"]) == len(self.harm[K])
                    and list(b["shifts"]) == self.shifts[K]
                    and b["J"] == self.cells[K]["J"]
                    and sorted(b["neighbour_blocks"])
                    == sorted(l + d for d in [0] + self.shifts[K] if abs(l + d) <= self.l_max[K])
                    and b.get("l_max", self.l_star) == self.l_max[K],
                    ("leaf job: wrong harmonics, J or neighbour blocks", K, l))
            require(b["joint"] == 0, ("flag joint is set", K, l))
        return None

    def check_summaries_Q(self):

        table = self.index.get("Q_table")
        if not self.summaries() or table is None:
            return InputMissing("entries or Q table")
        skeleton_index = self.at(0)["index"]
        require(skeleton_index["Q_given"] and all(table[K] == d["Q"] for K, d in zip(self.mesh_cells, skeleton_index["cells"])),
                "Q table disagrees with skeleton")
        for (K, l), v in self.summaries().items():
            b = v["book"]
            require(v["Q"] == table[K] and (b is None or b["Q"] == table[K]), ("Q disagrees with the table", K, l))
        return None

    def check_summaries_data_key(self):

        if not self.summaries():
            return InputMissing("books of the leaves")
        first = {}
        for (K, l), v in self.summaries().items():
            b = v["book"]
            x = (v["data_key"], b["length"] if b else b)
            require(first.setdefault(K, x) == x and (not b or b["length"] > 0),
                    ("blocks disagree on data key or length", K, l))
        return None

    def check_summaries_shares(self):



        if not self.books_complete():
            return InputMissing("books of the leaves")
        entries = self.summaries()
        split = {}
        for (K, l), v in entries.items():
            b = v["book"]
            shares = {int(d): Fraction(x) for d, x in b["shares"].items()}
            own = Fraction(b["own_share"])
            require(sorted(shares) == self.shifts[K] and own > 0
                    and all(x > 0 and shares[-d] == x for d, x in shares.items())
                    and own + sum(shares.values()) <= 1,
                    ("shares", K, l))
            require(split.setdefault(K, (own, shares)) == (own, shares), ("blocks disagree on shares", K, l))

        if any(self.shifts[K] and "share_patterns" not in v["book"] for (K, l), v in entries.items()):
            return InputMissing("per-source shares across blocks of either sign")
        done = set()
        for (K, l), v in entries.items():
            if not self.shifts[K]:
                continue
            b = v["book"]
            own, shares = split[K]
            J = self.cells[K]["J"]
            patterns = [frozenset((int(d), Fraction(x)) for d, x in p) for p in b["share_patterns"]]
            source_of = b["share_of_source"]
            require(set(source_of) == self.band(K, l) | {(n, g) for g in b["neighbour_blocks"] for n in range(-J, J + 1)},
                    ("set of sources having shares", K, l))
            for (n, g), i in source_of.items():

                seeing = frozenset(d for a, d in self.harm[K] if abs(n + a) <= J and abs(g + d) <= self.l_max[K])
                if (K, seeing, patterns[i]) not in done:
                    total = sum(shares.get(d, own) for d in seeing)
                    require(patterns[i] == {(d, shares.get(d, own) / total) for d in seeing},
                            ("shares disagree with the defined ones", K, l, (n, g)))
                    done.add((K, seeing, patterns[i]))
            coeffs = b["band_port_coeffs"]
            for (x, g), y in coeffs.items():
                require(Fraction(y) == dict(patterns[source_of[x]])[l - x[1]] - (1 if g == l else 0),
                        ("band port coefficient", K, l, x, g))
            require({x for x, _ in coeffs} == {tuple(p) for p in b["port_parts"]}
                    and (not self.has_ports[l]
                         or (b["port_reach"], b["port_pairs"])
                         == (self.par.get("port_reach", 99), self.par.get("band_ports", 1)))
                    and self.far_rule_ok(l, b.get("far_rule", (0, -1))),
                    ("band ports vs port parts; port reach", K, l))
        return None

    def check_summaries_closed(self):



        if not self.books_complete():
            return InputMissing("books of the leaves")
        entries = self.summaries()
        for (K, l), v in entries.items():
            b = v["book"]
            require(sorted(b["closed_shifts"]) == sorted(b["neighbour_blocks"]), ("set of closed shifts", K, l))
            for g, x in b["closed_shifts"].items():
                require(sorted(x) == [d for d in self.shifts[K] if abs(g + d) <= self.l_max[K]],
                        ("closed shifts disagree with the generated ones", K, l, g))
        if any(self.shifts[K] and "beta" not in v["book"] for (K, l), v in entries.items()):
            return InputMissing("beta, y, suprema and terms of the entries")

        def canonical(p, r):
            return (-p, -r) if (r, p) < (0, 0) else (p, r)

        terms, pairs = {}, {}
        eta = Fraction(self.par["eta_floor"])
        for (K, l), v in entries.items():
            if not self.shifts[K]:
                continue
            b = v["book"]
            beta = {int(d): Fraction(x) for d, x in b["beta"].items()}
            require(sorted(beta) == sorted(b["closed_shifts"][l]) and all(x > 0 for x in beta.values()),
                    ("shifts beta", K, l))
            if "x1_lengths" in b:
                ey = {int(d): Fraction(x) for d, x in b["x1_lengths"].items()}
            else:
                ey = {d: eta for d in beta}
            require(sorted(ey) == sorted(beta) and all(x > 0 for x in ey.values())
                    and ("x1_lengths" in b or not self.par.get("eta_gain")),
                    ("X1(beta) lengths", K, l))


            sup = b["suprema"]
            S0 = sum(x * Fraction(sup[abs(d)][0]) for d, x in beta.items())
            G1 = sum(x * Fraction(sup[abs(d)][1]) * ey[d] for d, x in beta.items())
            G2 = sum(x * Fraction(sup[abs(d)][1]) / ey[d] for d, x in beta.items())
            y = [Fraction(z) for z in b["closing_bounds"]]
            require(min(y) >= 0 and y[0] >= S0 and 8 * y[1] ** 2 >= 9 * G1 ** 2 and 8 * y[2] ** 2 >= 9 * G2 ** 2,
                    ("y falls short of the bound from the closed shifts", K, l))

            for d, x in beta.items():
                for pair, z in (((l, l + d), x), ((l + d, l), 1 / x), ((-l, -l - d), x), ((-l - d, -l), 1 / x)):
                    require(pairs.setdefault((K, "ey") + pair, ey[d]) == ey[d],
                            ("X1(beta) length not equal on both blocks", K, pair))
                    require(pairs.setdefault((K,) + pair, z) == z, ("shifts beta", K, pair))

            require(set(b["closing_terms"]) == {canonical(p, r) for d in beta for p, r in ((l, l + d), (l + d, l))},
                    ("closing terms", K, l))
            for k, x in b["closing_terms"].items():
                require(terms.setdefault((K,) + k, x) == x, ("closing parameters disagree across jobs", K, k))
        return None

    def check_summaries_band(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")
        for (K, l), v in self.summaries().items():
            x = [tuple(m) for m in v["book"]["band_modes"]]
            require(len(set(x)) == len(x) and set(x) == self.band(K, l),
                    ("band modes not equal to the computed set", K, l, sorted(set(x) ^ self.band(K, l))[:3]))
        return None

    def check_summaries_tau(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")
        tau = {}
        self.info["tau_max"] = str(self.tau_top)
        for (K, l), v in self.summaries().items():
            b = v["book"]
            require(self.dc_ok(l, b.get("dc", (0, 0))) and self.row_weights_ok(l, b.get("row_weight_table", "")),
                    ("dc or row weights of a leaf book", K, l))
            require(sorted(b["tau"]) == sorted(b["neighbour_blocks"]), ("blocks carrying tau", K, l))
            for g, x in b["tau"].items():
                require(0 < Fraction(x) <= self.tau_top and tau.setdefault((K, abs(g)), x) == x, ("tau value", K, l, g))
        envelope = {}
        for (K, h), x in tau.items():
            envelope[h] = max(envelope.get(h, 0), Fraction(x) / Fraction(self.cells[K]["tau_factor"]))
        self.info["tau_envelope"] = [str(envelope[h]) for h in range(self.l_star + 1)]
        self.tau_table = tau
        return None

    def check_summaries_K0(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")
        entries = self.summaries()
        full = True
        require(all(not v["book"].get("split_xy") or (l >= 1 and len(self.carried_ports(K, l)) == 0)
                    for (K, l), v in entries.items()),
                "a leaf with ports splits xi, y differently")
        at_port = {}
        given = [tuple(a[-3:]) for a in self.index.get("attempts", [])]
        given += [(K, l, v["K0"]) for (K, l), v in entries.items() if v["K0"] is not None]
        for K, l, k0 in given:
            for (n, g), h in k0.items():
                r = representative(n, g)[:2]
                if r in self.port_modes[K]:
                    require(at_port.setdefault((K,) + r, h) == h, ("jobs disagree on K_0 for a port mode", K, l, (n, g)))
            covered = all((s * n, y) in k0
                          for y in entries[K, l]["book"]["neighbour_blocks"] if self.within_reach(y, l)
                          for s in ((1, -1) if y == 0 else (1 if y > 0 else -1,))
                          for n in self.w_modes[K].get(abs(y), ()))
            full = covered and full
        if not full:
            return InputMissing("K_0 entries keyed by the actual index (n, l)")
        return None

    def check_summaries_closings(self):


        if not self.books_complete():
            return InputMissing("books of the leaves")
        entries = self.summaries()
        matrices = {}
        first = next((v["book"].get("closing_convention") for v in entries.values() if v["book"]), None)

        def canon(k):
            return k if (k[1], k[0], k[2]) >= (0, 0, 0) else negated(k)

        raw = False
        for (K, l), v in entries.items():
            J = self.cells[K]["J"]
            need = set()
            for n in range(-J, J + 1):
                for a, d in self.harm[K]:
                    if d != 0 and abs(n - a) <= J:
                        if abs(l - d) <= self.l_max[K]:
                            need.add((n, l, l - d))
                        if abs(l + d) <= self.l_max[K]:
                            need.add((n, l + d, l))
            conv = v["book"].get("closing_convention")
            closings = v["closings"]
            if conv == 2:
                need = {k if (k[2], k[1]) > (0, 0) else negated(k) for k in need}
                require(all((k[2], k[1]) > (0, 0) for k in closings), ("key is not a representative", K, l))
            require(set(closings) >= need, ("closing key missing", K, l, sorted(need - set(closings))[:2]))
            raw = raw or (conv not in (1, 2) and any(k[1] <= 0 or k[2] <= 0 for k in closings))
            require(first == conv, "closings use mixed conventions")
            for k, h in closings.items():
                require(matrices.setdefault((K, canon(k) if conv == 1 else k), h) == h,
                        ("closing matrix: target and source disagree, or -iota does not give the conjugate", K, k))
        if raw:
            return InputMissing("canonical keys for closings reaching l <= 0")
        return None

    def check_summaries_w_alpha(self):


        entries = self.summaries()
        if not self.books_complete() or any("w_alpha" not in v["book"] for v in entries.values()):
            return InputMissing("w_alpha in the leaf books")
        largest = {}
        for (K, l), v in entries.items():
            families = v["book"]["w_alpha"]
            for i, w in enumerate(families):
                require(set(w) == self.harm[K] and all(Fraction(x) > 0 for x in w.values()), ("w_alpha harmonics", K, l))
                t = largest.setdefault((K, i % 2), {})
                for a, x in w.items():
                    for c in (a, (-a[0], -a[1])):
                        t[c] = max(t.get(c, 0), Fraction(x))
            require(len(families) >= 2 and len(families) % 2 == 0, ("w_alpha families", K, l))
        for k, t in largest.items():
            require(sum(t.values()) <= Fraction(19, 20), ("w_alpha total", k))
        return None

    def check_summaries_weights(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")
        weight = {}
        for (K, l), v in self.summaries().items():
            b = v["book"]
            w = b.get("weights")
            if w is None:
                return InputMissing("weights in the leaf books")
            J = self.cells[K]["J"]
            require(set(w) == {(n, g) for g in b["neighbour_blocks"] for n in range(-J, J + 1)}
                    | {tuple(a) for a in b["band_modes"]},
                    ("some modes lack weights", K, l))
            for (n, g), x in w.items():
                require(weight.setdefault((K,) + representative(n, g)[:2], x) == x, ("weights disagree", K, l, (n, g)))
        return None

    def check_summaries_port_parts(self):

        if not self.books_complete():
            return InputMissing("books of the leaves")

        def neg(modes):
            return {(-a, -b) for a, b in modes}

        def sees(K, x, modes):
            return any((x[0] + a, x[1] + d) in modes for a, d in self.harm[K])

        for (K, l), v in self.summaries().items():
            x = [tuple(m) for m in v["book"]["port_parts"]]
            band = self.band(K, l)
            require(len(set(x)) == len(x) and set(x) <= band,
                    ("port part given for a mode outside the block's band modes", K, l))
            require(set(x) == {y for y in band
                               if self.par.get("band_ports", 1)
                               and sees(K, y, self.port_modes[K] | neg(self.port_modes[K]))},
                    ("block port parts", K, l))
        return None

    def check_summaries_mode_keys(self):


        entries = self.summaries()
        if not self.books_complete() or any("mode_keys" not in v["book"] for v in entries.values()):
            return InputMissing("mode keys in the leaf books")
        n_families = int(self.par.get("port_families", 0))
        require(self.families is None or n_families == len(self.families), "block 0 did not read every port family")
        read_counts = {0: n_families}
        for l, b in self.blocks().items():
            read_counts[l] = int(b["options"].get("port_families", 0))
            require(not self.has_ports[l] or (read_counts[l] <= n_families and read_counts[l] >= self.families_needed(l)),
                    ("block missed a family holding fields in its reach", l))
        self.info["port_families_read"] = read_counts

        if self.par.get("budgets"):
            hold_key = {}
            for (K, l), v in entries.items():
                require(l > self.reach or hold_key.setdefault(K, v["book"]["hold_key"]) == v["book"]["hold_key"],
                        ("hold keys disagree inside the reach", K, l))
            self.hold_keys = hold_key
        self.info["reach"] = self.reach

        coefficient = {}
        for (K, l), v in entries.items():
            b = v["book"]
            J = self.cells[K]["J"]
            require(set(b["mode_keys"]) == {(n, x) for x in b["neighbour_blocks"] for n in range(-J, J + 1)}
                    and set(b["band_keys"]) == self.band(K, l),
                    ("key modes", K, l))
            for keys in (b["mode_keys"], b["band_keys"]):
                for k, h in keys.items():
                    require(coefficient.setdefault((K,) + representative(*k)[:2], h) == h,
                            ("jobs disagree on a mode's coefficients", K, l, k))
        return None



    def check_columns(self):


        b = self.block0()
        if b is None or not any(name == "kappa" for name, _, _ in column_groups(b)):
            return InputMissing("column data")
        groups = column_groups(b)
        size_of = {}
        for name, kind, ids in groups:
            size_of[name] = (kind, len(ids))
        col = np.concatenate([ids for _, _, ids in groups] + [np.zeros(0, np.int64)])
        kind_of = {"kappa": "slaved", "zeta": "free", "eta_re": "free", "eta_im": "free"}
        require(len(size_of) == len(groups)
                and len(np.unique(col)) == len(col)
                and bool((col >= self.b0["n_x"]).all())
                and all(kind == kind_of.get(name) for name, (kind, _) in size_of.items())
                and ("kappa" in size_of) == ("zeta" in size_of),
                "column names, kinds or sizes wrong")
        sizes = {size_of[name][1] for name in ("kappa", "zeta") if name in size_of}
        sizes |= getattr(self, "hold_sizes", set())
        require(len(sizes) == 1, "hold count")
        (self.k,) = sizes
        eta = [x for bl in self.blocks().values() for x in bl["columns"] if x[0][:3] == "eta"]
        self.all_ports = sorted(set(b["port_names"]) | {x[1] for x in eta})
        plus = {x[1] for x in eta if x[2] > 0}
        minus = {x[1] for x in eta if x[2] < 0}
        self.copies = sorted(plus & minus)
        self.info["k"] = self.k
        self.info["ports"] = len(self.all_ports)
        self.info["real_ports"] = len(set(self.all_ports) & self.real_ports)
        self.info["copies"] = len(self.copies)

    def check_keys(self):






        b = self.block0()
        if (b is None or isinstance(self.check_blocks_complete(), InputMissing)
                or not hasattr(self, "k")):
            return InputMissing("block 0, the blocks or the columns")
        B = self.blocks()
        l_star = self.l_star
        sizes = [self.at(l)["n"] for l in range(l_star + 1)]
        offset = np.cumsum([0] + sizes)

        kept = [np.zeros(sizes[l], bool) for l in range(l_star + 1)]
        k0 = np.asarray(b["kept"], dtype=np.int64) // 2
        k0 = k0[(k0 // sizes[0] == 0) & (k0 < self.b0["n_x"] // 2)]
        kept[0][k0 % sizes[0]] = True
        for l, bl in B.items():
            kl = np.asarray(bl["kept"], dtype=np.int64).ravel()
            kept[l][kl[kl < sizes[l]]] = True

        rows = []
        for l in range(l_star + 1):
            flip = self.at(l)["flip"]
            g, n, l2, g2, c2, n2 = self.pairs(l)
            w = kept[l][g]
            require(np.count_nonzero(w) == np.count_nonzero(kept[l]),
                    ("kept datum not among the plane data", l))
            stored = g2 >= 0
            other = np.zeros(len(g), bool)
            for x in np.unique(l2[stored]):
                s = stored & (l2 == x)
                other[s] = kept[int(x)][g2[s]]
            require(np.array_equal(other[stored], w[stored]),
                    ("datum kept on one side but closed on its partner side", l))
            g, n, l2, g2, c2, n2, stored = (v[w] for v in (g, n, l2, g2, c2, n2, stored))

            first = ~stored | (l < l2) | ((l == l2) & (n <= n2))
            me = (l2 == l) & (n2 == n)
            key = np.where(first, offset[l] + g, offset[np.minimum(l2, l_star)] + g2)
            N = len(g)
            for p in (0, 1):
                zero_part = me & (flip[g] == (1 if p == 1 else -1))
                sign = np.where(first, 1, flip[g] * c2 if p == 1 else flip[g])
                rows.append(np.c_[np.full(N, -1 if l == 0 else l),
                                  self.real_id(g, p) if l == 0 else g,
                                  np.full(N, p),
                                  np.where(zero_part, -1, 2 * key + p),
                                  sign])

        K = np.concatenate(rows)
        u, inv, ct = np.unique(K[:, 3], return_inverse=True, return_counts=True)
        off = 1 if u[0] == -1 else 0
        K[:, 3] = np.where(K[:, 3] < 0, -1, inv - off)
        nk = len(u) - off
        require(max(ct[off:]) <= 2, "some final variable gets over two contributions")
        self.n_identified = int((ct[off:] - 1).sum())
        self.n_dead = int(ct[0]) if off == 1 else 0

        k = self.k
        hold = {"kappa": nk + np.arange(k), "zeta": nk + k + np.arange(k)}
        nk += 2 * k
        at = {}
        for x in list(self.all_ports) + [(y,) for y in self.copies]:
            t = 1 if x in self.real_ports else 2
            at[x] = (nk, nk + 1) if t == 2 else (nk, -1)
            nk += t
        self.ties = {(at[y][p], at[(y,)][p], 2 * p - 1) for y in self.copies for p in (0, 1)}

        def final(a, y, c, p):
            if a in ("kappa", "zeta"):
                return (hold[a][y] if p == 0 else -1, 1)
            if c < 0 and y in self.copies:
                return (at[(y,)][p], 1)
            return (at[y][p], c if p == 1 else 1)

        extra = []
        for a, kind, i in column_groups(b):
            if a in ("kappa", "zeta"):
                ids = hold[a]
            else:
                ids = [at[y][1 if a == "eta_im" else 0] for y in b["port_names"]
                       if a == "eta_re" or y not in self.real_ports]
            extra.append(np.c_[np.full(len(i), -1), i, np.zeros(len(i), np.int64),
                               ids, np.ones(len(i), np.int64)])
        for l, bl in B.items():
            extra.append(np.array([(l, sizes[l] + t, p) + final(name, y, c, p)
                                   for t, (name, y, c) in enumerate(bl["columns"])
                                   for p in (0, 1)], dtype=np.int64).reshape(-1, 5))


        K[K[:, 0] < 0, 2] = 0
        self.keys = np.concatenate([K] + extra).astype(np.int64)
        self.info["last_front"] = nk
        self.info["identified"] = self.n_identified
        self.info["dead_parts"] = self.n_dead

    def check_last_front_inputs(self):


        B = self.blocks()
        if self.block0() is None or any(bl.get("block") is None or bl.get("plane_list") is None
                                        for bl in B.values()):
            return InputMissing("some block lacks a number or a plane list")
        for l, bl in B.items():
            P = np.asarray(bl["plane_list"], dtype=np.int64).reshape(-1, 5)
            pl = self.at(l)["plane"]
            require(bl["block"] == l
                    and len(P) == len(pl)
                    and set(map(tuple, P.tolist())) == set(map(tuple, pl.tolist()))
                    and np.array_equal(bl["kept"],
                                       np.concatenate([P[:, 0],
                                                       bl["gid_count"] + np.arange(len(bl["columns"]))])),
                    ("wrong block number, plane list or kept order", l))

    def check_final_keys(self):


        f = self.index.get("final")
        if f is None or not hasattr(self, "keys"):
            return InputMissing("last-front table")
        A = self.keys
        B = np.asarray(f["keys"], dtype=np.int64)
        require(A.shape == B.shape, "row count")
        A = A[np.lexsort((A[:, 2], A[:, 1], A[:, 0]))]
        B = B[np.lexsort((B[:, 2], B[:, 1], B[:, 0]))]
        require(np.array_equal(A[:, :3], B[:, :3]), "rows")
        require(np.array_equal(A[:, 3] < 0, B[:, 3] < 0), "removed parts")
        live = A[:, 3] >= 0
        A, B = A[live], B[live]
        require(bool(np.isin(B[:, 4], (1, -1)).all()), "sign values")
        ids_a, ids_b = A[:, 3], B[:, 3]
        sign = A[:, 4] * B[:, 4]
        n = len(np.unique(ids_a))
        require(len(np.unique(ids_b)) == n
                and len(np.unique(np.c_[ids_a, ids_b], axis=0)) == n,
                "ids are matched otherwise than defined")
        require(len(np.unique(np.c_[ids_a, sign], axis=0)) == n,
                "relative signs disagree with the definitions")
        to = {}
        for x, y, s in zip(ids_b.tolist(), ids_a.tolist(), sign.tolist()):
            to[x] = (y, s)
        T = np.asarray(f.get("ties", np.zeros((0, 4), np.int64)), dtype=np.int64).tolist()
        require(len(T) == len(self.ties)
                and {(to[a][0], to[c][0], x * y * to[a][1] * to[c][1]) for a, x, c, y in T} == self.ties,
                "copy ties")

    def check_final_scale(self):


        f = self.index.get("final")
        if f is None:
            return InputMissing("last-front table")
        require(sorted(tuple(x) for x in f["scale"])
                == [(-1, 1)] + [(l, 2) for l in range(1, self.l_star + 1)],
                "summand factors")
        require(int(f["glob"]) == 1, "global term must appear once")
        self.check_partner_credit(f)
        return None

    def check_partner_credit(self, f):




        A = np.asarray(f.get("plane_rows", np.zeros((0, 6), np.int64)), dtype=np.int64).reshape(-1, 6)
        self.info["partner_credit"] = None
        T = self.index.get("plane_credit")
        if T is None:
            require(len(A) == 0, "rows given for a partner credit that is absent")
            return
        require(T["passed"] is True and not T.get("dummy") and int(T["l_star"]) == self.l_star,
                "partner credit: consistency")

        def exact(x):
            return Fraction(float.fromhex(x)) if type(x) is str else Fraction(x)


        layers = {}
        for x in T["rows"]:
            K = tuple(x[0])
            if len(x) == 6:
                e = (exact(x[3]), exact(x[4]), exact(x[5]))
            else:
                cb = self.cells[K]["box"]
                e = (Fraction(cb[2]), Fraction(cb[3]), exact(x[3]))
            layers.setdefault((K, x[1], x[2]), []).append(e)
        for k, v in layers.items():
            v.sort()
            cb = self.cells[k[0]]["box"]
            require(v[0][0] == Fraction(cb[2]) and v[-1][1] == Fraction(cb[3])
                    and all(s[1] == t[0] for s, t in zip(v, v[1:]))
                    and all(e[0] < e[1] for e in v),
                    ("partner credit: layer split", k))

        rows = []
        plane_of = {}
        use = {}
        units = self.at(0)["booking"].unit_box
        box = {K: tuple(Fraction(x) for x in c["box"]) for K, c in self.cells.items()}
        H0 = Fraction(float(self.index["H0"]))
        patches = sorted(enumerate(T["spec"]), key=lambda e: (e[1]["l"], e[0]))

        for u, (t, p) in enumerate(patches):
            n, l = p["n"], p["l"]
            r1, r2, d = (Fraction(x) for x in p["box"])
            bb = [[tuple(Fraction(y) for y in e) for e in x] if type(x) is list
                  else [(0, d, Fraction(x))] for x in p["b"]]

            C = sorted((K for K in self.cells
                        if box[K][2] == 0 and r1 <= box[K][0] and box[K][1] <= r2),
                       key=lambda K: box[K][0])
            require(type(n) is type(l) and type(l) is int
                    and n < 0
                    and 1 <= l <= self.l_star < l - n
                    and 0 < d <= H0
                    and len(C) > 0
                    and box[C[0]][0] == r1 and r1 > 0
                    and box[C[-1]][1] == r2
                    and all(box[a][1] == box[c][0] for a, c in zip(C, C[1:]))
                    and len(p["b"]) == len(C)
                    and all(x[0][0] == 0 and x[-1][1] == d
                            and all(e[1] == e2[0] for e, e2 in zip(x, x[1:]))
                            and all(e[0] < e[1] and e[2] > 0 for e in x)
                            for x in bb)
                    and all(-n <= self.cells[K]["J"] and l <= self.l_max[K] for K in C),
                    ("partner credit: bad patch", t))
            covered = sum(max(0, min(c[1], r2) - max(c[0], r1)) * max(0, min(c[3], d) - c[2])
                          for c in box.values())
            require(covered == (r2 - r1) * d, ("partner credit: cells leave gaps in the patch", t))

            v = max(a for a in self.starts if a <= l)
            if v not in plane_of:
                pd = self.level[v]["plane_data"]
                plane_of[v] = set(zip(pd["mode"].tolist(), pd["slot"].tolist(),
                                      pd["a"].tolist(), pd["b"].tolist()))
            Ks = []
            for K in C:
                ub = units(K)
                Ks.extend((i, ub[0], ub[1]) for i in range(2 * (self.q + 2), 3 * (self.q + 2)))
            require(all((n,) + k in plane_of[v] for k in Ks)
                    and [list(s) for s in T["segments"][t]]
                    == [[units(K)[0], units(K)[1]] for K in C],
                    ("partner credit: segment list", t))
            rows.extend((u, n, l) + k for k in Ks)


            for K, c in box.items():
                w = [x for x, a in zip(bb, C)
                     if c[2] < d and c[0] < box[a][1] and box[a][0] < c[1]]
                if w:
                    for j, (z1, z2, y) in enumerate(layers.get((K, n, l), [(c[2], c[3], 0)])):
                        key = (K, n, l, j)
                        met = [e[2] for x in w for e in x if e[0] < z2 and z1 < e[1]]
                        use[key] = (use.get(key, (0,))[0] + max(met + [0]), y)

        require(np.array_equal(A, np.asarray(rows, dtype=np.int64).reshape(-1, 6)),
                "partner credit: table rows")
        over = [key for key, (x, y) in use.items() if x > y]
        require(not over, ("partner credit: charge too large", over[:3]))
        self.info["partner_credit"] = {"patches": len(patches), "ties": T.get("constants", {})}



    def check_elimination_counts(self):



        trees = self.index.get("trees", {})
        B = self.blocks()
        if any(trees.get(l, {}).get("counts") is None for l in [0] + list(B)):
            return InputMissing("no elimination counts")
        if isinstance(self.check_blocks_complete(), InputMissing):
            return InputMissing("no elimination counts")
        self.negatives = {}
        for l in [0] + sorted(B):
            c = trees[l]["counts"]
            i = self.info["tree%d" % l]
            require(len(c["passes"]) > 0
                    and {tuple(x) for x in c["passes"]} == {(i["fronts"], i["largest"])}
                    and c["free_inside_leaves"] == (self.b0["free"] if l == 0 else 0),
                    ("elimination counts of block", l))
            self.negatives[l] = c["negative_tree"] + c["negative_leaves"]
        self.info["negatives_below_last_front"] = sum(
            v * (2 if l > 0 else 1) for l, v in self.negatives.items())

    def check_count(self):


        if not hasattr(self, "keys"):
            return InputMissing("keys and columns")
        P = len(set(self.all_ports) & self.real_ports)
        self.b = (self.b0["free"] + self.k + 2 * len(self.all_ports) - P
                  + 2 * len(self.copies))
        alive = sum(int((~self.at(l)["deleted"]).sum()) for l in range(1, self.l_star + 1))
        self.a = (self.b0["slaved"] + 2 * alive - self.n_identified - self.n_dead
                  + self.k + 2 * len(self.copies))
        if hasattr(self, "negatives"):
            self.info["allowed_in_last_front"] = self.b - self.info["negatives_below_last_front"]

    def check_exterior_labels(self):



        docs = self.index.get("exterior_labels")
        if not docs:
            return InputMissing("label reports")
        labels = {}
        constants = ("c_mu", "Omega1_low", "Omega1_high", "c", "w0")
        for d in docs:
            require(d["passed"] is True
                    and not d.get("dummy")
                    and not d.get("failed")
                    and all(d.get(k) is not None for k in constants)
                    and Fraction(str(d["c_mu"])) == Fraction(str(docs[0]["c_mu"])),
                    "label reports disagree")
            for z, v in d["labels"].items():
                labels.setdefault(z, []).extend(v)
        W = {K: {tuple(h) for h in self.harm[K]} | {(0, 0)} for K in self.cells}
        require(all(s == {(-a, -c) for a, c in s} for s in W.values()), "asymmetric harmonics")
        bad = label_cover.uncovered({K: (c["box"], int(c["J"])) for K, c in self.cells.items()},
                                    W, self.l_max, self.m, labels)
        require(not bad, bad[:3])
        self.info["m3"] = {
            "c_mu": str(docs[0]["c_mu"]),
            "glob_D": [d["glob_D"] for d in docs if "glob_D" in d],
            "Omega1_low": str(max(Fraction(d["Omega1_low"]) for d in docs)),
            "Omega1_high": str(min(Fraction(d["Omega1_high"]) for d in docs)),
            "c": str(min(Fraction(d["c"]) for d in docs)),
            "w0": str(min(Fraction(d["w0"]) for d in docs)),
        }


def check_elimination_order(leaves, kept, fronts, rank, free=None):



    n_ids = len(rank)
    uses = np.zeros(n_ids, np.int64)
    for x in leaves:
        require(len(np.unique(x)) == len(x), "repeated id inside a leaf")
        uses[x] += 1
    used = uses > 0
    r = rank[used]
    N = len(r)
    require(np.all(r >= 0) and np.all(rank[~used] < 0) and np.array_equal(np.sort(r), np.arange(N)),
            "rank fails to biject the used ids")
    uses_r = np.zeros(N, np.int64)
    uses_r[r] = uses[used]
    require(np.all(used[kept]) and np.unique(kept).size == len(kept), "bad kept variables")
    is_kept = np.zeros(N, bool)
    is_kept[rank[kept]] = True
    is_free = np.zeros(N, bool)
    if free is not None:
        is_free[r] = free[:n_ids][used]
    leaf_used = np.zeros(len(leaves), int)
    front_used = np.zeros(len(fronts), int)
    pivot = np.zeros(N, np.int8)
    acc = np.zeros(N, np.int64)
    rest = {}
    n_free = 0
    for f, (ids, k, parts) in enumerate(fronts):
        require(0 <= k <= len(ids) and np.all(np.diff(ids) > 0), ("front ids unsorted", f))
        total = 0
        for tag, i in parts:
            if tag == "leaf":
                leaf_used[i] += 1
                a = rank[leaves[i]]
                acc[a] += 1
                total += len(a)
                continue
            require(tag == "front" and i < f, ("child comes later than parent", f, i))
            front_used[i] += 1
            a, m = rest.pop(i)
            acc[a] += m
            total += int(m.sum())
        mult = acc[ids].copy()
        acc[ids] = 0
        require(np.all(mult > 0) and int(mult.sum()) == total, ("front variables differ from those of its parts", f))
        piv = ids[:k]
        require(np.all(mult[:k] == uses_r[piv]), ("pivot taken before its leaves are all in", f))
        require(not np.any(is_kept[piv]), ("pivot on a kept variable", f))
        require(not np.any(pivot[piv]), ("repeated pivot", f))
        pivot[piv] = 1
        n_free += int(is_free[piv].sum())
        rest[f] = (ids[k:], mult[k:])
    require(np.all(leaf_used == 1), "leaf absent or reused")
    require(np.all(front_used[:-1] == 1) and front_used[-1] == 0, "front absent or reused")
    a, m = rest.pop(len(fronts) - 1)
    require(not rest and np.array_equal(a, rank[kept]) and np.all(m == uses_r[a]),
            "root leaves a set other than the kept variables")
    require(np.all(pivot.astype(bool) != is_kept), "variable neither pivoted nor kept")
    return n_free


SKELETON_CHECKS = [
    ("triples of the mesh", "check_triples"),
    ("mesh covering", "check_cover"),
    ("mesh balanced", "check_balance"),
    ("modes on the axis", "check_axis_modes"),
    ("degree test", "check_degrees"),
    ("slots of the data", "check_data_slots"),
    ("side coverage", "check_sides_data"),
    ("each block once", "check_blocks_once"),
    ("modes per block", "check_block_modes"),
    ("unique data", "check_unique_data"),
    ("incidence of data", "check_incidence"),
    ("data shared", "check_incidence"),
    ("kinds of data", "check_kinds"),
    ("gauge", "check_gauge"),
    ("list of plane data", "check_plane_list"),
    ("exterior covering", "check_exterior_cover"),
    ("exterior region a staircase", "check_staircase"),
    ("constant of the exterior lemma", "check_exterior_constant"),
]

INDEX_CHECKS = [
    ("cells of the skeleton", "check_skeleton_cells"),
    ("harmonics", "check_harmonics"),
    ("block 0: head", "check_block0_head"),
    ("block 0: leaves", "check_block0_leaves"),
    ("block 0: skeleton ids", "check_block0_skeleton_ids"),
    ("block 0: interior", "check_block0_interior"),
    ("block 0: cuts", "check_block0_cuts"),
    ("block 0: pieces", "check_block0_pieces"),
    ("block 0: ties", "check_block0_ties"),
    ("block 0: kept", "check_block0_kept"),
    ("block 0: free", "check_block0_free"),
    ("block 0: columns", "check_block0_columns"),
    ("block 0: tree", "check_block0_tree"),
    ("all blocks present", "check_blocks_complete"),
    ("options per block", "check_block_options"),
    ("leaves per block", "check_block_leaves"),
    ("kept per block", "check_block_kept"),
    ("trees per block", "check_block_trees"),
    ("leaf reports: complete", "check_summaries_complete"),
    ("leaf reports: harmonics", "check_summaries_harmonics"),
    ("leaf reports: Q", "check_summaries_Q"),
    ("leaf reports: data key", "check_summaries_data_key"),
    ("leaf reports: shares", "check_summaries_shares"),
    ("leaf reports: closed", "check_summaries_closed"),
    ("leaf reports: band", "check_summaries_band"),
    ("leaf reports: tau", "check_summaries_tau"),
    ("leaf reports: K0", "check_summaries_K0"),
    ("leaf reports: closings", "check_summaries_closings"),
    ("leaf reports: w_alpha", "check_summaries_w_alpha"),
    ("leaf reports: weights", "check_summaries_weights"),
    ("leaf reports: port parts", "check_summaries_port_parts"),
    ("leaf reports: mode keys", "check_summaries_mode_keys"),
    ("column data", "check_columns"),
    ("keys", "check_keys"),
    ("inputs of the last front", "check_last_front_inputs"),
    ("keys of the last front", "check_final_keys"),
    ("scale of the last front", "check_final_scale"),
    ("counts per elimination", "check_elimination_counts"),
    ("variable count", "check_count"),
    ("cover of the (M3) labels", "check_exterior_labels"),
]


def _skeleton_test(state, method, shared):

    def test():
        for a in state.starts:
            S = state.level[a]["booking"]
            check = getattr(S, method)
            r = check(shared=True) if shared else check()
            if method == "check_balance" and r is None:
                S.read_mode_sets()
            if isinstance(r, InputMissing):
                return r
        return None
    return test


def check_index(index):

    state = IndexState(index)
    passed, failed, not_run = [], [], []
    tests = [(name, _skeleton_test(state, method, name == "data shared"))
             for name, method in SKELETON_CHECKS]
    tests += [(name, getattr(state, method)) for name, method in INDEX_CHECKS]
    for name, test in tests:
        outcome, reason = run_check(test)
        if outcome == "passed":
            passed.append(name)
        elif outcome == "failed":
            failed.append((name, reason))
        elif outcome == "not run":
            not_run.append((name, reason))
    if failed:
        outcome = "FAIL"
    elif len(passed) == len(tests):
        outcome = "PASS"
    else:
        outcome = "INCOMPLETE"
    return {
        "outcome": outcome,
        "a": getattr(state, "a", None),
        "b": getattr(state, "b", None),
        "passed": passed,
        "failed": failed,
        "not_run": not_run,
        "info": state.info,
        "keys": getattr(state, "keys", None),
    }

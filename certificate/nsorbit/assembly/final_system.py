












import json
import os

import numpy as np
import torch

from nsorbit.arith.front import SUM_FACTOR
from nsorbit.assembly.final_map import (
    CHI,
    ETA,
    ETA_COPY,
    KAPPA,
    PLANE,
    ZETA,
    Identification,
    check_identification,
    is_free,
    last_front_table,
    plane_credits,
    representative,
)
from nsorbit.assembly.index_checks import check_elimination_order
from nsorbit.data import require
from nsorbit.elimination import stored_forms as sf
from nsorbit.elimination.numeric import eliminate_fronts
from nsorbit.elimination.symbolic import symbolic_fronts

REAL = torch.float64
INT32 = torch.int32
TABLE = "final_table.npz"
COMPLEMENT = "complement.npz"

ROOT_NUMBERS = ("kept", "n_ids", "block", "q", "lc", "first_block", "group_bounds", "plane_rows",
                "columns", "column_groups", "ports", "real_ports", "aid_counts", "aid_beta",
                "shared", "n_neg", "n_neg_leaves", "n_free_leaves")


def pow2(e):

    require(bool(((e >= -1022) & (e <= 1023)).all()),
            "2^e is a normal binary64 number")
    return ((e.to(torch.int64) + 1023) << 52).view(torch.float64)


def real_form(ranks, arena, d, rows, ids, rank, factor, chunk=4096):








    device = ranks.device
    n = len(d["ids"])
    k = len(rows) // n
    require(len(rows) == k * n and k in (1, 2) and factor in (1, 2, 4),
            "one or two real rows per id; factor 1, 2 or 4")
    planes = 3 * k

    live = np.array([x is not None for x in rows], dtype=bool)
    at = np.concatenate([[0], np.cumsum(live)])

    sign = torch.tensor([float(x[2]) if x else 0.0 for x in rows],
                        dtype=REAL, device=device)
    require({x[2] for x in rows if x is not None} <= {1, -1},
            "signs are +1 or -1")
    alive = torch.tensor(live, device=device)

    expo = d["expo"].to(device=device, dtype=INT32).contiguous()
    edges = np.array(d["edges"])
    require(edges[0] == 0 and edges[-1] == n, "the panels cover the form")

    row_hash = torch.as_tensor(sf.odd_hash(d["ids"], 1), device=device)
    col_hash = torch.as_tensor(sf.odd_hash(d["ids"], 2), device=device)
    index = torch.arange(n, dtype=INT32, device=device)
    word_total = torch.zeros(1, dtype=torch.int64, device=device)


    w = pow2(2 * expo)
    require(bool(torch.isfinite(d["diag"].to(device).abs() * w).all()),
            "the diagonal entries times 2^(2 e_i) are finite")
    loss = ((d["sur"].to(device) * w * factor * SUM_FACTOR + sf.UNDERFLOW_FLOOR)
            .repeat_interleave(k) * SUM_FACTOR)


    generator = torch.Generator().manual_seed(7)
    u = (torch.randn(k * n, generator=generator, dtype=REAL).to(device) * alive
         * pow2(-expo).repeat_interleave(k))
    if k == 2:
        z = torch.complex(u[0::2] * sign[0::2], u[1::2] * sign[1::2])
    else:
        z = u * sign
    probe = torch.zeros(3, dtype=REAL, device=device)

    source, pieces = [], []
    for p in range(len(edges) - 1):
        c0, c1 = int(edges[p]), int(edges[p + 1])
        spans = [(c0, c1)] + [(r, min(n, r + chunk)) for r in range(c1, n, chunk)]
        for r0, r1 in spans:
            source.append((p, r0, r1, c0, c1))
            pieces.append((int(at[k * r0]), int(at[k * r1]),
                           int(at[k * c0]), int(at[k * c1]), len(source) - 1))

    def stored(t):
        p, r0, r1, c0, c1 = source[t]
        words = sf.round_up(c1 - c0, 4)
        panel = d["panels"][p]
        require(len(panel) == max(4, (n - c0) * planes * words),
                "a panel has the size of a real or complex form")
        panel = panel[(r0 - c0) * planes * words:(r1 - c0) * planes * words].to(device)
        Q = torch.zeros((2, r1 - r0, c1 - c0),
                        dtype=torch.complex128 if k == 2 else REAL, device=device)
        sf.unpack_rows(panel, planes * words, words, r1 - r0, c1 - c0,
                       Q[0], Q[1], sf.GRID_BITS, 1,
                       row_map=index[r0:], row0=r0,
                       col_map=index[c0:], col0=c0,
                       lim=(index[r0:r1] + 1).contiguous(), lim0=c0,
                       row_exp=expo[r0:], col_exp=expo[c0:],
                       row_hash=row_hash[r0:], col_hash=col_hash[c0:],
                       checksum=word_total)
        return Q

    def value(M, x, y, diagonal):

        if diagonal:
            return (x.conj() @ (M @ y) + x.conj() @ (torch.tril(M, -1).mH @ y)).real
        return 2 * (x.conj() @ (M @ y)).real

    def piece(pc):
        p, r0, r1, c0, c1 = source[pc[4]]
        Q = stored(pc[4])
        live_rows = alive[k * r0:k * r1]
        live_columns = alive[k * c0:k * c1]
        diagonal = r0 == c0
        if diagonal and k == 2:
            require(bool((torch.diagonal(Q, dim1=1, dim2=2).imag == 0).all()),
                    "the diagonal of a Hermitian form is real")
        out = []
        for X in Q:
            if k == 2:

                re, im = X.real, X.imag
                Y = torch.stack((torch.stack((re, -im), dim=-1),
                                 torch.stack((im, re), dim=-1)), dim=1)
                Y = Y.reshape(2 * (r1 - r0), 2 * (c1 - c0))
            else:
                Y = X.clone()
            Y *= sign[k * r0:k * r1][:, None] * factor
            Y *= sign[k * c0:k * c1][None, :]
            if not (bool(live_rows.all()) and bool(live_columns.all())):
                Y = Y[live_rows][:, live_columns].contiguous()
            out.append(Y)


        a = u[k * r0:k * r1][live_rows]
        b = u[k * c0:k * c1][live_columns]
        Y0 = torch.tril(out[0]) if diagonal else out[0]
        probe[0] += k * value(Q[0], z[r0:r1], z[c0:c1], diagonal)
        probe[1] += value(Y0, a, b, diagonal)
        probe[2] += value(Y0.abs(), a.abs(), b.abs(), diagonal)
        del Y0, Q

        require(bool(torch.isfinite(out[0]).all()), "finite entries")
        charge = loss[k * r0:k * r1][live_rows].contiguous() if diagonal else None
        return out[0], out[1], charge, None

    nonempty = [p for p in pieces if p[0] < p[1] and p[2] < p[3]]
    for t, p in enumerate(pieces):
        if not (p[0] < p[1] and p[2] < p[3]) and t % ranks.size == ranks.rank:
            stored(p[4])

    S = sf.form_from_pieces(ranks, arena, rank[ids], nonempty, piece, 0,
                            host=(len(ids) > 2e5),
                            e0=(expo.repeat_interleave(k)[alive] + 1).contiguous())

    require(int(ranks.reduce_sum(word_total).item()) == d["checksum"],
            "checksum of the words of a stored form")
    probe = ranks.reduce_sum(probe)
    p0, p1, p2 = (float(v) for v in probe.tolist())
    require(abs(p0 - p1) <= 1e-11 * p2,
            "probe: the real form equals 2 Re z^H S z")
    ranks.check_flags()
    return S


def credit_leaf(ranks, arena, ids, H, s):

    lower = torch.tril(H).to(torch.complex128)
    whole = [(0, len(ids), 0, len(ids))]
    return sf.form_from_pieces(ranks, arena, ids, whole,
                               lambda pc: (lower, None, s, None), 1)


def _same_table(path, table):

    z = np.load(path, allow_pickle=False)
    if set(z.files) != set(table):
        return False
    for key, value in table.items():
        want = np.asarray(value)
        have = z[key]
        if have.dtype != want.dtype or not np.array_equal(have, want):
            return False
    return True


def save_form(S, ranks, path, **extra):

    device = ranks.device
    panels = []
    for p in range(len(S.panels)):
        c0 = int(S.edges[p])
        width = S.planes * S.words[p]
        first = S.first_own[p]
        x = torch.zeros((S.n - c0, width), dtype=INT32, device=device)
        own_rows = torch.as_tensor(S.own[first:], device=device).long() - c0
        x[own_rows] = S.panels[p][:(len(S.own) - first) * width].view(-1, width).to(device)
        x = ranks.reduce_sum(x)
        panels.append(x.flatten().cpu().numpy() if ranks.rank == 0 else None)
    if ranks.rank == 0:
        numbers = dict(edges=np.asarray(S.edges),
                       expo=S.expo.cpu().numpy(), sur=S.sur.cpu().numpy(),
                       diag=S.diag.cpu().numpy(), rowmax=S.rowmax.cpu().numpy(),
                       checksum=np.int64(S.checksum), ids=np.asarray(S.ids))
        numbers.update(extra)
        numbers.update({f"panel_{p}": x for p, x in enumerate(panels)})
        with open(path + ".part", "wb") as f:
            np.savez(f, **numbers)
        os.replace(path + ".part", path)
    ranks.reduce_sum(torch.zeros(1, device=device)).item()


def _tuples(x):

    if isinstance(x, list):
        return tuple(_tuples(y) for y in x)
    return x


class LazyPanels:









    def __init__(self, z, count):
        self.z = z
        self.count = count
        self.last = None
        self.kept = None

    def __len__(self):
        return self.count

    def __getitem__(self, p):
        if not 0 <= p < self.count:
            raise IndexError(f"panel {p} of {self.count}")
        if p != self.last:
            self.kept = None
            self.kept = torch.from_numpy(self.z[f"panel_{p}"])
            self.last = p
        return self.kept

    def __iter__(self):
        return (self[p] for p in range(self.count))


def read_form(path, meta=None):


    z = np.load(path, allow_pickle=False)
    d = {name: z[name] for name in z.files if not name.startswith("panel_")}
    d["panels"] = LazyPanels(z, len(d["edges"]) - 1)
    for key in ("expo", "sur", "diag", "rowmax"):
        d[key] = torch.from_numpy(d[key])
    d["checksum"] = int(d["checksum"])
    if meta:
        with open(meta) as f:
            numbers = json.load(f)
        numbers = {key: numbers[key] for key in ROOT_NUMBERS if key in numbers}
        for key in ("columns", "column_groups", "ports", "real_ports"):
            if key in numbers:
                numbers[key] = [_tuples(x) for x in numbers[key]]

        if isinstance(numbers.get("aid_beta"), str):
            numbers["aid_beta"] = float.fromhex(numbers["aid_beta"])
        d.update(numbers)
    return d


def _root_ok(x):

    require(all(int(x[c]) >= 0 for c in ("n_neg", "n_neg_leaves", "n_free_leaves"))
            and bool(torch.isfinite(x["sur"]).all()) and bool((x["sur"] > 0).all())
            and x["expo"].shape == x["sur"].shape == (len(x["ids"]),),
            "a root: counts >= 0, finite surpluses > 0, one per id")
    return x


def _negative(x):

    return int(x["n_neg"]) + int(x["n_neg_leaves"])


def _column_mask(rank, ix, plain):

    mask = np.zeros(len(rank), dtype=bool)
    mask[rank[[i for key, i in ix.items() if plain(key)]]] = True
    sf.COLUMN_RULE[:] = [mask, -5]


class FinalSystem:



    def __init__(self, real_roots, block_roots, L, group_bounds, glob=None, credits=None,
                 check_map=True):
        self.L = L
        self.bounds = bounds = list(group_bounds)
        require(bounds[0] == 0 and len(bounds) == 2,
                "one real group, the blocks 0 .. lc (several real groups are not supported)")
        lc = bounds[1] - 1
        self.real_roots = {a: _root_ok(x) for a, x in real_roots.items()}
        self.block_roots = {l: _root_ok(x) for l, x in block_roots.items()}
        require(sorted(self.real_roots) == bounds[:-1]
                and sorted(self.block_roots) == list(range(bounds[-1], L + 1)),
                "one real root per group and one root per complex block")
        real_roots, block_roots = self.real_roots, self.block_roots

        q = real_roots[0]["q"]
        self.q = q
        shared_rows = {}

        def plane_rows(x):
            rows = np.asarray(x["plane_rows"], dtype=np.int64).reshape(-1, 5)
            return shared_rows.setdefault(rows.tobytes(), rows)

        plane = {}
        for l in range(L + 1):
            if l >= bounds[-1]:
                plane[l] = plane_rows(block_roots[l])
            else:
                plane[l] = plane_rows(real_roots[max(a for a in bounds if a <= l)])

        for a, a1 in zip(bounds[:-1], bounds[1:]):
            x = real_roots[a]
            require(x["lc"] == lc and x.get("first_block", 0) == a
                    and list(x.get("group_bounds", bounds)) == bounds and x["q"] == q
                    and len(x["ids"]) == len(x["kept"]),
                    "a real root with other group bounds, degree q or numbering")
            width = int(x["n_ids"])
            own = []
            for l in range(a, a1):
                for g, n, slot, u, v in plane[a].tolist():
                    if representative(n, l)[2] > 0 and not (a <= representative(-n, l - n)[1] < a1):
                        for part in (0, 1):
                            own.append(2 * ((l - a) * width + int(g)) + part)
            named = np.sort(np.concatenate(
                [np.asarray(c[2], dtype=np.int64) for c in x.get("column_groups", [])]
                + [np.empty(0, dtype=np.int64)]))
            require(np.array_equal(x["kept"],
                                   np.concatenate([np.asarray(own, dtype=np.int64), named])),
                    "kept variables of a real root: its data, then its columns")

        for l, x in block_roots.items():
            rows = plane[l]
            n_ids = int(x["n_ids"])
            require(x["block"] == l and x["q"] == q and len(x["ids"]) == len(x["kept"])
                    and bool(np.all(rows[:, 0] < n_ids))
                    and np.array_equal(x["kept"], np.concatenate(
                        [rows[:, 0], n_ids + np.arange(len(x.get("columns", [])), dtype=np.int64)])),
                    "kept variables of block %d: its plane data, then all its columns in order" % l)

        groups = {a: (x["kept"], x.get("column_groups", []), x.get("ports", []),
                      set(x.get("real_ports", [])), int(x["n_ids"]))
                  for a, x in real_roots.items()}
        self.groups, self.plane, self.glob = groups, plane, glob
        columns = {l: [tuple(c) for c in x.get("columns", [])] for l, x in block_roots.items()}

        self.ident = Identification(plane, q, bounds, L, groups, columns,
                                    glob["keys"] if glob is not None else [])
        self.n_map = (check_identification(self.ident, plane, bounds, L, groups)
                      if check_map else None)
        self.table = last_front_table(self.ident, real_roots, block_roots, glob is not None)
        self.credits = plane_credits(credits or [], q, L)

        I = self.ident
        require(all(l >= I.first_independent
                    and all(I.X[key] is None and (key, 1) in pivots
                            for pivots in [set(I.C[l])]
                            for p in self.credits[l] for key in p[0])
                    for l in self.credits),
                "credits lie on pivots of the complex stage, with sign +1")

        self.patches = [(l, t) for l in sorted(self.credits) for t in range(len(self.credits[l]))]
        self.table["pt"] = np.asarray(
            [(u,) + tuple(key[1:]) for u, (l, t) in enumerate(self.patches)
             for key in self.credits[l][t][0]], dtype=np.int64).reshape(-1, 6)
        self.passive_keys = [key for key in I.X if I.X[key] is not None]

    def stage_keys(self):

        I = self.ident
        return (np.array([repr(key) for key in self.passive_keys]),
                np.array([repr((l, I.C[l])) for l in sorted(I.C)]))

    def complex_stage(self, ranks, arena, delta, overflow_dir, complement_path, reserve=9e9):


        I = self.ident
        ix = {key: i for i, key in enumerate(I.X)}
        order = sorted((l for l in I.C if I.C[l]), reverse=True)
        leaves = [(l, "C", np.array([ix[key] for key, s in I.C[l]], dtype=np.int64))
                  for l in order]
        uses = np.bincount(np.concatenate([x[2] for x in leaves]))
        require(all(uses[ix[key]] == 1 for l, t in self.patches
                    for key in self.credits[l][t][0]),
                "a credited moment is a datum of one block only")
        n_blocks = len(leaves)
        for x in self.patches:
            leaves.append((("pt",) + x, "C",
                           np.array([ix[key] for key in self.credits[x[0]][x[1]][0]],
                                    dtype=np.int64)))
        sequence = []
        for l in order:
            sequence.append(l)
            sequence.extend(("pt",) + y for y in self.patches if y[0] == l)
        tree = order[0]
        for part in sequence[1:]:
            tree = [tree, part]
        require(all(uses[ix[key]] <= 2 for key in I.X if key[0] == PLANE),
                "a plane datum lies in at most two blocks")

        kept = np.array([ix[key] for key in self.passive_keys], dtype=np.int64)
        fronts, rank = symbolic_fronts(leaves, tree, kept, 1, 2.0)
        free = np.array([is_free(key[0]) for key in I.X], dtype=bool)
        n_free = check_elimination_order([x[2] for x in leaves], kept, fronts, rank, free)
        require(n_free == sum(1 for key in I.X if I.X[key] is None and is_free(key[0])),
                "free pivots of the complex stage")
        _column_mask(rank, ix, lambda key: key[0] != PLANE)

        def load(i):
            if i >= n_blocks:
                l, t = self.patches[i - n_blocks]
                keys, H, s = self.credits[l][t]
                return credit_leaf(ranks, arena, rank[leaves[i][2]],
                                   torch.as_tensor(H), torch.as_tensor(s))
            l = order[i]
            leaf = dict(self.block_roots[l])
            leaf["sg"] = np.array([s for key, s in I.C[l]])
            return leaf

        S, report = eliminate_fronts(leaves, load, fronts, rank, arena, 1, card_group=ranks,
                                     delta=delta, margin_start=3, reserve=reserve,
                                     overflow_dir=overflow_dir)
        _fronts_ok(report, fronts)
        passive, rows = self.stage_keys()
        save_form(S, ranks, complement_path, n_neg=np.int64(report["n_neg"]),
                  sur_max=np.float64(report["sur"]),
                  first_independent=np.int64(I.first_independent), delta=np.float64(delta),
                  passive_keys=passive, complex_rows=rows)
        S.free(arena)
        return report["n_neg"], report["sur"], n_free

    def real_stage(self, ranks, arena, delta, overflow_dir, complement=None, reserve=9e9,
                   chunk=4096):



        I = self.ident
        parts = []
        if complement is not None:
            require(len(complement["ids"]) == len(self.passive_keys),
                    "the complement carries the passive variables")
            parts.append(("c", complement, [x for key in self.passive_keys for x in I.X[key]]))
        for l in sorted(I.real_blocks, reverse=True):
            parts.append((l, self.block_roots[l], I.real_blocks[l]))



        aid_ok = True
        for a in sorted(self.real_roots, reverse=True):
            x = self.real_roots[a]
            parts.append((-1 - a, x, I.real_groups[a]))
            counts = np.asarray(x.get("aid_counts", []), dtype=np.int64)
            beta = x.get("aid_beta")
            aid_ok = aid_ok and (not counts.any() or beta is not None)
            require(not (counts.any() and beta),
                    "the counts c_i of a term beta c_i |x_i|^2 on the columns of a real root "
                    "come with beta = 0 (beta != 0 is not supported)")
        if self.glob is not None:
            parts.append(("glob", self.glob, I.glob))


        port_expo = {}
        for a, d, r in parts:
            if "expo" in d:
                per = len(r) // len(d["ids"])
                expo = d["expo"].tolist()
                for t, x in enumerate(r):
                    if x and x[0][0] in (ETA, ETA_COPY):
                        port_expo[x[0][1]] = max(port_expo.get(x[0][1], -999), expo[t // per])

        for t in range(0, len(I.ties), 512):
            parts.append((("tie", t), None, [x for y in I.ties[t:t + 512] for x in y]))

        ix = {}
        leaves = [(a, "C", np.array([ix.setdefault(x[:2], len(ix)) for x in r if x],
                                    dtype=np.int64))
                  for a, d, r in parts]
        tree = parts[0][0]
        for a, d, r in parts[1:]:
            tree = [tree, a]

        uses = np.bincount(np.concatenate([x[2] for x in leaves]))
        require(all(uses[i] <= 2 for key, i in ix.items() if key[0][0] == PLANE),
                "a plane variable lies in at most two forms")
        if self.glob is not None:
            glob_keys = {tuple(key) for key in self.glob["keys"]}
            require(all(key[0] in glob_keys for key in ix if key[0][0] in (KAPPA, ZETA)),
                    "every column kappa, zeta is in the global leaf")
        require(sum(1 for key in ix if key[0][0] == CHI) == len(I.ties)
                and all(x[:2] in ix and uses[ix[x[:2]]] >= 2 for y in I.ties for x in y[:2]),
                "each tie joins two variables that a root carries")

        stage = np.array([2 if key[0][0] == CHI else 1 for key in ix], dtype=np.int8)
        nothing = np.empty(0, dtype=np.int64)
        fronts, rank = symbolic_fronts(leaves, tree, nothing, 1, 2.0, stage)
        free = np.array([is_free(key[0][0]) for key in ix], dtype=bool)
        n_free = check_elimination_order([x[2] for x in leaves], nothing, fronts, rank, free)
        require(n_free == sum(1 for key in ix if is_free(key[0][0])),
                "every free real variable is a pivot of the real stage")
        _column_mask(rank, ix, lambda key: key[0][0] not in (PLANE, CHI))

        def load(i):
            a, d, r = parts[i]
            if d is None:

                ranks_of = rank[leaves[i][2]]
                o = np.argsort(ranks_of)
                pos = np.empty(len(o), dtype=np.int64)
                pos[o] = np.arange(len(o))
                H = torch.zeros((len(o), len(o)), dtype=REAL, device=ranks.device)
                e = torch.zeros(len(o), dtype=INT32, device=ranks.device)
                for t in range(0, len(r), 3):
                    for u in (0, 1):
                        i0, i1 = int(pos[t + 2]), int(pos[t + u])
                        H[max(i0, i1), min(i0, i1)] = r[t + u][2]
                        e[i1] = port_expo[r[t][0][1]]
                return sf.pack_form(ranks, arena, H, torch.zeros_like(H), ranks_of[o], e=e,
                                    clean=True)
            if a == "glob":
                require(d["H"].dtype == REAL, "a leaf in binary64")
                m = len(r)
                return sf.form_from_pieces(ranks, arena, rank[leaves[i][2]], [(0, m, 0, m)],
                                           lambda piece: (d["H"].clone(), d["L"].clone()), 0)
            if a != "c" and a < 0:
                require(len(r) == len(d["ids"]), "one real row per id of a real root")
                return real_form(ranks, arena, d, r, leaves[i][2], rank, 1, 2 * chunk)
            require(len(r) == 2 * len(d["ids"]), "two real rows per id of a complex form")
            return real_form(ranks, arena, d, r, leaves[i][2], rank, 2, chunk)

        S, report = eliminate_fronts(leaves, load, fronts, rank, arena, 0, card_group=ranks,
                                     delta=delta, margin_start=3, reserve=reserve,
                                     overflow_dir=overflow_dir)
        require(S is None, "nothing is left at the root of the real stage")
        _fronts_ok(report, fronts)
        return (report["n_neg"], report["sur"], report["largest"], len(ix),
                sum(1 for key in ix if is_free(key[0][0])), aid_ok)

    def count(self, t_c, free_c, t_r, free_r):

        real, blocks = self.real_roots.values(), self.block_roots.values()
        negatives = (sum(_negative(x) for x in real) + 2 * sum(_negative(x) for x in blocks)
                     + 2 * t_c + t_r)
        b = (sum(int(x["n_free_leaves"]) for x in real)
             + 2 * sum(int(x["n_free_leaves"]) for x in blocks) + 2 * free_c + free_r)
        return negatives, b


def _fronts_ok(report, fronts):
    rec = report["fronts"]
    require([x[0] for x in rec] == list(range(len(fronts)))
            and all(y[4] < y[5] for y in rec if y[2])
            and sum(y[3] for y in rec) == report["n_neg"],
            "fronts: each once, surplus below the shift")


def outcome(negatives, b, b_index, index_consistent, with_glob, aid_ok, map_checked):


    if negatives < b or (b_index is not None and b_index != b):
        return "REFUSED"
    if negatives > b:
        return "FAIL"
    if (b_index is not None and with_glob and index_consistent and aid_ok
            and map_checked is not None):
        return "PASS"
    return "INCOMPLETE"


def read_global_leaf(path):
    z = np.load(path, allow_pickle=False)
    return dict(keys=[(str(kind), int(number)) for kind, number in zip(z["kinds"], z["numbers"])],
                H=torch.from_numpy(z["H"]), L=torch.from_numpy(z["L"]))


def read_credits(path):
    z = np.load(path, allow_pickle=False)
    return [(int(n), int(l), z["seg_%d" % i], z["H_%d" % i], z["Lo_%d" % i])
            for i, (n, l) in enumerate(zip(z["n"], z["l"]))]


def final_system(cfg, check_map):
    real_roots = {int(a): read_form(*paths) for a, paths in cfg["real_roots"].items()}
    block_roots = {int(l): read_form(*paths) for l, paths in cfg["block_roots"].items()}
    glob = read_global_leaf(cfg["global_leaf"]) if cfg.get("global_leaf") else None
    credits = read_credits(cfg["credits"]) if cfg.get("credits") else None
    return FinalSystem(real_roots, block_roots, int(cfg["L"]), cfg["group_bounds"], glob,
                       credits, check_map)


def sweep_phase(cfg, phase):












    work = cfg["work"]
    os.makedirs(work, exist_ok=True)
    if phase == "table":
        F = final_system(cfg, True)
        np.savez(os.path.join(work, TABLE), **F.table)
        return F.table

    rank = int(cfg.get("rank", 0))
    F = final_system(cfg, rank == 0)
    ranks = sf.Ranks()
    arena = sf.Arena(ranks.device, float(cfg.get("card_budget", 30e9)),
                     float(cfg.get("host_budget", 100e9)))
    delta = float(cfg["delta"])
    eps = float(cfg.get("eps", 0.))
    require(eps == 0., "no charge eps * scale is taken off the free columns (eps = 0)")
    path = os.path.join(work, COMPLEMENT)
    require(_same_table(os.path.join(work, TABLE), F.table),
            "the table of the count is the table that the index check read")

    if phase == "complex":
        if F.ident.C:
            F.complex_stage(ranks, arena, delta, work, path)
        return None

    require(phase == "real", "phases: table, complex, real")
    t_c, sur_c, free_c, complement = 0, 0.0, 0, None
    if F.ident.C:
        complement = read_form(path)
        passive, rows = F.stage_keys()
        require(int(complement["first_independent"]) == F.ident.first_independent
                and float(complement["delta"]) == delta
                and np.array_equal(complement["passive_keys"], passive)
                and np.array_equal(complement["complex_rows"], rows),
                "the complement belongs to these blocks, this identification and this shift")
        t_c = int(complement["n_neg"])
        sur_c = float(complement["sur_max"])
        free_c = sum(1 for key in F.ident.X if F.ident.X[key] is None and is_free(key[0]))

    t_r, sur_r, largest, n_real, free_r, aid_ok = F.real_stage(ranks, arena, delta, work,
                                                               complement)
    negatives, b = F.count(t_c, free_c, t_r, free_r)

    index = cfg.get("index_check") or {}
    b_index = index.get("b")
    roots = list(F.real_roots.values()) + list(F.block_roots.values())
    shared = {x.get("shared") for x in roots}
    consistent = (index.get("passed") is True and index.get("L") == F.L
                  and index.get("lc") == F.bounds[1] - 1
                  and list(index.get("group_bounds", [])) == F.bounds
                  and len(shared) == 1 and None not in shared
                  and index.get("shared") in shared)

    out = dict(n_neg=negatives, b=b, b_index=b_index,
               t_real={str(a): _negative(x) for a, x in F.real_roots.items()},
               t_block={str(l): _negative(x) for l, x in F.block_roots.items()},
               t_complex=t_c, t_last=t_r, surplus=negatives - b,
               copies=len(F.ident.ties) // 2, real_variables=n_real, largest=largest,
               sur=float(sur_r), sur_complex=sur_c, delta=delta, eps=eps,
               first_independent=F.ident.first_independent, map_checked=F.n_map,
               trees_checked=True, global_leaf=F.glob is not None, credits=len(F.patches),
               group_bounds=F.bounds, index_consistent=consistent,
               outcome=outcome(negatives, b, b_index, consistent, F.glob is not None, aid_ok,
                               F.n_map))
    return out if rank == 0 else None

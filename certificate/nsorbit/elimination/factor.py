















import numpy as np
import torch
import torch.distributed as dist

from nsorbit.arith.residue_product import (
    TILE_K, TILE_M, TILE_N, SUPER_TILE, ArithmeticFault, as_real_view, crt_tile,
    ensure_ok, exact_pow2, f64, fault_word, i64, modular_tile, moduli_plan, native,
    private_fault_word, product, product_of_integers, ptr, raise_if_fault, stream,
    to_integers)
from nsorbit.arith.front import (
    SUM_FACTOR, FrontReport, abs_sums, add_to_diagonal, matvec_check, pow2_exponent,
    scale_pow2)
from nsorbit.arith.checks import require
from nsorbit.elimination.stored_forms import (
    GRID_BITS, RANGE_BITS, UNDERFLOW_FLOOR, Addend, ResidueSum, StoredForm,
    _factor_lib, column_mask, odd_hash, pack_rows, packed_residues, reset_flags,
    round_up, torch_flag, unpack_rows)

INT32 = torch.int32
INT64 = torch.int64
FLOAT64 = torch.float64
ROW_CHUNK = 16384


def _ceil_div(a, b):
    return -(-a // b)


def _pointer(t):
    return None if t is None else ptr(t)


def _hermitian_full(t):

    return (torch.tril(t) + torch.tril(t, -1).mH).resolve_conj().contiguous()


def _rounded(X, Z, **options):

    return product(X, Z, 110, 110, **options)[0]


def indefinite_candidates(H, L, cholesky):






    w = H.shape[0]
    blk = [_hermitian_full(H), _hermitian_full(L)]
    eye = torch.eye(w, dtype=H.dtype, device=H.device)
    left = [eye.clone(), eye * 0]
    inv = [eye.clone(), eye * 0]
    for sweep in range(4):

        d = exact_pow2((-pow2_exponent(torch.sqrt(blk[0].diagonal().real.abs()))).to(INT64))
        blk = [(a * d[:, None]) * d[None, :] for a in blk]
        left = [a / d for a in left]
        inv = [a * d[:, None] for a in inv]
        if sweep >= 1:
            off = blk[0] - torch.diag(blk[0].diagonal())
            if torch.norm(off).item() < 0.05:
                break
        lam, V = torch.linalg.eigh(blk[0])
        key = torch.where(lam > 0, lam, -1 / (1 - lam))
        V = V[:, torch.argsort(key, descending=True)].contiguous()

        blk = [_hermitian_full(a) for a in _rounded(V, _rounded(blk, V), op_x='H')]
        if H.is_complex():
            for a in blk:
                a.diagonal().imag.zero_()

        E = _rounded(V, V, op_x='H', C=(-eye, eye * 0))[0]
        left = _rounded(left, (V, -(V @ (E - E @ E))))
        inv = _rounded(V, inv, op_x='H')

    negative = blk[0].diagonal().real < 0
    order = torch.argsort(negative.to(INT32), stable=True)
    r = int(negative.sum())
    n_pos = w - r
    blk = [a[order][:, order].contiguous() for a in blk]
    left = [a[:, order].contiguous() for a in left]
    inv = [a[order].contiguous() for a in inv]

    left_t = [eye * 0, eye * 0]
    inv_t = [eye * 0, eye * 0]
    schur = [-a[n_pos:, n_pos:] for a in blk]
    if n_pos > 0:
        l11, t11 = cholesky(blk[0][:n_pos, :n_pos], blk[1][:n_pos, :n_pos])
        for u in range(2):
            left_t[u][:n_pos, :n_pos] = l11[u]
            inv_t[u][:n_pos, :n_pos] = t11[u]
        if r > 0:
            l21 = _rounded([a[n_pos:, :n_pos].contiguous() for a in blk], t11, op_z='H')

            schur = _rounded(l21, l21, op_z='H', C=[a.contiguous() for a in schur])
            for u in range(2):
                left_t[u][n_pos:, :n_pos] = l21[u]
    if r > 0:
        l22, t22 = cholesky(schur[0], schur[1])
        for u in range(2):
            left_t[u][n_pos:, n_pos:] = l22[u]
            inv_t[u][n_pos:, n_pos:] = t22[u]
        if n_pos > 0:
            t21 = _rounded(t22, _rounded(l21, t11), alpha=-1.)
            for u in range(2):
                inv_t[u][n_pos:, :n_pos] = t21[u]
    return _rounded(left, left_t), _rounded(inv_t, inv), r


class TileElimination:








    def __init__(self, cx, device, bits, block, max_raised=1024):
        self.cx = cx
        self.device = device
        self.bits = bits
        self.block = block
        self.max_raised = max_raised
        self.residue_plan = moduli_plan(2 * bits, cx)
        self.plan_inverse = moduli_plan(bits + 4 + 110, cx)
        self.bits_rows = bits + 4
        self.bits_inverse = 110
        self.inverses = {}
        self.row_exp = torch.full((65536,), bits, dtype=INT32, device=device)
        self.neg = np.empty(0, dtype=np.int64)
        self.mag = []
        self.n_raised = torch.zeros(1, dtype=INT32, device=device)
        self.raised_index = torch.zeros(max_raised, dtype=INT32, device=device)
        self.raised_amount = torch.zeros(max_raised, dtype=FLOAT64, device=device)

    def negate_columns(self, x, c0):

        lo, hi = (int(v) for v in np.searchsorted(self.neg, [c0, c0 + x.n_inner]))
        if hi > lo and self.neg[hi - 1] - self.neg[lo] == hi - lo - 1:
            x.residues[:, int(self.neg[lo]) - c0:int(self.neg[hi - 1]) - c0 + 1].neg_()
        elif hi > lo:
            cols = torch.as_tensor(self.neg[lo:hi] - c0, device=x.residues.device)
            x.residues[:, cols] = -x.residues.index_select(1, cols)
        return x

    def residues_of(self, h, l, c0=None):


        x = to_integers(h, l, self.bits, self.residue_plan,
                        conj=bool(c0 is not None and self.cx),
                        row_exp=self.row_exp[:h.shape[0]])

        torch_flag(self.device).bitwise_or_((x.rest != 0).any().to(INT32) * 4)
        if c0 is None:
            return x
        return self.negate_columns(x, c0)

    def candidate_factor(self, H, L):

        w = H.shape[0]
        G = torch.zeros((6, w, w), dtype=H.dtype, device=self.device)
        G[0] = H
        G[1] = L
        self.n_raised.zero_()
        ensure_ok(native().fk_cholesky_candidate(
            int(self.cx), ptr(G[0]), ptr(G[1]), i64(w), w,
            ptr(G[2]), ptr(G[3]), i64(w), ptr(G[4]), ptr(G[5]), i64(w),
            f64(0.0), 0, ptr(self.n_raised), ptr(self.raised_index),
            ptr(self.raised_amount), self.max_raised, stream()))
        return (G[2], G[3]), (G[4].clone(), G[5].clone())

    def eliminate(self, D, B, g0, rD, rB, rC, qB, first):




        return _Sweep(self, D, B, g0, rD, rB, rC, qB, first).recurse(0, D[0].shape[0])


class _Sweep:


    def __init__(self, t, D, B, g0, rD, rB, rC, qB, first):
        self.t = t
        self.D = D
        self.g0 = g0
        self.first = first
        self.rD = rD
        self.rB = rB
        self.rC = rC
        self.qB = qB
        self.M = D if first else B
        self.m = self.M[0].shape[0]

    def update(self, j0, jm, j1):

        t, D, M, m, first = self.t, self.D, self.M, self.m, self.first
        rb = t.residues_of(D[0][jm:j1, j0:jm], D[1][jm:j1, j0:jm], self.g0 + j0)
        tm, tn = SUPER_TILE
        tn = tn // (1 + t.cx)
        for a in range(jm if first else 0, m, ROW_CHUNK):
            c = min(m, a + ROW_CHUNK)
            ra = t.residues_of(M[0][a:c, j0:jm], M[1][a:c, j0:jm])
            end = min(j1, c) if first else j1
            for i in range(a, c, tm):
                i1 = min(c, i + tm)
                for j in range(jm, min(end, i1) if first else end, tn):
                    j_end = min(end, j + tn, i1) if first else min(end, j + tn)
                    tri = (i - j) if (first and j_end - 1 > i) else None
                    buf, Mp, Np = modular_tile(ra, rb, i - a, i1 - a, j - jm, j_end - jm, tri)
                    t_hi = M[0][i:i1, j:j_end]
                    t_lo = M[1][i:i1, j:j_end]
                    crt_tile(buf, Mp, Np, ra, rb, i - a, i1 - a, j - jm, j_end - jm, -1.,
                             t_hi, t_lo, t_hi, t_lo, None, tri)

    def diagonal(self, j0, j1):

        t, g0 = self.t, self.g0
        w = j1 - j0
        H = self.D[0][j0:j1, j0:j1]
        L = self.D[1][j0:j1, j0:j1]
        inner = pow2_exponent(torch.sqrt(H.diagonal().real.abs())).clamp(-200, 200)
        n_neg = w if bool((H.diagonal().real < 0).all()) else 0
        with private_fault_word(t.device):
            if n_neg:
                Lc, Tc = t.candidate_factor(-H, -L)
            else:
                Lc, Tc = t.candidate_factor(H, L)
            raised = int(t.n_raised)
            if raised:
                Lc, Tc, n_neg = indefinite_candidates(H, L, t.candidate_factor)
        if raised or n_neg:
            t.neg = np.concatenate([t.neg, g0 + j1 - n_neg + np.arange(n_neg, dtype=np.int64)])
            if n_neg > 0:

                Tc[0][w - n_neg:].mul_(-1)
                Tc[1][w - n_neg:].mul_(-1)
            t.mag = t.mag + Lc[0][:, w - n_neg:].abs().square().sum(0).tolist()

        ra = to_integers(Lc[0], Lc[1], t.bits, t.residue_plan, quantise=True,
                         row_exp=t.row_exp[:w])
        rb = t.residues_of(Lc[0], Lc[1], g0 + j0)
        self.qB[j0:j1] += ra.int_norm * ra.int_norm

        R = torch.zeros_like(Lc[0])
        product_of_integers(ra, rb, -1., (H, L), (R, None), lower=True)
        abs_sums(R, None, self.rD[j0:j1], self.rD[j0:j1], diag=0)
        H.copy_(Lc[0])
        L.copy_(Lc[1])
        t.inverses[g0 + j0] = (Tc[0], Tc[1], inner)
        return rb

    def panel(self, i0, j0, j1, rb):


        t, M, first = self.t, self.M, self.first
        Th, Tl, inner = t.inverses[self.g0 + j0]
        rT = to_integers(Th, Tl, t.bits_inverse, t.plan_inverse, inner_exp=inner,
                         inner_sign=1, conj=bool(t.cx))
        row_sums = self.rD if first else self.rB
        col_sums = self.rD if first else self.rC
        for a in range(i0, self.m, ROW_CHUNK):
            c = min(self.m, a + ROW_CHUNK)
            Bq = (M[0][a:c, j0:j1], M[1][a:c, j0:j1])
            X = product_of_integers(
                to_integers(Bq[0], Bq[1], t.bits_rows, t.plan_inverse, inner_exp=inner,
                            inner_sign=-1),
                rT)
            rx = to_integers(X[0], X[1], t.bits, t.residue_plan, quantise=True,
                             row_exp=t.row_exp[:c - a])
            self.qB[a:c] += rx.int_norm * rx.int_norm
            R = torch.empty_like(X[0])
            product_of_integers(rx, rb, -1., Bq, (R, None))
            abs_sums(R, None, row_sums[a:c], col_sums[j0:j1])
            Bq[0].copy_(X[0])
            Bq[1].copy_(X[1])

    def recurse(self, j0, j1):
        t, D, first = self.t, self.D, self.first
        if j1 - j0 <= t.block:
            if first:
                rb = self.diagonal(j0, j1)
            else:
                rb = t.residues_of(D[0][j0:j1, j0:j1], D[1][j0:j1, j0:j1], self.g0 + j0)
            a = j1 if first else 0
            if a < self.m:
                self.panel(a, j0, j1, rb)
            return 1
        jm = j0 + ((_ceil_div(j1 - j0, t.block) + 1) // 2) * t.block
        depth = self.recurse(j0, jm)
        self.update(j0, jm, j1)
        return max(depth, 1 + self.recurse(jm, j1))


class FactorStore:







    def __init__(self, rank_set, buffer_pool, cx, k, w, tag, block):
        self.rank_set = rank_set
        self.buffer_pool = buffer_pool
        self.cx = cx
        self.k = k
        self.w = w
        self.tag = tag
        self.block = block
        self.device = rank_set.device
        self.n_chunks = _ceil_div(k, w)
        self.parts = {'A': [None] * self.n_chunks, 'B': [None] * self.n_chunks}
        self.col_hash = torch.as_tensor(odd_hash(np.arange(w), 3), device=self.device)
        self.cache = {}

    def place(self, ids):
        n = len(ids)
        size = self.rank_set.size
        rank = self.rank_set.rank
        self.owner = self.rank_set.owner_of(ids)
        order = np.argsort(self.owner, kind='stable')
        starts = np.searchsorted(self.owner[order], np.arange(size + 1))

        self.local = np.empty(n, dtype=np.int64)
        self.local[order] = np.arange(n) - starts[self.owner[order]]
        self.own = order[starts[rank]:starts[rank + 1]]
        self.own_d = torch.as_tensor(self.own, dtype=INT32, device=self.device)
        self.positions = torch.arange(n, dtype=INT32, device=self.device)
        self.pos_hash = torch.as_tensor(odd_hash(np.arange(n), 4 + self.tag), device=self.device)
        self.n_pivot_own = int(np.searchsorted(self.own, self.k))
        self.cache = {}

    def width(self, c):
        return min(self.w, self.k - c * self.w)

    def words(self, c):
        return round_up(self.width(c), 4)

    def row_words(self, c):
        return 3 * (self.cx + 1) * self.words(c) + 4

    def first_row(self, part, c):
        if part == 'A':
            return int(np.searchsorted(self.own, c * self.w))
        return self.n_pivot_own

    def col_limit(self, pos):

        return (pos // self.block + 1) * self.block

    def row_key(self, pos, c):
        return self.pos_hash[pos.to(INT64)] * (2 * c + 1)

    def gather_map(self, p0, p1):

        hit = self.cache.get((p0, p1))
        if hit is not None:
            return hit
        ow = self.owner[p0:p1]
        lc = self.local[p0:p1]
        count = np.bincount(ow, minlength=self.rank_set.size)
        first = np.zeros(self.rank_set.size, dtype=np.int64)

        first[ow[::-1]] = lc[::-1]
        per_rank = int(count.max())
        where = torch.as_tensor(ow * per_rank + lc - first[ow], dtype=INT32, device=self.device)
        hit = (where, per_rank, int(np.searchsorted(self.own, p0)), int(count[self.rank_set.rank]))
        self.cache[(p0, p1)] = hit
        return hit

    def allocate(self, part, host):
        end = self.n_pivot_own if part == 'A' else len(self.own)
        for c in range(self.n_chunks):
            self.parts[part][c] = self.buffer_pool.take(
                (end - self.first_row(part, c)) * self.row_words(c), host)

    def store(self, part, c, a, H, L, b, staging):

        m = H.shape[0]
        rs = self.row_words(c)
        t = self.parts[part][c]
        o = (a - self.first_row(part, c)) * rs
        q = t[o:] if t.host_run is None else staging
        pos = self.own_d[a:a + m]
        pack_rows(H, L, q, rs, self.words(c), b, b, 1, lim=self.col_limit(pos),
                  lim0=c * self.w, tail=rs - 4, key=self.row_key(pos, c),
                  col_hash=self.col_hash)
        if t.host_run is not None:
            t[o:o + m * rs].copy_(q[:m * rs], non_blocking=True)

    def release(self):
        for part in ('A', 'B'):
            chunks = self.parts[part]
            for c, t in enumerate(chunks):
                if t is not None:
                    self.buffer_pool.release(t)
                    chunks[c] = None


class RowFeed:







    def __init__(self, store, requests, side):
        self.F = store
        self.requests = list(requests)
        self.side = side
        self.taken = 0
        self.issued = 0
        F = store
        G = F.rank_set.size
        S = 4
        T = 4
        for kind, part, c, x0, x1 in self.requests:
            if kind == 'g' and G > 1:
                m = F.gather_map(x0, x1)[1] * F.row_words(c)
                T = max(T, m)
                S = max(S, G * m)
            elif F.parts[part][c].host_run is not None:
                S = max(S, (x1 - x0) * F.row_words(c))
        self.buf = [torch.zeros(S, dtype=INT32, device=F.device) for _ in range(2)]
        self.send_buf = torch.zeros(T, dtype=INT32, device=F.device)
        self.out = [None, None]
        self.ready = [None, None]
        self.freed = [None, None]
        side.wait_stream(torch.cuda.current_stream(F.device))
        self._issue()

    def _issue(self):
        if self.issued >= len(self.requests):
            return
        F = self.F
        G = F.rank_set.size
        u = self.issued & 1
        kind, part, c, x0, x1 = self.requests[self.issued]
        self.issued += 1
        rs = F.row_words(c)
        t = F.parts[part][c]
        base = F.first_row(part, c)
        with torch.cuda.stream(self.side):
            if self.freed[u] is not None:
                self.side.wait_event(self.freed[u])
            if kind == 'o' or G == 1:
                if kind == 'o':
                    a, b = x0, x1
                else:
                    a, b = (int(v) for v in np.searchsorted(F.own, [x0, x1]))
                src = t[(a - base) * rs:(b - base) * rs]
                where = None
                pos = F.own_d[a:b]
                if t.host_run is not None:
                    dst = self.buf[u][:len(src)]
                    dst.copy_(src, non_blocking=True)
                    src = dst
            else:
                where, per_rank, a, count = F.gather_map(x0, x1)
                src = t[(a - base) * rs:(a - base + per_rank) * rs]
                pos = F.positions[x0:x1]
                if t.host_run is not None or len(src) < per_rank * rs:
                    self.send_buf[:count * rs].copy_(src[:count * rs], non_blocking=True)
                    src = self.send_buf[:per_rank * rs]
                src = F.rank_set.gather_into(self.buf[u][:G * per_rank * rs], src)
            M = len(pos)
            lim = F.col_limit(pos)
            key = F.row_key(pos, c)
            ensure_ok(_factor_lib().form_check_rows(
                int(F.cx), ptr(src), i64(rs), F.words(c), rs - 4, M, F.width(c),
                _pointer(where), ptr(lim), c * F.w, ptr(key), ptr(F.col_hash),
                ptr(fault_word(F.device)), stream()))
            self.out[u] = (src, rs, F.words(c), where, M, F.width(c))
            self.ready[u] = torch.cuda.Event()
            self.ready[u].record(self.side)

    def next(self):
        u = self.taken & 1
        if self.issued <= self.taken + 1:
            self._issue()
        torch.cuda.current_stream(self.F.device).wait_event(self.ready[u])
        return self.out[u]

    def done(self):
        ev = torch.cuda.Event()
        ev.record(torch.cuda.current_stream(self.F.device))
        self.freed[self.taken & 1] = ev
        self.taken += 1


def pair_sum_over_ranks(rank_set, y):

    if rank_set.size == 1:
        return y
    z = torch.empty((rank_set.size,) + tuple(y.shape), dtype=y.dtype, device=y.device)
    rank_set.gather_into(as_real_view(z), as_real_view(y))
    hi = z[0, 0].clone()
    lo = z[0, 1].clone()
    for g in range(1, rank_set.size):
        s = hi + z[g, 0]
        bb = s - hi
        lo += ((hi - (s - bb)) + (z[g, 0] - bb)) + z[g, 1]
        hi = s
    s = hi + lo
    return torch.stack((s, lo - (s - hi)))


_SIDE_STREAMS = {}


def side_streams(device):

    key = torch.device(device)
    if key not in _SIDE_STREAMS:
        _SIDE_STREAMS[key] = [torch.cuda.Stream(device=device, priority=-1) for _ in range(3)]
    return _SIDE_STREAMS[key]


def provisional_exponents(forms, ids, k, device, margin_pivot):


    n = len(ids)
    diag = torch.zeros(n, dtype=FLOAT64, device=device)
    top = torch.full((n,), -10 ** 6, dtype=INT32, device=device)
    places = [torch.as_tensor(np.searchsorted(ids, S.ids), device=device) for S in forms]
    for S, p in zip(forms, places):
        x = S.expo + (pow2_exponent(S.rowmax * (1 + 2 ** -9)) + 1) // 2
        top[p] = torch.maximum(top[p], torch.where(S.rowmax > 0, x, -10 ** 6).to(INT32))
    top = torch.where(top > -10 ** 6, top, 0).to(INT32)
    for S, p in zip(forms, places):
        diag.index_add_(0, p, (S.diag - S.sur) * exact_pow2(2 * (S.expo.to(INT64) - top[p].to(INT64))))
    e = top.clone()
    x = pow2_exponent(torch.sqrt(diag[:k].abs()) * (1 + 2 ** -9))
    col = column_mask(ids[:k], device)
    e[:k] += (x if col is None else torch.where(col, x.clamp(min=0), x)) + margin_pivot
    return e


def pending_surplus(forms, ids, e, device):

    p_sum = torch.zeros(len(ids), dtype=FLOAT64, device=device)
    for S in forms:
        p = torch.as_tensor(np.searchsorted(ids, S.ids), device=device)
        p_sum.index_add_(0, p, S.sur * exact_pow2(2 * (S.expo.to(INT64) - e[p].to(INT64))))
    return p_sum * SUM_FACTOR + UNDERFLOW_FLOOR


def _pass_range(start, index, length, end):
    lo = min(end, start + index * length)
    return lo, min(end, start + index * length + length)


class _Prefetch:





    def __init__(self, front, passes):
        self.f = front
        self.passes = passes
        self.i = 0
        size = 2 * max(rows * (c1 - c0) for (_, _, c0, c1, rows) in passes)
        self.bufs = [torch.empty(size, dtype=front.dtype, device=front.device)
                     for _ in range(min(2, len(passes)))]
        self._load(0)

    def _load(self, i):
        if i >= len(self.passes):
            return
        f = self.f
        a, c, c0, c1, rows = self.passes[i]
        f.s3.wait_stream(f.cur)
        with torch.cuda.stream(f.s3):
            Q = self.bufs[i & 1][:2 * rows * (c1 - c0)].view(2, rows, c1 - c0)
            Q.zero_()
            for C in f.addends:
                C.add_into(Q[0, :c - a], Q[1, :c - a], a, c, c0, c1, f.amax[a:], f.h1, f.h2, f.stage)
            ready = torch.cuda.Event()
            ready.record(f.s3)
        self.pending = (Q, ready)

    def next(self):
        Q, ready = self.pending
        self.i += 1
        self._load(self.i)
        self.f.cur.wait_event(ready)
        return Q


def _long(x, device):

    return torch.as_tensor(x, device=device).long()


def _flag_unless(device, ok):

    word = torch_flag(device)
    word |= torch.where(ok.all(), 0, 4).to(INT32)


def _tile_limits(lim, m):

    if not m:
        return None
    at = torch.arange(TILE_M - 1, round_up(m, TILE_M), TILE_M, device=lim.device).clamp_max(m - 1)
    return lim[at].contiguous()


def eliminate_front_packed(rank_set, buffer_pool, forms, ids, k, **options):


    buffer_pool.journal = []
    try:
        return PackedFront(rank_set, buffer_pool, forms, ids, k, **options).run()
    except (ArithmeticFault, torch.OutOfMemoryError):
        reset_flags(rank_set.device)
        for buf in list(buffer_pool.journal):
            buffer_pool.release(buf)
        raise
    finally:
        buffer_pool.journal = None


class PackedFront:



    def __init__(self, rank_set, buffer_pool, forms, ids, k, n_columns=0, bits=90, delta=1e-21, block=512, tile=None,
                 max_neg=10**9, margin_rows=1, margin_pivot=1, pass_rows_pivot=16384, mem_rows_x=16e9,
                 pass_rows_x=65536, pass_rows_schur=16384, pass_cols_schur=32768, panel_width=None,
                 host_factor=False, host_schur=False, vector_test=True, release_addends=True):
        self.cx = cx = forms[0].cx
        self.rank_set, self.buffer_pool, self.forms, self.ids, self.k = rank_set, buffer_pool, forms, ids, k
        self.n_columns, self.bits, self.delta, self.block = n_columns, bits, delta, block
        self.max_neg, self.margin_rows, self.margin_pivot = max_neg, margin_rows, margin_pivot
        self.pass_rows_pivot, self.mem_rows_x, self.pass_rows_x = pass_rows_pivot, mem_rows_x, pass_rows_x
        self.pass_rows_schur, self.pass_cols_schur = pass_rows_schur, pass_cols_schur
        self.host_factor, self.host_schur = host_factor, host_schur
        self.vector_test, self.release_addends = vector_test, release_addends
        self.device = device = rank_set.device
        self.dtype = dtype = torch.complex128 if cx else FLOAT64
        self.w = w = tile if tile else 8192 >> cx
        self.wp = wp = panel_width if panel_width else 8192 >> cx
        self.n = n = len(ids)
        self.G = rank_set.size
        self.planes = 3 * (cx + 1)
        require(w % block == 0 and pass_cols_schur % wp == 0 and wp % TILE_N == 0 and pass_rows_pivot >= w
                and 0 < k <= n and bits <= 92 and n_columns <= n - k,
                'tile sizes divide each other, 0 < k <= n, b <= 92')
        self.tile = TileElimination(cx, device, bits, block)
        self.residue_plan = self.tile.residue_plan
        self.F = FactorStore(rank_set, buffer_pool, cx, k, w, int(ids[0]), block)
        self.F.place(ids)
        self.F.allocate('A', host_factor)
        self.s1, self.s2, self.s3 = side_streams(device)
        self.cur = torch.cuda.current_stream(device)
        self.e = provisional_exponents(forms, ids, k, device, margin_pivot)
        rank_set.require_equal(self.e, 'the exponents of the front (every rank forms the same)')
        self.addends = [Addend(form, ids, self.F.own, self.e, device) for form in forms]
        self.h2 = torch.from_numpy(odd_hash(ids, 2)).to(device)
        self.h1 = torch.from_numpy(odd_hash(ids[self.F.own], 1)).to(device)
        self.pending = pending_surplus(forms, ids, self.e, device)
        self.r = torch.zeros(n, dtype=FLOAT64, device=device)
        self.spare_sums = torch.zeros(w, dtype=FLOAT64, device=device)
        self.amax = torch.zeros(n, dtype=INT64, device=device)
        self.q = torch.zeros(n, dtype=FLOAT64, device=device)
        self.stage = torch.empty(1 << 26, dtype=INT32, device=device)
        self.rounds = 1

        self.gen = torch.Generator(device=device)
        self.gen.manual_seed(int(ids[0]) + n)
        self.v = torch.zeros((2, n), dtype=dtype, device=device)
        self.v[0] = torch.randint(0, 2, (n,), generator=self.gen, device=device) * 2.0 - 1
        if cx:
            self.v[0] *= torch.where(torch.rand(n, generator=self.gen, device=device) < 0.5, 1 + 0j, 1j)
        self.y = torch.zeros_like(self.v)
        self.z = torch.zeros_like(self.v)

    def probe(self, H, L, pos, c0, sg, acc=None, sym=True):

        if not self.vector_test or H.shape[0] == 0:
            return
        if acc is None:
            acc = self.y
        c1 = c0 + H.shape[1]
        p = pos.long()
        vr = self.v[:, p].contiguous()
        matvec_check(H, L, vr, acc[:, c0:c1], sg, adjoint=True)
        if sym:
            t = torch.zeros_like(vr)
            matvec_check(H, L, self.v[:, c0:c1], t, sg)
            col = torch.where((c0 <= pos) & (pos < c1), pos - c0, -1).to(INT32)

            ensure_ok(_factor_lib().form_diag_probe(int(self.cx), ptr(H), ptr(L), i64(H.stride(0)), len(p), ptr(col),
                                                    ptr(vr[0]), ptr(vr[1]), ptr(t[0]), ptr(t[1]), f64(sg), stream()))
            s = acc[0, p] + t[0]
            bb = s - t[0]
            acc[1, p] += (t[0] - (s - bb)) + (acc[0, p] - bb) + t[1]
            acc[0, p] = s

    def diag_shift(self, H, L, pos, c0, val, sg):

        p = pos.long()
        rows = torch.nonzero((c0 <= p) & (p < c0 + H.shape[1])).flatten()
        if rows.numel():
            cols = p[rows] - c0
            d_hi = H[rows, cols].unsqueeze(1).contiguous()
            d_lo = L[rows, cols].unsqueeze(1).contiguous()
            vals = val[p[rows]].contiguous()
            ensure_ok(native().fk_diag_add(ptr(d_hi), ptr(d_lo), i64(self.cx + 1), len(rows), ptr(vals),
                                           f64(0.), f64(sg), stream()))
            H[rows, cols] = d_hi[:, 0]
            L[rows, cols] = d_lo[:, 0]

    def run(self):
        self.pivot_tiles()
        self.n2 = self.n - self.k
        self.n_neg = len(self.tile.neg)
        self.neg_d = _long(self.tile.neg, self.device)
        self.sg = torch.ones(self.k, dtype=FLOAT64, device=self.device)
        self.sg[self.neg_d] = -1.0
        self.X_neg = torch.zeros((2, self.n_columns, self.n_neg), dtype=self.dtype, device=self.device)
        if self.n_neg > self.max_neg:
            raise ArithmeticFault('number of negative pivots %d exceeds the bound' % self.n_neg, kind='count')
        self.S = None
        if self.n2 > 0:
            self.row_scales()
            self.rows_of_x()
            self.schur_complement()
        if self.vector_test:
            self.vector_check()
        return self.conclude()

    def _passes_of_chunk(self, J):
        F = self.F
        most = int(np.bincount(F.owner[J * self.w:self.k]).max())
        return -(-most // self.pass_rows_pivot)

    def pivot_tiles(self):

        F, w, k, cx, dev, dt = self.F, self.w, self.k, self.cx, self.device, self.dtype
        residue_plan, tile, rank_set, bits = self.residue_plan, self.tile, self.rank_set, self.bits
        n_chan = residue_plan.n_chan
        rows_max = min(self.pass_rows_pivot, round_up(max(F.n_pivot_own, 1), TILE_M))
        u8 = dict(dtype=torch.uint8, device=dev)
        self.acc_mem = torch.empty(n_chan * round_up(rows_max, TILE_M) * round_up(w, TILE_N), **u8)
        self.ra_mem = torch.empty(n_chan * round_up(rows_max, TILE_N) * w, **u8)
        self.rb_mem = torch.empty(n_chan * round_up(w, TILE_N) * w, **u8)
        host = any(not buf.is_cuda for buf in F.parts['A'])
        staging = torch.empty(rows_max * F.row_words(0) if host else 4, dtype=INT32, device=dev)
        shift = self.pending + self.delta
        n_passes = [self._passes_of_chunk(J) for J in range(F.n_chunks)]
        schedule = []
        for J in range(F.n_chunks):
            j0, j1 = J * w, min(k, J * w + w)
            per_rank = F.gather_map(j0, j1)[1]
            for ps in range(n_passes[J]):
                a, c = _pass_range(F.first_row('A', J), ps, self.pass_rows_pivot, F.n_pivot_own)
                schedule.append((a, c, j0, j1, max(per_rank, c - a)))
        prefetch = _Prefetch(self, schedule)
        for J in range(F.n_chunks):
            j0, j1 = J * w, min(k, J * w + w)
            wj = j1 - j0
            where, per_rank, _, count = F.gather_map(j0, j1)
            tile_f = None
            for ps in range(n_passes[J]):
                a, c = _pass_range(F.first_row('A', J), ps, self.pass_rows_pivot, F.n_pivot_own)
                m = c - a
                Q = prefetch.next()
                H, L = Q[0, :m], Q[1, :m]
                pos = F.own_d[a:c]
                lim = pos - j0 + 1

                self.diag_shift(H, L, pos, j0, shift, -1.0)
                self.probe(H, L, pos, j0, 1.0)
                if J > 0:

                    fb = RowFeed(F, [('g', 'A', cq, j0, j1) for cq in range(J)], self.s1)
                    fa = RowFeed(F, [('o', 'A', cq, a, c) for cq in range(J)], self.s2)
                    acc = ResidueSum(residue_plan, m, wj, self.acc_mem)
                    tile_lim = _tile_limits(lim, m)
                    for cq in range(J):
                        rb = tile.negate_columns(packed_residues(*fb.next(), residue_plan, cx, self.rb_mem), cq * w)
                        fb.done()
                        x = fa.next()
                        if m:
                            ra = packed_residues(*x, residue_plan, 0, self.ra_mem)
                        fa.done()
                        if m:
                            acc.accumulate(ra, rb, cq == 0, tile_lim)
                    if m:
                        acc.reconstruct(bits, -1.0, H, L, lim)
                done_rows = 0
                if tile_f is None:

                    if self.G == 1:
                        tile_f = Q[:, :wj].clone()
                    else:
                        tile_f = torch.empty((2, wj, wj), dtype=dt, device=dev)
                        for u in (0, 1):
                            gathered = torch.empty((self.G * per_rank, wj), dtype=dt, device=dev)
                            rank_set.gather_into(as_real_view(gathered), as_real_view(Q[u, :per_rank]))
                            tile_f[u] = gathered[_long(where, dev)]
                    qd = torch.zeros(wj, dtype=FLOAT64, device=dev)
                    kept = self.r[j0:j1] if rank_set.rank == 0 else self.spare_sums[:wj]
                    self.rounds = max(self.rounds, 1 + tile.eliminate(tile_f, None, j0, kept, None, None, qd, True))
                    if self.G > 1:
                        self._share_tile(tile_f, qd, j0, j1)
                    done_rows = count
                    pp = (pos[:count] - j0).long()
                    Q[:, :count] = tile_f[:, pp]
                    self.q[a:a + count] += qd[pp]
                if m > done_rows:

                    rl = torch.zeros(m - done_rows, dtype=FLOAT64, device=dev)
                    self.rounds = max(self.rounds, 1 + tile.eliminate(
                        tile_f, (H[done_rows:], L[done_rows:]), j0, None, rl, self.r[j0:j1],
                        self.q[a + done_rows:c], False))
                    self.r.index_add_(0, pos[done_rows:].long(), rl)
                if m:
                    self.probe(H, L, pos, j0, 1.0, self.z, False)
                    F.store('A', J, a, H, L, bits, staging)
            del Q, H, L, tile_f
        del prefetch
        _flag_unless(dev, self.q * SUM_FACTOR <= 4.0 ** bits)
        rank_set.check_flags()

    def _share_tile(self, Dd, qd, j0, j1):

        group = self.rank_set.group
        root = dist.get_global_rank(group, 0) if group is not None else 0
        dist.broadcast(as_real_view(Dd), root, group)
        dist.broadcast(qd, root, group)
        neg = self.tile.neg
        signs = np.zeros(j1 - j0, dtype=np.int64)
        signs[neg[neg >= j0] - j0] = 1
        self.rank_set.require_equal(torch.from_numpy(signs).to(self.device), 'the signs of the diagonal block')

    def row_scales(self):

        F, w, k, dev, dt, block = self.F, self.w, self.k, self.device, self.dtype, self.block
        W = torch.randn((k, 32), dtype=dt, generator=self.gen, device=dev)
        chunk = torch.empty((w, w), dtype=dt, device=dev)
        sg = self.sg
        for J in range(F.n_chunks - 1, -1, -1):
            j0, j1 = J * w, min(k, J * w + w)
            a0 = int(np.searchsorted(F.own, j1))
            below = [('o', 'A', J, a, min(F.n_pivot_own, a + w)) for a in range(a0, F.n_pivot_own, w)]
            feed = RowFeed(F, below + [('g', 'A', J, j0, j1)], self.s1)
            acc = torch.zeros((j1 - j0, 32), dtype=dt, device=dev)
            for req in below:
                src, rs, pw, _, M, width = feed.next()
                unpack_rows(src, rs, pw, M, width, chunk, None, self.bits, 0)
                feed.done()
                acc += chunk[:M, :width].mH @ W[F.own_d[req[3]:req[4]].long()]
            if self.G > 1:
                self.rank_set.reduce_sum(as_real_view(acc))
            src, rs, pw, where, M, width = feed.next()
            unpack_rows(src, rs, pw, M, width, chunk, None, self.bits, 0, src_rows=where)
            feed.done()
            W[j0:j1] -= acc

            for off in range((width - 1) // block * block, -1, -block):
                off1 = min(width, off + block)
                W[j0 + off:j0 + off1] = self.tile.inverses[j0 + off][0].mH @ (
                    W[j0 + off:j0 + off1] * sg[j0 + off:j0 + off1, None])
                if off > 0:
                    W[j0:j0 + off] -= chunk[off:off1, :off].mH @ W[j0 + off:j0 + off1]
        self.W = W

    def rows_of_x(self):

        F, w, k, n, cx, dev, dt = self.F, self.w, self.k, self.n, self.cx, self.device, self.dtype
        residue_plan, tile, rank_set, bits = self.residue_plan, self.tile, self.rank_set, self.bits
        mk, mo = F.n_pivot_own, len(F.own)
        F.allocate('B', self.host_factor)
        per_rank = int(np.bincount(F.owner[k:]).max())
        rows = int(min(max(TILE_N, self.pass_rows_x // TILE_N * TILE_N),
                       max(TILE_N, self.mem_rows_x // (32 * (cx + 1) * k) // TILE_N * TILE_N),
                       round_up(max(1, per_rank), TILE_N)))
        self.acc_mem = self.ra_mem = None
        self.acc_mem = torch.empty(residue_plan.n_chan * rows * round_up(min(w, k), TILE_N), dtype=torch.uint8, device=dev)
        e_rows = torch.zeros(self.n, dtype=INT32, device=dev)
        tile_f = torch.empty((2, w, w), dtype=dt, device=dev)
        host = any(not buf.is_cuda for buf in F.parts['B'])
        staging = torch.empty(rows * F.row_words(0) if host else 4, dtype=INT32, device=dev)
        n_pass = -(-per_rank // rows)
        rows = min(rows, round_up(-(-per_rank // n_pass), TILE_N))
        ranges = [_pass_range(mk, ps, rows, mo) for ps in range(n_pass)]
        prefetch = _Prefetch(self, [(a, c, 0, k, c - a) for a, c in ranges])
        for a, c in ranges:
            m = c - a
            Q = prefetch.next()
            x_hi, x_lo = Q[0], Q[1]
            pos = F.own_d[a:c]
            feed = RowFeed(F, [('g', 'A', cq, J * w, min(k, J * w + w))
                               for J in range(F.n_chunks) for cq in range(J + 1)], self.s1)
            if m:

                e2 = torch.clamp_min(pow2_exponent(torch.linalg.vector_norm(x_hi @ self.W, dim=1) / 32 ** 0.5)
                                     + self.margin_rows, 0)
                e_rows[pos.long()] = e2
                scale_pow2(x_hi, x_lo, -e2, None)
                self.amax[a:c] = (self.amax[a:c].view(FLOAT64) * exact_pow2((-e2).long())).view(INT64)
                self.probe(x_hi, x_lo, pos, 0, 1.0)
                rl = torch.zeros(m, dtype=FLOAT64, device=dev)
            for J in range(F.n_chunks):
                j0, j1 = J * w, min(k, J * w + w)
                acc = ResidueSum(residue_plan, m, j1 - j0, self.acc_mem) if m else None
                for cq in range(J):
                    x = feed.next()
                    if m:
                        rb = tile.negate_columns(packed_residues(*x, residue_plan, cx, self.rb_mem), cq * w)
                    feed.done()
                    if m:
                        acc.accumulate(tile.residues_of(x_hi[:, cq * w:cq * w + w], x_lo[:, cq * w:cq * w + w]),
                                       rb, cq == 0)
                src, rs, pw, where, M, K = feed.next()
                if m:
                    if J > 0:
                        acc.reconstruct(bits, -1.0, x_hi[:, j0:j1], x_lo[:, j0:j1])
                    unpack_rows(src, rs, pw, M, K, tile_f[0], tile_f[1], bits, 0, src_rows=where)
                feed.done()
                if m:
                    self.rounds = max(self.rounds, 1 + tile.eliminate(
                        tile_f[:, :M, :K], (x_hi[:, j0:j1], x_lo[:, j0:j1]), j0, None, rl, self.r[j0:j1],
                        self.q[a:c], False))
            if m:
                self.r.index_add_(0, pos.long(), rl)
                self.probe(x_hi, x_lo, pos, 0, 1.0, self.z, False)
                if self.n_neg and self.n_columns:
                    first = n - self.n_columns
                    i = torch.nonzero(pos >= first).flatten()
                    self.X_neg[:, (pos[i] - first).long()] = Q[:, i][:, :, self.neg_d]
                for cq in range(F.n_chunks):
                    F.store('B', cq, a, x_hi[:, cq * w:cq * w + w], x_lo[:, cq * w:cq * w + w], bits, staging)
            del Q, x_hi, x_lo, feed
        del tile_f, staging, prefetch
        self.acc_mem = self.W = None
        rank_set.reduce_sum(e_rows)
        self.e = self.e + e_rows
        rank_set.require_equal(self.e, 'the final exponents of the front (every rank forms the same)')
        for addend in self.addends:
            addend.set_units(self.e)
        self.pending = pending_surplus(self.forms, self.ids, self.e, dev)
        _flag_unless(dev, self.q[:mo] * SUM_FACTOR <= 4.0 ** bits)
        rank_set.check_flags()

    def schur_complement(self):

        F, w, k, n, cx, dev, dt = self.F, self.w, self.k, self.n, self.cx, self.device, self.dtype
        residue_plan, tile, rank_set, bits, planes, wp = self.residue_plan, self.tile, self.rank_set, self.bits, self.planes, self.wp
        mk, mo, n2 = F.n_pivot_own, len(F.own), self.n2
        S = StoredForm()
        S.layout(rank_set, self.ids[k:], cx, wp)
        S.panels = [self.buffer_pool.take((len(S.own) - S.first_own[pn]) * planes * S.words[pn], self.host_schur)
                    for pn in range(len(S.words))]
        entries = round_up(self.pass_rows_schur, TILE_M) * self.pass_cols_schur
        passes = []
        q0 = 0
        while q0 < n2:
            per_rank = int(np.bincount(F.owner[k + q0:]).max())
            n_pass = -(-per_rank // self.pass_rows_schur)
            t = round_up(-(-per_rank // n_pass), TILE_M)
            q1 = min(n2, q0 + max(wp, entries // t // wp * wp))
            start = mk + int(np.searchsorted(S.own, q0))
            passes += [(q0, q1) + tuple(_pass_range(start, ps, t, mo)) for ps in range(n_pass)]
            q0 = q1
        entries = max(round_up(max(c - a, 1), TILE_M) * round_up(q1 - q0, TILE_N) for q0, q1, a, c in passes)
        rows_max = max(max(c - a, 1) for q0, q1, a, c in passes)
        cols = min(round_up(n2, TILE_N), 16384)
        inner = round_up(min(k, w), TILE_K)
        u8 = dict(dtype=torch.uint8, device=dev)
        self.rb_mem = None
        acc_mem = torch.empty(residue_plan.n_chan * entries, **u8)
        ra_mem = torch.empty(residue_plan.n_chan * round_up(rows_max, TILE_N) * inner, **u8)
        rb_mem = torch.empty(residue_plan.n_chan * cols * inner, **u8)
        buffer = torch.empty(2 * entries, dtype=dt, device=dev)
        host = any(not panel.is_cuda for panel in S.panels)
        out = torch.empty(entries * planes if host else 4, dtype=INT32, device=dev)
        fb = RowFeed(F, [('g', 'B', cq, k + x, k + min(q1, x + cols))
                         for q0, q1, a, c in passes for cq in range(F.n_chunks) for x in range(q0, q1, cols)], self.s1)
        fa = RowFeed(F, [('o', 'B', cq, a, c) for q0, q1, a, c in passes for cq in range(F.n_chunks)], self.s2)
        schur_checksum = torch.zeros(1, dtype=INT64, device=dev)
        g1 = torch.from_numpy(odd_hash(self.ids[F.own], 1)).to(dev)
        g2 = torch.from_numpy(odd_hash(self.ids, 2)).to(dev)
        rowmax = torch.zeros(n, dtype=FLOAT64, device=dev)
        diag_s = torch.zeros(n, dtype=FLOAT64, device=dev)
        amax2 = torch.zeros(n, dtype=INT64, device=dev)
        cur, s3 = self.cur, self.s3
        s3.wait_stream(cur)
        packed_before = None
        copies = []
        quota = [0]

        def flush_out(fraction=1.0):
            for _ in range(min(len(copies), max(1, int(fraction * quota[0] + 1)))):
                dst, src = copies.pop(0)
                dst.copy_(src, non_blocking=True)

        for q0, q1, a, c in passes:
            m, wq = c - a, q1 - q0
            Q = buffer[:2 * m * wq].view(2, m, wq)
            H, L = Q[0], Q[1]
            pos = F.own_d[a:c]
            lim = pos - (k + q0) + 1
            acc = ResidueSum(residue_plan, m, wq, acc_mem) if m else None
            tile_lim = _tile_limits(lim, m)

            with torch.cuda.stream(s3):
                if packed_before is not None:
                    s3.wait_event(packed_before)
                Q.zero_()
                if m:
                    for addend in self.addends:
                        addend.add_into(H, L, a, c, k + q0, k + q1, amax2[a:], self.h1, self.h2, self.stage)
                assembled = torch.cuda.Event()
                assembled.record(s3)
            quota[0] = len(copies)
            for cq in range(F.n_chunks):
                if copies:
                    s3.wait_stream(cur)
                    with torch.cuda.stream(s3):
                        flush_out(1.25 / F.n_chunks if cq < F.n_chunks - 1 else 1.0)
                x = fa.next()
                if m:
                    ra = packed_residues(*x, residue_plan, 0, ra_mem)
                fa.done()
                for x0 in range(q0, q1, cols):
                    x = fb.next()
                    if m:
                        rb = tile.negate_columns(packed_residues(*x, residue_plan, cx, rb_mem), cq * w)
                    fb.done()
                    if m:
                        acc.accumulate(ra, rb, cq == 0, tile_lim, x0 - q0)
            operands_done = torch.cuda.Event()
            operands_done.record(s3)
            cur.wait_event(assembled)
            if m:
                self.diag_shift(H, L, pos, k + q0, self.pending, -1.0)
                self.probe(H, L, pos, k + q0, 1.0)
                acc.reconstruct(bits, -1.0, H, L, lim)
                self.probe(H, L, pos, k + q0, -1.0)

                Hr = as_real_view(H).reshape(m, -1)
                p = pos.long()
                rowmax[p] = torch.maximum(rowmax[p], torch.linalg.vector_norm(Hr, float('inf'), dim=1))
                colmax = torch.linalg.vector_norm(Hr, float('inf'), dim=0).view(wq, -1).amax(1)
                rowmax[k + q0:k + q1] = torch.maximum(rowmax[k + q0:k + q1], colmax)
                i = torch.nonzero((k + q0 <= p) & (p < k + q1)).flatten()
                diag_s[p[i]] = H[i, p[i] - k - q0].real
            cur.wait_event(operands_done)
            o = 0
            for pn in range(q0 // wp, -(-q1 // wp)):
                c0, c1 = int(S.edges[pn]), int(S.edges[pn + 1])
                pw = S.words[pn]
                r0 = max(a, mk + S.first_own[pn])
                n_rows = c - r0
                if n_rows <= 0:
                    continue
                panel = S.panels[pn]
                size = n_rows * planes * pw
                begin = (r0 - mk - S.first_own[pn]) * planes * pw
                dst = panel[begin:begin + size]
                if panel.is_cuda:
                    target = dst
                else:
                    target = out[o:o + size]
                    o += size
                    copies += [(dst[s:s + (1 << 25)], target[s:s + (1 << 25)]) for s in range(0, size, 1 << 25)]
                pack_rows(H[r0 - a:, c0 - q0:c1 - q0], L[r0 - a:, c0 - q0:c1 - q0], target, planes * pw, pw,
                          GRID_BITS, RANGE_BITS, 0, lim=lim[r0 - a:], lim0=c0 - q0,
                          row_hash=g1[r0:], col_hash=g2[k + c0:], checksum=schur_checksum)
            packed_before = torch.cuda.Event()
            packed_before.record(cur)
        with torch.cuda.stream(s3):
            s3.wait_event(packed_before)
            quota[0] = len(copies)
            flush_out()
        cur.wait_stream(s3)
        self.amax = torch.maximum(self.amax, amax2)
        self.S, self.rowmax, self.diag_s, self.checksum_s = S, rowmax, diag_s, schur_checksum

    def vector_check(self):

        F, w, dev, dt, rank_set = self.F, self.w, self.device, self.dtype, self.rank_set
        mk, mo = F.n_pivot_own, len(F.own)
        back = pair_sum_over_ranks(rank_set, self.z)
        back[:, :self.k] *= self.sg
        chunk = torch.empty((2, 4096, w), dtype=dt, device=dev)
        requests = [('o', part, cq, a, min(end, a + 4096))
                    for cq in range(F.n_chunks) for part, end in (('A', mk), ('B', mo))
                    for a in range(F.first_row(part, cq), end, 4096)]
        feed = RowFeed(F, requests, self.s1)
        t = torch.zeros((2, mo), dtype=dt, device=dev)
        for req in requests:
            src, rs, pw, _, n_r, n_c = feed.next()
            unpack_rows(src, rs, pw, n_r, n_c, chunk[0], chunk[1], self.bits, 0)
            feed.done()
            matvec_check(chunk[0, :n_r, :n_c], chunk[1, :n_r, :n_c], back[:, req[2] * w:], t[:, req[3]:], -1.0)
        y, p = self.y, F.own_d.long()
        s = y[0, p] + t[0]
        bb = s - t[0]
        y[1, p] += (t[0] - (s - bb)) + (y[0, p] - bb) + t[1]
        y[0, p] = s
        self.y = pair_sum_over_ranks(rank_set, y)

    def conclude(self):

        F, k, n, cx, dev, rank_set = self.F, self.k, self.n, self.cx, self.device, self.rank_set
        mo = len(F.own)
        _flag_unless(dev, (self.q[:mo] * SUM_FACTOR <= 4.0 ** self.bits).all()
                     & (self.amax[:mo].view(FLOAT64) <= 8 * (cx + 1)).all())
        r_all = rank_set.reduce_sum(self.r)[:n]
        rounds_total = self.rounds + len(self.forms) + 1
        apriori = torch.full((n,), 2.0 ** -104 * rounds_total * 10 * (cx + 1) * n, dtype=FLOAT64, device=dev)
        sur = (r_all * (1 + 2.0 ** -51) + apriori) * SUM_FACTOR
        if self.vector_test:
            vt = float(((self.y[0] + self.y[1]).abs() / (sur + n * 2.0 ** -98)).max())
        else:
            vt = 0
        for addend in self.addends:
            if int(rank_set.reduce_sum(addend.checksum_acc)) != addend.form.checksum:
                raise ArithmeticFault('checksum of an addend differs from its stored value', kind='checksum')
        rank_set.check_flags()
        if not (bool((sur[:k] < self.delta).all()) and bool(torch.isfinite(sur).all())):
            raise ArithmeticFault('surplus %.2e not below the shift %.2e' % (float(sur[:k].max()), self.delta),
                                  kind='surplus')
        if not vt <= 1:
            raise ArithmeticFault('vector test %.2e exceeds 1' % vt, kind='vector_test')
        S = self.S
        if self.n2 > 0:
            n2 = self.n2
            S.expo = self.e[k:].clone()
            S.sur = (sur[k:] + n2 * (cx + 1) * 2.0 ** -GRID_BITS) * SUM_FACTOR
            S.diag = rank_set.reduce_sum(self.diag_s)[k:].clone()
            S.checksum = int(rank_set.reduce_sum(self.checksum_s))
            rowmax = self.rowmax
            if self.G > 1:
                dist.all_reduce(rowmax, dist.ReduceOp.MAX, rank_set.group)
            S.rowmax = rowmax[k:] * (cx + 1) * (1 + 2.0 ** -40) + 2.0 ** -92 * (rowmax[k:] > 0)
        torch.cuda.synchronize()
        F.release()
        if self.release_addends:
            for form in self.forms:
                form.free(self.buffer_pool)
        if self.X_neg.numel():
            rank_set.reduce_sum(as_real_view(self.X_neg))
        tile = self.tile
        return S, FrontReport(n=n, k=k, rounds=self.rounds, vector_test=vt, resid1=float(r_all[:k].max()),
                              sur=float(sur.max()), n_neg=self.n_neg, neg=tile.neg,
                              mag=np.array(tile.mag) * 4.0 ** self.margin_pivot, X_neg=self.X_neg,
                              e_neg=self.e[n - self.n_columns:].clone(), expo=self.e)


def eliminate_front_dense(mat_hi, mat_lo, k, bits=90, delta=1e-21, block=512, n_add=2, margin_rows=1, margin_pivot=1,
                          vector_test=True, restore_units=True, max_neg=10**9, keep_F_neg=False, assembly_term=None,
                          columns=None):



    k = int(k)
    n = mat_hi.shape[0]
    n2 = n - k
    cx = mat_hi.is_complex()
    device, dtype = mat_hi.device, mat_hi.dtype
    require(mat_hi.shape == mat_lo.shape == (n, n) and mat_hi.stride() == mat_lo.stride() and mat_hi.stride(1) == 1
            and 0 < k <= min(n, 65536), 'a square pair with unit column stride and 0 < k <= min(n, 65536)')
    if cx:
        require(not bool((mat_hi.diagonal().imag != 0).any()) and not bool((mat_lo.diagonal().imag != 0).any()),
                'the diagonal is real')
    tile = TileElimination(cx, device, bits, block)

    e = pow2_exponent(torch.sqrt(mat_hi.diagonal().real.abs()) * (1 + 2.0 ** -9))
    if columns is not None:
        e = torch.where(columns, e.clamp_min(0), e)
    e[:k] += margin_pivot
    if assembly_term is not None:
        e[k:].clamp_(min=0)
    scale_pow2(mat_hi, mat_lo, -e, -e, True)
    r, r0, q = torch.zeros((3, n), dtype=FLOAT64, device=device)
    gen = torch.Generator(device=device)
    gen.manual_seed(n + k)
    for j in range(0, k, block):
        mat_hi[j:j + block, j:min(k, j + block)].tril_()
        mat_lo[j:j + block, j:min(k, j + block)].tril_()
    add_to_diagonal(mat_hi[:k, :k], mat_lo[:k, :k], delta, -1.0)
    abs_sums(mat_hi[:k, :k], mat_lo[:k, :k], r0[:k], r0[:k], diag=0)
    if vector_test:
        probe = torch.zeros((2, n), dtype=dtype, device=device)
        probe[0] = torch.randint(0, 2, (n,), generator=gen, device=device) * 2.0 - 1
        resid = torch.zeros_like(probe)
        if cx:
            probe[0] *= torch.where(torch.rand(n, generator=gen, device=device) < 0.5, 1 + 0j, 1j)
        matvec_check(mat_hi[:k, :k], mat_lo[:k, :k], probe, resid, diag=0)
        matvec_check(mat_hi[:k, :k], mat_lo[:k, :k], probe, resid, adjoint=True, diag=1)
    D = (mat_hi[:k, :k], mat_lo[:k, :k])
    rounds = tile.eliminate(D, None, 0, r[:k], None, None, q[:k], True)
    neg_d = _long(tile.neg, device)
    signs = torch.ones(k, dtype=FLOAT64, device=device)
    signs[neg_d] = -1.0
    e2 = None
    if len(tile.neg) > max_neg:
        raise ArithmeticFault('number of negative pivots %d exceeds the bound' % len(tile.neg), kind='count')
    if n2 > 0:

        W = torch.randn((k, 32), dtype=dtype, generator=gen, device=device)
        for c_lo in range((k - 1) // block * block, -1, -block):
            c_hi = min(k, c_lo + block)
            W[c_lo:c_hi] = tile.inverses[c_lo][0].mH @ (W[c_lo:c_hi] * signs[c_lo:c_hi, None])
            if c_lo > 0:
                W[:c_lo] -= mat_hi[c_lo:c_hi, :c_lo].mH @ W[c_lo:c_hi]

        est = (mat_hi[k:, :k] @ W).norm(dim=1) / 32 ** 0.5
        e2 = pow2_exponent(est) + margin_rows
        free = (mat_hi.diagonal().real[k:] == 0) & (est > 0)
        if assembly_term is not None:
            free.fill_(False)
        e2 = torch.where(free, e2, e2.clamp_min(0))
        scale_pow2(mat_hi[k:, :k], mat_lo[k:, :k], -e2, None)
        scale_pow2(mat_hi[k:, k:], mat_lo[k:, k:], -e2, -e2, True)
        e[k:] += e2
        abs_sums(mat_hi[k:, :k], mat_lo[k:, :k], r0[k:], r0[:k])
        abs_sums(mat_hi[k:, k:], mat_lo[k:, k:], r0[k:], r0[k:], diag=0)
        if vector_test:
            matvec_check(mat_hi[k:], mat_lo[k:], probe, resid[:, k:], diag=k)
            matvec_check(mat_hi[k:, :k], mat_lo[k:, :k], probe[:, k:], resid, adjoint=True)
            matvec_check(mat_hi[k:, k:], mat_lo[k:, k:], probe[:, k:], resid[:, k:], adjoint=True, diag=1)
        for a in range(k, n, 32768):
            c = min(n, a + 32768)
            rounds = max(rounds, tile.eliminate(D, (mat_hi[a:c, :k], mat_lo[a:c, :k]), 0, None, r[a:c], r[:k],
                                                q[a:c], False))
        rounds = max(rounds, _dense_schur(tile, mat_hi, mat_lo, k, n, cx))
    if vector_test:

        back = torch.zeros_like(probe)
        for j in range(0, k, block):
            c_hi = min(k, j + block)
            matvec_check(mat_hi[j:c_hi, j:c_hi], mat_lo[j:c_hi, j:c_hi], probe[:, j:], back[:, j:], adjoint=True)
        for j in range(0, k, block):
            c_hi = min(k, j + block)
            if c_hi < n:
                matvec_check(mat_hi[c_hi:, j:c_hi], mat_lo[c_hi:, j:c_hi], probe[:, c_hi:], back[:, j:], adjoint=True)
        back[:, :k] *= signs
        for j in range(0, k, block):
            c_hi = min(k, j + block)
            matvec_check(mat_hi[j:c_hi, :c_hi], mat_lo[j:c_hi, :c_hi], back, resid[:, j:], -1.0)
        if n2:
            matvec_check(mat_hi[k:, :k], mat_lo[k:, :k], back, resid[:, k:], -1.0)
            matvec_check(mat_hi[k:, k:], mat_lo[k:, k:], probe[:, k:], resid[:, k:], -1.0, diag=0)
            matvec_check(mat_hi[k:, k:], mat_lo[k:, k:], probe[:, k:], resid[:, k:], -1.0, adjoint=True, diag=1)
    _flag_unless(device, q * SUM_FACTOR <= 4.0 ** bits)
    eta = 2.0 ** -104 * (rounds + 2 * n_add)
    sur = r * (1 + 2.0 ** -51) + eta * (r0 + (rounds + 1) * n)
    if assembly_term is not None:
        a_row, n_addends = assembly_term
        u = exact_pow2((-e).long())
        sur = sur + 2.0 ** -104 * n_addends * u * (a_row * u.sum() + (a_row * u).sum()) * SUM_FACTOR + UNDERFLOW_FLOOR
    sur = sur * SUM_FACTOR
    vt = float(((resid[0] + resid[1]).abs() / (sur + n * 2.0 ** -98)).max()) if vector_test else 0
    F_neg = None
    if keep_F_neg:
        F_neg = torch.stack((mat_hi[:, neg_d], mat_lo[:, neg_d]))
        above = torch.arange(n, device=device)[:, None] < (neg_d // block * block)[None, :]
        F_neg.masked_fill_(above, 0)
    report = FrontReport(n=n, k=k, rounds=rounds, vector_test=vt, resid1=float(r[:k].max()), n_neg=len(tile.neg),
                         neg=tile.neg, mag=np.array(tile.mag) * 4.0 ** margin_pivot, expo=e, expo2=e2, sur=sur,
                         delta=delta, F_neg=F_neg, growth=float(torch.sqrt(q.max()) * 2.0 ** -bits))
    raise_if_fault()
    if not (bool((sur[:k] < delta).all()) and bool(torch.isfinite(sur).all())):
        raise ArithmeticFault('surplus %.2e not below the shift %.2e' % (float(sur[:k].max()), delta), kind='surplus')
    if not vt <= 1:
        raise ArithmeticFault('vector test %.2e exceeds 1' % vt, kind='vector_test')
    if n2:
        add_to_diagonal(mat_hi[k:, k:], mat_lo[k:, k:], sur[k:].contiguous(), -1.0)
        if restore_units:
            scale_pow2(mat_hi[k:, k:], mat_lo[k:, k:], e[k:].contiguous(), e[k:].contiguous(), True)
        raise_if_fault()
    return report


def _dense_schur(tile, mat_hi, mat_lo, k, n, cx):

    residue_plan = tile.residue_plan
    n2 = n - k
    kc = max(tile.block, min(k, int(6e9 / (residue_plan.n_chan * n2)) // 128 * 128))
    tm, tn = SUPER_TILE
    tn = tn // (1 + cx)
    chunks = 0
    for in0 in range(0, k, kc):
        in1 = min(k, in0 + kc)
        chunks += 1
        for j in range(k, n, 32768):
            col_end = min(n, j + 32768)
            rb = tile.residues_of(mat_hi[j:col_end, in0:in1], mat_lo[j:col_end, in0:in1], in0)
            for a in range(j, n, tm):
                c = min(n, a + tm)
                ra = tile.residues_of(mat_hi[a:c, in0:in1], mat_lo[a:c, in0:in1])
                for c_lo in range(j, min(col_end, c), tn):
                    c_hi = min(col_end, c_lo + tn, c)
                    tri = (a - c_lo) if c_hi - 1 > a else None
                    buf, Mp, Np = modular_tile(ra, rb, 0, c - a, c_lo - j, c_hi - j, tri)
                    t_hi, t_lo = mat_hi[a:c, c_lo:c_hi], mat_lo[a:c, c_lo:c_hi]
                    crt_tile(buf, Mp, Np, ra, rb, 0, c - a, c_lo - j, c_hi - j, -1.0, t_hi, t_lo, t_hi, t_lo, None, tri)
    return chunks

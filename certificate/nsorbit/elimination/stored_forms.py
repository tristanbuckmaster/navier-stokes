














import ctypes
import os
import threading
from concurrent.futures import ThreadPoolExecutor

import numpy
import torch
import torch.distributed as dist
import triton
import triton.language as tl
from triton.tools.tensor_descriptor import TensorDescriptor

from nsorbit.arith.build import compile_source
from nsorbit.arith.checks import require
from nsorbit.arith.front import SUM_FACTOR, pow2_exponent, scale_pow2
from nsorbit.arith.residue_product import (
    K_BLOCK_MAX, TILE_K, TILE_M, TILE_N, ArithmeticFault, RowIntegers, as_real_view, ensure_ok,
    exact_pow2, f64, fault_word, i64, ptr, raise_if_fault, stream,
)
from nsorbit.elimination.transport import pinned_host_buffer

REAL = torch.float64
INT32 = torch.int32
INT64 = torch.int64

UNDERFLOW_FLOOR = 2.0 ** -900
GRID_BITS = 92
RANGE_BITS = 94
OWNER_BLOCK = 32



COLUMN_RULE = [2 ** 62, 0]


_W0 = 0x9E3779B97F4A7C15
_W1 = 0xC2B2AE3D27D4EB4F
_W2 = 0x165667B19E3779F9
_WI = 0xD6E8FEB86659FD93
_MOD = 2 ** 64
_MIX = ((30, 0xBF58476D1CE4E5B9), (27, 0x94D049BB133111EB), (31, None))


def odd_hash(x, seed):

    z = numpy.asarray(x).astype(numpy.uint64)
    with numpy.errstate(over='ignore'):
        z = (z + numpy.uint64(seed)) * numpy.uint64(_W0)
        for shift, mult in _MIX:
            z = z ^ (z >> numpy.uint64(shift))
            if mult is not None:
                z = z * numpy.uint64(mult)
    return (z | numpy.uint64(1)).view(numpy.int64)


def column_mask(ids, device):
    rule = COLUMN_RULE[0]
    if isinstance(rule, numpy.ndarray):
        mask = rule[ids]
    else:
        mask = ids >= rule
    if not mask.any():
        return None
    return torch.as_tensor(mask, device=device)


def raised_exponents(e, rowmax, col):

    if col is not None and bool((col & (rowmax > 2)).any()):
        return e + torch.where(col, pow2_exponent(rowmax) - 1, 0).clamp(min=0).to(e.dtype)
    return e + ((pow2_exponent(rowmax) + 1) // 2).clamp(min=0)


def torch_flag(device):
    fault_word(device)
    return fault_word(device, 'torch')


def reset_flags(device):
    torch.cuda.synchronize()
    fault_word(device).zero_()
    torch_flag(device).zero_()


def round_up(x, m):
    return -((-int(x)) // m) * m


class Ranks:


    def __init__(self, group=None, single=False):
        self.group = group
        if single or not dist.is_initialized():
            self.size = 1
        else:
            self.size = dist.get_world_size(group)
        self.rank = 0 if self.size == 1 else dist.get_rank(group)
        self.device = torch.device('cuda', torch.cuda.current_device())

    def owner_of(self, ids):
        return (ids // OWNER_BLOCK) % self.size

    def reduce_sum(self, t):
        if self.size > 1:
            dist.all_reduce(t, group=self.group)
        return t

    def gather_into(self, out, t):
        dist.all_gather_into_tensor(out, t, group=self.group)
        return out

    def require_equal(self, t, what):
        if self.size > 1:
            both = torch.cat([t, -t])
            dist.all_reduce(both, op=dist.ReduceOp.MAX, group=self.group)
            m = len(t)
            if not bool((both[:m] == -both[m:]).all()):
                raise ArithmeticFault('the ranks hold different values of ' + what, kind='ranks')

    def check_flags(self):
        if self.size > 1:
            word = torch_flag(self.device)
            word |= fault_word(self.device)
            dist.all_reduce(word, op=dist.ReduceOp.MAX, group=self.group)
        raise_if_fault()


class Arena:


    journal = None
    when_full = None

    def __init__(self, device, device_budget, host_budget):
        self.device = device
        self.device_budget = device_budget
        self.device_used = 0
        if host_budget:
            nbytes = int(host_budget) // 4096 * 4096
            self.host_words = pinned_host_buffer(nbytes).view(INT32)
            self.free_runs = [(0, len(self.host_words))]
        else:
            self.host_words = None
            self.free_runs = []
        self.peak = 0
        self.host_used = 0

    def take(self, n, host=False):
        t = self._take(n, host)
        if isinstance(self.journal, list):
            self.journal.append(t)
        return t

    def _take(self, n, host):
        n = max(int(n), 4)
        if not host and self.device_used + 4 * n <= self.device_budget:
            self.device_used += 4 * n
            t = torch.empty(n, dtype=INT32, device=self.device)
            t.host_run = None
            return t
        length = round_up(n, 1024)
        for k, (start, size) in enumerate(self.free_runs):
            if size >= length:
                self.free_runs[k] = (start + length, size - length)
                t = self.host_words[start:start + n]
                t.host_run = (start, length)
                self.host_used += 4 * length
                self.peak = max(self.peak, self.host_used)
                return t
        if self.when_full is not None and self.when_full():
            return self._take(n, True)
        raise MemoryError('host arena full: %d bytes asked, %d taken' % (4 * n, self.host_used))

    def move_to_host(self, form):
        if form.panels is None:
            return
        for p, t in enumerate(form.panels):
            if t is None or t.host_run is not None:
                continue
            h = self._take(len(t), True)
            h.copy_(t)
            self.release(t)
            form.panels[p] = h

    def release(self, t):
        if isinstance(self.journal, list):
            self.journal = [u for u in self.journal if u is not t]
        if t.host_run is None:
            self.device_used -= 4 * len(t)
            return
        self.host_used -= 4 * t.host_run[1]
        merged = []
        for start, size in sorted(self.free_runs + [t.host_run], key=lambda r: r[0]):
            if size == 0:
                continue
            if merged and merged[-1][0] + merged[-1][1] == start:
                merged[-1] = (merged[-1][0], merged[-1][1] + size)
            else:
                merged.append((start, size))
        self.free_runs = merged


class StoredForm:


    def __init__(self):
        self.file = None
        self.panels = None

    def layout(self, procs, ids, cx, panel_width, edges=None):
        self.procs = procs
        self.ids = ids
        self.cx = cx
        self.n = len(ids)
        self.planes = 3 * (cx + 1)
        self.own = numpy.nonzero(procs.owner_of(ids) == procs.rank)[0]
        if edges is None:
            self.edges = numpy.append(numpy.arange(0, self.n, panel_width), self.n)
        else:
            self.edges = numpy.asarray(edges)
        self.file = None
        self.panels = [None] * (len(self.edges) - 1)
        self.first_own = numpy.searchsorted(self.own, self.edges[:-1], side='left')
        self.words = [round_up(self.edges[p + 1] - self.edges[p], 4) for p in range(len(self.edges) - 1)]
        return self

    def free(self, buffers):
        for t in self.panels:
            if t is not None:
                buffers.release(t)
        self.panels = None


_lib_lock = threading.Lock()
_lib_cache = [None]


def _factor_lib():
    with _lib_lock:
        if _lib_cache[0] is None:
            here = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kernels')
            _lib_cache[0] = compile_source('#include "factor.cu"\n', include_dirs=[here])
        return _lib_cache[0]


def _ld(t, cx):

    return i64(t.stride(0) * (cx + 1))


def pack_rows(H, L, out, row_words, words, s, rb, exact, rows=None, M=None, lim=None, lim0=0, tail=-1,
              key=None, row_hash=None, col_hash=None, checksum=None):

    cx = 1 if H.is_complex() else 0
    require(H.stride() == L.stride() and (H.shape[1] <= 1 or H.stride(1) == 1), 'pair with rows of unit stride')
    n_rows = H.shape[0] if M is None else M
    ensure_ok(_factor_lib().form_pack_rows(
        cx, ptr(H), ptr(L), _ld(H, cx), n_rows, H.shape[1], words, s, rb, int(exact), ptr(rows), ptr(lim), lim0,
        ptr(out), i64(row_words), words, tail, ptr(key), ptr(row_hash), ptr(col_hash), ptr(checksum),
        ptr(fault_word(H.device)), stream()))


def unpack_rows(src, row_words, words, M, N, H, L, s, add, src_rows=None, row_map=None, row0=0, col_map=None,
                col0=0, lim=None, lim0=0, row_exp=None, col_exp=None, amax=None, row_hash=None, col_hash=None,
                checksum=None):

    cx = 1 if H.is_complex() else 0
    ensure_ok(_factor_lib().form_unpack_rows(
        cx, ptr(src), i64(row_words), words, M, N, ptr(src_rows), ptr(row_map), row0, ptr(col_map), col0,
        ptr(lim), lim0, s, ptr(row_exp), ptr(col_exp), ptr(H), ptr(L), _ld(H, cx), int(add), ptr(amax),
        ptr(row_hash), ptr(col_hash), ptr(checksum), ptr(fault_word(H.device)), stream()))


def copy_rect(dst, dst_pitch, src, src_pitch, width, height):

    ensure_ok(_factor_lib().form_copy_rect(
        ptr(dst), i64(4 * dst_pitch), ptr(src), i64(4 * src_pitch), i64(4 * width), i64(height), stream()))


def add_leaf_block(H, L, idx, ex, Mh, Ml, amax):

    require(H.dtype == Mh.dtype and Mh.dim() == 2 and Mh.shape[0] == Mh.shape[1] and Mh.stride(0) == Mh.shape[0],
            'the addend has the type of the front, which is square and contiguous')
    cx = 1 if Mh.is_complex() else 0
    ensure_ok(_factor_lib().form_add_lower(
        cx, ptr(H), ptr(L), i64(len(idx)), len(idx), ptr(idx), ptr(ex), ptr(Mh), ptr(Ml), i64(Mh.shape[0]),
        ptr(amax), ptr(fault_word(Mh.device)), stream()))


def _residue_tile(a_desc, b_desc, c_desc, chan_table, lim, a_rows, b_rows, c_rows, c_col0, K, tiles_m, tiles_n,
                  TM: tl.constexpr, TN: tl.constexpr, TK: tl.constexpr, GROUP: tl.constexpr,
                  LIMITED: tl.constexpr, ADD: tl.constexpr):

    tile = tl.program_id(0)
    chan = tl.program_id(1)
    per_group = GROUP * tiles_n
    first_m = (tile // per_group) * GROUP
    group_m = tl.minimum(tiles_m - first_m, GROUP)
    tm = first_m + (tile % per_group) % group_m
    tn = (tile % per_group) // group_m
    if LIMITED:
        if c_col0 + tn * TN >= tl.load(lim + tm):
            return
    row_a = chan * a_rows + tm * TM
    row_b = chan * b_rows + tn * TN
    acc = tl.zeros((TM, TN), dtype=tl.int32)
    for k in range(0, K, TK):
        a = a_desc.load([row_a, k])
        b = b_desc.load([row_b, k])
        acc = tl.dot(a, tl.trans(b), acc, out_dtype=tl.int32)
    p = tl.load(chan_table + 3 * chan).to(tl.uint32)
    magic = tl.load(chan_table + 3 * chan + 1).to(tl.uint32)
    shift = tl.load(chan_table + 3 * chan + 2).to(tl.uint32)

    x = acc.to(tl.uint32, bitcast=True) + shift
    res = x - tl.umulhi(x, magic) * p
    res = tl.minimum(res, res - p)
    row_c = chan * c_rows + tm * TM
    col_c = c_col0 + tn * TN
    if ADD:
        res = res + c_desc.load([row_c, col_c]).to(tl.uint32)
        res = tl.minimum(res, res - p)
    c_desc.store([row_c, col_c], res.to(tl.uint8))


_residue_gemm = triton.jit(_residue_tile)


class ResidueSum:


    def __init__(self, residue_plan, M, N, mem):
        self.residue_plan = residue_plan
        self.M = M
        self.N = N
        self.Mp = round_up(M, TILE_M)
        self.Np = round_up(N, TILE_N)
        n_chan = residue_plan.n_chan
        self.res = mem[:n_chan * self.Mp * self.Np].view(n_chan * self.Mp, self.Np)
        self.desc = TensorDescriptor.from_tensor(self.res, [TILE_M, TILE_N])

    def accumulate(self, ra, rb, first, tile_lim=None, col0=0):

        require(ra.inner_padded == rb.inner_padded <= K_BLOCK_MAX and ra.n_rows == self.M
                and col0 % TILE_N == 0 and col0 + rb.n_rows <= self.Np, 'factors fit the block')
        tiles_m = self.Mp // TILE_M
        tiles_n = -(-rb.n_rows // TILE_N)
        table = self.residue_plan.channel_table(self.res.device)
        grid = (tiles_m * tiles_n, self.residue_plan.n_chan)
        _residue_gemm[grid](
            TensorDescriptor.from_tensor(ra.residues, [TILE_M, TILE_K]),
            TensorDescriptor.from_tensor(rb.residues, [TILE_N, TILE_K]),
            self.desc, table, table if tile_lim is None else tile_lim,
            ra.rows_padded, rb.rows_padded, self.Mp, col0, ra.inner_padded, tiles_m, tiles_n,
            TM=TILE_M, TN=TILE_N, TK=TILE_K, GROUP=8, LIMITED=tile_lim is not None, ADD=not first,
            num_warps=8, num_stages=4)

    def reconstruct(self, b, alpha, H, L, lim=None, lim0=0):

        moduli = self.residue_plan
        cx = int(moduli.complex_)
        require(H.shape == (self.M, self.N) and H.stride() == L.stride() and H.stride(1) == 1
                and 2 * b <= moduli.bits, 'output block and bits admissible')
        ensure_ok(_factor_lib().form_reconstruct(
            cx, ptr(self.res), i64(self.Mp * self.Np), i64(self.Np), self.M, self.N, b, f64(alpha),
            ptr(H), ptr(L), _ld(H, cx), ptr(lim), lim0, ptr(fault_word(H.device)),
            ctypes.byref(moduli.device_struct(2)), stream()))


def packed_residues(src, row_words, words, row_map, M, K, residue_plan, conj, mem, k0=0):

    r = RowIntegers()
    r.n_rows = M
    r.n_inner = K
    r.residue_plan = residue_plan
    r.rows_padded = round_up(M, TILE_N)
    r.inner_padded = round_up(K, TILE_K)
    n = residue_plan.n_chan * r.rows_padded * r.inner_padded
    r.residues = mem[:n].view(torch.int8).view(residue_plan.n_chan * r.rows_padded, r.inner_padded)
    ensure_ok(_factor_lib().form_packed_residues(
        int(residue_plan.complex_), ptr(src), i64(row_words), words, ptr(row_map), M, k0, K, r.inner_padded,
        int(conj), ptr(r.residues), i64(r.rows_padded * r.inner_padded),
        ctypes.byref(residue_plan.device_struct(3)), stream()))
    return r






BAND = 2048


def pack_form(procs, buffers, *args, **kwargs):


    outer = buffers.journal
    buffers.journal = []
    try:
        return _pack_form(procs, buffers, *args, **kwargs)
    except (ArithmeticFault, torch.OutOfMemoryError):
        for t in list(buffers.journal):
            buffers.release(t)
        raise
    finally:
        buffers.journal = outer


def _candidate_units(H, e, col, rounds):



    n = H.shape[0]
    m = torch.zeros(n, dtype=REAL, device=H.device)
    for _ in range(rounds):
        u = exact_pow2(-e.to(INT64))
        m.zero_()
        m_col = torch.zeros(n, dtype=REAL, device=H.device)
        for a in range(0, n, BAND):
            band = H[a:a + BAND].abs() * u[a:a + BAND, None] * u[None, :]
            band.tril_(a)
            m[a:a + BAND] = band.amax(dim=1)
            m_col = torch.maximum(m_col, band.amax(dim=0))
        m = torch.maximum(m, m_col)
        if float(m.max()) <= 2:
            break
        e = raised_exponents(e, m, col)
    return e, m


def _pack_form(procs, buffers, H, L, ids, e=None, sur=None, panel_width=None,
               host=False, clean=False):




    dev = procs.device
    cx = 1 if H.is_complex() else 0
    n = len(ids)
    S = StoredForm().layout(procs, ids, cx, panel_width or (8192 >> cx))
    require(tuple(H.shape) == (n, n) and bool(numpy.all(numpy.diff(ids) > 0)),
            'square pair on increasing ids')


    m_given = None
    if clean and e is not None:
        Hr = as_real_view(H)
        d_row, d_col = ((1, 2), (0, 2)) if cx else (1, 0)
        m_given = torch.maximum(
            torch.linalg.vector_norm(Hr, float('inf'), dim=d_row),
            torch.linalg.vector_norm(Hr, float('inf'), dim=d_col)) * (1.4143 if cx else 1)
        if float(m_given.max()) > 3:
            m_given = None

    if m_given is None:
        e_in = e
        if e_in is None:
            e = pow2_exponent(torch.sqrt(H.diagonal().real.abs()) * (1 + 2 ** -9))
        else:
            e = torch.zeros(n, dtype=INT32, device=dev)
        col = column_mask(ids, dev)
        if col is not None and e_in is None:
            e = torch.where(col, torch.clamp(e, min=COLUMN_RULE[1]), e)
        e, _ = _candidate_units(H, e, col, 8)
        if e_in is None or bool((e != 0).any()):
            scale_pow2(H, L, -e, -e, True)
            if sur is not None:
                sur = sur * exact_pow2(-2 * e.to(INT64)) * SUM_FACTOR + UNDERFLOW_FLOOR
        if e_in is not None:
            e = e + e_in

    S.expo = e.clone()
    grid = n * (cx + 1) * 2.0 ** -GRID_BITS
    S.sur = ((sur if sur is not None else 0.) + grid * torch.ones(n, dtype=REAL, device=dev)) * SUM_FACTOR
    S.diag = H.diagonal().real.clone()

    if m_given is not None:
        m = m_given
    else:
        m = torch.zeros(n, dtype=REAL, device=dev)
        for a in range(0, n, BAND):
            band = H[a:a + BAND].abs().tril_(a)
            m[a:a + BAND] = torch.maximum(m[a:a + BAND], band.amax(dim=1))
            m = torch.maximum(m, band.amax(dim=0))

    S.rowmax = m * (1 + 2 ** -40) + (2.0 ** -GRID_BITS * (m > 0).to(REAL)) * 2

    total = torch.zeros(1, dtype=INT64, device=dev)
    own = torch.as_tensor(S.own, dtype=INT32, device=dev)
    h_row = torch.as_tensor(odd_hash(ids[S.own], 1), device=dev)
    h_col = torch.as_tensor(odd_hash(ids, 2), device=dev)
    lim = own + 1
    for p in range(len(S.panels)):
        c0, c1 = int(S.edges[p]), int(S.edges[p + 1])
        first = int(S.first_own[p])
        words = S.words[p]
        rows = len(S.own) - first
        t = S.panels[p] = buffers.take(rows * S.planes * words, host)
        dst = t if t.host_run is None else torch.empty(len(t), dtype=INT32, device=dev)
        pack_rows(H[:, c0:c1], L[:, c0:c1], dst, S.planes * words, words,
                  GRID_BITS, RANGE_BITS, 0, rows=own[first:], M=rows, lim=lim[first:], lim0=c0,
                  row_hash=h_row[first:], col_hash=h_col[c0:], checksum=total)
        if dst is not t:
            t.copy_(dst)

    S.checksum = int(procs.reduce_sum(total).item())
    procs.check_flags()
    return S






class Addend:




    def __init__(self, form, ids, own, e, device):
        pos = numpy.searchsorted(ids, form.ids)
        require(bool(numpy.all(pos < len(ids))) and bool(numpy.all(ids[pos] == form.ids)),
                'the variables of an addend lie in the front')
        pos_own = pos[form.own]
        loc = numpy.searchsorted(own, pos_own)
        require(bool(numpy.all(loc < len(own))) and bool(numpy.all(own[loc] == pos_own)),
                'the rows of an addend are owned by this rank in the front')
        self.form = form
        self.pos = pos
        self.pos_own = pos_own
        self.loc = loc
        self.pos_d = torch.as_tensor(pos, dtype=INT32, device=device)
        self.loc_d = torch.as_tensor(loc, dtype=INT32, device=device)
        self.lim_d = torch.as_tensor(form.own + 1, dtype=INT32, device=device)
        self.own_d = torch.as_tensor(form.own, device=device)
        self.checksum_acc = torch.zeros(1, dtype=INT64, device=device)
        self.set_units(e)

    def set_units(self, e):

        self.col_exp = (self.form.expo - e[self.pos_d.to(INT64)]).contiguous()
        self.row_exp = self.col_exp[self.own_d].contiguous()

    def add_into(self, H, L, a, b, c0, c1, amax, h1, h2, stage):



        S = self.form
        x_lo, x_hi = (int(v) for v in numpy.searchsorted(self.pos, [c0, c1]))
        r_lo, r_hi = (int(v) for v in numpy.searchsorted(self.loc, [a, b]))
        if x_lo == x_hi or r_lo == r_hi:
            return 0
        copied = 0
        p_first = int(numpy.searchsorted(S.edges, x_lo, side='right')) - 1
        p_end = int(numpy.searchsorted(S.edges, x_hi - 1, side='right'))
        for p in range(p_first, p_end):
            p0 = int(S.edges[p])
            x0 = max(x_lo, p0)
            x1 = min(x_hi, int(S.edges[p + 1]))
            width = x1 - x0
            words = S.words[p]
            t = S.panels[p]
            r_start = max(r_lo, int(numpy.searchsorted(S.own, x0)))
            on_host = t.host_run is not None
            step = max(1, len(stage) // (S.planes * round_up(width, 4))) if on_host else r_hi
            for r in range(r_start, r_hi, step):
                m = min(r_hi, r + step) - r
                src = t[(r - int(S.first_own[p])) * S.planes * words + (x0 - p0):]
                pitch = words
                if on_host:
                    pitch = round_up(width, 4)
                    copy_rect(stage, pitch, src, words, width, m * S.planes)
                    src = stage
                    copied += 4 * width * m * S.planes
                unpack_rows(src, S.planes * pitch, pitch, m, width, H, L, GRID_BITS, 1,
                            row_map=self.loc_d[r:], row0=a, col_map=self.pos_d[x0:], col0=c0,
                            lim=self.lim_d[r:], lim0=x0, row_exp=self.row_exp[r:],
                            col_exp=self.col_exp[x0:], amax=amax, row_hash=h1[a:],
                            col_hash=h2[c0:], checksum=self.checksum_acc)
        return copied






def checked_meta(d):
    sur = d['sur']
    n = len(d['ids'])
    require(tuple(d['expo'].shape) == tuple(sur.shape) == (n,) and sur.dtype == REAL
            and bool(((sur >= 0) & torch.isfinite(sur)).all()),
            'saved form with finite surpluses >= 0')
    return d


def form_to_dict(S, on_card=False):

    require(S.procs.size == 1, 'one rank holds all rows')
    panels = [t.clone() if on_card else t.cpu().clone() for t in S.panels]
    return dict(panels=panels, edges=S.edges,
                expo=S.expo.cpu(), sur=S.sur.cpu(), diag=S.diag.cpu(), rowmax=S.rowmax.cpu(),
                checksum=S.checksum, ids=S.ids)


def empty_form_dict():
    none = torch.empty(0, dtype=REAL)
    return dict(panels=[], edges=numpy.zeros(1, dtype=numpy.int64),
                expo=torch.empty(0, dtype=INT32), sur=none, diag=none, rowmax=none,
                checksum=0, ids=numpy.zeros(0, dtype=numpy.int64))






def relabel_form(procs, buffers, d, new, sg=None, cj=False, host=False):




    dev = procs.device
    new = numpy.asarray(new)
    n = len(new)
    edges = numpy.array(checked_meta(d)['edges'])
    width = int(edges[1] - edges[0])
    require(n == len(d['ids']) and len(numpy.unique(new)) == n
            and bool(numpy.all(numpy.diff(edges)[:-1] == width)),
            'a permutation of the variables and panels of equal width')
    old = [t.to(dev) for t in d['panels']]
    cx = 1 if len(old[0]) // (n * round_up(width, 4)) == 6 else 0
    order = numpy.argsort(new)
    S = StoredForm().layout(procs, new[order], cx, 8192 >> cx)
    order_d = torch.as_tensor(order, device=dev)
    require(len(edges) == 2 or width % 4 == 0, 'panel width a multiple of 4')

    table = torch.tensor([t.data_ptr() for t in old], dtype=INT64, device=dev)
    perm = order_d.to(INT32)
    signs = numpy.ones(n) if sg is None else numpy.asarray(sg)
    require(set(numpy.unique(signs).tolist()) <= {-1, 1}, 'signs are +1 or -1')
    signs8 = torch.as_tensor(signs[order].astype(numpy.int8), device=dev)
    own = torch.as_tensor(S.own, dtype=INT32, device=dev)

    h1_old = torch.as_tensor(odd_hash(d['ids'], 1), dtype=INT64, device=dev)
    h2_old = torch.as_tensor(odd_hash(d['ids'], 2), dtype=INT64, device=dev)
    h1_new = torch.as_tensor(odd_hash(S.ids, 1), dtype=INT64, device=dev)
    h2_new = torch.as_tensor(odd_hash(S.ids, 2), dtype=INT64, device=dev)
    sums = torch.zeros(2, dtype=INT64, device=dev)
    last_words = round_up(edges[-1] - edges[-2], 4)

    lib = _factor_lib()
    for p in range(len(S.panels)):
        c0, c1 = int(S.edges[p]), int(S.edges[p + 1])
        first = int(S.first_own[p])
        words = S.words[p]
        rows = len(S.own) - first
        t = S.panels[p] = buffers.take(rows * S.planes * words, host)
        dst = t if t.host_run is None else torch.empty(len(t), dtype=INT32, device=dev)
        ensure_ok(lib.form_relabel(cx, ptr(table), max(width, 1), len(old), last_words,
                                   ptr(perm), ptr(signs8), int(cj), ptr(own[first:]), rows,
                                   c0, c1 - c0, ptr(dst), words, ptr(h1_old), ptr(h2_old),
                                   ptr(h1_new), ptr(h2_new), ptr(sums), stream()))
        if dst is not t:
            t.copy_(dst)

    sums = procs.reduce_sum(sums).tolist()
    if sums[0] != d['checksum']:
        raise RuntimeError('the words read do not have the checksum of the stored form')
    S.checksum = sums[1]
    S.expo, S.sur, S.diag, S.rowmax = (d[k].to(dev)[order_d].contiguous()
                                       for k in ('expo', 'sur', 'diag', 'rowmax'))
    return S






def group_numbers(pieces):



    labels = sorted({p[4] for p in pieces if p[4] >= 0})
    number = {v: k for k, v in enumerate(labels)}
    return [number[p[4]] if p[4] >= 0 else 0 for p in pieces], max(len(labels), 1)


def _on_card(x, device):
    if x is None:
        return None
    return x.to(device).resolve_conj().contiguous()


def form_from_pieces(procs, buffers, ids, pieces, get, cx, host=False, owner=None, e0=None):








    dev = procs.device
    n = len(ids)
    G = procs.size
    order = numpy.argsort(ids)
    pos = numpy.empty_like(order)
    pos[order] = numpy.arange(n)
    S = StoredForm().layout(procs, ids[order], cx, 8192 >> cx)
    dtype = torch.complex128 if cx else REAL

    box = [tuple(int(v) for v in p[:4]) for p in pieces]
    cuts = sorted({v for b in box for v in b})
    cover = numpy.zeros((len(cuts), len(cuts)), dtype=numpy.int64)
    for top, bottom, left, right in box:
        square = top == left and bottom == right
        require(left >= 0 and top >= left and bottom > top and n >= bottom
                and (square or top >= right), 'a piece lies in the lower triangle')
        i0, i1, j0, j1 = numpy.searchsorted(cuts, [top, bottom, left, right])
        cover[i0:i1, j0:j1] += 1
    require(cover.max(initial=0) <= 1, 'the pieces are disjoint')

    owner = [t % G for t in range(len(pieces))] if owner is None else [int(x) % G for x in owner]
    held = {t: [_on_card(x, dev) for x in get(pieces[t])]
            for t in range(len(pieces)) if owner[t] == procs.rank}

    diag = torch.zeros(n, dtype=REAL, device=dev)
    loss = torch.zeros(n, dtype=REAL, device=dev)
    for t in held:
        top, bottom, left, right = box[t]
        for v, (c0, c1) in zip(held[t][2:4], ((top, bottom), (left, right))):
            if v is not None:
                require(v.dtype == REAL and tuple(v.shape) == (c1 - c0,) and bool((v >= 0).all()),
                        'diagonal losses >= 0')
                loss[c0:c1] += v
        held[t] = held[t][:2]
    additions = len(pieces) + G + 2
    loss = procs.reduce_sum(loss) * (1 + additions * 2 ** -51)

    for t in held:
        top, bottom, left, right = box[t]
        h, l = held[t]
        require(h.dtype == dtype and tuple(h.shape) == (bottom - top, right - left)
                and (l is None or (l.dtype == dtype and l.shape == h.shape)),
                'a piece has the shape of its rectangle')
        if top == left:
            diag[top:bottom] = h.diagonal().real
    procs.reduce_sum(diag)


    e = pow2_exponent(torch.sqrt(diag.abs()) * (1 + 2 ** -9))
    col = column_mask(ids, dev)
    zero_diag = diag == 0
    if col is not None:
        e = torch.where(col, torch.clamp(e, min=COLUMN_RULE[1]), e)
        zero_diag = zero_diag & ~col
    if e0 is not None:
        e = torch.as_tensor(e0).to(dev, INT32).clone()
        zero_diag = torch.zeros(n, dtype=torch.bool, device=dev)


    for it in range(9):
        u = exact_pow2(-e.to(INT64))
        m = torch.zeros(n, dtype=REAL, device=dev)
        for t in held:
            top, bottom, left, right = box[t]
            h = held[t][0]
            for a in range(top, bottom, BAND):
                z = min(bottom, a + BAND)
                band = h[a - top:a - top + BAND].abs() * u[a:z, None] * u[None, left:right]
                if top == left:
                    band.tril_(a - top)
                m[a:z] = torch.maximum(m[a:z], band.amax(dim=1))
                m[left:right] = torch.maximum(m[left:right], band.amax(dim=0))
        if G > 1:
            dist.all_reduce(m, op=dist.ReduceOp.MAX, group=procs.group)
        if it == 0 and bool(zero_diag.any()):
            e = torch.where(zero_diag, pow2_exponent(m), e)
            continue
        if float(m.max()) <= 2:
            break
        e = raised_exponents(e, m, col)

    order_d = torch.as_tensor(order, dtype=INT64, device=dev)
    S.expo = e[order_d].contiguous()
    inv_unit2 = exact_pow2(-2 * e.to(INT64))
    S.diag = (diag * inv_unit2)[order_d]
    S.rowmax = (m * (1 + 2 ** -40) + 2.0 ** (1 - GRID_BITS) * (m > 0).to(REAL))[order_d]
    S.sur = (n * (cx + 1) * 2.0 ** -GRID_BITS + (loss * inv_unit2)[order_d] + UNDERFLOW_FLOOR) * SUM_FACTOR
    require(bool(torch.isfinite(S.sur).all()), 'finite surpluses')


    staged = []
    for p in range(len(S.panels)):
        first = int(S.first_own[p])
        z = torch.zeros(((len(S.own) - first) * S.planes // 3, 3, S.words[p]), dtype=INT32, device=dev)
        z[:, 2] = -2 ** 31
        staged.append(z)
    table = torch.tensor([z.data_ptr() for z in staged], dtype=INT64, device=dev)
    first_d = torch.as_tensor(S.first_own, dtype=INT32, device=dev)
    local = numpy.full(n, -1)
    local[S.own] = numpy.arange(len(S.own))
    local = torch.as_tensor(local, dtype=INT32, device=dev)
    pos_d = torch.as_tensor(pos, dtype=INT32, device=dev)
    h1 = torch.as_tensor(odd_hash(S.ids, 1), dtype=INT64, device=dev)
    h2 = torch.as_tensor(odd_hash(S.ids, 2), dtype=INT64, device=dev)


    zero_entry = (2 ** 31 * _W2 * (1 + cx * _WI)) % _MOD
    if zero_entry >> 63:
        zero_entry -= _MOD
    own_d = torch.as_tensor(S.own, dtype=INT64, device=dev)
    total = ((h1 * torch.cumsum(h2, dim=0))[own_d].sum() * zero_entry).reshape(1).clone()

    lib = _factor_lib()
    for t in range(len(pieces)):
        top, bottom, left, right = box[t]
        x = held.pop(t, None)
        if G > 1:
            has_lo = torch.tensor([1 if x is not None and x[1] is not None else 0], device=dev)
            src = dist.get_global_rank(procs.group, owner[t]) if procs.group is not None else owner[t]
            dist.broadcast(has_lo, src, group=procs.group)
            if x is None:
                shape = (bottom - top, right - left)
                x = [torch.empty(shape, dtype=dtype, device=dev),
                     torch.empty(shape, dtype=dtype, device=dev) if int(has_lo.item()) else None]
            for v in x:
                if v is not None:
                    dist.broadcast(as_real_view(v), src, group=procs.group)
        ensure_ok(lib.form_pack_piece(cx, ptr(x[0]), ptr(x[1]), _ld(x[0], cx), bottom - top,
                                      right - left, int(top == left), ptr(pos_d[top:bottom]),
                                      ptr(pos_d[left:right]), ptr(S.expo), ptr(local), ptr(table),
                                      ptr(first_d), 8192 >> cx, len(staged), S.words[-1],
                                      GRID_BITS, RANGE_BITS, ptr(h1), ptr(h2), ptr(total),
                                      ptr(fault_word(dev)), stream()))
        del x

    S.checksum = int(procs.reduce_sum(total).item())
    procs.check_flags()
    for p in range(len(staged)):
        size = staged[p].numel()
        t = S.panels[p] = buffers.take(size, host)
        t[:size].copy_(staged[p].reshape(-1))
        staged[p] = None
    return S






CHUNK_WORDS = 2 ** 23
STAGE_WORDS = 2 ** 27
_file_tools = {}


def _io_pool():
    if not _file_tools:
        _file_tools['pool'] = ThreadPoolExecutor(6)
        _file_tools['stage'] = torch.empty(STAGE_WORDS, dtype=INT32).pin_memory()
    return _file_tools['pool'], _file_tools['stage']


def file_io(fd, t, runs, write):




    pool, stage = _io_pool()

    def transfer(job):
        view, offset = job
        while len(view):
            k = os.pwrite(fd, view, offset) if write else os.preadv(fd, [view], offset)
            require(k > 0, 'file transfer made progress')
            view = view[k:]
            offset += k

    chunks = [(a + u, b + u, min(z - u, CHUNK_WORDS))
              for a, b, z in runs for u in range(0, z, CHUNK_WORDS)]
    if t.host_run is not None:
        torch.cuda.synchronize()
        view = t.numpy().view(numpy.uint8)
        list(pool.map(transfer, [(view[4 * a:4 * (a + z)], 4 * b) for a, b, z in chunks]))
        return
    sview = stage.numpy().view(numpy.uint8)
    i = 0
    while i < len(chunks):
        a0 = chunks[i][0]
        j = i
        while j < len(chunks) and chunks[j][0] + chunks[j][2] - a0 <= len(stage):
            j += 1
        group = chunks[i:j]
        a1 = group[-1][0] + group[-1][2]
        if write:
            stage[:a1 - a0].copy_(t[a0:a1])
        list(pool.map(transfer, [(sview[4 * (a - a0):4 * (a - a0 + z)], 4 * b) for a, b, z in group]))
        if not write:
            t[a0:a1].copy_(stage[:a1 - a0])
        i = j


def _inside(folder, name):
    require(isinstance(name, str) and name not in ('', '.', '..') and os.path.basename(name) == name,
            'a stored form is named by a plain file name')
    return os.path.join(folder, name)


def write_form(S, folder, name, buffers, keep=False):



    if S.file is None:
        fd = os.open(_inside(folder, name), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            at = 0
            for p, t in enumerate(S.panels):
                size = (len(S.own) - int(S.first_own[p])) * S.planes * S.words[p]
                file_io(fd, t, [(0, at, size)], True)
                at += size
        finally:
            os.close(fd)
        if not keep:
            S.free(buffers)
        S.file = name
        return S
    if not keep:
        S.free(buffers)
    return S


def form_meta(S):
    return dict(ids=S.ids, edges=S.edges, cx=S.cx, file=S.file, checksum=S.checksum,
                expo=S.expo.cpu(), sur=S.sur.cpu(), diag=S.diag.cpu(), rowmax=S.rowmax.cpu())


def read_form(procs, buffers, d, whole, folder, host=True):



    S = StoredForm().layout(procs, checked_meta(d)['ids'], d['cx'], 0, d['edges'])
    n = S.n
    P = len(S.panels)
    rows = [(n - int(S.edges[p])) if whole else (len(S.own) - int(S.first_own[p])) for p in range(P)]
    fd = os.open(_inside(folder, d['file']), os.O_RDONLY)
    try:
        need = 4 * sum(rows[p] * S.planes * S.words[p] for p in range(P))
        require(os.fstat(fd).st_size >= need, 'the file is complete')
        at = 0
        for p in range(P):
            row_size = S.planes * S.words[p]
            local_rows = S.own[int(S.first_own[p]):] - int(S.edges[p])
            t = S.panels[p] = buffers.take(len(local_rows) * row_size, host)
            if len(local_rows):
                if whole:

                    cut = [0, *(numpy.flatnonzero(numpy.diff(local_rows) != 1) + 1).tolist(), len(local_rows)]
                    runs = [(u * row_size, at + int(local_rows[u]) * row_size, (v - u) * row_size)
                            for u, v in zip(cut[:-1], cut[1:])]
                else:
                    runs = [(0, at, len(local_rows) * row_size)]
                file_io(fd, t, runs, False)
            at += rows[p] * row_size
    finally:
        os.close(fd)
    S.checksum = d['checksum']
    S.expo, S.sur, S.diag, S.rowmax = (d[k].to(procs.device) for k in ('expo', 'sur', 'diag', 'rowmax'))
    return S






def form_to_dense(S, true=True):



    dev = S.procs.device
    Q = torch.zeros((2, S.n, S.n), dtype=torch.complex128 if S.cx else REAL, device=dev)
    own = torch.as_tensor(S.own, dtype=INT32, device=dev)
    ar = torch.arange(S.n, dtype=INT32, device=dev)
    for p, t in enumerate(S.panels):
        first = int(S.first_own[p])
        c0, c1 = int(S.edges[p]), int(S.edges[p + 1])
        rows = own[first:]
        unpack_rows(t.to(dev), S.planes * S.words[p], S.words[p], len(S.own) - first, c1 - c0,
                    Q[0], Q[1], GRID_BITS, 1, row_map=rows, col_map=ar[c0:], lim=rows + 1, lim0=c0,
                    row_exp=S.expo[rows.to(INT64)].contiguous() if true else None,
                    col_exp=S.expo[c0:] if true else None)
    if S.procs.size > 1:
        S.procs.reduce_sum(as_real_view(Q))
    return Q










import contextlib
import ctypes
import functools
import math

import torch
import triton
import triton.language as tl
from triton.tools.tensor_descriptor import TensorDescriptor

from .build import compile_source
from .checks import require

MAX_MODULI = 48
MAX_DIGITS = 7
DIGIT_BITS = 38
REDUNDANT_BITS = 9
K_BLOCK_MAX = 131056
TILE_M, TILE_N, TILE_K = 128, 256, 128
SUPER_TILE = (4096, 8192)


def ceil_div(a, b):
    return -(-a // b)


def coprime_descending(candidates, count, avoid=()):

    kept = []
    for n in candidates:
        if len(kept) == count:
            break
        if all(math.gcd(n, q) == 1 for q in avoid) and all(math.gcd(n, q) == 1 for q in kept):
            kept.append(n)
    return kept


def has_root_of_minus_one(n):
    return any((x * x + 1) % n == 0 for x in range(n))


REAL_MODULI = coprime_descending(range(256, 1, -1), 40)
SPLIT_MODULI = coprime_descending([n for n in range(255, 2, -2) if has_root_of_minus_one(n)], 22)
INERT_MODULI = coprime_descending(range(256, 1, -1), 18, avoid=SPLIT_MODULI)


def prefix_product(moduli, count):
    P = 1
    for p in moduli[:count]:
        P *= p
    return P


def choose_moduli(bits, complex):





    need = 2 ** (bits + REDUNDANT_BITS) + 2 ** (bits + REDUNDANT_BITS - 20)
    if not complex:
        for count in range(len(REAL_MODULI) + 1):
            if prefix_product(REAL_MODULI, count) >= need:
                return [(p, 0) for p in REAL_MODULI[:count]]
    else:
        admissible = [(2 * a + 3 * b, a, b)
                      for a in range(len(SPLIT_MODULI) + 1)
                      for b in range(len(INERT_MODULI) + 1)
                      if prefix_product(SPLIT_MODULI, a) * prefix_product(INERT_MODULI, b) >= need]
        if admissible:
            _, a, b = min(admissible)
            return [(p, 1) for p in SPLIT_MODULI[:a]] + [(p, 2) for p in INERT_MODULI[:b]]
    raise ValueError('the product needs more moduli than the tables hold')


class ResiduePlan(ctypes.Structure):
    _fields_ = [
        ('n_mod', ctypes.c_int),
        ('n_chan', ctypes.c_int),
        ('n_digits', ctypes.c_int),
        ('n_words', ctypes.c_int),
        ('modulus', ctypes.c_int * MAX_MODULI),
        ('magic', ctypes.c_uint * MAX_MODULI),
        ('kind', ctypes.c_int * MAX_MODULI),
        ('chan0', ctypes.c_int * MAX_MODULI),
        ('byte_w', (ctypes.c_uint * 4) * MAX_MODULI),
        ('byte_w_j', (ctypes.c_uint * 4) * MAX_MODULI),
        ('off_re', ctypes.c_uint * MAX_MODULI),
        ('off_plus', ctypes.c_uint * MAX_MODULI),
        ('off_minus', ctypes.c_uint * MAX_MODULI),
        ('crt_re', (ctypes.c_double * MAX_DIGITS) * MAX_MODULI),
        ('crt_im', (ctypes.c_double * MAX_DIGITS) * MAX_MODULI),
        ('prod_digits', ctypes.c_double * MAX_DIGITS),
        ('quot1', ctypes.c_double),
        ('quot2', ctypes.c_double),
        ('quot3', ctypes.c_double),
    ]


compiled = []


def native():
    if not compiled:
        library = compile_source('#include "residue_product.cu"\n')
        require(library.rp_plan_bytes() == ctypes.sizeof(ResiduePlan),
                'the residue_plan structure has the size the kernels expect')
        compiled.append(library)
    return compiled[0]


def square_root_of_minus_one(p):
    return next(x for x in range(p) if (x * x + 1) % p == 0)


class ModuliPlan:


    def __init__(self, bits, complex_):
        self.bits = bits
        self.complex_ = complex_
        self.moduli = choose_moduli(bits, complex_)
        ps = [p for p, _ in self.moduli]
        self.product = prefix_product(ps, len(ps))
        P = self.product
        require(all(math.gcd(ps[u], ps[v]) == 1 for u in range(len(ps)) for v in range(u)),
                'moduli pairwise coprime')
        require(max(ps) <= 256 and len(ps) <= MAX_MODULI
                and P >= 2 ** (bits + REDUNDANT_BITS) + 2 ** (bits - 11),
                'moduli <= 256 and their product >= 2^(bits+9) + 2^(bits-11)')
        require(sum(p * (kind + 1) for p, kind in self.moduli) < 2 ** 15,
                'sum of the channel moduli below 2^15')
        self.n_digits = max(2, ceil_div(P.bit_length(), DIGIT_BITS))
        require(self.n_digits <= MAX_DIGITS, 'at most 7 digits of 38 bits')
        self.channel_moduli = [p for p, kind in self.moduli for _ in range(kind + 1)]
        self.n_chan = len(self.channel_moduli)
        self.structs = {}
        self.tables = {}

    def digits(self, w):

        mask = 2 ** DIGIT_BITS - 1
        return [float((w >> (DIGIT_BITS * l)) & mask) for l in range(self.n_digits)]

    def device_struct(self, n_words):
        if n_words in self.structs:
            return self.structs[n_words]
        P, L = self.product, self.n_digits
        s = ResiduePlan()
        s.n_mod = len(self.moduli)
        s.n_chan = self.n_chan
        s.n_digits = L
        s.n_words = n_words
        offset = 2 ** (32 * n_words - 1)
        chan = 0
        for m, (p, kind) in enumerate(self.moduli):
            half = p // 2
            j = square_root_of_minus_one(p) if kind == 1 else 0
            s.modulus[m] = p
            s.magic[m] = ceil_div(2 ** 32, p)
            s.kind[m] = kind
            s.chan0[m] = chan
            chan += kind + 1
            for t in range(n_words):

                s.byte_w[m][t] = sum(pow(256, 4 * t + y, p) << (8 * y) for y in range(4))
                s.byte_w_j[m][t] = sum((j * pow(256, 4 * t + y, p)) % p << (8 * y) for y in range(4))
            s.off_re[m] = (-offset) % p + half
            if kind == 1:
                s.off_plus[m] = (-(1 + j) * offset) % p + half
            else:
                s.off_plus[m] = (-2 * offset) % p + half
            s.off_minus[m] = ((j - 1) * offset) % p + half + p * ceil_div(2 ** 20, p)
            cofactor = P // p
            w = cofactor * pow(cofactor, -1, p) % P
            if kind == 1:
                w_re = w * pow(2, -1, p) % P
                w_im = w * pow(2 * j, -1, p) % P
            else:
                w_re = w_im = w
            for l, d in enumerate(self.digits(w_re)):
                s.crt_re[m][l] = d
            for l, d in enumerate(self.digits(w_im)):
                s.crt_im[m][l] = d
        for l, d in enumerate(self.digits(P)):
            s.prod_digits[l] = d
        quotients = [2 ** (DIGIT_BITS * (L - 1 - y)) / P if L - 1 - y >= 0 else 0.0 for y in range(3)]
        s.quot1, s.quot2, s.quot3 = quotients
        self.structs[n_words] = s
        return s

    def channel_table(self, device):

        if device not in self.tables:
            rows = [[p, 2 ** 32 // p, ceil_div(2 ** 31 - 256, p) * p] for p in self.channel_moduli]
            self.tables[device] = torch.tensor(rows, dtype=torch.int64, device=device)
        return self.tables[device]


moduli_plan = functools.lru_cache(None)(ModuliPlan)


class ArithmeticFault(Exception):
    def __init__(self, message, kind=None):
        super().__init__(message)
        self.kind = kind


fault_words = {}


def device_key(device):
    d = torch.device(device)
    if d.type == 'cuda' and d.index is None:
        d = torch.device('cuda', torch.cuda.current_device())
    return d


def fault_word(device, tag=None):






    key = device_key(device) if tag is None else (tag, str(device))
    if key not in fault_words:
        fault_words[key] = torch.zeros(1, dtype=torch.int32, device=device)
    return fault_words[key]


@contextlib.contextmanager
def private_fault_word(device):
    d = device_key(device)
    saved = fault_word(d)
    fault_words[d] = torch.zeros(1, dtype=torch.int32, device=d)
    try:
        yield fault_words[d]
    finally:
        fault_words[d] = saved


def raise_if_fault():
    for word in list(fault_words.values()):
        v = int(word)
        if v != 0:
            word.zero_()
            raise ArithmeticFault('fault word %d (1 norm range, 2 residue test, 4 scaling, 8 pivot, '
                                  '16 index list or inner exponent, 32 operand not normalised)' % v,
                                  'fault_word')


def clear_faults():
    hit = any(int(word) != 0 for word in fault_words.values())
    for word in fault_words.values():
        word.zero_()
    return hit


def ptr(t):
    return ctypes.c_void_p(t.data_ptr() if t is not None else 0)


def stream():
    return ctypes.c_void_p(torch.cuda.current_stream().cuda_stream)


i64 = ctypes.c_longlong
f64 = ctypes.c_double


def ensure_ok(code):
    require(code == 0, 'kernel launch returned %d' % code)


@triton.jit
def residue_products(a, b, c, table, stride_a, stride_b, stride_c, row_a0, row_b0, k_start, inner_n,
                     n_m, n_n, diag, BM: tl.constexpr, BN: tl.constexpr, BK: tl.constexpr,
                     GROUP: tl.constexpr, LOWER: tl.constexpr, ADD: tl.constexpr):

    tile = tl.program_id(0)
    channel = tl.program_id(1)
    per_group = GROUP * n_n
    group_first = (tile // per_group) * GROUP
    group_rows = tl.minimum(n_m - group_first, GROUP)
    tm = group_first + (tile % per_group) % group_rows
    tn = (tile % per_group) // group_rows
    if LOWER:
        if tn * BN > tm * BM + BM - 1 + diag:
            return
    s = tl.zeros((BM, BN), dtype=tl.int32)
    row_a = channel * stride_a + row_a0 + tm * BM
    row_b = channel * stride_b + row_b0 + tn * BN
    for k in range(k_start, k_start + inner_n, BK):
        a_block = a.load([row_a, k])
        b_block = b.load([row_b, k])
        s = tl.dot(a_block, tl.trans(b_block), s, out_dtype=tl.int32)
    p = tl.load(table + channel * 3).to(tl.uint32)
    magic = tl.load(table + channel * 3 + 1).to(tl.uint32)
    lift = tl.load(table + channel * 3 + 2).to(tl.uint32)

    x = s.to(tl.uint32, bitcast=True) + lift
    r = x - tl.umulhi(x, magic) * p
    r = tl.minimum(r, r - p)
    row_c = channel * stride_c + tm * BM
    if ADD:
        r = r + c.load([row_c, tn * BN]).to(tl.uint32)
        r = tl.minimum(r, r - p)
    c.store([row_c, tn * BN], r.to(tl.uint8))


def exact_pow2(e):

    e = e.to(torch.int64)
    normal = ((e.clamp(-1022, 1023) + 1023) << 52).view(torch.float64)
    subnormal = (torch.ones_like(e) << (e + 1074).clamp(0, 51)).view(torch.float64)
    zero = torch.zeros_like(normal)
    infinity = torch.full_like(normal, math.inf)
    v = torch.where(e >= -1022, normal, torch.where(e >= -1074, subnormal, zero))
    return torch.where(e > 1023, infinity, v)


def as_real_view(t):
    if t is None:
        return None
    return torch.view_as_real(t) if t.is_complex() else t


def check_pair_layout(hi, lo):
    require(hi.dim() == 2 and hi.dtype in (torch.float64, torch.complex128), 'a matrix of binary64 numbers')
    require((hi.shape[1] <= 1 or hi.stride(1) == 1) and not hi.is_conj() and not hi.is_neg(),
            'rows of unit stride, no lazy sign')
    require(lo is None or (lo.shape == hi.shape and lo.dtype == hi.dtype
                           and not lo.is_conj() and not lo.is_neg()
                           and all(lo.stride(d) == hi.stride(d) for d in range(2) if hi.shape[d] != 1)),
            'low part laid out as the high part')


def row_norms(hi, lo=None, inner_exp=None, inner_sign=1, range_check=True):

    check_pair_layout(hi, lo)
    rows, inner = hi.shape
    cplx = int(hi.is_complex())
    out = torch.empty(rows, dtype=torch.float64, device=hi.device)
    if range_check:
        flag = fault_word(hi.device)
    else:
        flag = torch.zeros(1, dtype=torch.int32, device=hi.device)
    ensure_ok(native().rp_row_norms(ptr(hi), ptr(lo), i64(hi.stride(0) * (cplx + 1)), rows,
                                    inner * (cplx + 1), cplx, ptr(inner_exp), inner_sign, ptr(out),
                                    0, None, ptr(flag), stream()))
    return out


class RowIntegers:
    pass


def to_integers(hi, lo, bits, residue_plan, inner_exp=None, inner_sign=1, conj=False, quantise=False,
                row_exp=None, no_channels=False):
    check_pair_layout(hi, lo)
    rows, inner = hi.shape
    cplx = int(hi.is_complex())
    require(bool(cplx) == residue_plan.complex_ and 24 <= bits <= 124
            and residue_plan.n_chan * (rows + 256) < 2 ** 31, 'residue_plan, bits and size admissible')
    A = RowIntegers()
    A.n_rows = rows
    A.n_inner = inner
    A.bits = bits
    A.residue_plan = residue_plan
    A.rows_padded = ceil_div(rows, 256) * 256
    A.inner_padded = ceil_div(inner, TILE_K) * TILE_K
    lead = hi.stride(0) * (cplx + 1)
    device = hi.device
    block = torch.empty((3, rows), dtype=torch.float64, device=device)
    A.norm, A.rest, A.int_norm = block[0], block[1], block[2]
    exponents_given = row_exp is not None
    A.row_exp = row_exp if exponents_given else torch.empty(rows, dtype=torch.int32, device=device)
    flag = fault_word(device)
    if inner_exp is not None:
        fault_word(device, 'torch').bitwise_or_((inner_exp.abs() > 500).any().to(torch.int32) * 16)
    lib = native()
    ensure_ok(lib.rp_row_norms(ptr(hi), ptr(lo), i64(lead), rows, inner * (cplx + 1), cplx, ptr(inner_exp),
                               inner_sign, ptr(A.norm), bits, None if exponents_given else ptr(A.row_exp),
                               ptr(flag), stream()))
    if no_channels:
        A.residues = None
    else:
        A.residues = torch.empty((residue_plan.n_chan * A.rows_padded, A.inner_padded), dtype=torch.int8, device=device)
    n_part = ceil_div(A.inner_padded, 512)
    partial = torch.empty((rows, n_part), dtype=torch.float64, device=device)
    n_words = ceil_div(bits + 2, 32) if bits > 62 else 2
    ensure_ok(lib.rp_residues(ptr(hi), ptr(lo), i64(lead), rows, inner, A.inner_padded, ptr(A.row_exp),
                              ptr(inner_exp), inner_sign, cplx, int(conj), int(quantise), ptr(A.residues),
                              i64(A.rows_padded * A.inner_padded), ptr(partial), int(no_channels),
                              ctypes.byref(residue_plan.device_struct(n_words)), stream()))
    ensure_ok(lib.rp_row_rests(ptr(partial), n_part, rows, ptr(A.norm), ptr(A.row_exp), bits, ptr(A.rest),
                               ptr(A.int_norm), ptr(flag), stream()))
    if quantise:

        A.norm = (A.norm + A.rest) * (1 + 2 ** -50)
        A.rest_before_quant = A.rest
        A.rest = torch.zeros_like(A.rest)
    return A


def modular_tile(int_a, int_b, i0, i1, j0, j1, diag=None, buf=None, add=False, k0=0, k1=None):

    residue_plan = int_a.residue_plan
    require(int_b.residue_plan is residue_plan and int_a.inner_padded == int_b.inner_padded
            and int_a.bits + int_b.bits <= residue_plan.bits, 'factors of one residue_plan')
    if k1 is None:
        k1 = int_a.inner_padded
    n_m = ceil_div(i1 - i0, TILE_M)
    n_n = ceil_div(j1 - j0, TILE_N)
    rows_pad = TILE_M * n_m
    cols_pad = TILE_N * n_n
    if buf is None:
        buf = torch.empty((residue_plan.n_chan * rows_pad, cols_pad), dtype=torch.uint8, device=int_a.residues.device)
    require(tuple(buf.shape) == (residue_plan.n_chan * rows_pad, cols_pad), 'residue buffer of the tile size')
    da = TensorDescriptor.from_tensor(int_a.residues, [TILE_M, TILE_K])
    db = TensorDescriptor.from_tensor(int_b.residues, [TILE_N, TILE_K])
    dc = TensorDescriptor.from_tensor(buf, [TILE_M, TILE_N])
    table = residue_plan.channel_table(buf.device)
    step = (K_BLOCK_MAX // TILE_K) * TILE_K
    for k in range(k0, k1, step):
        residue_products[(n_m * n_n, residue_plan.n_chan)](
            da, db, dc, table, int_a.rows_padded, int_b.rows_padded, rows_pad, i0, j0, k, min(step, k1 - k),
            n_m, n_n, diag or 0, BM=TILE_M, BN=TILE_N, BK=TILE_K, GROUP=8, LOWER=diag is not None,
            ADD=add or k > k0, num_warps=8, num_stages=4)
    return buf, rows_pad, cols_pad


def crt_tile(buf, rows_pad, cols_pad, int_a, int_b, i0, i1, j0, j1, alpha, Ch, Cl, Oh, Ol, O3=None, diag=None):

    residue_plan = int_a.residue_plan
    cplx = int(residue_plan.complex_)
    m, e = math.frexp(alpha)
    require(abs(m) == 0.5 and abs(e) <= 20, 'alpha a signed power of two, |log2 alpha| <= 20')
    for block in (Ch, Oh):
        if block is not None:
            require(tuple(block.shape) == (i1 - i0, j1 - j0) and block.is_complex() == residue_plan.complex_,
                    'blocks of the tile shape')
    if Ch is not None:
        check_pair_layout(Ch, Cl)
    check_pair_layout(Oh, Ol)
    check_pair_layout(Oh, O3)
    require(Ch is not None or Cl is None, 'no low part without a high part')
    ld_c = Ch.stride(0) * (cplx + 1) if Ch is not None else 0
    ensure_ok(native().rp_crt(ptr(buf), i64(rows_pad * cols_pad), cols_pad, i1 - i0, j1 - j0,
                              ptr(int_a.row_exp[i0:]), ptr(int_b.row_exp[j0:]),
                              ptr(int_a.int_norm[i0:]), ptr(int_b.int_norm[j0:]), f64(alpha),
                              ptr(Ch), ptr(Cl), i64(ld_c), ptr(Oh), ptr(Ol), ptr(O3),
                              i64(Oh.stride(0) * (cplx + 1)), int(diag is not None), diag or 0, 0, cplx,
                              ptr(fault_word(buf.device)), ctypes.byref(residue_plan.device_struct(2)), stream()))


def product_of_integers(int_a, int_b, alpha=1., C=None, out=None, lower=False):

    residue_plan = int_a.residue_plan
    n_a, n_b = int_a.n_rows, int_b.n_rows
    if out is None:
        dtype = torch.complex128 if residue_plan.complex_ else torch.float64
        shape = (2, n_a, n_b)
        device = int_a.row_exp.device
        whole = torch.zeros(shape, dtype=dtype, device=device) if lower else \
            torch.empty(shape, dtype=dtype, device=device)
        out = whole.unbind(0)
    if C is None:
        C = (None, None)
    height, width = SUPER_TILE
    if residue_plan.complex_:
        width //= 2
    for top in range(0, n_a, height):
        bottom = min(n_a, top + height)
        col_end = min(n_b, bottom) if lower else n_b
        for left in range(0, col_end, width):
            right = min(col_end, left + width)
            diag = top - left if lower and right - 1 > top else None

            def cut(t):
                return None if t is None else t[top:bottom, left:right]

            buf, rp, cp = modular_tile(int_a, int_b, top, bottom, left, right, diag)
            crt_tile(buf, rp, cp, int_a, int_b, top, bottom, left, right, alpha, cut(C[0]), cut(C[1]),
                     cut(out[0]), cut(out[1]), cut(out[2]) if len(out) > 2 else None, diag)
    return out


def as_pair(X):
    return (X, None) if isinstance(X, torch.Tensor) else (X[0], X[1])


def rows_of_op(X, op):

    hi, lo = as_pair(X)
    if op == 'N':
        def rows(t):
            return t if t.stride(1) == 1 else t.contiguous()
    else:
        def rows(t):
            return t.T if t.stride(0) == 1 else t.T.contiguous()
    return rows(hi), None if lo is None else rows(lo), op == 'H'


def product(X, Z, bits_x=90, bits_z=None, op_x='N', op_z='N', alpha=1., C=None, out=None, lower=False):

    if bits_z is None:
        bits_z = bits_x
    xh, xl, conj_x = rows_of_op(X, op_x)
    zh, zl, _ = rows_of_op(Z, 'T' if op_z == 'N' else 'N')
    conj_z = op_z == 'H'
    if xh.is_complex() != zh.is_complex():
        raise ValueError('both factors real or both complex')
    residue_plan = moduli_plan(bits_x + bits_z, xh.is_complex())
    if C is not None:
        C = as_pair(C)
    int_a = to_integers(xh, xl, bits_x, residue_plan, None, 1, conj_x)
    int_b = to_integers(zh, zl, bits_z, residue_plan, None, -1, conj_z)
    return product_of_integers(int_a, int_b, alpha, C, out, lower), error_bound(int_a, int_b, alpha)


class ErrorBound:
    pass


def error_bound(int_a, int_b, alpha=1.):
    up = 1 + 2 ** -48
    a = abs(alpha)
    E = ErrorBound()
    na = (int_a.norm + int_a.rest) * up
    E.row1 = (int_a.rest + na * 2 ** -145) * (a * up)
    E.col1 = (int_b.norm + int_b.rest) * up
    E.row2 = na * a
    E.col2 = int_b.rest
    return E


def error_matrix(E, out_hi, C_hi=None):

    f = 2 ** 0.5 if out_hi.is_complex() else 1
    bound = torch.outer(E.row1, E.col1) + torch.outer(E.row2, E.col2) + out_hi.abs() * (f * 2 ** -105)
    if C_hi is not None:
        bound = bound + C_hi.abs() * (f * 2 ** -146)
    return bound * (1 + 2 ** -48)
















import torch

from . import residue_product as rp
from .checks import require
from .residue_product import ArithmeticFault, f64, i64, ptr, stream, ensure_ok

SUM_FACTOR = 1 + 2 ** -30
FAR = 2 ** 30


def _is_complex(t):
    return int(t.is_complex())


def _ceil_div(a, b):
    return -(-a // b)


def abs_sums(h, l, row_sums, col_sums, row_weights=None, col_weights=None, diag=None):





    rows, n_columns = h.shape
    require(h.stride(1) == 1 and (l is None or l.stride() == h.stride()), 'rows of unit stride')
    partials = torch.empty(_ceil_div(n_columns, 256) * rows + _ceil_div(rows, 64) * n_columns,
                          dtype=torch.float64, device=h.device)
    ensure_ok(rp.native().fk_abs_sums(
        _is_complex(h), ptr(h), ptr(l), i64(h.stride(0)), rows, n_columns, ptr(row_weights), ptr(col_weights),
        ptr(row_sums), ptr(col_sums), int(diag is not None), diag or 0, ptr(partials), stream()))


def add_to_diagonal(h, l, v, sign):

    vector = isinstance(v, torch.Tensor)
    step = (h.stride(0) + 1) * (_is_complex(h) + 1)
    ensure_ok(rp.native().fk_diag_add(
        ptr(h), ptr(l), i64(step), h.shape[0], ptr(v) if vector else None,
        f64(0.0 if vector else v), f64(sign), stream()))


def scale_pow2(h, l, row_exp, col_exp, lower=False, tolerate_underflow=True):

    strict = int(not tolerate_underflow)
    fault = rp.fault_word(h.device)
    lib = rp.native()
    cx = _is_complex(h)
    rows = h.shape[0]
    for top in range(0, rows, 32768):
        bottom = min(rows, top + 32768)
        lo_rows = None if l is None else l[top:bottom]
        shifted = None if row_exp is None else row_exp[top:]
        if lower and top > 0:

            ensure_ok(lib.fk_scale_pow2(cx, ptr(h[top:bottom]), ptr(lo_rows), i64(h.stride(0)), bottom - top,
                                        bottom, ptr(shifted), ptr(col_exp), 0, ptr(fault), strict, stream()))
        else:
            ensure_ok(lib.fk_scale_pow2(cx, ptr(h[top:bottom]), ptr(lo_rows), i64(h.stride(0)), bottom - top,
                                        h.shape[1], ptr(shifted), ptr(col_exp), int(lower), ptr(fault), strict,
                                        stream()))


def extend_add(Sh, Sl, index, Dh, Dl, exponents=None):

    ensure_ok(rp.native().fk_extend_add(
        _is_complex(Sh), ptr(Sh), ptr(Sl), i64(Sh.stride(0)), Sh.shape[0], ptr(index), ptr(exponents),
        ptr(Dh), ptr(Dl), i64(Dh.stride(0)), stream()))


def matvec_check(h, l, v, y, sign=1., adjoint=False, diag=None):

    rows, n_columns = h.shape
    if adjoint:
        partial = torch.empty((2, _ceil_div(rows, 256), n_columns), dtype=h.dtype, device=h.device)
    else:
        partial = (None, None)
    if diag is None:
        diag = -FAR if adjoint else FAR
    ensure_ok(rp.native().fk_matvec_check(
        _is_complex(h), int(adjoint), ptr(h), ptr(l), i64(h.stride(0)), rows, n_columns, diag,
        ptr(v[0]), ptr(v[1]), ptr(y[0]), ptr(y[1]), f64(sign), ptr(partial[0]), ptr(partial[1]), stream()))


def pow2_exponent(v):

    return torch.where(v > 2.0 ** -150, torch.frexp(v).exponent, 0).to(torch.int32)


class FrontReport(dict):


    def __getattr__(self, key):
        try:
            return self[key]
        except KeyError:
            raise AttributeError(key) from None


def _real_diagonal(t):
    return torch.real(t.diagonal()).abs()


class _Front:


    def __init__(self, Mh, Ml, k, bits, block, bits_panel, bits_inverse, threshold, mem, max_raised):
        self.Mh, self.Ml, self.k = Mh, Ml, k
        self.bits, self.block, self.mem = bits, block, mem
        self.n = Mh.shape[0]
        self.cx = _is_complex(Mh)
        self.device, self.dtype = Mh.device, Mh.dtype
        self.bits_panel, self.bits_inverse = bits_panel, bits_inverse
        self.threshold, self.max_raised = threshold, max_raised
        self.residue_plan = rp.moduli_plan(2 * bits, self.cx)
        self.plan_panel = rp.moduli_plan(bits_panel + bits_inverse, self.cx)
        self.row_exp = torch.full((self.n,), bits, dtype=torch.int32, device=self.device)
        sums = torch.zeros((2, self.n), dtype=torch.float64, device=self.device)
        self.resid, self.magnitude = sums[0], sums[1]
        self.n_raised = torch.zeros(1, dtype=torch.int32, device=self.device)
        self.raised_index = torch.zeros(max_raised, dtype=torch.int32, device=self.device)
        self.raised_amount = torch.zeros(max_raised, dtype=torch.float64, device=self.device)
        self.inverses = {}
        self.raise_pivots = max_raised > 0 and threshold is not None

    def rows_per_pass(self, inner, moduli):
        return max(256, int(self.mem / (moduli.n_chan * max(inner, self.block))) // 256 * 256)

    def on_grid(self, ints):

        word = rp.fault_word(self.device)
        word |= (ints.rest != 0).any().to(torch.int32) * 4
        return ints

    def integers(self, r0, r1, c0, c1, bits, moduli, **options):
        return rp.to_integers(self.Mh[r0:r1, c0:c1], self.Ml[r0:r1, c0:c1], bits, moduli, **options)

    def update(self, r0, r1, c0, c1, a0, a1):

        moduli = self.residue_plan
        width = max(self.block, min(a1 - a0, int(self.mem / (moduli.n_chan * (c1 - c0))) // 128 * 128))
        rounds = 0
        for p in range(a0, a1, width):
            q = min(a1, p + width)
            right = self.on_grid(self.integers(c0, c1, p, q, self.bits, moduli, conj=self.cx,
                                               row_exp=self.row_exp[c0:c1]))
            rounds += 1
            height = min(self.rows_per_pass(q - p, moduli), 32768)
            for top in range(r0, r1, height):
                bottom = min(r1, top + height)
                left = self.on_grid(self.integers(top, bottom, p, q, self.bits, moduli,
                                                  row_exp=self.row_exp[top:bottom]))
                self.subtract_lower(left, right, top, bottom, c0, min(c1, bottom))
        return rounds

    def subtract_lower(self, ints_left, ints_right, a, c, c_start, j_end):

        tile_rows, tile_cols = rp.SUPER_TILE
        tile_cols //= 1 + self.cx
        for i in range(a, c, tile_rows):
            i2 = min(c, i + tile_rows)
            for j in range(c_start, min(j_end, i2), tile_cols):
                j2 = min(j_end, j + tile_cols, i2)
                diag = i - j if j2 - 1 > i else None
                buf, rows_pad, cols_pad = rp.modular_tile(ints_left, ints_right, i - a, i2 - a,
                                                          j - c_start, j2 - c_start, diag)
                H, L = self.Mh[i:i2, j:j2], self.Ml[i:i2, j:j2]
                rp.crt_tile(buf, rows_pad, cols_pad, ints_left, ints_right, i - a, i2 - a,
                            j - c_start, j2 - c_start, -1.0, H, L, H, L, None, diag)

    def diagonal_block(self, c0, c1):

        w = c1 - c0
        moduli = self.residue_plan
        Gh, Gl = self.Mh[c0:c1, c0:c1], self.Ml[c0:c1, c0:c1]
        work = torch.zeros((6, w, w), dtype=self.dtype, device=self.device)
        work[0].copy_(Gh)
        work[1].copy_(Gl)
        inner = pow2_exponent(torch.sqrt(_real_diagonal(work[0]))).clamp(-200, 200)
        raised_before = self.n_raised.clone()
        threshold = self.threshold
        ensure_ok(rp.native().fk_cholesky_candidate(
            self.cx, ptr(work[0]), ptr(work[1]), i64(w), w, ptr(work[2]), ptr(work[3]), i64(w),
            ptr(work[4]), ptr(work[5]), i64(w), f64(threshold), c0, ptr(self.n_raised),
            ptr(self.raised_index), ptr(self.raised_amount), self.max_raised, stream()))
        exps = self.row_exp[c0:c1]
        ints_left = rp.to_integers(work[2], work[3], self.bits, moduli, quantise=True, row_exp=exps)
        ints_right = rp.to_integers(work[2], work[3], self.bits, moduli, conj=True, row_exp=exps) \
            if self.cx else ints_left
        if self.raise_pivots:

            fresh = torch.arange(self.max_raised, device=self.device) >= raised_before
            gamma = torch.zeros(self.n, dtype=torch.float64, device=self.device)
            gamma.index_add_(0, self.raised_index.long(), self.raised_amount * fresh)
            add_to_diagonal(Gh, Gl, gamma[c0:c1], +1.0)
        residual = work[0]
        rp.product_of_integers(ints_left, ints_right, -1.0, (Gh, Gl), (residual, None), lower=True)
        abs_sums(residual, None, self.resid[c0:c1], self.resid[c0:c1], diag=0)
        Gh.copy_(work[2])
        Gl.copy_(work[3])
        self.inverses[c0] = (work[4].clone(), work[5].clone(), inner)
        return ints_right

    def panel(self, r0, r1, c0, c1, ints_right, row_weights):

        Th, Tl, inner = self.inverses[c0]
        moduli = self.plan_panel
        ints_inverse = rp.to_integers(Th, Tl, self.bits_inverse, moduli, inner_exp=inner, inner_sign=1,
                                      conj=self.cx)
        step = min(self.rows_per_pass(self.block, moduli), 16384)
        for a in range(r0, r1, step):
            c = min(r1, a + step)
            rows = (self.Mh[a:c, c0:c1], self.Ml[a:c, c0:c1])
            ints_rows = rp.to_integers(rows[0], rows[1], self.bits_panel, moduli, inner_exp=inner, inner_sign=-1)
            X = rp.product_of_integers(ints_rows, ints_inverse)
            ints_x = rp.to_integers(X[0], X[1], self.bits, self.residue_plan, quantise=True,
                                    row_exp=self.row_exp[a:c])
            residual = torch.empty_like(X[0])
            rp.product_of_integers(ints_x, ints_right, -1.0, rows, (residual, None))
            abs_sums(residual, None, self.resid[a:c], self.resid[c0:c1],
                     row_weights=None if row_weights is None else row_weights[a:c])
            rows[0].copy_(X[0])
            rows[1].copy_(X[1])

    def columns(self, c0, c1, r0, r1, first):

        if c1 - c0 <= self.block:
            if first:
                ints_right = self.diagonal_block(c0, c1)
            else:
                ints_right = self.on_grid(self.integers(c0, c1, c0, c1, self.bits, self.residue_plan,
                                                        conj=self.cx, row_exp=self.row_exp[c0:c1]))
            start = c1 if first else r0
            if start < r1:
                self.panel(start, r1, c0, c1, ints_right, None)
            return 1
        middle = c0 + ((_ceil_div(c1 - c0, self.block) + 1) // 2) * self.block
        left_rounds = self.columns(c0, middle, r0, r1, first)
        rounds = self.update(middle if first else r0, r1, middle, c1, c0, middle)
        return max(left_rounds, rounds + self.columns(middle, c1, r0, r1, first))


def eliminate_front(Mh, Ml, k, bits=90, delta=1e-21, block=512, bits_panel=None, bits_inverse=110, n_add=2,
                    threshold=0., mem=4e9, max_raised=256, margin=2, margin1=None, spare=0, vector_test=True,
                    restore_scale=True, exp2_given=None, weights2=None, probe_vectors=64,
                    tolerate_underflow=True):








    k = int(k)
    n = Mh.shape[0]
    n2 = n - k
    if bits_panel is None:
        bits_panel = bits + 4
    require(Mh.dim() == 2 and tuple(Mh.shape) == (n, n) and tuple(Ml.shape) == (n, n)
            and Mh.stride() == Ml.stride() and Mh.stride(1) == 1 and block % 256 == 0,
            'square pair of one layout, block a multiple of 256')
    if Mh.is_complex():
        require(not bool((Mh.diagonal().imag != 0).any()) and not bool((Ml.diagonal().imag != 0).any()),
                'real diagonal')
    if margin1 is None:
        margin1 = 1 if spare else 0
    front = _Front(Mh, Ml, k, bits, block, bits_panel, bits_inverse, threshold, mem, max_raised)
    resid, magnitude = front.resid, front.magnitude

    def rescale(h, l, a, b, lower):
        scale_pow2(h, l, a, b, lower, tolerate_underflow)


    e = pow2_exponent(torch.sqrt(_real_diagonal(Mh)) * (1 + 2 ** -9)) + margin1
    if weights2 is not None:
        e[k:] = pow2_exponent(weights2)
    rescale(Mh, Ml, -e, -e, True)
    add_to_diagonal(Mh[:k, :k], Ml[:k, :k], delta, -1.0)
    abs_sums(Mh[:k, :k], Ml[:k, :k], magnitude[:k], magnitude[:k], diag=0)

    if vector_test:

        v = torch.zeros((2, n), dtype=Mh.dtype, device=Mh.device)
        v[0] = torch.randint(0, 2, (n,), device=Mh.device) * 2 - 1
        y = torch.zeros_like(v)
        if Mh.is_complex():
            v[0] *= torch.where(torch.rand(n, device=Mh.device) < 0.5, 1 + 0j, 1j)
        matvec_check(Mh[:k, :k], Ml[:k, :k], v, y, diag=0)
        matvec_check(Mh[:k, :k], Ml[:k, :k], v, y, adjoint=True, diag=1)

    rounds = front.columns(0, k, 0, k, True)

    n_raised = int(front.n_raised)
    if n_raised > max_raised or (spare and n_raised > spare):
        raise ArithmeticFault('%d raised pivots exceed the room' % n_raised, 'raised')
    idx = front.raised_index[:n_raised].long()
    gamma = front.raised_amount[:n_raised]
    if n_raised:
        magnitude.index_add_(0, idx, gamma.abs())
    if n_raised and vector_test:

        for j, g in zip(idx.tolist(), gamma.tolist()):
            a = y[0][j] + g * v[0][j]
            b = a - y[0][j]
            y[1][j] += (y[0][j] - (a - b)) + (g * v[0][j] - b)
            y[0][j] = a

    if spare:
        n0 = n - spare
        require(n0 >= k and bool((Mh[n0:] == 0).all()) and bool((Ml[n0:] == 0).all()),
                'the spare places are zero')
        n = n0 + n_raised
        n2 = n - k
        new = torch.arange(n0, n, device=Mh.device)

        Mh[new, idx] = (-gamma).to(Mh.dtype)
        Mh[new, new] = gamma.to(Mh.dtype)
        e[new] = e[idx]
        Mh, Ml, e = Mh[:n, :n], Ml[:n, :n], e[:n]
        resid, magnitude = resid[:n], magnitude[:n]
        front.Mh, front.Ml, front.resid = Mh, Ml, resid
        front.row_exp = front.row_exp[:n]
        if vector_test:
            v, y = v[:, :n], y[:, :n]

    if n2 > 0:

        gen = torch.Generator(Mh.device)
        gen.manual_seed(n + k)
        G = torch.randn((k, probe_vectors), generator=gen, dtype=Mh.dtype, device=Mh.device)
        for c0 in range(((k - 1) // block) * block, -1, -block):
            c1 = min(k, c0 + block)
            G[c0:c1] = front.inverses[c0][0].mH @ G[c0:c1]
            if c0:
                G[:c0] -= Mh[c0:c1, :c0].mH @ G[c0:c1]
        est = (Mh[k:, :k] @ G).norm(dim=1) / probe_vectors ** 0.5
        e2 = pow2_exponent(est) + margin
        if exp2_given is None:
            free = (_real_diagonal(Mh)[k:] < 2.0 ** -300) & (est > 2.0 ** -150) & (weights2 is None)
            e2 = torch.where(free, e2, e2.clamp(min=0))
        else:
            e2 = exp2_given
        rescale(Mh[k:, :k], Ml[k:, :k], -e2, None, False)
        rescale(Mh[k:, k:], Ml[k:, k:], -e2, -e2, True)
        e[k:] += e2
        abs_sums(Mh[k:, :k], Ml[k:, :k], magnitude[k:], magnitude[:k])
        abs_sums(Mh[k:, k:], Ml[k:, k:], magnitude[k:], magnitude[k:], diag=0)
        if vector_test:
            matvec_check(Mh[k:], Ml[k:], v, y[:, k:], diag=k)
            matvec_check(Mh[k:, :k], Ml[k:, :k], v[:, k:], y, adjoint=True)
            matvec_check(Mh[k:, k:], Ml[k:, k:], v[:, k:], y[:, k:], adjoint=True, diag=1)
        rounds = max(rounds, front.columns(0, k, k, n, False))
        rounds = max(rounds, front.update(k, n, k, n, 0, k))

    if vector_test:
        t = torch.zeros_like(v)
        matvec_check(Mh[:, :k], Ml[:, :k], v, t, adjoint=True, diag=0)
        matvec_check(Mh[:, :k], Ml[:, :k], t, y, -1.0, diag=0)
        if n2:
            matvec_check(Mh[k:, k:], Ml[k:, k:], v[:, k:], y[:, k:], -1.0, diag=0)
            matvec_check(Mh[k:, k:], Ml[k:, k:], v[:, k:], y[:, k:], -1.0, adjoint=True, diag=1)

    front.inverses.clear()
    require(n < 2 ** 22 and 0 <= n_add < 2 ** 20 and rounds < 2 ** 24,
            'sizes within the bounds of the a-priori term')

    eta = 2 ** -104 * (rounds + 2 * n_add)
    row_bound = (resid * (1 + 2 ** -51) + eta * (magnitude + (rounds + 1) * n)) * SUM_FACTOR
    below = bool((row_bound[:k] <= delta).all())
    finite = bool(torch.isfinite(row_bound).all())
    vt = 0.0
    if vector_test:
        allowed = row_bound + n * 2 ** -98
        vt = float(((y[0] + y[1]).abs() / allowed).max())

    report = FrontReport(
        n=n, k=k, rounds=rounds, vector_test=vt,
        resid1=float(resid[:k].max()),
        resid2=float(resid[k:].max()) if n2 else 0.0,
        apriori=float((eta * (magnitude + (rounds + 1) * n)).max()),
        min_pivot=float(torch.real(Mh[:k].diagonal()).min()) ** 2,
        n_raised=n_raised,
        raised_index=front.raised_index[:n_raised].tolist(),
        raised_amount=front.raised_amount[:n_raised].tolist(),
        exponents=e, row_bound=row_bound,
        max_exp2=int(e2.max()) if n2 else 0,
        exp2=e2 if n2 else None)

    rp.raise_if_fault()
    if not (below and finite):
        raise ArithmeticFault('residual bound %.2e above delta = %.2e' % (float(row_bound[:k].max()), delta),
                              'surplus')
    if not vt <= 1:
        raise ArithmeticFault('check product off by %.2e of the bound' % vt, 'check')
    if n2:

        add_to_diagonal(Mh[k:, k:], Ml[k:, k:], row_bound[k:].contiguous(), -1.0)
        if restore_scale:
            ex = e[k:].contiguous()
            rescale(Mh[k:, k:], Ml[k:, k:], ex, ex, True)
    rp.raise_if_fault()
    return report


def gram_lower_bound(A, E=None, bits=90, n_add=0):




    ah, al, _ = rp.rows_of_op(A, 'H')
    cx = _is_complex(ah)
    moduli = rp.moduli_plan(2 * bits, cx)
    n = ah.shape[0]
    left = rp.to_integers(ah, al, bits, moduli, conj=cx)
    right = rp.to_integers(ah, al, bits, moduli) if cx else left
    C = rp.as_pair(E) if E is not None else None
    Mh, Ml = rp.product_of_integers(left, right, 1.0, C, lower=True)
    B = rp.error_bound(left, right)
    ew = pow2_exponent(torch.maximum(left.norm, torch.sqrt(_real_diagonal(Mh))))
    w = rp.exact_pow2(ew)
    iw = rp.exact_pow2(-ew)
    S = torch.zeros((2, n), dtype=torch.float64, device=Mh.device)
    abs_sums(Mh, Ml, S[0], S[0], iw, iw, diag=0)
    if C is not None:
        abs_sums(C[0], C[1], S[1], S[1], iw, iw, diag=0)

    def weighted(u):
        return torch.sum(u * iw)

    shift = w * (B.row1 * weighted(B.col1) + B.col1 * weighted(B.row1) + B.row2 * weighted(B.col2)
                 + B.col2 * weighted(B.row2) + S[0] * (2 ** -104 * (1 + 2 * n_add)) + S[1] * 2 ** -145) \
        * SUM_FACTOR * SUM_FACTOR
    shift = shift.clamp(min=2 ** -600)
    require(bool(torch.isfinite(shift).all()), 'finite shift')
    add_to_diagonal(Mh, Ml, shift, -1.0)
    return Mh, Ml, float((shift * iw * iw).max())


def form_below_ball(ball, n_add=0, weights=None):





    h, l, rad = ball.parts()
    h, l = h.contiguous(), l.contiguous()
    n = h.shape[0]
    if h.is_complex():
        h.diagonal().imag.zero_()
        l.diagonal().imag.zero_()
    scales = torch.sqrt(_real_diagonal(h))
    if weights is not None:
        k, v = weights
        scales = torch.cat((scales[:k], v))
    ew = pow2_exponent(scales)
    w, iw = rp.exact_pow2(ew), rp.exact_pow2(-ew)
    S = torch.zeros((2, n), dtype=torch.float64, device=h.device)
    abs_sums(rad.contiguous(), None, S[0], S[0], iw, iw, diag=0)
    if n_add:
        abs_sums(h, l, S[1], S[1], iw, iw, diag=0)
    row_bound = (w * (S[0] + S[1] * (2 ** -103 * n_add)) * SUM_FACTOR * SUM_FACTOR).clamp(min=2 ** -600)
    require(bool(torch.isfinite(row_bound).all()), 'finite row_bound')
    add_to_diagonal(h, l, row_bound, -1.0)
    return h, l, float((row_bound * iw * iw).max())

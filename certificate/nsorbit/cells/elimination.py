from fractions import Fraction

import numpy as np
import torch
from torch.linalg import cholesky, cholesky_ex, solve_triangular

from nsorbit.arith import front
from nsorbit.arith.backends import BallBackend, index_concat, index_tensor
from nsorbit.arith.balls import Ball, Exact, rational_to_ball, short_product_batch
from nsorbit.arith.checks import require
from nsorbit.arith.residue_product import exact_pow2 as pow2
from nsorbit.arith.residue_product import moduli_plan, raise_if_fault, row_norms, to_integers
from nsorbit.cells.field_products import column_weights


ROUND_UP = 1 + 2. ** -50

SUM_UP = 1 + 2. ** -30


def _diag(t):
    return t.diagonal(dim1=-2, dim2=-1)


def _real_diagonal(*mats):

    for t in mats:
        _diag(t).imag.zero_()


def _card_eye(n):
    return torch.eye(n, dtype=torch.float64, device='cuda')


def _card_zeros(shape):
    return torch.zeros(shape, dtype=torch.float64, device='cuda')


def _equilibrate(A, d):

    return A * d[..., :, None] * d[..., None, :]


def _hermitian_lower(t):

    return (torch.tril(t) + torch.tril(t, -1).mH).resolve_conj()


def _entry_bound(E):

    return ((E.hi.real.abs() + E.hi.imag.abs()) * ROUND_UP + E.rad) * ROUND_UP


def _line_sums_bound(E):

    b = _entry_bound(E)
    return torch.maximum(b.sum(0).max(), b.sum(1).max())


def park_snapshot(ar, frequency_free, n0, host_limit=8e9):


    F, Fy, Hyy, coupled_to, shares, col_sets = frequency_free
    N = F.shape[0]
    parts = (lambda X: X.parts()) if ar.is_ball else (lambda X: (X,))
    cut = sorted(set(range(0, n0, 2048)) | set(range(n0, N, 2048)) | {N})
    strips = [(a, b, b if ar.is_ball else N) for a, b in zip(cut, cut[1:])]
    entries = sum((b - a) * e for a, b, e in strips)
    entries += sum(g.shape[0] * len(i) for g, i in zip(Fy, col_sets))
    big = entries * (40 if ar.is_ball else 16) > host_limit

    def keep(t):
        if big:
            return torch.empty(t.shape, dtype=t.dtype, pin_memory=True).copy_(t)
        return t.clone()

    strip_copies = [(a, b, e, [keep(t[a:b, :e]) for t in parts(F)]) for a, b, e in strips]
    band_copies = [(i, [keep(t[:, i]) for t in parts(g)]) for g, i in zip(Fy, col_sets)]
    return strip_copies, band_copies, big, coupled_to, shares


HOST_ARENA = {}


class _MappedBytes:


    def __init__(self, h):
        self.__cuda_array_interface__ = {
            'version': 2, 'typestr': '|u1', 'shape': (len(h),),
            'data': (h.data_ptr(), False)}


def zero_strips(ar, rows, n, host_limit=40e9):


    total = sum(r or 0 for r in rows) * n
    if not ar.is_ball or (total + n * n) * 40 < host_limit:
        return [None if r is None else ar.zeros(r, n) for r in rows]
    if HOST_ARENA.get('n', 0) < total * 40:
        HOST_ARENA.clear()
        h = torch.empty(int(total * 44), dtype=torch.uint8, pin_memory=True)
        mapped = torch.as_tensor(_MappedBytes(h), device='cuda')
        HOST_ARENA.update(n=len(h), h=h, d=mapped)
        require(mapped.data_ptr() == h.data_ptr(), 'host memory is mapped at the same address')
    torch.cuda.synchronize()
    arena = HOST_ARENA['d'][:total * 40]
    arena.zero_()
    strips, o = [], 0
    for r in rows:
        if r is None:
            strips.append(None)
            continue
        k = r * n

        mid, low, rad = (arena[o + s * k:o + e * k] for s, e in ((0, 16), (16, 32), (32, 40)))
        strips.append(Ball.leaf(mid.view(torch.complex128).view(r, n),
                                low.view(torch.complex128).view(r, n),
                                rad.view(torch.float64).view(r, n)))
        o += 40 * k
        require(o % 16 == 0, 'aligned strips')
    return strips


def eliminate_y(ar, F, Fy, Hyy, coupled_to, ix_x, ix_rows, n_x, n_cols, info):



    F = F.pop()
    N = F.shape[0]
    hold = index_tensor(np.arange(n_x - n_cols, n_x))
    index_of = {'x': ix_x}
    col_sets = [index_concat([index_of.get(kind, ix_rows)[j] for kind, j in t] + [hold], True)
                for t in coupled_to]
    pivots = []

    if not ar.is_ball:
        for H, G, ii in zip(Hyy, Fy, col_sets):

            d = torch.rsqrt(_diag(H).real.abs())
            C, failed = cholesky_ex(_equilibrate(H, d))
            require(not bool(failed) and bool((_diag(C).real > 0).all()), 'H_j is positive definite')
            pivots.append(float(_diag(C).real.min()) ** 2)

            Y = solve_triangular(C, G[:, ii] * d[:, None], upper=False)
            F[ii[:, None], ii[None]] -= Y.mH @ Y
        if info is not None:
            info.update(min_pivot=min(pivots))
        if N == n_x:
            return F

        Y = solve_triangular(cholesky(-F[n_x:, n_x:]), F[n_x:, :n_x], upper=False)
        return F[:n_x, :n_x] + Y.mH @ Y

    everything = torch.arange(N, device='cuda') if N > 4096 else index_tensor(np.arange(N))
    every_row = slice(None)
    batch = max(4, int(1e8 / N / 250))
    for first in range(0, len(col_sets), batch):
        group = range(first, min(first + batch, len(col_sets)))
        LG = ar.zeros(sum(Hyy[n].shape[0] for n in group), N)
        o = 0
        checks = []
        for n in group:
            ii = col_sets[n]
            H = ar.view(Hyy[n], _hermitian_lower)
            G = Fy[n]
            Hyy[n] = Fy[n] = None
            _real_diagonal(H.hi, H.lo)
            hi = H.hi
            m = len(hi)
            d = torch.rsqrt(_diag(hi).real.abs())
            C, failed = cholesky_ex(_equilibrate(hi, d))
            smallest = _diag(C).real.min()

            L = ar.data(solve_triangular(C, torch.diag(d).to(C.dtype), upper=False).contiguous())
            E = ar.evaluate(ar.mm(L, ar.mm(H, ar.adjoint(L))) - ar.data(_card_eye(m)))
            checks.append(torch.stack([failed.double(), smallest, _line_sums_bound(E) * SUM_UP]))

            rows_j = ar.evaluate(ar.mm(L, ar.view(G, lambda v: v[:, ii])))
            for target, source in zip(LG.parts(), rows_j.parts()):
                target[o:o + m, ii] = source
            o += m
            del G
        checks = torch.stack(checks)
        excess = float(checks[:, 2].max())
        pivots.append(float(checks[:, 1].min()) ** 2)
        require(not bool(checks[:, 0].any()) and 0 <= excess < 2. ** -20,
                'every H_j is positive definite, with |L H L* - I| < 2^-20')

        f = 1 / (1 - Exact(excess))
        for a in range(0, N, 3072):
            panel = ar.hm(ar.slice(LG, every_row, slice(a, None)), ar.slice(LG, every_row, slice(a, a + 3072)))
            ar.accumulate(F, everything[a:], everything[a:a + 3072], panel, -f)
        del LG, panel

    radius = F.parts()[2]
    hi, lo, allowance = front.form_below_ball(
        F, 1, (0, column_weights(_diag(F.parts()[0]), n_x - n_cols, n_x)))
    del F
    if info is not None:
        info.update(min_pivot=min(pivots), diagonal_allowance=allowance)
    if N == n_x:
        raise_if_fault()
        return hi, lo

    def exact_ball(a, b):
        return Ball.leaf(a.contiguous(), b.contiguous(), _card_zeros(a.shape))


    D = exact_ball(-_hermitian_lower(hi[n_x:, n_x:]), -_hermitian_lower(lo[n_x:, n_x:]))
    n_u = N - n_x
    d = torch.rsqrt(_diag(D.hi).real)
    L = ar.data(solve_triangular(cholesky(_equilibrate(D.hi, d)), torch.diag(d).to(hi.dtype), upper=False))
    E = ar.evaluate(ar.mm(L, ar.mm(D, ar.adjoint(L))) - ar.data(_card_eye(n_u)))
    excess = float(_line_sums_bound(E)) * SUM_UP
    require(excess < 1e-6, '|L D L^H - I| < 1e-6 for the row multipliers')
    del D, E


    LB = ar.zeros(n_u, n_x)
    for a in range(0, n_x, 4096):
        b = min(n_x, a + 4096)
        panel = ar.evaluate(ar.mm(L, exact_ball(hi[n_x:, a:b], lo[n_x:, a:b])))
        for target, source in zip(LB.parts(), panel.parts()):
            target[:, a:a + 4096] = source
    del L


    radius.zero_()
    W = Ball.leaf(hi, lo, radius)
    for a in range(0, n_x, 3072):
        e = min(n_x, a + 3072)
        panel = ar.hm(ar.slice(LB, every_row, slice(a, None)), ar.slice(LB, every_row, slice(a, e)))
        ar.accumulate(W, everything[a:n_x], everything[a:e], panel, 1 - Exact(excess))
    del LB, W, panel

    hi, lo, radius = (t[:n_x, :n_x] for t in (hi, lo, radius))
    _real_diagonal(hi, lo)

    ew = front.pow2_exponent(column_weights(_diag(hi), n_x - n_cols, n_x))
    w, iw = pow2(ew), pow2(-ew)
    sums = _card_zeros((2, n_x))
    front.abs_sums(radius, None, sums[0], sums[0], iw, iw, diag=0)
    front.abs_sums(hi, lo, sums[1], sums[1], iw, iw, diag=0)
    lowered = w * (sums[0] + sums[1] * 2. ** -102) * front.SUM_FACTOR * front.SUM_FACTOR
    lowered = lowered.clamp(min=2. ** -600)
    require(bool(torch.isfinite(lowered).all()), 'the diagonal allowance is finite')
    front.add_to_diagonal(hi, lo, lowered, -1.)
    raise_if_fault()
    if info is not None:
        info.update(eps=excess)
    return hi, lo


def inverse_factor(ar, H, refine=False):


    g = ar.mid(H)
    d = _diag(g).real
    require(bool((d > 0).all()), 'the matrix is positive definite (its diagonal is positive)')
    d = torch.rsqrt(d)
    C, failed = cholesky_ex(_equilibrate(g, d))
    require(refine or not bool(failed.any()), 'the matrix is positive definite')
    L = solve_triangular(C, torch.diag_embed(d).to(g.dtype), upper=False)
    if not ar.is_ball:
        return L, 0.

    n = g.shape[-1]
    if refine:
        L[failed > 0] = torch.eye(n, dtype=L.dtype, device='cuda')
    stacked = g.dim() == 3
    L = ar.data(L)
    I = Ball.leaf(_card_eye(n))

    def residual(L):

        if stacked:
            LHL = short_product_batch(L, short_product_batch(H, ar.adjoint(L)))
        else:
            LHL = ar.mm(L, ar.mm(H, ar.adjoint(L)))
        return (LHL - I).evaluate()

    E = residual(L)
    steps = 5 * refine
    while steps:
        steps -= 1

        x = (L - Ball.leaf((.5 * (E.hi @ L.hi)).contiguous())).evaluate()
        x_hi, x_lo, x_rad = x.parts()
        L = Ball.leaf(x_hi, x_lo, torch.zeros_like(x_rad))
        E = residual(L)
        largest = E.hi.abs().amax(dim=(-2, -1))
        if not bool(((1e-21 < largest) & (largest < .1)).any()):
            break

    b = _entry_bound(E)
    eps = torch.maximum(b.sum(-1).amax(-1), b.sum(-2).amax(-1)) * SUM_UP
    require(refine or bool((eps < 1e-6).all()), '|L H L^H - I| < 1e-6')
    return L, eps


def hermitian_ball(ar, X):

    if not ar.is_ball:
        return _hermitian_lower(X)
    X = ar.view(X, _hermitian_lower)
    _real_diagonal(*X.parts()[:2])
    return X


def batch_from_ball(X, n_cols=0):


    hi, lo, r = X.evaluate().parts()
    _real_diagonal(hi, lo)
    n = hi.shape[-1]
    w = pow2(front.pow2_exponent(column_weights(_diag(hi), n - n_cols, n)))
    q = torch.tril(r) / w[:, :, None] / w[:, None, :]
    lowered = (w * w * (q.sum(2) + q.sum(1)) * (1 + 2. ** -29)).clamp(min=2. ** -600)
    rounding = (_diag(hi).real.abs() + lowered) * 2. ** -102
    exact = Ball.leaf(_diag(hi).real.contiguous(), _diag(lo).real.contiguous())
    y = (exact - Ball.leaf(((lowered + rounding) * ROUND_UP).contiguous())).evaluate()
    require(bool((y.rad <= rounding).all()) and bool(torch.isfinite(lowered).all()),
            'the lowered diagonal is exact within its allowance')
    _diag(hi).real.copy_(y.parts()[0])
    _diag(lo).real.copy_(y.parts()[1])
    return hi, lo, float((lowered / w / w).max())


class FrequencyForm:







    def __init__(self, ar, F, Fy, Hyy, coupled_to, ix_x, ix_rows, n_x, Y1, own, n_xi, kind,
                 n_cols, hold_owner):
        F = F.pop()
        N = F.shape[0]
        hold = torch.arange(n_x - n_cols, n_x, device='cuda')
        self.n_cols, self.ar, self.n_x, self.n_xi, self.kind = n_cols, ar, n_x, n_xi, kind
        every = slice(None)


        n_u = N - n_x
        C1 = ar.zeros(n_u, N)
        C2 = ar.zeros(n_u, n_u)
        self.n_tests = [len(ix_rows[i]) for i in own]
        eps_max = 0
        is_ball = 1 if ar.is_ball else 0

        for p, i in enumerate(own):
            joined = [(ix_x if side == 'x' else ix_rows)[j] for (side, j) in coupled_to[p]]
            ii = torch.sort(torch.cat(joined + [hold])).values
            H, G, Y = Hyy[p], Fy[p], Y1[p]
            Hyy[p] = Fy[p] = Y1[p] = None
            b = H.shape[0]
            L, eps = inverse_factor(ar, hermitian_ball(ar, H))

            f = 1 / (1 - Exact(float(eps)))
            eps_max = max(eps_max, float(eps))
            t = ix_rows[i] - n_x
            Z0 = ar.mm(L, ar.view(G, lambda g: g[:, ii]))
            Z1 = ar.mm(L, ar.adjoint(ar.slice(Y, every, slice(0, b))))
            del G
            for a in range(0, len(ii), 4096):
                ar.accumulate(F, ii[a * is_ball:], ii[a:a + 4096],
                              ar.hm(ar.slice(Z0, every, slice(a * is_ball, None)),
                                    ar.slice(Z0, every, slice(a, a + 4096))), -f)
            ar.accumulate(C1, t, ii, ar.hm(Z1, Z0), -f)
            ar.accumulate(C1, t, ix_x[i], ar.slice(Y, every, slice(b, None)), 1)
            ar.accumulate(C2, t, t, ar.hm(Z1, Z1), f)

        self.eps_y = eps_max
        self.n_fronts = 0
        X = slice(0, n_x)
        U = slice(n_x, N)

        if kind == 'coupled':
            def clone(M, r, c):
                return ar.view(M, lambda m: m[r, c].clone())

            def clone_t(M, r, c):
                return ar.view(M, lambda m: m[r, c].t().clone())

            self.pieces = [None, clone_t(F, U, X), hermitian_ball(ar, clone(F, U, U)),
                           clone_t(C1, every, X), clone(C1, every, U), None, C2]
            del C1
            self.pieces[5] = ar.adjoint(self.pieces[4])
            if ar.is_ball:
                weights = column_weights(F.parts()[0].diagonal()[:n_x], n_x - n_cols, n_x)
                self.pieces[0] = front.form_below_ball(ar.slice(F, X, X), 0, (0, weights))[:2]
            else:
                self.pieces[0] = clone(F, X, X)
            return


        self.pieces = {}
        for p, i in enumerate(own):
            require(set(coupled_to[p]) <= {('x', i), ('t', i)},
                    'an uncoupled cell joins no two modes')
            size = (len(ix_x[i]), len(ix_rows[i]), self.count_xi(ix_x[i]))
            self.pieces.setdefault(size, []).append(p)

        def gather(M, r, c):
            return ar.view(M, lambda m: m[r[:, :, None], c[:, None, :]])

        for size, members in self.pieces.items():
            x = torch.stack([torch.cat([ix_x[own[p]], hold]) for p in members])
            u = torch.stack([ix_rows[own[p]] for p in members])
            c = gather(C1, u - n_x, u)
            X0 = gather(F, x, x)
            if n_cols:

                others = [q for q, p in enumerate(members) if p != hold_owner]
                for part in (X0.parts() if ar.is_ball else (X0,)):
                    part[others, -n_cols:, -n_cols:] = 0
            self.pieces[size] = (members, [
                hermitian_ball(ar, X0), gather(F, u, x), hermitian_ball(ar, gather(F, u, u)),
                gather(C1, u - n_x, x), c, ar.adjoint(c), gather(C2, u - n_x, u - n_x)])

    def count_xi(self, col_sets):

        return int((col_sets < self.n_xi).sum())

    def frequencies(self, omegas, repeat):

        a = torch.tensor([rational_to_ball(Fraction(w)) for w in omegas],
                         dtype=torch.float64, device='cuda')
        a = a.repeat_interleave(torch.tensor(repeat, device=a.device), dim=0).t().contiguous()
        return Ball.leaf(*a) if self.ar.is_ball else a[0]

    def block(self, omegas):

        ar = self.ar
        Bx, Ut, D0, Cxt, Cu, CuH, C2 = self.pieces
        o = self.frequencies(omegas, self.n_tests)
        r = o[:, None]
        c = o[None, :]

        def dg(M):
            return ar.mid(M).diagonal().real


        of = ar.mid(o)
        w = pow2(-front.pow2_exponent(
            (of * of * dg(C2) - dg(D0) - 2 * of * dg(Cu)).abs().sqrt()))
        wl = Ball.leaf(w) if ar.is_ball else w

        D = ar.evaluate((r * r * C2 - D0 - r * Cu - CuH * c) * wl[:, None] * wl[None, :])
        C, failed = torch.linalg.cholesky_ex(ar.mid(D))
        require(not failed, 'D is positive definite')
        L = torch.linalg.solve_triangular(
            C, torch.eye(len(C), dtype=C.dtype, device=C.device), upper=False)
        del C
        eta = 2. ** -36

        if not ar.is_ball:
            Z = ((Ut + Cxt * c) * wl[None, :]) @ L.t()
            return Bx + Z.conj() @ Z.t()

        B1 = BallBackend(64)
        B2 = BallBackend(80)
        B1.sharp = False
        B2.sharp = False
        L = ar.data(L)

        Nn = B1.product_nt(B1.product_nt(L, D.conj().evaluate()), L.conj().evaluate())
        del D
        n_rows = len(Nn.hi)
        norm = float(_line_sums_bound(Nn))
        del Nn
        self.eps = max(Fraction(norm * (1 + 2. ** -40)) - 1, Fraction(0))
        require(self.eps < 1e-6 and n_rows < 8192,
                '|L D L*| <= 1 + 1e-6 with fewer than 2^13 rows')
        Bt = ar.evaluate((Ut + Cxt * c) * wl[None, :] * Exact(1 - self.eps - Fraction(eta)))
        hi, lo, e = B2.product_nt(Bt, L).parts()
        del Bt, L
        e = row_norms(e, range_check=False)
        qq = to_integers(hi, lo, 71, moduli_plan(144, 1), quantise=True, no_channels=True)
        e = (e + qq.rest_before_quant) * (1 + 2. ** -50)
        del qq
        hi, lo, self.allowance = front.gram_lower_bound((hi.t(), lo.t()), Bx, 72, 2)

        factor = 2.01 / eta * len(e) * (1 + 2. ** -40)
        front.add_to_diagonal(hi, lo, (e * e * factor).clamp(min=2. ** -600), -1.)
        return hi, lo

    def blocks(self, omegas):




        ar = self.ar
        n_cols = self.n_cols
        out = {}
        n_l = len(omegas)
        for (nx, nt, kx), (members, P) in self.pieces.items():
            nb = len(members)
            step = max(1, int(1.2e9 / (nb * (nx + n_cols) ** 2 * 40)))
            for a in range(0, n_l, step):
                m = min(step, n_l - a)
                Bx, U, D0, Cx, Cu, CuH, C2 = [ar.view(M, lambda s: s.repeat(m, 1, 1)) for M in P]
                o = self.frequencies([omegas[a + i][n] for i in range(m) for n in members], 1)
                r = ar.view(o, lambda s: s[:, None, None])
                D = ar.evaluate(r * r * C2 - D0 - r * (Cu + CuH))
                L, eps = inverse_factor(ar, D)
                Bu = ar.evaluate(U + r * Cx)

                if ar.is_ball:
                    def col(v):
                        return Ball.leaf(v[:, None, None].contiguous())


                    Z = short_product_batch(L, Bu)
                    Z = short_product_batch(Z, Z, True)
                    S = (Bx + Z - col(eps) * Z).evaluate()

                    L, eps = inverse_factor(
                        ar, hermitian_ball(ar, S.view(lambda s: s[:, :kx, :kx].contiguous())), True)
                    Z = short_product_batch(L, S.view(lambda s: s[:, :kx, kx:]))
                    Z = short_product_batch(Z, Z, True)
                    S0 = S
                    S = (S.view(lambda s: s[:, kx:, kx:]) - Z - col(2 * eps) * Z).evaluate()

                    for zz, small in enumerate((eps < 1e-17).tolist()):
                        if small:
                            continue
                        n_ = S0.shape[-1]
                        weights = column_weights(S0.parts()[0][zz].diagonal(), n_ - n_cols, n_)
                        hi, lo, _ = front.form_below_ball(
                            S0.view(lambda s: s[zz].clone()), 2, (0, weights))
                        weights2 = (column_weights(hi.diagonal()[kx:], n_ - kx - n_cols, n_ - kx)
                                    if n_cols else None)
                        report = front.eliminate_front(hi, lo, kx, n_add=0, margin=3, margin1=1,
                                                       weights2=weights2)
                        require(report.n_raised == 0,
                                'the interior block is positive definite (no pivot raised)')
                        S.parts()[0][zz] = hi[kx:, kx:]
                        S.parts()[1][zz] = lo[kx:, kx:]
                        S.parts()[2][zz] = 0.
                        self.n_fronts += 1
                    del S0
                else:
                    Z = L @ Bu
                    S = Bx + Z.mH @ Z
                    Z = inverse_factor(ar, S[:, :kx, :kx])[0] @ S[:, :kx, kx:]
                    S = S[:, kx:, kx:] - Z.mH @ Z

                out.update({(a + i, n): (S, i * nb + j)
                            for i in range(m) for j, n in enumerate(members)})
        return out


class FormTail:


    def _finish_form(self):
        self.product_store = self.shifted_cache = self.K0_cache = self.closing_data = None
        self.LG_r = self.LG_v = self.hold_rhat = None
        self.port_w.clear()
        self.port_u.clear()
        if self.n_all > 20000 and self.n_ports and len(self.index_of) > 1:
            self.ports['w'].clear()
            self.ports['u'].clear()
        own = [i for i in range(self.n_modes) if self.is_own[i]]

        if self.part == 'A':
            ix_x, ix_rows = self.ix_x, self.ix_rows
            out = (
                self.F,
                [self.Fy[i] for i in own],
                [self.Hyy[i] for i in own],
                [{(side, own.index(j)) for (side, j) in self.y_touch[i]} for i in own],
                [{k: str(v) for k, v in weights.items()} for weights in self.w_alpha],
                [torch.sort(torch.cat([(ix_x if side == 'x' else ix_rows)[j]
                                       for (side, j) in self.y_touch[i]] + [ix_x[i][:0]])).values
                 for i in own],
            )
            self.F = self.Fy = None
            return out

        for table in (self.test_phi, self.row_W, self.row_O, self.row_Or, self.S_mult,
                      self.LG_low, self.OmV):
            table.clear()
        holder = [self.F]
        self.F = None
        Fy = [self.Fy[i] for i in own]
        self.Fy.clear()
        Hyy = [self.Hyy[i] for i in own]
        touch = [self.y_touch[i] for i in own]

        opt = self.opt
        if opt.get('frequency_form'):
            require(all(self.modes[i]['omega'] == 0 and self.modes[i]['has_rows'] for i in own)
                    and all('omega_ref' in mode for mode in self.modes),
                    'the frequency form is made with omega = 0 on rows of every own mode, '
                    'and omega_ref given')
            return FrequencyForm(self.ar, holder, Fy, Hyy, touch, self.ix_x, self.ix_rows,
                                 int(self.n_x), [self.own_row_freq[i] for i in own], own,
                                 int(self.off_xi[-1]), opt['frequency_form'], int(self.n_cols),
                                 opt.get('hold_owner', 0))

        form = eliminate_y(self.ar, holder, Fy, Hyy, touch, self.ix_x, self.ix_rows, self.n_x,
                           self.n_cols, self.info)
        return form, dict(n_xi=int(self.off_xi[-1]), off_x=self.off_x, off_xi=self.off_xi,
                          off_rows=self.off_rows, n_x=int(self.n_x), n_all=int(self.n_all))








import numpy as np
import torch

from . import balls as bl
from . import residue_product as rp
from .checks import require

DEVICE = 'cuda'


def to_device(x):

    if x.is_cuda:
        return x
    return x.contiguous().pin_memory().to(DEVICE, non_blocking=True)


_INDEX_CACHE = {}
_INDEX_CACHE_LIMIT = 20000


def index_tensor(a):





    a = np.ascontiguousarray(a)
    key = (a.dtype.str, a.shape, a.tobytes(), torch.cuda.current_device())
    u = _INDEX_CACHE.get(key)
    if u is not None:
        return u
    if len(_INDEX_CACHE) > _INDEX_CACHE_LIMIT:
        _INDEX_CACHE.clear()
    host = a.copy()
    u = to_device(torch.as_tensor(host))
    host.flags.writeable = False
    u._host = host
    if host.dtype == np.int64 and host.size:
        u._index_summary = (int(host.min()), int(host.max()), bool(np.unique(host).size == host.size))
    _INDEX_CACHE[key] = u
    return u


def index_concat(parts, sort=False):

    if not all(hasattr(p, '_host') for p in parts):
        u = torch.cat(parts)
        return torch.sort(u).values if sort else u
    host = np.concatenate([p._host for p in parts])
    if sort:
        host = np.sort(host)
    if host.size <= 4096:
        return index_tensor(host)
    u = to_device(torch.as_tensor(host))
    u._host = host
    lo, hi = int(host.min()), int(host.max())
    u._index_summary = (lo, hi, bool(lo >= 0 and np.bincount(host).max() <= 1))
    return u


def index_host(u):

    host = getattr(u, '_host', None)
    return host if host is not None else u.cpu().numpy()


class FloatBackend:


    is_ball = False

    def table(self, X, *, precision=None):

        rows, cols = X.nrows(), X.ncols()
        values = np.zeros((rows, cols), dtype=np.float64)
        for i, j in np.ndindex(rows, cols):
            values[i, j] = float(X[i, j].mid())
        return to_device(torch.as_tensor(values))

    def data(self, a):
        return to_device(torch.as_tensor(a))

    @staticmethod
    def num(c):

        if isinstance(c, complex):
            return complex(c)
        if hasattr(c, 're'):
            return complex(float(c.re), float(c.im))
        return float(c)

    def scale(self, c, X):
        c = self.num(c)
        if isinstance(c, complex) and c.imag == 0:
            c = c.real
        return c * X

    def mm(self, X, Y):
        if Y.is_complex():
            return X.to(Y.dtype) @ Y
        return (X @ Y).to(X.dtype)

    def hm(self, X, Y):

        return self.mm(X.mH, Y)

    def kron(self, X, Y):
        return torch.kron(X.contiguous(), Y.contiguous())

    def zeros(self, m, n, cx=True):
        return torch.zeros((m, n), dtype=torch.complex128 if cx else torch.float64, device=DEVICE)

    def cat(self, parts, dim=0):
        if any(p.is_complex() for p in parts):
            parts = [p.to(torch.complex128) for p in parts]
        return torch.cat(parts, dim=dim)

    def view(self, X, f):
        return f(X)

    def add_into(self, S, i, j, X):
        S[i, j] += X

    def adjoint(self, X):
        return X.mH.resolve_conj()

    def accumulate(self, S, i, j, X, f=1, adjoint=False):

        X = self.scale(f, X.mH if adjoint else X)
        if i is None:
            rows = slice(None)
        else:
            rows = i[:, None] if j is not None else i
        if j is None:
            cols = slice(None)
        else:
            cols = j[None] if i is not None else j
        S[rows, cols] += X

    def slice(self, X, a, b):
        return X[a, b]

    def evaluate(self, X):
        return X

    def mid(self, X):
        return X


class BallBackend:










    is_ball = True
    SHORT_K = 160

    def __init__(self, bits=100, smw=4e8, dispatch='smw', summation='two_pass', keep_low_parts=None):
        require(dispatch in ('smw', 'plain'), 'dispatch is smw or plain')
        require(summation in ('two_pass', 'direct'), 'summation is two_pass or direct')
        self.bits = bits
        self.smw = smw
        self.dispatch = dispatch
        self.summation = summation
        if keep_low_parts is not None:
            bl.configure(keep_low_parts)
        self.residues = rp
        self.balls = bl
        self.Ball = bl.Ball
        self.sharp = True

    def table(self, X, *, precision):






        from .precision import working_precision
        rows, cols = X.nrows(), X.ncols()
        pieces = np.zeros((3, rows, cols), dtype=np.float64)
        with working_precision(precision):
            for i, j in np.ndindex(rows, cols):
                v = X[i, j]
                if v == 0 and v.is_exact():
                    continue
                hi = float(v.mid())
                lo = float((v - hi).mid())
                err = float(abs(v - hi - lo).upper())
                pieces[0, i, j] = hi
                pieces[1, i, j] = lo
                pieces[2, i, j] = err * (1 + 2.0 ** -50) + 1e-320
        hi, lo, rad = pieces
        require(bool(np.isfinite(pieces).all())
                and bool((np.abs(lo) <= 2.0 ** -53 * np.abs(hi)).all())
                and bool((rad >= 0).all()),
                'table: finite, normalised pairs, radius >= 0')
        u = to_device(torch.as_tensor(pieces))
        return bl.Ball.leaf(u[0], u[1], u[2])

    def data(self, a):

        u = to_device(torch.as_tensor(a)).contiguous()
        return bl.Ball.leaf(u, torch.zeros_like(u), torch.zeros(u.shape, dtype=torch.float64, device=u.device))

    def scale(self, c, X):

        c = bl.Exact.of(c)
        c = bl.Exact(c.re, c.im, literal=(abs(c.re) + abs(c.im) == 1))
        if c.re == 0 and c.im == 0:
            return self.zeros(*X.shape, cx=X.complex_)
        return c * X

    def evaluate(self, X):
        return X.evaluate()

    def view(self, X, f):
        return X.view(lambda u: f(u).contiguous())

    def as_complex(self, X):
        if X.complex_:
            return X
        return bl.Ball('to_complex', (X,), True, X.shape).evaluate()

    def product(self, a, b):
        if self.sharp:
            return bl.ball_product_sharp(a, b)
        return bl.ball_product(a, b)

    def operand(self, X, residue_plan):
        return bl.IntegerOperand(X, self.bits, residue_plan)

    def product_nt(self, X, Y, lower=False):

        n_a, n_b = X.shape[0], Y.shape[0]
        rows = max(256, int(2.5e9 / (90 * max(X.shape[1], 128))) // 256 * 256)
        if lower:
            rows = min(rows, 4096)
        if max(n_a, n_b) > rows and X.complex_ == Y.complex_:
            result = self.zeros(n_a, n_b, X.complex_)
            residue_plan = rp.moduli_plan(2 * self.bits, X.complex_)
            X.evaluate()
            Y.evaluate()
            for c in range(0, n_b, rows):
                ob = self.operand(Y[c:c + rows], residue_plan)
                for r in range(c if lower else 0, n_a, rows):
                    tile = self.product(self.operand(X[r:r + rows], residue_plan), ob).evaluate()
                    for target, part in zip(result.args, tile.args):
                        target[r:r + rows, c:c + rows] = part
            return result
        if X.shape[1] == 0:
            return self.zeros(n_a, n_b, X.complex_ or Y.complex_)
        if X.complex_ == Y.complex_:
            residue_plan = rp.moduli_plan(2 * self.bits, X.complex_)
            return self.product(self.operand(X, residue_plan), self.operand(Y, residue_plan)).evaluate()
        if X.complex_:
            return self.view(self.product_nt(Y, X), lambda u: u.t())

        h, l, r = Y.evaluate().args

        def split(u):
            return torch.view_as_real(u).permute(0, 2, 1).reshape(-1, u.shape[1]).contiguous()

        residue_plan = rp.moduli_plan(2 * self.bits, 0)
        B_split = bl.Ball.leaf(split(h), split(l), r.repeat_interleave(2, 0))
        Q = bl.ball_product_sharp(self.operand(X, residue_plan), self.operand(B_split, residue_plan)).evaluate()
        p_hi, p_lo, p_rad = Q.args

        def join(u):
            return torch.view_as_complex(u.reshape(n_a, -1, 2))

        rad = ((p_rad[:, 0::2] + p_rad[:, 1::2]) * (1 + 2.0 ** -51)).contiguous()
        return bl.Ball.leaf(join(p_hi), join(p_lo), rad)

    def short_by_size(self, n_inner, n_terms):
        return self.dispatch == 'smw' and n_inner < 2048 and n_terms <= self.smw

    def mm(self, X, Y):
        limit = self.SHORT_K // 2 + 20 if (X.complex_ and Y.complex_) else self.SHORT_K
        k = X.shape[1]
        if k <= limit or self.short_by_size(k, X.shape[0] * k * Y.shape[1]):
            return bl.short_product(X, Y, False, self.summation)
        return self.product_nt(self.view(X, lambda u: u), self.view(Y, lambda u: u.t()))

    def hm(self, X, Y, lower=False):

        k = X.shape[0]
        if self.dispatch == 'smw':
            short = ((k <= self.SHORT_K // 2 + 20 and X.shape[1] * Y.shape[1] <= 2e7)
                     or self.short_by_size(k, k * X.shape[1] * Y.shape[1]))
        else:
            short = k <= self.SHORT_K // 2 + 20
        if short:
            return bl.short_product(X, Y, True, self.summation)
        return self.product_nt(self.adjoint(X), self.view(Y, lambda u: u.t()), lower)

    def kron(self, X, Y):
        (ra, ca), (rb, cb) = X.shape, Y.shape
        outer = (X.view(lambda u: u.reshape(-1, 1)) * Y.view(lambda u: u.reshape(1, -1))).evaluate()
        return self.view(outer, lambda u: u.reshape(ra, ca, rb, cb).permute(0, 2, 1, 3).reshape(ra * rb, ca * cb))

    def accumulate(self, S, i, j, X, f=1, adjoint=False):

        bl.accumulate(S, i, j, X, f, adjoint)

    def slice(self, X, a, b):
        return X.view(lambda u: u[a, b])

    def adjoint(self, X):
        return self.view(X, lambda u: u.mH.resolve_conj())

    def zeros(self, m, n, cx=True):
        dtype = torch.complex128 if cx else torch.float64
        return bl.Ball.leaf(torch.zeros((m, n), dtype=dtype, device=DEVICE),
                            torch.zeros((m, n), dtype=dtype, device=DEVICE),
                            torch.zeros((m, n), dtype=torch.float64, device=DEVICE))

    def cat(self, parts, dim=0):
        if any(p.complex_ for p in parts):
            parts = [self.as_complex(p) for p in parts]
        parts = [p.evaluate() for p in parts]
        return bl.Ball.leaf(*(torch.cat([p.args[k] for p in parts], dim=dim) for k in range(3)))

    def add_into(self, S, i, j, X):

        bl.guard_indices(i, S.shape[0])
        bl.guard_indices(j, S.shape[1])
        Q = (S.view(lambda u: u[i, j]) + X).evaluate()
        for target, part in zip(S.args, Q.args):
            target[i, j] = part

    def mid(self, X):
        return X.evaluate().args[0]

import ctypes
import math
import numbers
from fractions import Fraction

import torch

from . import residue_product as rp
from .build import compile_source
from .checks import require








_MODE = {'keep_low_parts': False, 'extra': ''}

_OPS = {
    'add': 'ball_add',
    'mul': 'ball_mul',
    'neg': 'ball_neg',
    'conj': 'ball_conj',
    'real': 'ball_re',
    'imag': 'ball_im',
    'inv': 'ball_inv',
    'times_i': 'ball_times_i',
    'scale2': 'ball_scale2',
    'widen': 'ball_widen',
    'to_complex': 'ball_to_complex',
}



GRID_BLOCKS = 132 * 4
BLOCK_SIZE = 128

_LIBRARIES = {}

_i64 = ctypes.c_longlong


def configure(keep_low_parts):


    _MODE['keep_low_parts'] = bool(keep_low_parts)


def _prelude():
    head = '#define KEEP_LOW_PARTS\n' if _MODE['keep_low_parts'] else ''
    return head + '#include "exact_arith.cuh"\n#include "balls.cuh"\n' + _MODE['extra']


def register_device_ops(source, ops):

    require(all(name not in _OPS or _OPS[name] == fn for name, fn in ops.items()),
            'no operation redefined')
    text = source + '\n'
    if text not in _MODE['extra']:
        _MODE['extra'] += text
    _OPS.update(ops)


def compile_kernel(source):
    key = _prelude() + source
    lib = _LIBRARIES.get(key)
    if lib is None:
        lib = compile_source(key)
        _LIBRARIES[key] = lib
    return lib


def _stream(device):
    return torch.cuda.current_stream(device).cuda_stream


def _ptr(t):
    return None if t is None else ctypes.c_void_p(t.data_ptr())


def _broadcast(*shapes):
    shape = tuple(shapes[0])
    for s in shapes[1:]:
        s = tuple(s)
        if s == shape or not s:
            continue
        if not shape:
            shape = s
        else:
            shape = tuple(torch.broadcast_shapes(shape, s))
    return shape


class Exact:



    def __init__(self, re=0, im=0, literal=False):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        if isinstance(im, Fraction):
            self.im = im
        elif isinstance(im, int) and im == 0:
            self.im = Fraction(0)
        else:
            self.im = Fraction(im)
        self.literal = literal

    @staticmethod
    def of(v):
        if isinstance(v, Exact):
            return v
        if isinstance(v, numbers.Rational):
            return Exact(Fraction(int(v.numerator), int(v.denominator)), 0, True)
        if isinstance(v, numbers.Real):
            return Exact(float(v), 0, True)
        if isinstance(v, numbers.Complex):
            return Exact(v.real, v.imag, True)
        return None

    def zero(self):
        return self.re == 0 and self.im == 0

    def _sum(self, c, sign):
        if self.im != 0 or c.im != 0:
            im = self.im + sign * c.im
        else:
            im = Fraction(0)
        return Exact(self.re + sign * c.re, im, self.literal and c.literal)

    def __add__(self, other):
        c = Exact.of(other)
        if c is None:
            return NotImplemented
        return self._sum(c, 1)

    __radd__ = __add__

    def __sub__(self, other):
        c = Exact.of(other)
        if c is None:
            return NotImplemented
        return self._sum(c, -1)

    def __rsub__(self, other):
        c = Exact.of(other)
        if c is None:
            return NotImplemented
        return c._sum(self, -1)

    def __mul__(self, other):
        c = Exact.of(other)
        if c is None:
            return NotImplemented
        literal = self.literal and c.literal
        if self.im != 0 or c.im != 0:
            return Exact(self.re * c.re - self.im * c.im,
                         self.re * c.im + self.im * c.re, literal)
        return Exact(self.re * c.re, 0, literal)

    __rmul__ = __mul__

    def inv(self):
        if self.im == 0:
            return Exact(1 / self.re, 0, self.literal)
        n = self.re * self.re + self.im * self.im
        return Exact(self.re / n, -self.im / n, self.literal)

    def __truediv__(self, other):
        c = Exact.of(other)
        if c is None and not isinstance(other, Ball):
            return NotImplemented
        return self * (c.inv() if c is not None else other.inv())

    def __rtruediv__(self, other):
        if Exact.of(other) is None and not isinstance(other, Ball):
            return NotImplemented
        return self.inv() * other

    def __neg__(self):
        return Exact(-self.re, -self.im, self.literal)

    def conj(self):
        return Exact(self.re, -self.im, self.literal)

    def __abs__(self):
        require(self.im == 0, 'modulus of a real number only')
        return Exact(abs(self.re), 0, self.literal)

    def __pow__(self, n):
        if n == 0:
            return Exact(1, 0, True)
        return self * self ** (n - 1)

    def __getitem__(self, index):
        return self


_BALL_OF_RATIONAL = {}


def rational_to_ball(x):

    key = (x.numerator, x.denominator)
    found = _BALL_OF_RATIONAL.get(key)
    if found is not None:
        return found
    hi = float(x)
    lo = float(x - Fraction(hi))
    err = abs(x - Fraction(hi) - Fraction(lo))
    rad = float(err)
    if Fraction(rad) < err:
        rad = math.nextafter(rad, math.inf)
    require(abs(lo) <= 2.0 ** -53 * abs(hi), 'normalised pair')
    if len(_BALL_OF_RATIONAL) > 200000:
        _BALL_OF_RATIONAL.clear()
    found = (hi, lo, rad)
    _BALL_OF_RATIONAL[key] = found
    return found


def _is_power_of_two(q):
    n, d = q.numerator, q.denominator
    if abs(n) == 1 and d & (d - 1) == 0:
        return True
    return d == 1 and abs(n) & (abs(n) - 1) == 0


def _column_or_row(index):

    if not isinstance(index, tuple) or len(index) != 2:
        return None
    a, b = index
    if isinstance(a, slice) and a == slice(None) and b is None:
        return True
    if a is None and isinstance(b, slice) and b == slice(None):
        return False
    return None


class Ball:




    __array_priority__ = 1000

    def __init__(self, op, args, complex_, shape):
        self.op = op
        self.args = args
        self.complex_ = complex_
        self.shape = tuple(shape)

    @staticmethod
    def leaf(hi, lo=None, rad=None):
        require(hi.dtype in (torch.complex128, torch.float64) and not hi.is_conj(),
                'binary64 midpoint without lazy conjugation')
        for part in (lo, rad):
            require(part is None or (
                part.shape == hi.shape and (
                    part.stride() == hi.stride()
                    or all(n == 1 or s == t
                           for n, s, t in zip(hi.shape, part.stride(), hi.stride())))),
                'parts of one layout')
        return Ball('leaf', (hi, lo, rad), hi.is_complex(), hi.shape)

    @staticmethod
    def from_data(hi, lo=None, rad=None, device='cuda'):
        def stored(t):
            return None if t is None else torch.as_tensor(t, device=device).contiguous()

        hi, lo, rad = stored(hi), stored(lo), stored(rad)

        def real_view(t):
            return torch.view_as_real(t) if t.is_complex() else t

        ok = bool(torch.isfinite(real_view(hi)).all())
        if ok and lo is not None:
            ok = bool((real_view(lo).abs() <= 2.0 ** -53 * real_view(hi).abs()).all())
        if ok and rad is not None:
            ok = bool((rad >= 0).all())
        require(ok, 'stored balls: finite, normalised, radius >= 0')
        return Ball.leaf(hi, lo, rad)

    def parts(self):
        return self.evaluate().args

    @property
    def hi(self):
        return self.evaluate().args[0]

    @property
    def lo(self):
        return self.evaluate().args[1]

    @property
    def rad(self):
        return self.evaluate().args[2]

    def evaluate(self):
        if self.op != 'leaf':
            evaluate([self])
        return self

    def view(self, f):
        self.evaluate()
        return Ball.leaf(*(None if t is None else f(t) for t in self.args))

    def __getitem__(self, index):
        as_column = _column_or_row(index)
        if self.op == 'leaf' or len(self.shape) != 1 or as_column is None:
            return self.view(lambda t: t[index])
        return self._reshaped(index, as_column)

    def _reshaped(self, index, as_column):

        done = {}
        stack = [self]
        while stack:
            node = stack[-1]
            if id(node) in done:
                stack.pop()
                continue
            if node.op not in ('const', 'leaf', 'symbol'):
                pending = [a for a in node.args if isinstance(a, Ball) and id(a) not in done]
                if pending:
                    stack.extend(pending)
                    continue
            stack.pop()
            shape = node.shape + (1,) if as_column else (1,) + node.shape
            if node.op == 'const':
                new = node
            elif node.op == 'leaf':
                new = Ball.leaf(*(None if t is None else t[index] for t in node.args))
            elif node.op == 'symbol':
                new = Ball('symbol', (node.args[0] + (as_column,),), node.complex_, shape)
            else:
                args = tuple(done[id(a)] if isinstance(a, Ball) else a for a in node.args)
                new = Ball(node.op, args, node.complex_, shape)
            done[id(node)] = new
        return done[id(self)]

    def _unary(self, op, *extra, complex_=None):
        return Ball(op, (self,) + extra,
                    self.complex_ if complex_ is None else complex_, self.shape)

    def __neg__(self):
        if self.op == 'neg':
            return self.args[0]
        return self._unary('neg')

    def conj(self):
        return self._unary('conj') if self.complex_ else self

    @property
    def real(self):
        return self._unary('real', complex_=False) if self.complex_ else self

    @property
    def imag(self):
        return self._unary('imag', complex_=False) if self.complex_ else Exact(0, 0, True)

    def inv(self):
        require(not self.complex_, 'inverse of a real ball only')
        return self._unary('inv')

    @staticmethod
    def _const(c):
        return Ball('const', (c,), c.im != 0, ())

    def __add__(self, other):
        c = Exact.of(other)
        if c is None and not isinstance(other, Ball):
            return NotImplemented
        if c is not None:
            if c.zero():
                return self
            other = Ball._const(c)
        return Ball('add', (self, other), self.complex_ or other.complex_,
                    _broadcast(self.shape, other.shape))

    __radd__ = __add__

    def __sub__(self, other):
        if Exact.of(other) is None and not isinstance(other, Ball):
            return NotImplemented
        return self + (-other)

    def __rsub__(self, other):
        if Exact.of(other) is None and not isinstance(other, Ball):
            return NotImplemented
        return (-self) + other

    def __mul__(self, other):
        c = Exact.of(other)
        if c is None and not isinstance(other, Ball):
            return NotImplemented
        if c is not None:
            if c.zero():
                return c
            if c.re == 0:
                return (self * Exact(c.im, 0, c.literal))._unary('times_i', complex_=True)
            if c.literal and c.im == 0:
                if abs(c.re) == 1:
                    return self if c.re == 1 else -self
                if _is_power_of_two(c.re):
                    require(Fraction(1, 2 ** 200) < abs(c.re) < 2 ** 200, 'power of two in range')
                    return self._unary('scale2', float(c.re))
            other = Ball._const(c)
        return Ball('mul', (self, other), self.complex_ or other.complex_,
                    _broadcast(self.shape, other.shape))

    __rmul__ = __mul__

    def __truediv__(self, other):
        c = Exact.of(other)
        if c is None and not isinstance(other, Ball):
            return NotImplemented
        return self * (c.inv() if c is not None else other.inv())

    def __rtruediv__(self, other):
        if Exact.of(other) is None and not isinstance(other, Ball):
            return NotImplemented
        return self.inv() * other

    def __pow__(self, n):
        require(isinstance(n, numbers.Integral) and n >= 1, 'positive integer power')
        if n == 1:
            return self
        if n == 2:
            return self * self
        return self * self ** (n - 1)


def resolve_placeholders(roots):

    seen = set()
    groups = {}
    stack = list(roots)
    while stack:
        node = stack.pop()
        if id(node) in seen:
            continue
        seen.add(id(node))
        if node.op == 'lazy':
            group, key = node.args
            groups.setdefault(id(group), (group, []))[1].append((key, node))
        else:
            stack.extend(a for a in node.args if isinstance(a, Ball))
    for group, found in groups.values():
        group.fill(found)


def evaluate(targets, sums=(), into=None):


    resolve_placeholders([b for b in list(targets) + list(sums) if isinstance(b, Ball)])
    if into is None:
        distinct, ids = [], set()
        for t in targets:
            if isinstance(t, Ball) and t.op != 'leaf' and id(t) not in ids:
                ids.add(id(t))
                distinct.append(t)
        targets = distinct
    else:
        targets = list(targets)
        into = list(into)
        n = math.prod(targets[0].shape) if targets else 0

        def fits(t, buffers):
            return (t.op != 'leaf' and t.shape == targets[0].shape
                    and all(b.is_contiguous() and b.numel() == n for b in buffers)
                    and buffers[0].is_complex() == t.complex_)

        require(all(fits(t, b) for t, b in zip(targets, into)), 'output buffers')
    if not targets and not sums:
        return []
    shape = _broadcast(*[t.shape for t in targets], *[s.shape for s in sums])
    keep = [j for j, t in enumerate(targets) if t.shape == shape]
    other = [t for t in targets if t.shape != shape]
    if other:
        evaluate(other)
    if into is not None:
        into = [into[j] for j in keep]
    targets = [targets[j] for j in keep]
    kernel = FusedKernel(targets, sums)
    results, totals = kernel.run(shape, None, into)
    for t, r in zip(targets, results):
        t.op = 'leaf'
        t.args = tuple(r)
    return totals


class SumEnclosure:


    def __init__(self, partials):
        self.partials = partials

    def enclosure(self):
        rows = self.partials.cpu().tolist()
        require(all(math.isfinite(v) for row in rows for v in row),
                'a partial sum or its radius is infinite')
        mid = sum((Fraction(h) + Fraction(l) for h, l, _ in rows), Fraction(0))
        rad = sum((Fraction(r) for _, _, r in rows), Fraction(0))
        return mid, rad


class FusedKernel:



    def __init__(self, targets, sums=()):
        require(not any(s.complex_ for s in sums), 'sums of real expressions only')
        self._targets = list(targets)
        self.leaves = []
        self.out_complex = [t.complex_ for t in self._targets]
        self.n_sums = len(sums)
        self.sum_shapes = [s.shape for s in sums]
        konst = []
        lines = []
        names = {}
        seen = {}

        def expression(node):
            if node.op in ('leaf', 'symbol'):
                if node.op == 'symbol':
                    key = ('symbol', node.args[0])
                else:
                    hi = node.args[0]
                    key = ('leaf', tuple(None if t is None else t.data_ptr() for t in node.args),
                           tuple(hi.shape), tuple(hi.stride()))
                if key in seen:
                    return key, None
                i = len(self.leaves)
                if node.op == 'symbol':
                    self.leaves.append(node.args[0])
                    lo, rad = 'p.lo[%d]' % i, 'p.rad[%d]' % i
                else:
                    self.leaves.append(Ball.leaf(*node.args))
                    lo = '0' if node.args[1] is None else 'p.lo[%d]' % i
                    rad = '0' if node.args[2] is None else 'p.rad[%d]' % i
                load = 'load_cball' if node.complex_ else 'load_rball'
                at = 'ix*p.stride[{0}][0]+iy*p.stride[{0}][1]+iz*p.stride[{0}][2]'.format(i)
                return key, '%s(p.hi[%d],%s,%s,%s)' % (load, i, lo, rad, at)
            if node.op == 'const':
                c = node.args[0]
                key = ('const', c.re, c.im) if c.literal else ('const', id(c))
                if key in seen:
                    return key, None
                first = len(konst)
                a = rational_to_ball(c.re)
                if node.complex_:
                    b = rational_to_ball(c.im)
                    konst.extend([a[0], a[1], b[0], b[1], math.nextafter(a[2] + b[2], math.inf)])
                else:
                    konst.extend(a)
                return key, '{%s}' % ','.join('p.konst[%d]' % k for k in range(first, len(konst)))
            operands = [names[id(a)] if isinstance(a, Ball) else float(a).hex() for a in node.args]
            if node.op in ('add', 'mul'):
                operands.sort()
            text = '%s(%s)' % (_OPS[node.op], ','.join(operands))
            return text, text

        def name_tree(root):
            stack = [root]
            while stack:
                node = stack[-1]
                if id(node) in names:
                    stack.pop()
                    continue
                if node.op not in ('leaf', 'symbol', 'const'):
                    pending = [a for a in node.args if isinstance(a, Ball) and id(a) not in names]
                    if pending:
                        stack.extend(reversed(pending))
                        continue
                stack.pop()
                key, text = expression(node)
                if key not in seen:
                    seen[key] = 'y%d' % len(lines)
                    kind = 'CBall' if node.complex_ else 'RBall'
                    lines.append('const %s %s=%s;' % (kind, seen[key], text))
                names[id(node)] = seen[key]
            return names[id(root)]

        for j, t in enumerate(self._targets):
            lines.append('store_ball(p.out_hi[{0}],p.out_lo[{0}],p.out_rad[{0}],e,{1});'
                         .format(j, name_tree(t)))
        for j, s in enumerate(sums):
            lines.append('acc{0}=ball_add(acc{0},{1});'.format(j, name_tree(s)))

        n_leaves = max(1, len(self.leaves))
        n_out = max(1, len(self._targets))
        n_konst = max(1, len(konst))
        self._source = _kernel_text(lines, self.n_sums, n_leaves, n_out, n_konst)
        self.symbols = [x for x in self.leaves if not isinstance(x, Ball)]

        class Args(ctypes.Structure):
            _fields_ = [
                ('hi', ctypes.c_void_p * n_leaves),
                ('lo', ctypes.c_void_p * n_leaves),
                ('rad', ctypes.c_void_p * n_leaves),
                ('stride', (_i64 * 3) * n_leaves),
                ('out_hi', ctypes.c_void_p * n_out),
                ('out_lo', ctypes.c_void_p * n_out),
                ('out_rad', ctypes.c_void_p * n_out),
                ('partial', ctypes.c_void_p),
                ('n', _i64),
                ('len1', _i64),
                ('len2', _i64),
                ('konst', ctypes.c_double * n_konst),
            ]

        self.args = Args()
        for k, v in enumerate(konst):
            self.args.konst[k] = v
        lib = compile_kernel(self._source)
        lib.args_bytes.restype = ctypes.c_int
        lib.args_bytes.argtypes = []
        lib.launch.restype = ctypes.c_int
        lib.launch.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p]
        require(lib.args_bytes() == ctypes.sizeof(Args), 'argument block layout')
        self._launch = lib.launch

    @property
    def source(self):
        return self._source

    @property
    def targets(self):
        return self._targets

    def run(self, shape, bind=None, into=None):
        shape = tuple(shape)
        require(len(shape) <= 3 and (bind is not None or all(s == shape for s in self.sum_shapes)),
                'shape of the run')
        shape3 = (1,) * (3 - len(shape)) + shape
        n = math.prod(shape)
        blocks = min(GRID_BLOCKS if self.n_sums else 2 ** 20, -(-n // BLOCK_SIZE))
        p = self.args
        device = None
        for i, x in enumerate(self.leaves):
            hi, lo, rad = x.args if isinstance(x, Ball) else bind[x].args
            require(isinstance(x, Ball) or (lo is not None and rad is not None),
                    'a bound symbol is a full ball')
            p.hi[i] = hi.data_ptr()
            p.lo[i] = None if lo is None else lo.data_ptr()
            p.rad[i] = None if rad is None else rad.data_ptr()
            strides = (0,) * (3 - len(shape)) + tuple(hi.expand(shape).stride())
            for a in range(3):
                p.stride[i][a] = strides[a]
            device = hi.device
        if device is None:
            device = torch.device('cuda', torch.cuda.current_device())
        results = []
        for j, cplx in enumerate(self.out_complex):
            if into is not None:
                out = tuple(b.view(shape) for b in into[j])
            else:
                mid = torch.complex128 if cplx else torch.float64
                out = (torch.empty(shape, dtype=mid, device=device),
                       torch.empty(shape, dtype=mid, device=device),
                       torch.empty(shape, dtype=torch.float64, device=device))
            p.out_hi[j], p.out_lo[j], p.out_rad[j] = (t.data_ptr() for t in out)
            results.append(out)
        partial = None
        if self.n_sums:
            partial = torch.empty((self.n_sums, blocks * 4, 3), dtype=torch.float64, device=device)
        p.partial = None if partial is None else partial.data_ptr()
        p.n, p.len1, p.len2 = n, shape3[1], shape3[2]
        code = self._launch(ctypes.addressof(p), blocks, _stream(device))
        require(code == 0, 'kernel launch')
        return results, [SumEnclosure(partial[j]) for j in range(self.n_sums)]


def _kernel_text(lines, n_sums, n_leaves, n_out, n_konst):
    body = '\n'.join('    ' + line for line in lines)
    acc = ''.join('  RBall acc%d = {0, 0, 0};\n' % j for j in range(n_sums))

    tail = '  const int lane = threadIdx.x % 32, warp = threadIdx.x / 32;\n' if n_sums else ''
    tail += ''.join(
        '  for (int m = 16; m >= 1; m /= 2) acc{0} = ball_add(acc{0}, ball_shuffle(acc{0}, m));\n'
        '  if (lane == 0) {{\n'
        '    double *q = p.partial + 3 * ((i64){0} * gridDim.x * 4 + blockIdx.x * 4 + warp);\n'
        '    q[0] = acc{0}.hi; q[1] = acc{0}.lo; q[2] = acc{0}.rad;\n'
        '  }}\n'.format(j) for j in range(n_sums))
    return (
        'struct Args {\n'
        '  const double *hi[%d];\n'
        '  const double *lo[%d];\n'
        '  const double *rad[%d];\n'
        '  i64 stride[%d][3];\n'
        '  double *out_hi[%d];\n'
        '  double *out_lo[%d];\n'
        '  double *out_rad[%d];\n'
        '  double *partial;\n'
        '  i64 n, len1, len2;\n'
        '  double konst[%d];\n'
        '};\n'
        '\n'
        '__global__ void __launch_bounds__(128) fused(const __grid_constant__ Args p)\n'
        '{\n'
        '%s'
        '  for (i64 e = (i64)blockIdx.x * 128 + threadIdx.x; e < p.n; e += (i64)gridDim.x * 128) {\n'
        '    const i64 rest = e / p.len2, iz = e %% p.len2;\n'
        '    const i64 ix = rest / p.len1, iy = rest %% p.len1;\n'
        '%s\n'
        '  }\n'
        '%s'
        '}\n'
        '\n'
        'extern "C" int launch(const Args *a, int blocks, cudaStream_t stream)\n'
        '{\n'
        '  fused<<<blocks, 128, 0, stream>>>(*a);\n'
        '  return (int)cudaGetLastError();\n'
        '}\n'
        '\n'
        'extern "C" int args_bytes() { return (int)sizeof(Args); }\n'
        % (n_leaves, n_leaves, n_leaves, n_leaves, n_out, n_out, n_out, n_konst, acc, body, tail))






class BandTable:




    def __init__(self, hi, lo, start, kappa, eta=0., device='cuda'):
        self.device = device
        self.ball = Ball.from_data(hi, lo, None, device)
        self.hi, self.lo = self.ball.args[0], self.ball.args[1]
        self.start = torch.as_tensor(start).to(device=device, dtype=torch.int32).contiguous()
        self.kappa, self.eta = kappa, eta
        self.first = int(self.start.min())
        require(self.hi.dim() == 3 and 0 <= kappa < 2.0 ** -60 and self.first >= 0
                and 0 <= eta < 1e100 and self.lo is not None and not self.hi.is_complex(),
                'band table')
        self.stop = int(self.start.max()) + self.hi.shape[1]

    def sub(self, nodes):

        return BandTable(self.hi[:, :, nodes], self.lo[:, :, nodes], self.start[nodes],
                         self.kappa, self.eta, self.device)


def _band_text(n_tab, depth, cplx):
    return (
        'extern "C" int launch(const double *t_hi, const double *t_lo, const int *start,\n'
        '                      i64 n_nodes, i64 n_other, int by_node,\n'
        '                      const double *c_hi, const double *c_lo, const double *c_rad,\n'
        '                      i64 c_step, i64 c_other,\n'
        '                      double cm, double c_r, double c_eta,\n'
        '                      double *o_hi, double *o_lo, double *o_rad, cudaStream_t stream)\n'
        '{\n'
        '    i64 blocks = (n_nodes * n_other + 127) / 128;\n'
        '    band_kernel<%d, %d, %d><<<blocks, 128, 0, stream>>>(\n'
        '        t_hi, t_lo, start, n_nodes, n_other, by_node, c_hi, c_lo, c_rad,\n'
        '        c_step, c_other, cm, c_r, c_eta, o_hi, o_lo, o_rad);\n'
        '    return (int)cudaGetLastError();\n'
        '}\n' % (n_tab, depth, int(cplx)))


def band_apply(table, coeffs, axis):


    h, l, r = coeffs.parts()
    n_tab, depth, n_nodes = table.hi.shape
    require(h.dim() == 2 and table.stop <= h.shape[axis] and depth < 4096
            and table.kappa < 2.0 ** -60, 'band shapes')
    n_other = h.shape[1 - axis]
    lib = compile_kernel(_band_text(n_tab, depth, h.is_complex()))
    shape = (n_tab, n_nodes, n_other) if axis == 0 else (n_tab, n_other, n_nodes)
    o_hi = torch.empty(shape, dtype=h.dtype, device=h.device)
    o_lo = torch.empty(shape, dtype=h.dtype, device=h.device)
    o_rad = torch.empty(shape, dtype=torch.float64, device=h.device)

    cm = ((9 + 4 * depth + depth * (depth + 1) // 2) * 2.0 ** -106 + table.kappa) * (1 + 2.0 ** -39)
    result = lib.launch(
        _ptr(table.hi), _ptr(table.lo), _ptr(table.start),
        _i64(n_nodes), _i64(n_other), ctypes.c_int(axis),
        _ptr(h), _ptr(l), _ptr(r), _i64(h.stride(axis)), _i64(h.stride(1 - axis)),
        ctypes.c_double(cm), ctypes.c_double(1 + 2.0 ** -51),
        ctypes.c_double(table.eta * (1 + 2.0 ** -50)),
        _ptr(o_hi), _ptr(o_lo), _ptr(o_rad), ctypes.c_void_p(_stream(h.device)))
    require(result == 0, 'band kernel')
    return [Ball.leaf(o_hi[t], o_lo[t], o_rad[t]) for t in range(n_tab)]






class IntegerOperand:




    def __init__(self, ball, bits, residue_plan, real=False):
        ball.evaluate()
        h, l, rad = ball.args
        require(h.dim() == 2, 'a matrix')
        if real and h.is_complex():
            h = torch.view_as_real(h).reshape(h.shape[0], -1)
            if l is not None:
                l = torch.view_as_real(l).reshape(l.shape[0], -1)
        self.ball = ball
        self.real = real
        self.ints = rp.to_integers(h, l, bits, residue_plan)
        if rad is not None:
            self.rad_norms = rp.row_norms(rad, range_check=False)
        else:
            self.rad_norms = torch.zeros_like(self.ints.norm)


_UP = 1 + 2.0 ** -50
SQRT2_UP = math.nextafter(math.sqrt(2.0), math.inf)


def _column(v):
    return Ball.leaf(v[:, None])


def _row(v):
    return Ball.leaf(v[None, :])


def ball_product(a, b):


    h, l = rp.product_of_integers(a.ints, b.ints)
    E = rp.error_bound(a.ints, b.ints)
    f = (SQRT2_UP if h.is_complex() else 1) * _UP
    r1 = (E.row1 + a.rad_norms) * f
    r2 = (E.row2 + a.rad_norms) * f
    c2 = (E.col2 + b.rad_norms) * _UP
    x = Ball.leaf(h, l)
    return Ball('widen', (x, _column(r1), _row(E.col1), _column(r2), _row(c2)),
                x.complex_, tuple(h.shape))


def _modulus(t):

    if t.is_complex():
        return (t.real.abs() + t.imag.abs()) * _UP
    return t.abs() * _UP


def _floor_positive(t):
    return torch.where(t <= 0, t, t.clamp_min(2.0 ** -300))


def _radius(ball):
    h, _, rad = ball.args
    if rad is not None:
        return rad
    return torch.zeros(h.shape, dtype=torch.float64, device=h.device)


def ball_product_sharp(a, b):


    require(not a.real and not b.real, 'operands read as complex numbers')
    h, l = rp.product_of_integers(a.ints, b.ints)
    E = rp.error_bound(a.ints, b.ints)
    f = (SQRT2_UP if h.is_complex() else 1) * _UP
    a_hi, b_hi = a.ball.args[0], b.ball.args[0]
    rad_a, rad_b = _radius(a.ball), _radius(b.ball)
    plan40 = rp.moduli_plan(80, 0)
    ra = rp.to_integers(
        _floor_positive(torch.cat([_modulus(a_hi), rad_a * 2.0 ** 100], dim=1)),
        None, 40, plan40)
    rb = rp.to_integers(
        _floor_positive(torch.cat([rad_b * 2.0 ** 100, (_modulus(b_hi) + rad_b) * _UP], dim=1)),
        None, 40, plan40)
    R = torch.empty(h.shape, dtype=torch.float64, device=h.device)
    rp.product_of_integers(ra, rb, 1., None, (R, None))
    F = rp.error_bound(ra, rb)
    c = 2.0 ** -100
    cplx = h.is_complex()
    x = Ball('widen', (Ball.leaf(h, l, R.abs_().mul_(c * _UP)),
                       _column(F.row1 * c), _row(F.col1), _column(F.row2 * c), _row(F.col2)),
             cplx, tuple(h.shape))
    return Ball('widen', (x, _column(E.row1 * f), _row(E.col1), _column(E.row2 * f), _row(E.col2)),
                cplx, tuple(h.shape))






def _short_constant(k):

    return (9 + 4 * k + k * (k + 1) // 2) * 2.0 ** -106 * (1 + 2.0 ** -39)


def _dims(A, parts, adjoint):

    h = parts[0]
    if adjoint:
        return tuple(reversed(h.shape)), tuple(reversed(h.stride()))
    return tuple(h.shape), tuple(h.stride())


_DIRECT_TEXT = r'''
#define OPERANDS const double *a_h, const double *a_l, const double *a_r, i64 a_row, i64 a_col, \
    int conj_a, const double *b_h, const double *b_l, const double *b_r, i64 b_row, i64 b_col, \
    int M, i64 N, int K, double cm, double *o_h, double *o_l, double *o_r, cudaStream_t stream
#define KERNEL_ARGUMENTS a_h, a_l, a_r, a_row, a_col, conj_a, b_h, b_l, b_r, b_row, b_col, M, N, K, cm, o_h, o_l, o_r

template <int CA, int CB>
static int direct_product(OPERANDS)
{
    dim3 grid((unsigned)((N + 127) / 128), (unsigned)((M + 3) / 4));
    short_product_direct<CA, CB><<<grid, 128, 0, stream>>>(KERNEL_ARGUMENTS);
    return (int)cudaGetLastError();
}

extern "C" int product(int cplx_a, int cplx_b, OPERANDS)
{
    if (cplx_a)
        return cplx_b ? direct_product<1, 1>(KERNEL_ARGUMENTS, stream)
                      : direct_product<1, 0>(KERNEL_ARGUMENTS, stream);
    return cplx_b ? direct_product<0, 1>(KERNEL_ARGUMENTS, stream)
                  : direct_product<0, 0>(KERNEL_ARGUMENTS, stream);
}

extern "C" int product_batch(int count, i64 a_step, i64 b_step, OPERANDS)
{
    dim3 grid((unsigned)((N + 127) / 128), (unsigned)((M + 3) / 4), (unsigned)count);
    short_product_direct_batch<1, 1><<<grid, 128, 0, stream>>>(a_step, b_step, KERNEL_ARGUMENTS);
    return (int)cudaGetLastError();
}

extern "C" int accumulate(int cplx_x, double *m_hi, double *m_lo, double *m_rad, i64 m_ld,
                          const i64 *row_ix, const i64 *col_ix,
                          const double *x_h, const double *x_l, const double *x_r,
                          i64 x_row, i64 x_col, int conj_x,
                          i64 n_rows, i64 n_cols, const double *v, int f_kind,
                          cudaStream_t stream)
{
    CBall f = {v[0], v[1], v[2], v[3], v[4]};
    i64 blocks = (n_rows * n_cols + 127) / 128;
    if (cplx_x)
        accumulate_kernel<1><<<blocks, 128, 0, stream>>>(m_hi, m_lo, m_rad, m_ld, row_ix, col_ix,
            x_h, x_l, x_r, x_row, x_col, conj_x, n_rows, n_cols, f, f_kind);
    else
        accumulate_kernel<0><<<blocks, 128, 0, stream>>>(m_hi, m_lo, m_rad, m_ld, row_ix, col_ix,
            x_h, x_l, x_r, x_row, x_col, conj_x, n_rows, n_cols, f, f_kind);
    return (int)cudaGetLastError();
}
'''


_TWO_PASS_TEXT = '#include "short_products.cuh"\n' + r'''
template <int CA, int CB>
static int two_pass_product(int count, i64 z_a, i64 z_b,
                            const double *a_h, const double *a_l, const double *a_r,
                            i64 a_row, i64 a_col, int conj_a,
                            const double *b_h, const double *b_l, const double *b_r,
                            i64 b_row, i64 b_col, int M, i64 N, int K,
                            double *o_h, double *o_l, double *o_r, cudaStream_t stream)
{
    i64 wide_x = (M + 15) / 16, wide_y = (N + 63) / 64;
    i64 narrow_x = (M + 1) / 2, narrow_y = (N + 31) / 32;
    if (wide_y > 65535 || narrow_y > 65535)
        return -1;
    i64 tiles = wide_x * wide_y * count;
    if (tiles >= 200 || K < 64) {
        dim3 grid((unsigned)wide_x, (unsigned)wide_y, (unsigned)count);
        short_product_staged<CA, CB><<<grid, 128, 0, stream>>>(z_a, z_b, a_h, a_l, a_r, a_row, a_col,
            conj_a, b_h, b_l, b_r, b_row, b_col, M, N, K, o_h, o_l, o_r);
    } else {
        dim3 grid((unsigned)narrow_x, (unsigned)narrow_y, (unsigned)count);
        short_product_two_pass<CA, CB, 2, 1, 1><<<grid, 128, 0, stream>>>(z_a, z_b, a_h, a_l, a_r,
            a_row, a_col, conj_a, b_h, b_l, b_r, b_row, b_col, M, N, K, o_h, o_l, o_r);
    }
    return (int)cudaGetLastError();
}

extern "C" int product(int cplx_a, int cplx_b, int count, i64 z_a, i64 z_b,
                       const double *a_h, const double *a_l, const double *a_r,
                       i64 a_row, i64 a_col, int conj_a,
                       const double *b_h, const double *b_l, const double *b_r,
                       i64 b_row, i64 b_col, int M, i64 N, int K,
                       double *o_h, double *o_l, double *o_r, cudaStream_t stream)
{
#define TWO_PASS(CA, CB) two_pass_product<CA, CB>(count, z_a, z_b, a_h, a_l, a_r, a_row, a_col, \
    conj_a, b_h, b_l, b_r, b_row, b_col, M, N, K, o_h, o_l, o_r, stream)
    if (cplx_a)
        return cplx_b ? TWO_PASS(1, 1) : TWO_PASS(1, 0);
    return cplx_b ? TWO_PASS(0, 1) : TWO_PASS(0, 0);
#undef TWO_PASS
}
'''


def _two_passcompile_kernel():
    lib = compile_kernel(_TWO_PASS_TEXT)
    p, c_int = ctypes.c_void_p, ctypes.c_int
    lib.product.argtypes = [c_int, c_int, c_int, _i64, _i64, p, p, p, _i64, _i64, c_int,
                            p, p, p, _i64, _i64, c_int, _i64, c_int, p, p, p, p]
    lib.product.restype = c_int
    return lib


def _check_normalised(*balls):

    for ball in balls:
        h, l = ball.args[0], ball.args[1]
        if l is None or l.numel() == 0:
            continue
        if h.is_complex():
            h, l = torch.view_as_real(h), torch.view_as_real(l)
        bad = ~((l.abs() * 2.0 ** 52 <= h.abs()) | (l == 0))
        word = rp.fault_word(ball.args[0].device)
        word.bitwise_or_(bad.any().to(torch.int32) * 32)


def _empty_outputs(shape, cplx, device):
    dtype = torch.complex128 if cplx else torch.float64
    return (torch.empty(shape, dtype=dtype, device=device),
            torch.empty(shape, dtype=dtype, device=device),
            torch.empty(shape, dtype=torch.float64, device=device))


def _direct_product(A, B, adjoint):
    a, b = A.args, B.args
    (M, K), (s0, s1) = _dims(A, a, adjoint)
    N = b[0].shape[1]
    require(K == b[0].shape[0] and K < 2048 and M < 262144, 'direct short product: sizes')
    ca, cb = a[0].is_complex(), b[0].is_complex()
    out = _empty_outputs((M, N), ca or cb, a[0].device)
    cm = _short_constant(2 * K if ca and cb else K)
    if M * N > 0:
        result = compile_kernel(_DIRECT_TEXT).product(
            ctypes.c_int(ca), ctypes.c_int(cb),
            _ptr(a[0]), _ptr(a[1]), _ptr(a[2]), _i64(s0), _i64(s1), ctypes.c_int(adjoint),
            _ptr(b[0]), _ptr(b[1]), _ptr(b[2]), _i64(b[0].stride(0)), _i64(b[0].stride(1)),
            ctypes.c_int(M), _i64(N), ctypes.c_int(K), ctypes.c_double(cm),
            _ptr(out[0]), _ptr(out[1]), _ptr(out[2]), ctypes.c_void_p(_stream(out[0].device)))
        require(result == 0, 'direct short product')
    return Ball.leaf(*out)


def _direct_batch(A, B, adjoint):
    a, b = A.args, B.args
    nb = a[0].shape[0]
    shape, strides = tuple(a[0].shape[-2:]), tuple(a[0].stride()[-2:])
    if adjoint:
        shape, strides = shape[::-1], strides[::-1]
    (M, K), (s0, s1) = shape, strides
    N = b[0].shape[2]
    require(a[0].is_complex() and b[0].is_complex() and K == b[0].shape[1] and K < 2048
            and b[0].shape[0] == nb < 65536 and M < 262144,
            'direct batch of short products: sizes')
    out = _empty_outputs((nb, M, N), True, a[0].device)
    result = compile_kernel(_DIRECT_TEXT).product_batch(
        ctypes.c_int(nb), _i64(a[0].stride(0)), _i64(b[0].stride(0)),
        _ptr(a[0]), _ptr(a[1]), _ptr(a[2]), _i64(s0), _i64(s1), ctypes.c_int(adjoint),
        _ptr(b[0]), _ptr(b[1]), _ptr(b[2]), _i64(b[0].stride(1)), _i64(b[0].stride(2)),
        ctypes.c_int(M), _i64(N), ctypes.c_int(K), ctypes.c_double(_short_constant(2 * K)),
        _ptr(out[0]), _ptr(out[1]), _ptr(out[2]), ctypes.c_void_p(_stream(out[0].device)))
    require(result == 0, 'direct batch of short products')
    return Ball.leaf(*out)


def short_product(A, B, adjoint=False, summation='two_pass'):

    require(summation in ('two_pass', 'direct'), 'summation is two_pass or direct')
    A.evaluate()
    B.evaluate()
    _check_normalised(A, B)
    if summation == 'direct':
        return _direct_product(A, B, adjoint)
    a, b = A.args, B.args
    (M, K), (s0, s1) = _dims(A, a, adjoint)
    N = b[0].shape[1]
    require(K == b[0].shape[0] and K < 2 ** 20, 'short product: sizes')
    if N > 2000000:
        return _direct_product(A, B, adjoint)
    ca, cb = a[0].is_complex(), b[0].is_complex()
    mid = torch.empty((2, M, N), dtype=torch.complex128 if ca or cb else torch.float64,
                      device=a[0].device)
    out = (mid[0], mid[1], torch.empty((M, N), dtype=torch.float64, device=a[0].device))
    if M * N > 0:
        result = _two_passcompile_kernel().product(
            int(ca), int(cb), 1, 0, 0,
            _ptr(a[0]), _ptr(a[1]), _ptr(a[2]), s0, s1, int(adjoint),
            _ptr(b[0]), _ptr(b[1]), _ptr(b[2]), b[0].stride(0), b[0].stride(1),
            M, N, K, _ptr(out[0]), _ptr(out[1]), _ptr(out[2]), _stream(out[0].device))
        require(result == 0, 'two-pass short product')
    return Ball('leaf', out, ca or cb, (M, N))


def short_product_batch(A, B, adjoint=False, summation='two_pass'):

    require(summation in ('two_pass', 'direct'), 'summation is two_pass or direct')
    A.evaluate()
    B.evaluate()
    _check_normalised(A, B)
    if summation == 'direct':
        return _direct_batch(A, B, adjoint)
    a, b = A.args, B.args
    nb = a[0].shape[0]
    shape, strides = tuple(a[0].shape[-2:]), tuple(a[0].stride()[-2:])
    if adjoint:
        shape, strides = shape[::-1], strides[::-1]
    (M, K), (s0, s1) = shape, strides
    N = b[0].shape[2]
    require(a[0].is_complex() and b[0].is_complex() and K == b[0].shape[1] and K < 2 ** 20
            and b[0].shape[0] == nb < 65536, 'batch of short products: sizes')
    out = _empty_outputs((nb, M, N), True, a[0].device)
    if nb * M * N > 0:
        result = _two_passcompile_kernel().product(
            1, 1, nb, a[0].stride(0), b[0].stride(0),
            _ptr(a[0]), _ptr(a[1]), _ptr(a[2]), s0, s1, int(adjoint),
            _ptr(b[0]), _ptr(b[1]), _ptr(b[2]), b[0].stride(1), b[0].stride(2),
            M, N, K, _ptr(out[0]), _ptr(out[1]), _ptr(out[2]), _stream(out[0].device))
        require(result == 0, 'two-pass short product')
    return Ball.leaf(*out)






def guard_indices(index, n, once=True):

    if index is None or not torch.is_tensor(index) or index.numel() == 0:
        return
    summary = getattr(index, '_index_summary', None)
    if summary is not None:
        lo, hi, distinct = summary
        require(lo >= 0 and hi < n and (distinct or not once), 'index list')
        return
    flat = index.reshape(-1)
    bad = ((flat < 0) | (flat >= n)).any()
    if once:
        counts = torch.zeros(n, dtype=torch.int32, device=flat.device)
        counts.index_add_(0, flat.clamp(0, n - 1), torch.ones_like(flat, dtype=torch.int32))
        bad = bad | (counts > 1).any()
    rp.fault_word(index.device).bitwise_or_(bad.to(torch.int32) * 16)


def _index_ok(index, length, full):
    if index is None:
        return length == full
    return (index.dtype == torch.int64 and index.is_contiguous()
            and index.numel() == length)


def accumulate(M, rows, cols, X, factor=1, adjoint=False):


    f = Exact.of(factor)
    x = X.parts()
    (m, n), (s0, s1) = _dims(X, x, adjoint)
    mh, ml, mr = M.parts()
    require(mh.is_complex() and mh.stride(1) == 1, 'accumulate: complex row-major target')
    require(_index_ok(rows, m, mh.shape[0]) and _index_ok(cols, n, mh.shape[1]),
            'accumulate: index lists')
    if (f.re == 0 and f.im == 0) or m * n == 0:
        return
    guard_indices(rows, mh.shape[0])
    guard_indices(cols, mh.shape[1])
    a_hi, a_lo, a_rad = rational_to_ball(f.re)
    b_hi, b_lo, b_rad = rational_to_ball(f.im)
    power_of_two = f.im == 0 and a_lo == 0 and a_rad == 0 and abs(math.frexp(a_hi)[0]) == 0.5

    f_kind = 0 if f.im else (2 if f.re == 1 else 3 if power_of_two else 1)
    rad = a_rad + b_rad
    v = (ctypes.c_double * 5)(a_hi, a_lo, b_hi, b_lo, math.nextafter(rad, math.inf) if rad else 0.)
    result = compile_kernel(_DIRECT_TEXT).accumulate(
        ctypes.c_int(x[0].is_complex()), _ptr(mh), _ptr(ml), _ptr(mr), _i64(mh.stride(0)),
        _ptr(rows), _ptr(cols), _ptr(x[0]), _ptr(x[1]), _ptr(x[2]), _i64(s0), _i64(s1),
        ctypes.c_int(adjoint), _i64(m), _i64(n), v, ctypes.c_int(f_kind), ctypes.c_void_p(_stream(mh.device)))
    require(result == 0, 'accumulate')


def ball_of_pair(h, l):


    l = l.clone()
    h_view = torch.view_as_real(h) if h.is_complex() else h
    l_view = torch.view_as_real(l) if l.is_complex() else l
    l_view.masked_fill_(h_view.abs() < 2.0 ** -969, 0.)
    require(h.is_contiguous(), 'contiguous midpoint')
    rad = torch.full(h.shape, 2.0 ** -1000, dtype=torch.float64, device=h.device)
    rad = rad.as_strided(h.shape, h.stride())
    return Ball.leaf(h, l, rad)

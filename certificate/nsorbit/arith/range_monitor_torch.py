


















import ast
import contextlib
import functools
import importlib.abc
import importlib.machinery
import importlib.util
import math as _math
import operator
import sys
import threading
import typing

import numpy as np
import torch
from torch.utils._python_dispatch import TorchDispatchMode

from .checks import require

TINY = 2.0 ** -1000
_INF = float("inf")
_SCALAR_FACTOR_RANGE = (2.0 ** -500, 2.0 ** 500)
_DISC_RANGE = (2.0 ** -300, 2.0 ** 200)
_PENDING_LIMIT = 4096


_PRODUCT_LIKE = frozenset(
    "abs asin asinh div exp hypot log1p mul pow reciprocal sin".split())

_MATRIX_PRODUCTS = frozenset("bmm dot mm mv".split())


_SAFE = frozenset("angle cos cosh log sqrt".split())

_EXACT = frozenset("""
    _conj _conj_physical _index_put_impl _local_scalar_dense _reshape_alias
    _to_copy _unsafe_view add alias all amax amin any arange argmax argmin
    argsort as_strided bitwise_and bitwise_not bitwise_or cat ceil chunk clamp
    clamp_max clamp_min clone complex conj_physical constant_pad_nd contiguous
    copy cumsum detach diagonal empty empty_like empty_strided eq expand eye
    fill flatten flip floor full full_like gather ge gt imag index index_put
    index_select isfinite isinf isnan le lift_fresh logical_and logical_not
    logical_or lt masked_fill masked_select max maximum min minimum narrow ne
    neg new_empty new_full new_ones new_zeros nonzero nan_to_num ones ones_like
    permute real repeat repeat_interleave reshape resolve_conj round rsub
    scalar_tensor scatter searchsorted select sign slice sort split
    split_with_sizes squeeze stack sub sum t transpose tril triu unbind
    unique_consecutive unsqueeze view view_as_complex view_as_real
    where zero zeros zeros_like
""".split())




_NUMPY_CLOSED = frozenset("""
    array asarray ascontiguousarray float64 int64 zeros ones full load savez
    ndim inf pi errstate
    arange linspace meshgrid ix_ r_ c_ s_ outer prod
    concatenate stack tile repeat resize delete
    argsort searchsorted nonzero where
    max maximum minimum clip round nan_to_num cumsum diff
    sqrt cbrt sin cos
""".split())

_NUMPY_BLAS = frozenset("convolve correlate einsum fft linalg matmul polynomial".split())
_ATTRIBUTES_REFUSED = {
    "closed": frozenset("cumprod dot inner std tensordot var vdot".split()),
    "blas_free": frozenset("dot inner tensordot vdot".split()),
}


class Policy(typing.NamedTuple):





    numpy_names: str = "closed"
    host_numpy_scalars: bool = True
    numpy_check: bool = True


_policy = Policy()
_installed = set()
_loaded = set()
_monitored_files = set()
_mode = [None]
_discarding = [0]
_ops = [0]
_pending = {}
_pending_count = [0]
_sums = {}
_host_events = {}


def _is_float_tensor(a):
    return torch.is_tensor(a) and (a.is_floating_point() or a.is_complex())


def _nonzero(a):
    return (a != 0) if torch.is_tensor(a) else bool(a != 0)


def _finite(a):
    if _is_float_tensor(a):
        return torch.isfinite(a)
    if torch.is_tensor(a):
        return True
    return _math.isfinite(abs(a))


def smallest_nonzero(v):


    if v.is_complex():
        v = torch.view_as_real(v.resolve_conj())
    v = v.abs().double()
    if not v.numel():
        return torch.full((), _INF, device=v.device, dtype=torch.float64)
    return torch.where(v > 0, v, _INF).amin()


def _site(kind):

    frame = sys._getframe(1)
    while frame is not None:
        name = frame.f_code.co_filename
        if name != __file__ and (name in _monitored_files or name.startswith("<string>")):
            return (kind, name.rsplit("/", 1)[-1], frame.f_lineno)
        frame = frame.f_back
    return (kind, "?", 0)


def _flush():
    for key, flags in _pending.items():
        c = torch.stack(flags).sum()
        _sums[key] = _sums[key] + c if key in _sums else c
    _pending.clear()
    _pending_count[0] = 0


def _note(key, flag):

    _pending.setdefault(key + (str(flag.device),), []).append(flag)
    _pending_count[0] += 1
    if _pending_count[0] >= _PENDING_LIMIT:
        _flush()


def host_event(key):

    _host_events[key] = _host_events.get(key, 0) + 1


def count_op():
    _ops[0] += 1


_SCALAR_TYPES = (float, int, complex, np.number)


def _check_scalar_factor(x, zero_allowed):
    x = abs(x)
    lo, hi = _SCALAR_FACTOR_RANGE
    if not (lo <= x <= hi or (zero_allowed and x == 0)):
        host_event(_site("scalar"))


def _host_scalar_types():
    if _policy.host_numpy_scalars:
        return (float, complex, np.float64, np.complex128)
    return (float, complex)


def _host_operator(op, kind):
    def apply(a, b):
        r = op(a, b)
        t = type(r)
        if t in _host_scalar_types():
            if abs(r) < TINY and a != 0:
                if kind == "*":
                    exact_nonzero = b != 0
                else:
                    exact_nonzero = _math.isfinite(abs(b)) and _math.isfinite(abs(a))
                if exact_nonzero:
                    host_event(_site("host " + kind))
        elif t is np.ndarray:
            if _policy.host_numpy_scalars and kind == "**" and r.dtype.kind == "c":
                host_event(_site("complex power"))
        elif t is torch.Tensor and kind != "**":
            if isinstance(b, _SCALAR_TYPES):
                _check_scalar_factor(b, kind == "*")
            elif isinstance(a, _SCALAR_TYPES):
                _check_scalar_factor(a, True)
        return r
    return apply


mul = _host_operator(operator.mul, "*")
div = _host_operator(operator.truediv, "/")
power = _host_operator(operator.pow, "**")
imul = _host_operator(operator.imul, "*")
idiv = _host_operator(operator.itruediv, "/")
ipower = _host_operator(operator.ipow, "**")


def matmul(a, b):
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        host_event(_site("numpy matrix product"))
    return a @ b


def _library(name, zero_rule):




    f = getattr(_math, name)

    def value(*args):
        r = f(*args)
        if abs(r) < TINY:
            if r != 0:
                event = True
            elif zero_rule == 2 and _math.isfinite(args[0]):
                event = True
            elif zero_rule == 0:
                event = False
            elif name == "hypot":
                event = any(args)
            else:
                event = args[0] != 0 and all(map(_math.isfinite, args))
            if event:
                host_event(_site("math." + name))
        return r
    return value


class _MathProxy:
    inf = _math.inf
    pi = _math.pi
    ceil = staticmethod(_math.ceil)
    factorial = staticmethod(_math.factorial)
    perm = staticmethod(_math.perm)


for _name, _rule in (("acos", 0), ("cos", 0), ("log", 0), ("log2", 0),
                     ("asin", 1), ("atan2", 1), ("hypot", 1), ("log1p", 1),
                     ("sin", 1), ("sqrt", 1), ("exp", 2)):
    setattr(_MathProxy, _name, staticmethod(_library(_name, _rule)))
math = _MathProxy

_OPERATOR_CALLS = {ast.Mult: "mul", ast.Div: "div", ast.Pow: "power", ast.MatMult: "matmul"}
_AUGMENTED_CALLS = {ast.Mult: "imul", ast.Div: "idiv", ast.Pow: "ipower"}
_SELF = "__monitor__"


def _call(name, a, b):
    return ast.Call(ast.Attribute(ast.Name(_SELF, ast.Load()), name, ast.Load()), [a, b], [])


class _Rewriter(ast.NodeTransformer):
    def __init__(self, policy):
        self.policy = policy

    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = _OPERATOR_CALLS.get(type(node.op))
        if name is None:
            return node
        return ast.copy_location(_call(name, node.left, node.right), node)

    def visit_AugAssign(self, node):
        self.generic_visit(node)
        require(type(node.op) is not ast.MatMult, "no augmented matrix product in monitored code")
        name = _AUGMENTED_CALLS.get(type(node.op))
        if name is None:
            return node
        current = ast.parse(ast.unparse(node.target), mode="eval").body
        require(not any(isinstance(x, ast.Call) for x in ast.walk(current)),
                "the target of an augmented product is evaluated once")
        return ast.copy_location(ast.Assign([node.target], _call(name, current, node.value)), node)

    def visit_Import(self, node):
        names = [a for a in node.names if a.name == "math"]
        if not names:
            return node
        require(all(a.asname is None for a in names), "math is imported under its own name")
        proxy = ast.parse("math = %s.math" % _SELF).body[0]
        return [node, ast.copy_location(proxy, node)]

    def visit_ImportFrom(self, node):
        require(node.module not in ("math", "cmath", "operator") or [a.name for a in node.names] == ["comb"],
                "from math only comb is imported")
        return node

    def visit_Attribute(self, node):
        self.generic_visit(node)
        kind = self.policy.numpy_names
        require(node.attr not in _ATTRIBUTES_REFUSED[kind], node.attr)
        if isinstance(node.value, ast.Name) and node.value.id in ("np", "numpy"):
            if kind == "closed":
                require(node.attr in _NUMPY_CLOSED, node.attr)
            else:
                require(node.attr not in _NUMPY_BLAS, node.attr)
        return node

    def visit_Name(self, node):
        require(node.id not in ("pow", "eval", "cmath"), node.id)
        return node


def compile_monitored(source, filename, policy=None):


    tree = _Rewriter(policy or _policy).visit(ast.parse(source))
    _monitored_files.add(filename)
    return compile(ast.fix_missing_locations(tree), filename, "exec", optimize=0)


class _Loader(importlib.abc.MetaPathFinder, importlib.abc.Loader):
    def find_spec(self, name, path, target=None):
        if name not in _installed:
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path)
        require(spec is not None and spec.origin is not None, "monitored module found: " + name)
        return importlib.util.spec_from_file_location(name, spec.origin, loader=self)

    def exec_module(self, module):
        with open(module.__file__) as f:
            source = f.read()
        module.__dict__[_SELF] = sys.modules[__name__]
        exec(compile_monitored(source, module.__file__), module.__dict__)
        _loaded.add(module.__name__)


_loader = _Loader()


def install(module_names, policy=Policy()):


    global _policy
    require(not _installed or policy == _policy, "one policy per process")
    require(not set(module_names) & set(sys.modules), "the monitored modules are installed before their first import")
    _policy = policy
    _installed.update(module_names)
    if _loader not in sys.meta_path:
        sys.meta_path.insert(0, _loader)


def loaded_modules():

    return frozenset(_loaded)


class _DispatchMonitor(TorchDispatchMode):
    def __torch_dispatch__(self, func, types, args=(), kwargs=None):
        name = func.overloadpacket.__name__
        if name[-1] == "_":
            name = name[:-1]
        kwargs = kwargs or {}
        _ops[0] += 1
        if name in _EXACT:
            return _exact(func, name, args, kwargs)
        if name in _MATRIX_PRODUCTS:
            exponent = smallest_nonzero(args[0]).log2() + smallest_nonzero(args[1]).log2()
            _note(_site(name), ~(exponent >= -1000))
            return func(*args, **kwargs)
        if name in _PRODUCT_LIKE:
            return _product_like(func, name, args, kwargs)
        out = func(*args, **kwargs)
        if name not in _SAFE:
            host_event(_site(name + " unlisted"))
        elif name not in ("sqrt", "cosh"):
            _note(_site(name), ((out.abs() < TINY) & (out != 0)).any())
        return out


def _exact(func, name, args, kwargs):
    if kwargs.get("alpha", 1) != 1 or (name in ("rsub", "sub", "add") and len(args) > 2):
        host_event(_site(name + " alpha"))
    out = func(*args, **kwargs)
    if name in ("_to_copy", "copy"):
        source = args[1] if name == "copy" else args[0]
        if (_is_float_tensor(source) and _is_float_tensor(out)
                and out.dtype not in (torch.float64, torch.complex128) and source.dtype != out.dtype):
            host_event(_site(name + " short"))
    return out


def _exact_value_nonzero(name, args):

    a = args[0]
    if name in ("exp", "reciprocal"):
        return _finite(a)
    if name == "mul":
        return _nonzero(a) & _nonzero(args[1])
    if name == "div":
        return _nonzero(a) & _finite(args[1])
    if name == "pow":
        return _nonzero(a) & _finite(a) & _finite(args[1])
    if name == "hypot":
        return _nonzero(a) | _nonzero(args[1])
    return _nonzero(a)


def _product_like(func, name, args, kwargs):
    if name == "abs" and not args[0].is_complex():
        return func(*args, **kwargs)
    if kwargs.get("rounding_mode") is not None:
        host_event(_site(name + " mode"))
    if name in ("mul", "div"):
        for x in args[:2]:
            if isinstance(x, _SCALAR_TYPES):
                _check_scalar_factor(x, name == "mul")
    nonzero = _exact_value_nonzero(name, args)
    out = func(*args, **kwargs)
    if _is_float_tensor(out) and nonzero is not False:
        if out.dtype not in (torch.float64, torch.complex128):
            host_event(_site(name + " short"))
        _note(_site(name), ((out.abs() < TINY) & nonzero).any())
    return out


def _activate(on):
    if on and _mode[0] is None:
        _mode[0] = _DispatchMonitor()
        _mode[0].__enter__()
    elif not on and _mode[0] is not None:
        m, _mode[0] = _mode[0], None
        m.__exit__(None, None, None)


def _state(on, numpy_raise=True):

    before = _mode[0] is not None
    _activate(on)
    try:
        with np.errstate(under="raise" if numpy_raise else "ignore"):
            yield
    finally:
        _activate(before)


state = contextlib.contextmanager(_state)


def free():

    return state(False)


def wrap(f, on, numpy_raise=True):

    def g(*args, **kwargs):
        off = bool(_discarding[0])
        with state(on and not off, numpy_raise and not off):
            return f(*args, **kwargs)
    return functools.wraps(f)(g)


def _discarded_values():
    _discarding[0] = 1
    try:
        with state(False, False):
            yield
    finally:
        _discarding[0] = 0


discarded_values = contextlib.contextmanager(_discarded_values)
discarded_values.__doc__ = """for values that are not used: monitoring off and numpy underflow
ignored, also inside wrapped functions"""


def need(v, lo, name):

    with free():
        _note((name, "need", 0), ~(smallest_nonzero(v) >= lo))


def disc(a, div=False):


    lo, hi = _DISC_RANGE
    if not torch.is_tensor(a):
        if a and _math.isfinite(a) and not lo <= a <= hi:
            host_event(("disc scalar", "covers", 0))
        return
    require(_mode[0] is None, "disc() is called with monitoring off")
    _ops[0] += 1
    if div:
        _note(("disc large", "covers", 0), ((a > hi) & (a < _INF)).any())
    else:
        _note(("disc small", "covers", 0), ((a > 0) & (a < lo)).any())


def log2_least_modulus(v):

    if not torch.is_tensor(v):
        return _math.log2(abs(v)) if v else _INF
    with free():
        v = float(smallest_nonzero(v))
    require(v == v, "the smallest modulus is a number")
    return _math.log2(v)


def _numpy_underflow_cases():

    tiny, huge, f64, c128 = 1e-200, 1e200, np.float64, np.complex128
    yield lambda: f64(tiny) * f64(tiny)
    yield lambda: f64(tiny) * tiny
    yield lambda: tiny * f64(tiny)
    yield lambda: f64(tiny) / huge
    yield lambda: tiny / f64(huge)
    yield lambda: f64(tiny) ** 2
    yield lambda: f64(tiny) ** 2.0
    yield lambda: f64(tiny) ** 1.7
    yield lambda: f64(huge) ** -2.0
    yield lambda: c128(tiny) * tiny
    yield lambda: np.linspace(0, 1e-307, 1001)
    yield lambda: np.linspace(0, 3e-323, 8)
    for n in (1, 7, 64, 1001):
        for dtype in (f64, c128):
            for at in sorted({0, n // 2, n - 1}):
                def vec(x, n=n, dtype=dtype, at=at):
                    z = np.ones(n, dtype)
                    z[at] = x
                    return z
                yield lambda v=vec: v(tiny) * v(tiny)
                yield lambda v=vec: v(tiny) * tiny
                yield lambda v=vec: tiny * v(tiny)
                yield lambda v=vec: v(tiny) / v(huge)
                yield lambda v=vec: v(tiny) / huge
                yield lambda v=vec: tiny / v(huge)
                yield lambda v=vec: v(tiny) ** 2
                yield lambda v=vec: v(tiny) ** 3
                yield lambda v=vec: v(tiny) ** 1.7
                yield lambda v=vec: v(huge).real ** -2.0
                yield lambda v=vec: operator.imul(v(tiny), tiny)
                yield lambda v=vec: operator.itruediv(v(tiny), huge)
                yield lambda v=vec: np.outer(v(tiny), v(tiny))
                yield lambda v=vec: np.prod(np.r_[v(tiny), tiny])
                yield lambda v=vec: v(tiny)[:, None] * v(tiny)[None]
                yield lambda v=vec: v(tiny)[::-1] * f64(tiny)
        yield lambda n=n: f64(tiny) ** np.arange(n + 2)
        yield lambda n=n: tiny ** np.arange(n + 2.0)


def check_numpy_raises():

    for case in _numpy_underflow_cases():
        try:
            case()
        except FloatingPointError:
            continue
        require(False, "numpy raises on underflow")


def start():

    np.seterr(under="raise")
    if _policy.numpy_check:
        check_numpy_raises()
    _activate(True)


def stop():
    _activate(False)


def report():

    require(_mode[0] is not None, "the monitor is on")
    require(threading.current_thread() is threading.main_thread(), "report() is called by the main program")
    with free():
        _flush()
        sites = {}
        for (kind, file, line, _device), count in _sums.items():
            if int(count):
                sites["%s %s:%d" % (kind, file, line)] = int(count)
        for (kind, file, line), count in _host_events.items():
            sites["%s %s:%d" % (kind, file, line)] = count
    ops = _ops[0]
    _sums.clear()
    _host_events.clear()
    _ops[0] = 0
    return ops, sum(sites.values()), sites

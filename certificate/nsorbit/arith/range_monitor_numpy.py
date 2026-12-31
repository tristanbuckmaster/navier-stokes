
















import ast
import importlib.abc
import importlib.machinery
import importlib.util
import operator
import os
import resource
import sys
import threading

import numpy as _np

TINY = 2. ** -1000
_EVENTS = {}
_COUNTS = [0, 0]
_PREFIXES = []
_FILES = set()
_FLOATS = (float, complex, _np.floating, _np.complexfloating)

EXACT_NAMES = frozenset("""
    abs all amax amin any arange argsort array asarray atleast_2d bincount bool_ broadcast_to clongdouble complexfloating
    concatenate conj count_nonzero cumsum diff empty errstate float64 floating frexp full inf int64 isfinite isin isinf
    log2 longdouble max maximum min minimum moveaxis nan nan_to_num ndarray ndim newaxis nonzero number ones pi r_ real
    repeat searchsorted sign sqrt stack sum swapaxes triu unique unravel_index where zeros""".split())
UNSEEN_PRODUCTS = ("kron", "convolve", "tensordot", "cross", "inner", "cumprod", "vdot", "matmul", "dot", "Pool", "Process")
UNMONITORED_IMPORTS = ("multiprocessing", "concurrent", "threading", "subprocess", "math", "cmath", "operator")
_INSTALLED = []


def _children_usage():
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    return (u.ru_utime, u.ru_stime, u.ru_minflt, u.ru_majflt, u.ru_nvcsw, u.ru_nivcsw)


def _live_children():


    count = 0
    for task in os.listdir("/proc/self/task"):
        try:
            with open("/proc/self/task/%s/children" % task) as f:
                count += len(f.read().split())
        except OSError:
            pass
    return count


def _site():
    frame = sys._getframe(2)
    while frame is not None and frame.f_code.co_filename not in _FILES:
        frame = frame.f_back
    if frame is None:
        return "?", 0
    return os.path.basename(frame.f_code.co_filename), frame.f_lineno


def _event(kind, count=1):
    key = (kind,) + _site()
    _EVENTS[key] = _EVENTS.get(key, 0) + int(count)


def _examine(result, a, b, op):
    if isinstance(result, _np.ndarray):
        if result.dtype.kind in "fc":
            _COUNTS[0] += result.size
            small = _np.abs(result) < TINY
            if small.any():
                if op == "*":
                    other = _np.asarray(b) != 0
                elif op == "/":
                    other = _np.isfinite(_np.asarray(b))
                else:
                    other = True
                n = int(_np.count_nonzero(small & (_np.asarray(a) != 0) & other))
                if n:
                    _event("array " + op, n)
    elif isinstance(result, _FLOATS):
        _COUNTS[0] += 1
        if abs(result) < TINY and a != 0 and ((b != 0) if op == "*" else bool(_np.isfinite(b)) if op == "/" else True):
            _event("scalar " + op)
    return result


def mul(a, b):
    return _examine(a * b, a, b, "*")


def div(a, b):
    return _examine(a / b, a, b, "/")


def power(a, b):
    return _examine(a ** b, a, b, "**")


def _in_place(op, sym):
    def run(a, b):
        before = a.copy() if isinstance(a, _np.ndarray) else a
        return _examine(op(a, b), before, b, sym)
    return run


imul, idiv, ipower = _in_place(operator.imul, "*"), _in_place(operator.itruediv, "/"), _in_place(operator.ipow, "**")


def _smallest_nonzero(x):
    x = _np.abs(_np.asarray(x))
    x = x[x > 0]
    return float(x.min()) if x.size else _np.inf


def _sum_of_products(kind, operands, result):
    floats = [o for o in operands if isinstance(o, _np.ndarray) and o.dtype.kind in "fc"]
    _COUNTS[1] += int(_np.size(result))
    p = 1.
    for o in floats:
        if not _np.isfinite(o).all():
            _event(kind + " non-finite")
        p *= min(_smallest_nonzero(o), 1.)
    if p < TINY:
        _event(kind)
    return result


def matmul(a, b):
    return _sum_of_products("matmul", (a, b), a @ b)


def unseen(obj, name):
    _event("product not seen: " + name)
    return getattr(obj, name)


class _Numpy:


    def __getattr__(self, name):
        f = getattr(_np, name)
        if name in EXACT_NAMES:
            return f
        if name == "outer":
            return lambda a, b: _examine(f(a, b), _np.asarray(a).reshape(-1, 1), _np.asarray(b).reshape(1, -1), "*")
        if name in ("prod", "log1p", "hypot", "ldexp"):
            def elementary(*args, **kw):
                r = f(*args, **kw)
                first = _np.asarray(args[0]) != 0
                if name == "hypot":
                    exact_nonzero = first | (_np.asarray(args[1]) != 0)
                elif name == "prod":
                    exact_nonzero = (r != 0) | bool(first.all())
                else:
                    exact_nonzero = first
                lost = (_np.abs(r) < TINY) & exact_nonzero
                if _np.any(lost):
                    _event("np." + name, int(_np.count_nonzero(lost)))
                return r
            return elementary
        if name in ("exp2", "exp"):
            def power_of_e_or_2(x):
                r = f(x)
                small = _np.abs(r) < TINY
                if small.any():
                    _event("np." + name, int(_np.count_nonzero(small)))
                return r
            return power_of_e_or_2
        if name == "einsum":
            return lambda spec, *ops, **kw: _sum_of_products("einsum", ops, f(spec, *ops, **kw))
        _event("numpy function outside the lists: " + name)
        return f


_NUMPY = _Numpy()
_HOOK = "_range_monitor"


def _call(name, args):
    return ast.Call(ast.Attribute(ast.Name(_HOOK, ast.Load()), name, ast.Load()), args, [])


class _Rewrite(ast.NodeTransformer):
    BINARY = {ast.Mult: "mul", ast.Div: "div", ast.Pow: "power", ast.MatMult: "matmul"}
    AUGMENTED = {ast.Mult: "imul", ast.Div: "idiv", ast.Pow: "ipower"}

    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = self.BINARY.get(type(node.op))
        return ast.copy_location(_call(name, [node.left, node.right]), node) if name else node

    def visit_AugAssign(self, node):
        self.generic_visit(node)
        if isinstance(node.op, ast.MatMult):
            raise ImportError("augmented matrix products are not monitored")
        name = self.AUGMENTED.get(type(node.op))
        if name is None:
            return node
        target = ast.parse(ast.unparse(node.target), mode="eval").body
        if any(isinstance(x, ast.Call) for x in ast.walk(target)):
            raise ImportError("an augmented target with a call would be evaluated twice")
        return ast.copy_location(ast.Assign([node.target], _call(name, [target, node.value])), node)

    def visit_Attribute(self, node):
        self.generic_visit(node)
        if node.attr in UNSEEN_PRODUCTS and isinstance(node.ctx, ast.Load):
            return ast.copy_location(_call("unseen", [node.value, ast.Constant(node.attr)]), node)
        return node

    def visit_Call(self, node):
        self.generic_visit(node)
        if isinstance(node.func, ast.Name) and node.func.id in ("exec", "eval"):
            raise ImportError("exec and eval are not monitored")
        return node

    def visit_Import(self, node):
        rebound = []
        for alias in node.names:
            if alias.name.split(".")[0] in UNMONITORED_IMPORTS:
                raise ImportError("a monitored module imports " + alias.name)
            if alias.name == "numpy":
                rebound.append(ast.copy_location(ast.parse(f"{alias.asname or 'numpy'} = {_HOOK}._NUMPY").body[0], node))
        return [node] + rebound

    def visit_ImportFrom(self, node):
        root = (node.module or "").split(".")[0]
        integer_only = root == "math" and all(a.name in ("comb", "factorial") for a in node.names)
        if root == "numpy" or (root in UNMONITORED_IMPORTS and not integer_only):
            raise ImportError("a monitored module imports from " + str(node.module))
        return node


class _Loader(importlib.abc.Loader):



    def __init__(self, path):
        self.path = path

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        with open(self.path, encoding="utf-8") as f:
            tree = _Rewrite().visit(ast.parse(f.read(), self.path))
        ast.fix_missing_locations(tree)
        module.__dict__[_HOOK] = sys.modules[__name__]
        _FILES.add(self.path)
        exec(compile(tree, self.path, "exec"), module.__dict__)


class _Finder(importlib.abc.MetaPathFinder):


    def find_spec(self, name, path, target=None):
        if not any(name == p or name.startswith(p + ".") for p in _PREFIXES):
            return None
        spec = importlib.machinery.PathFinder.find_spec(name, path)
        if spec is None or not (spec.origin or "").endswith(".py"):
            return spec
        spec.loader = _Loader(spec.origin)
        return spec


def install(prefixes):


    for p in prefixes:
        if any(m == p or m.startswith(p + ".") for m in sys.modules):
            raise RuntimeError("a monitored module was imported before the monitor: " + p)
    _PREFIXES.extend(prefixes)
    sys.meta_path.insert(0, _Finder())
    _np.seterr(all="call")
    _np.seterrcall(lambda kind, flag: _event("numpy " + kind))
    _INSTALLED.append((os.getpid(), _children_usage(), _live_children()))


def active():

    return bool(_INSTALLED) and _INSTALLED[0][0] == os.getpid()


def rewritten(module):

    return getattr(module, "__file__", None) in _FILES


def report():

    if threading.active_count() != 1 or not active():
        _event("another thread is alive, or the report is made in another process")
    elif _children_usage() != _INSTALLED[0][1] or _live_children() > _INSTALLED[0][2]:
        _event("a child process ran while the monitor was installed")
    places = {"%s %s:%d" % k: n for k, n in _EVENTS.items()}
    return dict(events=sum(_EVENTS.values()), places=places, results=_COUNTS[0], sums=_COUNTS[1])

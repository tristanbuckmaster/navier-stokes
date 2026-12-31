
import contextlib

from flint import ctx


@contextlib.contextmanager
def working_precision(bits):

    saved = ctx.prec
    ctx.prec = bits
    try:
        yield
    finally:
        ctx.prec = saved


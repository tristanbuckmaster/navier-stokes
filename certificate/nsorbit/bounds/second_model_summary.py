










import math
from fractions import Fraction

import numpy as np

from ..arith.checks import require
from ..data.exact import rational_text


def _round_up_17(v):

    w = float(v) * (1 + 1e-12)
    w = np.nextafter(w, math.inf)
    return Fraction('%.17g' % w)


def second_model_suprema(t_breaks, x_breaks, L0, finite, curl_scaled, strain_scaled):





    require(t_breaks[0] == 0 and t_breaks[-1] == 1
            and x_breaks[0] == 0 and x_breaks[-1] == 1
            and bool(np.all(np.diff(t_breaks) > 0))
            and bool(np.all(np.diff(x_breaks) > 0)),
            "the cells cover [0, 1] x [0, 1] in increasing order")
    require(bool(np.all(finite)), "every cell bound of the potentials is finite")
    L0 = float(L0)

    s0 = 1 - t_breaks[:-1]
    out = {'sup_S_norm': 'operator'}
    for name, bound in (('sup_curl', curl_scaled), ('sup_S', strain_scaled)):

        factor = (s0 ** 2 / L0)[:, None]
        v = bound * factor
        require(bool(np.all(np.isfinite(v))) and bool(np.all(v >= 0)),
                "the cell suprema are finite and non-negative")
        out[name] = rational_text(_round_up_17(v.max()))
    return out

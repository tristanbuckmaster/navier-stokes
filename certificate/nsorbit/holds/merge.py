























import math
from fractions import Fraction

import numpy as np
from flint import arb, arb_mat

from ..arith.checks import require
from ..arith.precision import working_precision

UP = 1 + 1e-12


def _exact(x):

    return Fraction(repr(float(x)))


def _stack(family, parts, cells):

    keys = [tuple(int(i) for i in q) for part in parts for q in part["keys"]]
    radius = max(float(parts[0]["radius"]), 0)
    inside = {tuple(q) for q, box in cells.items()
              if math.hypot(box[0], box[2]) < radius}
    require(len(set(keys)) == len(keys) and set(keys) == inside,
            "the parts of family %s cover the cells within the support "
            "exactly once" % family)
    for part in parts:
        boxes = np.array([cells[tuple(int(i) for i in q)] for q in part["keys"]],
                         dtype=float).reshape(-1, 4)
        require(np.array_equal(np.asarray(part["boxes"], dtype=float).reshape(-1, 4),
                               boxes),
                "the parts used the boxes of the cells")
    modes0 = np.asarray(parts[0]["modes"])
    for part in parts:
        e2 = np.asarray(part["e2"], dtype=float)
        require(np.array_equal(np.asarray(part["modes"]), modes0)
                and part["range_ops"] > 0
                and bool(np.all(np.isfinite(e2))) and bool(np.all(e2 >= 0)),
                "the parts agree on the modes, ran under the range monitor "
                "and give finite non-negative errors")
    return keys, np.concatenate([part["e2"] for part in parts])


def positive_definite(M):

    n = M.nrows()
    for p in range(n):
        require(M[p, p] > 0, "a positive pivot of lam I - GH")
        for r in range(p + 1, n):
            ratio = M[r, p] / M[p, p]
            for c in range(p + 1, n):
                M[r, c] -= ratio * M[p, c]
    return True


def merge_parts(b_parts, X_parts, cells, hold_error_modes, rounding, w0, budgets):

    keys_b, e2_b = _stack("b", b_parts, cells)
    keys_X, e2_X = _stack("X", X_parts, cells)
    modes = b_parts[0]["modes"]

    both_signs = np.array([1 + (tuple(mode) != (0, 0)) for mode in modes],
                          dtype=float)

    errors = {}
    for q, e in zip(keys_b, e2_b):
        far = abs(modes[:, 0]) > hold_error_modes[q]
        errors[q] = {
            "eb": float(e[:, 0] @ both_signs) * UP,
            "eX": float(e[:, 1] @ both_signs) * UP,
            "xD": float((e[:, 1] * far) @ both_signs) * UP,
        }

    GH = sum(part["gram"] for part in X_parts)

    n_1 = max(int(part["gram_length"]) for part in X_parts)
    n_2 = sum(int(part["gram_additions"]) for part in X_parts) + len(X_parts)
    require((n_1 + n_2) * Fraction(1, 2 ** 53) < Fraction(1, 10 ** 9),
            "the float sums that form the Gram matrix have too many terms "
            "for the allowance 1e-9 trace(GH)")
    tail = sum(float(part["tail"][0]) for part in X_parts)
    rounding_Xi2 = sum(float(part["rounding2"][0]) for part in X_parts)
    k = len(GH)
    GH = (GH + GH.T) / 2
    lam = np.linalg.eigvalsh(GH)[-1] * 1.001


    with working_precision(100):
        lam_GH = arb_mat((lam * np.eye(k) - GH).tolist())
        for i in range(k):
            lam_GH[i, i] = arb(float(lam)) - arb(float(GH[i, i]))
        positive_definite(lam_GH)

    frobenius = (float((e2_X[:, :, 0] @ both_signs).sum() * 4 * math.pi * UP) ** .5
                 + rounding_Xi2 ** .5)
    operator = (1.001 * ((lam + 1e-9 * np.trace(GH)) ** .5 + tail ** .5)
                + rounding_Xi2 ** .5)
    xi_bound = float(min(frobenius, operator) * UP)
    round_Xh = rounding["Xc"]
    chi_bound = (float(w0) ** .5 * UP * xi_bound + round_Xh) * UP

    above = [(q, t) for q in errors for t in errors[q]
             if not 0 <= errors[q][t] <= budgets[q].get(t, 0.)]
    ratios = [errors[q][t] / budgets[q][t] for q in errors for t in errors[q]
              if budgets[q].get(t, 0.) > 0]
    all_parts = b_parts + X_parts
    events = int(sum(part["range_events"] for part in all_parts))

    sum_eb = sum(err["eb"] for err in errors.values())
    sum_eX = sum(err["eX"] for err in errors.values())
    summary = {
        "eps_b": _exact((sum_eb * 4 * math.pi) ** .5 * UP),
        "eps_l": _exact((sum_eX * 4 * math.pi) ** .5 * UP),
        "eps_Xi_frobenius": _exact(frobenius),
        "eps_Xi": _exact(xi_bound),
        "round_Xh": _exact(round_Xh),
        "eps_chi": _exact(chi_bound),
        "ET_root": _exact(tail ** .5),
        "ET": _exact(tail),
        "round_Xi2": _exact(rounding_Xi2),
        "round_b": _exact(rounding["b"]),
        "round_Xb": _exact(rounding["Xb"]),
        "pin_N": ["1"] * k,
        "range_events": events,
        "range_ops": int(sum(part["range_ops"] for part in all_parts)),
        "hold_format": True,
        "hold_lmax": int(modes[:, 1].max()),
        "hold_nmax": int(abs(modes[:, 0]).max()),
        "above_budget": above[:10],
        "largest_ratio": max(ratios),
        "passed": (not above) and events == 0,
    }
    return summary, errors, GH

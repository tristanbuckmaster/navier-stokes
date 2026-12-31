















import random

import numpy as np
import flint

from ..arith.checks import require

FRONT_MEMBERS = ("delta", "expo", "k", "block", "neg", "front_hi", "front_lo",
                 "factor_hi", "factor_lo", "complement_hi", "complement_lo")


ZERO_EXPONENT = 2 ** 20


def dyadic(x):

    require(x.dtype == np.float64 and bool(np.all(np.isfinite(x))),
            "entries are finite doubles")
    fraction, binary_exponent = np.frexp(x)
    mantissa = np.rint(np.ldexp(fraction, 53)).astype(np.int64)
    require(bool(np.all(np.ldexp(mantissa.astype(np.float64), binary_exponent - 53) == x)),
            "mantissa times power of two equals the entry")
    exponent = np.where(mantissa != 0, binary_exponent.astype(np.int64) - 53,
                        ZERO_EXPONENT).astype(np.int64)
    return mantissa, exponent


def _shift_left(mantissa, shift):
    return int(mantissa) << int(shift)


_shift_left_entrywise = np.frompyfunc(_shift_left, 2, 1)


class DyadicSum:


    def __init__(self):
        self.terms = []

    def add(self, x, shift=0):
        mantissa, exponent = dyadic(x)
        exponent = np.where(mantissa != 0, exponent + shift, ZERO_EXPONENT)
        self.terms.append((mantissa, exponent))

    def finest(self):

        return max([0] + [-int(exponent.min()) for _, exponent in self.terms if exponent.size])

    def scaled(self, grid_bits):

        total = None
        for mantissa, exponent in self.terms:
            shift = np.where(mantissa != 0, exponent + grid_bits, 0)
            term = _shift_left_entrywise(mantissa, shift)
            total = term if total is None else total + term
        return total


def to_float(y, grid_bits):

    if grid_bits < 900:
        return float(int(y) / 2 ** grid_bits)
    return float((int(y) >> (grid_bits - 900)) / 2 ** 900)


def _on_grid(P, lift):
    n = P.nrows()
    entries = [int(entry) * lift for row in P.tolist() for entry in row]
    return np.array(entries, dtype=object).reshape(n, n)


def check_front(front):

    require(all(name in front for name in FRONT_MEMBERS), "members of a front")
    k = int(front["k"])
    block_width = int(front["block"])
    require(np.issubdtype(np.asarray(front["expo"]).dtype, np.integer),
            "row exponents are integers")
    e = np.asarray(front["expo"]).astype(np.int64)
    negative = [int(column) for column in front["neg"]]
    M0_hi, M0_lo, F_hi, F_lo, S_hi, S_lo = (
        np.array(front[name]) for name in
        ("front_hi", "front_lo", "factor_hi", "factor_lo", "complement_hi", "complement_lo"))
    n = M0_hi.shape[0]

    require(0 < k <= n, "pivots: 0 < k <= n")
    require(block_width > 0, "positive block width")
    require(M0_hi.shape == (n, n) and M0_lo.shape == (n, n) and e.shape == (n,),
            "M0 of order n with one exponent per row")
    require(F_hi.shape == (n, k) and F_lo.shape == (n, k)
            and S_hi.shape == (n - k, n - k) and S_lo.shape == (n - k, n - k),
            "F is n x k, S of order n - k")
    require(len(set(negative)) == len(negative), "negative columns distinct")
    require(all(0 <= column < k for column in negative), "negative columns among the pivots")
    is_complex = np.iscomplexobj(M0_hi)
    require(all(np.iscomplexobj(part) == is_complex for part in (M0_lo, F_hi, F_lo, S_hi, S_lo)),
            "all parts real, or all complex")

    def component(x, which):
        if which == "re":
            return x.real
        return x.imag if is_complex else np.zeros(x.shape)

    lower = np.tril(np.ones((n, n), dtype=bool))
    lower_complement = lower[:n - k, :n - k]
    first_row = (np.arange(k) // block_width) * block_width
    carried = np.arange(n)[:, None] >= first_row[None, :]
    pair_shift = -(e[:, None] + e[None, :])

    M, S, F = {}, {}, {}
    for which in ("re", "im"):
        M[which], S[which], F[which] = DyadicSum(), DyadicSum(), DyadicSum()
        for x in (M0_hi, M0_lo):
            M[which].add(np.where(lower, component(x, which), 0.), pair_shift)
        for x in (S_hi, S_lo):
            S[which].add(np.where(lower_complement, component(x, which), 0.))
        for x in (F_hi, F_lo):
            F[which].add(np.where(carried, component(x, which), 0.))


    GF = max(F["re"].finest(), F["im"].finest())
    G = max(2 * GF, M["re"].finest(), M["im"].finest(), S["re"].finest(), S["im"].finest())
    Fr = F["re"].scaled(GF)
    Fi = F["im"].scaled(GF)
    sigma = np.array([1] * k, dtype=object)
    sigma[negative] = -1


    X = flint.fmpz_mat(Fr.tolist())
    Y = flint.fmpz_mat(Fi.tolist())
    Xs = flint.fmpz_mat((Fr * sigma).T.tolist())
    Ys = flint.fmpz_mat((Fi * sigma).T.tolist())
    P_re = X * Xs + Y * Ys
    P_im = Y * Xs - X * Ys

    probe = [random.getrandbits(64) - 2 ** 63 for _ in range(n)]
    v = np.array(probe, dtype=object)
    V = flint.fmpz_mat([[entry] for entry in probe])
    a = (Fr * sigma).T.dot(v)
    b = (Fi * sigma).T.dot(v)
    expected_re = Fr.dot(a) + Fi.dot(b)
    expected_im = Fi.dot(a) - Fr.dot(b)
    product_re = [int(row[0]) for row in (P_re * V).tolist()]
    product_im = [int(row[0]) for row in (P_im * V).tolist()]
    require(product_re == [int(entry) for entry in expected_re]
            and product_im == [int(entry) for entry in expected_im],
            "integer product F Sigma F^H agrees with a random vector")

    lift = 2 ** (G - 2 * GF)
    D_re = M["re"].scaled(G) - np.where(lower, _on_grid(P_re, lift), 0)
    D_im = M["im"].scaled(G) - np.where(lower, _on_grid(P_im, lift), 0)
    D_re[k:, k:] -= S["re"].scaled(G)
    D_im[k:, k:] -= S["im"].scaled(G)

    diagonal = D_re.diagonal().copy()
    require(all(int(entry) == 0 for entry in D_im.diagonal()),
            "no imaginary part on the diagonal")
    weight = np.abs(D_re) + np.abs(D_im)
    np.fill_diagonal(weight, 0)

    off = weight.sum(axis=1) + weight.sum(axis=0)
    margin = diagonal - off
    dominant = (all(entry > 0 for entry in margin[:k])
                and all(entry >= 0 for entry in margin[k:]))

    return dict(
        dominant=bool(dominant),
        order=n,
        pivots=k,
        negative_columns=len(negative),
        complex=is_complex,
        delta=float(front["delta"]),
        grid_bits=G,
        margin_pivots=to_float(min(margin[:k]), G),
        off_pivots=to_float(max(off[:k]), G),
        margin_rest=to_float(min(margin[k:]), G) if n > k else None,
        off_rest=to_float(max(off[k:]), G) if n > k else None,
    )


def check_file(path):

    try:
        with np.load(path, allow_pickle=False) as arrays:
            summary = check_front({name: arrays[name] for name in arrays.files})
    except Exception as error:
        summary = {"dominant": False, "error": f"{type(error).__name__}: {str(error)[:150]}"}
    summary["front"] = path
    return summary


def merge(summaries):

    summaries = list(summaries)
    require(len(summaries) > 0, "at least one front")
    blocks = {}
    for summary in summaries:
        entry = blocks.setdefault(summary["block"],
                                  {"fronts": 0, "failed": 0, "negative_columns": 0, "largest": 0})
        entry["fronts"] += 1
        entry["failed"] += 0 if summary["dominant"] else 1
        entry["negative_columns"] += summary.get("negative_columns", 0)
        entry["largest"] = max(entry["largest"], summary.get("order", 0))
    margins = [summary["margin_pivots"] for summary in summaries if "margin_pivots" in summary]
    return dict(
        dominant=all(summary["dominant"] for summary in summaries),
        fronts=len(summaries),
        failed=[summary["front"] for summary in summaries if not summary["dominant"]],
        with_negative_columns=sum(1 for summary in summaries if summary.get("negative_columns", 0) > 0),
        smallest_margin_pivots=min(margins) if margins else None,
        largest_order=max(summary.get("order", 0) for summary in summaries),
        blocks=dict(sorted(blocks.items())),
    )

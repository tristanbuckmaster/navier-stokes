











import multiprocessing
import re
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool

import numpy as np
from numpy.polynomial import legendre

from nsorbit.data import require


MEMBERS = {
    "W": ("vel", (3,)),
    "O": ("vort", (3,)),
    "S": ("strain", (3, 3)),
    "G": ("dvort", (3, 3)),
}
LEADING_SHAPE = dict(MEMBERS.values())


ROTATION = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])

UNCOMPARED_KEYS = ("ups", "L", "cls")

TRIPLE_KEY = re.compile(r"[0-9]+,[0-9]+,[0-9]+")
TUPLE_KEY = re.compile(r"\(([0-9]+), ([0-9]+), ([0-9]+)\)")


def bounded_by(verified, used):

    if isinstance(verified, dict):
        return all(bounded_by(verified[key], used[key])
                   for key in verified if key not in UNCOMPARED_KEYS) \
            and set(verified) == set(used)
    if isinstance(verified, (list, tuple)):
        return len(verified) == len(used) \
            and all(bounded_by(x, y) for x, y in zip(verified, used))
    if isinstance(verified, float):
        return 0 <= verified <= used < 1e100
    return verified == used


def representatives(harmonics):

    seen = set()
    chosen = []
    for n, l in harmonics:
        if (-n, -l) not in seen:
            chosen.append((n, l))
        seen.add((n, l))
    return chosen


def trace_free_exactly(G):

    g1, g2, g3 = (np.ascontiguousarray(G[i, i]).view(np.float64) for i in range(3))
    s = g1 + g2
    t = s - g1
    return not np.any((g1 - (s - t)) + (g2 - t)) and bool(np.all(s == -g3))


class Cell:


    def __init__(self, key, box, shifts, coupled, load, folded, used, verified,
                 verified_folded, verified_box, used_box):
        self.key = key
        self.box = box
        self.shifts = shifts
        self.coupled = coupled
        self.load = load
        self.folded = folded
        self.used = used
        self.verified = verified
        self.verified_folded = verified_folded
        self.verified_box = verified_box
        self.used_box = used_box


def conjugate_bits_agree(stored, beta, member):

    n, l = beta
    return np.array_equal(np.conj(stored[(n, l)][member]).view(np.uint64),
                          np.asarray(stored[(-n, -l)][member]).view(np.uint64))


def model_has_shape(name, model, degree):
    return model.shape == LEADING_SHAPE[name] + (degree + 1, degree + 1) \
        and model.dtype == np.complex128 \
        and bool(np.isfinite(model.view(np.float64)).all())


def check_cell(cell, W_all, a, m):

    failed = []
    harmonics, stored = cell.load()
    models = {beta: {MEMBERS[member][0]: np.array(value) for member, value in stored[beta].items()}
              for beta in representatives(harmonics)}
    kept = list(models)
    signed = set(kept) | {(-n, -l) for n, l in kept}
    r1, r2, z1, z2 = (float(x) for x in cell.box)
    degree = models[kept[0]]["vel"].shape[-1] - 1
    largest_l = max(abs(l) for n, l in kept)

    if not tuple(cell.box) == tuple(cell.verified_box) == tuple(cell.used_box):
        failed.append("box")
    if not (set(harmonics) == signed and len(signed) == 2 * len(kept) - 1 and (0, 0) in signed
            and all(conjugate_bits_agree(stored, beta, member)
                    for beta in kept if beta != (0, 0) for member in MEMBERS)):
        failed.append("list")
    if not (signed.isdisjoint(cell.folded) and signed | cell.folded == W_all
            and cell.verified_folded == cell.folded):
        failed.append("fold")
    if not (bounded_by(cell.verified, cell.used)
            and all(cell.verified.get(key) == cell.used.get(key) for key in ("ups", "L"))
            and not cell.used.get("cls")):
        failed.append("eps")
    shifts_used = {l for n, l in signed} - {0}
    if not (set(cell.shifts if cell.shifts is not None else shifts_used) == shifts_used
            and ((True if cell.coupled is None else cell.coupled) or all(n == 0 for n, l in signed))):
        failed.append("flags")
    if not (r1 > 0 or all(n == 0 for n, l in signed)):
        failed.append("axis")
    for beta in kept:
        c = models[beta]
        if not all(model_has_shape(name, model, degree) for name, model in c.items()):
            failed.append("shape")
        if not (c["strain"] == c["strain"].swapaxes(0, 1)).all():
            failed.append("sym")
        if not trace_free_exactly(c["dvort"]):
            failed.append("trace")
    if any(np.any(model.imag) for model in models[(0, 0)].values()):
        failed.append("real")

    if "shape" in failed:
        return cell.key, failed, [], largest_l
    rows = convention_residuals(models, kept, (r1, r2, z1), degree, a, m, cell.used["eO"])
    return cell.key, failed, rows, largest_l


def convention_residuals(models, kept, corner, degree, a, m, eps_O):

    r1, r2, z1 = corner
    h = r2 - r1
    nodes = legendre.leggauss(9)[0] * 0.8
    unit = np.eye(degree + 1)
    basis = [np.stack([legendre.legval(nodes, legendre.legder(unit[j], order))
                       * (2 / h) ** order * np.sqrt((2 * j + 1) / h)
                       for j in range(degree + 1)], axis=1)
             for order in (0, 1)]

    def at_nodes(A, d_rho=0, d_z=0):
        return np.einsum("...ij,xi,yj->...xy", A, basis[d_rho], basis[d_z])

    rho = (r1 + h * (nodes + 1) / 2)[:, None] + 0 * nodes
    z = (z1 + h * (nodes + 1) / 2)[None] + 0 * rho

    def norm(A):
        return float(np.linalg.norm(A))

    values = {beta: {name: at_nodes(model) for name, model in models[beta].items()} for beta in kept}
    for (n, l), at_beta in list(values.items()):
        values[(-n, -l)] = {name: np.conj(x) for name, x in at_beta.items()}

    def strength(beta):
        return norm(values[beta]["vort"]) * abs(2 * beta[1] - beta[0])

    def strongest(kind):
        return sorted([beta for beta in kept if kind(beta)], key=strength)[-2:]

    def relative(x, y):
        return norm(x) / (norm(y) + 1e-300)

    def curl(D):
        return np.array([D[j, i] - D[i, j] for i, j in ((1, 2), (2, 0), (0, 1))])

    rows = []
    for beta in strongest(lambda b: b[1] != 0) + strongest(lambda b: b[1] == 0 and b[0] != 0):
        c = models[beta]
        v = values[beta]
        k = beta[0] * m

        def angular(u, sign=1):

            return 1j * sign * k * u + np.einsum("ij,j...->i...", ROTATION, u)

        def grad(A, sign=1):
            return np.stack([at_nodes(A, 1, 0), angular(at_nodes(A), sign) / rho, at_nodes(A, 0, 1)], axis=1)

        dv = grad(c["vel"])
        dw = grad(c["vort"])
        residuals = [relative(curl(dv) - v["vort"], dv),
                     relative((dv + dv.swapaxes(0, 1)) / 2 - v["strain"], dv),
                     relative(dw - v["dvort"], v["dvort"]),
                     relative(dw - v["dvort"].swapaxes(0, 1), v["dvort"]),
                     relative(grad(c["vort"], -1) - v["dvort"], v["dvort"])]

        laplacian = at_nodes(c["dvort"][:, 0], 1, 0) + at_nodes(c["dvort"][:, 2], 0, 1) \
            + (v["dvort"][:, 0] + angular(v["dvort"][:, 1])) / rho

        def partner(g):
            return (beta[0] - g[0], beta[1] - g[1])


        quadratic = sum(np.einsum("ijxy,jxy->ixy", values[g]["dvort"], values[partner(g)]["vel"])
                        - np.einsum("ijxy,jxy->ixy", values[g]["strain"], values[partner(g)]["vort"])
                        for g in values if partner(g) in values)
        rest = v["vort"] + 0.5 * (rho * v["dvort"][:, 0] + z * v["dvort"][:, 2]) - laplacian + quadratic
        scale = a * m * norm(v["vort"])
        nu = 2 * beta[1] - beta[0]
        equation = [norm(rest + 1j * a * m * w * v["vort"]) / scale
                    for w in (nu, -nu, -2 * beta[1] - beta[0], beta[1] - beta[0])]
        rows.append((beta, norm(v["vort"]) / 9, eps_O, residuals, equation))
    return rows


def quantiles(values):

    if values:
        return [float("%.1e" % y) for y in np.quantile(values, [0.5, 0.9, 1])]
    return None


def summarise(rows):

    strong = [x for x in rows if x[1] > 300 * x[2]]
    with_l = [x for x in strong if x[0][1] != 0]
    without_l = [x for x in strong if x[0][1] == 0]

    def right_sign_wins(x):
        n, l = x[0]
        wrong = (n - 2 * l, -2 * l - n, l - n)
        return x[4][0] < 0.2 * min(x[4][i + 1] for i in range(3) if wrong[i] != 2 * l - n)

    def tested(group):
        return [x for x in group if 2 * x[0][1] != x[0][0]]

    return {
        "harmonics": len(strong),
        "with_l": len(with_l),
        "curl_W_vs_O": quantiles([x[3][0] for x in strong]),
        "sym_grad_W_vs_S": quantiles([x[3][1] for x in strong]),
        "grad_O_vs_G": quantiles([x[3][2] for x in strong]),
        "transposed_min": min(x[3][3] for x in strong),
        "k_flipped": quantiles([x[3][4] for x in strong if x[0][0] != 0]),
        "equation_l": quantiles([x[4][0] for x in with_l]),
        "equation_n": quantiles([x[4][0] for x in without_l]),
        "frequency_2l_minus_n_best": [sum(right_sign_wins(x) for x in tested(group))
                                      for group in (with_l, without_l)],
        "frequency_tested": [len(tested(group)) for group in (with_l, without_l)],
    }


shared_cells = {}


def check_shared_cell(key):
    return check_cell(shared_cells["cells"][key], shared_cells["W"], shared_cells["a"], shared_cells["m"])


def check_models(cells, W_all, a, m, used, verified, processes=8):

    by_key = {cell.key: cell for cell in cells}
    global_tests = {
        "cells": set(by_key) == set(used["cells"]) == set(verified["cells"]),
        "a,m": a == used["a"] == verified["a"] and m == used["m"] == verified["m"],
        "W": W_all == {(-n, -l) for n, l in W_all} == {(int(n), int(l)) for n, l in verified["W"]}
        and (0, 0) in W_all,
        "ea,lb": verified["ea"] <= used["ea"] and verified["lb"] == used["lb"],
    }
    shared_cells.update(cells=by_key, W=W_all, a=a, m=m)
    with ProcessPoolExecutor(processes, mp_context=multiprocessing.get_context()) as pool:
        try:
            results = list(pool.map(check_shared_cell, sorted(by_key), chunksize=8))
        except BrokenProcessPool:
            results = None
    require(results is not None, "cell models: a worker process ended without returning its result")
    failed = {str(key): sorted(set(kinds)) for key, kinds, rows, largest_l in results if kinds}
    evidence = summarise([row for outcome in results for row in outcome[2]])
    exact_ok = all(global_tests.values()) and not failed
    conventions_ok = all(evidence["frequency_2l_minus_n_best"][i] >= 0.95 * evidence["frequency_tested"][i]
                         and evidence["frequency_tested"][i] >= 20 for i in (0, 1)) \
        and max(evidence["curl_W_vs_O"][1], evidence["sym_grad_W_vs_S"][1], evidence["grad_O_vs_G"][1]) < 0.02
    result = {
        "exact_ok": exact_ok,
        "conventions_ok": bool(conventions_ok),
        "globals": global_tests,
        "failed": sorted(failed)[:20],
        "first": dict(list(failed.items())[:6]),
        "kinds": sorted({kind for kinds in failed.values() for kind in kinds}),
        "evidence": evidence,
        "max_l": max(outcome[3] for outcome in results),
    }
    require(exact_ok, "cell models and cells file: exact tests failed: %s %s" % (result["kinds"], result["failed"]))
    require(conventions_ok, "cell models: the conventions of curl, gradient and frequency are not confirmed")
    return result


def decode_key(key):

    if isinstance(key, str):
        if TRIPLE_KEY.fullmatch(key):
            return tuple(int(part) for part in key.split(","))
        match = TUPLE_KEY.fullmatch(key)
        if match:
            return tuple(int(part) for part in match.groups())
    return key


def decode(value):

    if isinstance(value, dict):
        return {decode_key(key): decode(item) for key, item in value.items()}
    if isinstance(value, list):
        return [decode(item) for item in value]
    if isinstance(value, str) and (value.startswith("0x") or value.startswith("-0x")):
        return float.fromhex(value)
    return value


def harmonic_set(pairs):
    return {(int(n), int(l)) for n, l in pairs}


def model_loader(data, key):
    def load():
        stored = data.model(key)
        return list(stored), stored
    return load


def units(ctx):
    return ["all"]


def run(ctx, unit):
    cells_file = ctx.data.cells()
    used = ctx.data.errors()
    verified = decode(ctx.store.get("cell_models", None, "errors_verified")[1])
    cells = [Cell(key, tuple(entry["box"]), entry.get("DL"), entry.get("coupled"),
                  model_loader(ctx.data, key),
                  harmonic_set(used["fold"][key]), used["cells"][key], verified["cells"][key],
                  harmonic_set(verified["fold"][key]), tuple(verified["box"][key]), tuple(used["box"][key]))
             for key, entry in cells_file["cells"].items()]
    result = check_models(cells, harmonic_set(used["W"]), cells_file["a"], cells_file["m"], used, verified,
                          processes=min(8, multiprocessing.cpu_count()))
    ctx.store.put("input_checks", summary=result)


def merge(ctx):
    result = ctx.store.get("input_checks", "all", "input_checks")[1]
    require(result["exact_ok"] is True and result["conventions_ok"] is True,
            "cell models: every exact test and the conventions")
    return {**result, "passed": True}

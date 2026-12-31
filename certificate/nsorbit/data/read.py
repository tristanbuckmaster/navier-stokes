










































import json
import math
import os
import re
import zipfile
from fractions import Fraction

import numpy as np

from ..arith.checks import require
from .exact import double_value, doubles, rational_value

ORBIT = "orbit"
COUNT = "count"

PORT_FILES = 75799
HOLD_FILES = 1334


FLIP_SIGN = {"u_r": 1, "pressure": 1, "u_theta": -1, "psi": -1, "omega": -1, "swirl": -1}


MIN_ORDER = {"u_r": (3, 2), "u_theta": (2, 3), "psi": (3, 3), "omega": (2, 2),
             "swirl": (2, 2), "pressure": (1, 1)}


SCALARS_OF_KEY = {True: {"u_r", "u_theta", "pressure"},
                  False: {"psi", "omega", "swirl", "pressure"}}

POTENTIAL_ORDER = {"Theta": (2, 2), "Phi": (2, 2), "flux_r": (1, 0), "flux_theta": (0, 1)}


OPENED = set()


def _plain(name, what):
    require(isinstance(name, str) and name != "" and "/" not in name and "\\" not in name
            and name not in (".", "..") and not name.startswith("."),
            what + " is a plain name inside its folder")
    return name


def _visible(path):

    return [name for name in os.listdir(path) if not name.startswith(".")]


def _opened(root, path):
    OPENED.add(os.path.relpath(path, root))
    return path


def _json(path, root=None):
    if root is not None:
        _opened(root, path)
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)






def space_of(entry):
    if entry.get("constant"):
        require(entry["constant"] is True and entry["axis"] in ("t", "x"),
                "a constant space names its axis")
        return ("const", entry["axis"])
    breaks = tuple(doubles(entry["breaks"]))
    scales = tuple(doubles(entry["scales"]))
    jet_count = entry["nl"]
    polynomial_order = entry["p"]
    require(type(jet_count) is int and type(polynomial_order) is int, "nl and p are integers")
    return ("hs", breaks, jet_count, polynomial_order, scales)


def hs_direction(sp, lower_end):
    _, breaks, jet_count, polynomial_order, scales = sp
    breaks = np.asarray(breaks, dtype=float)
    scales = np.asarray(scales, dtype=float)
    require(1 <= jet_count <= 3 and polynomial_order >= jet_count + 1 and breaks.ndim == 1
            and len(breaks) >= 2 and scales.shape == breaks.shape and breaks[0] == lower_end
            and breaks[-1] == 1 and bool(np.all(np.diff(breaks) > 0))
            and bool(np.all(np.isfinite(scales))) and bool(np.all(scales > 0)),
            "an H(nl, p) direction")
    return ("hs", tuple(float(b) for b in breaks), int(jet_count), int(polynomial_order),
            tuple(float(s) for s in scales))


def basis_size(sp):
    if sp[0] != "hs":
        return 1
    return (len(sp[1]) - 1) * (sp[3] - 1) + sp[2]


def degree(sp):
    return sp[3] + sp[2] - 2


def _mesh_ok(sp):
    breaks = np.asarray(sp[1], dtype=float)
    scales = np.asarray(sp[4], dtype=float)
    jet_count, polynomial_order = sp[2], sp[3]
    return bool(breaks.shape == scales.shape and np.all(np.diff(breaks) > 0)
                and np.min(scales) > 0 and jet_count in {0, 1, 2, 3}
                and polynomial_order > max(jet_count, 1) and breaks[-1] == 1)


def _t_space(sp):
    if sp[0] != "hs":
        require(sp[1] == "t", "the t space of a scalar")
        return ("bs", (0.0, 1.0), 0)
    require(_mesh_ok(sp) and sp[1][0] == 0, "an H(nl, p) direction in t on [0, 1]")
    return sp


def _x_half(sp):

    if sp[0] != "hs":
        require(sp[1] == "x", "the x space of a scalar")
        return (("bs", (0.0, 1.0), 0), 0)
    require(_mesh_ok(sp), "an H(nl, p) direction in x")
    breaks, scales = sp[1], sp[4]
    middle = len(breaks) // 2
    count = len(breaks)
    require(count % 2 == 1 and breaks[middle] == 0
            and all(breaks[i] == -breaks[count - 1 - i] for i in range(count))
            and all(scales[i] == scales[count - 1 - i] for i in range(count)),
            "the x mesh is symmetric about 0")
    return (("hs", breaks[middle:], sp[2], sp[3], scales[middle:]), middle)


SCALAR_COLUMNS = ["j1", "j2", "name", "e0", "e1", "kx", "kq", "t_space", "x_space", "start", "count"]


def field_index(root, name):
    _plain(name, "a field name")
    index = _json(os.path.join(root, ORBIT, "fields", name, "index.json"), root)
    m = index["m"]
    require(type(m) is int and m >= 3, "the symmetry order m is an integer >= 3")
    cutoff = index.get("chi_m")
    chi = None if cutoff is None else {"knots": doubles(cutoff["knots"]),
                                       "degree": cutoff["degree"],
                                       "coefficients": doubles(cutoff["coefficients"])}
    column_names = index["columns"].split()
    require(column_names == SCALAR_COLUMNS, "the columns of the scalars")
    spaces = [space_of(entry) for entry in index["spaces"]]
    scalars = []
    for row in index["scalars"]:
        entry = dict(zip(column_names, row))
        require(len(row) == len(column_names)
                and all(type(entry[column]) is int for column in column_names if column != "name"),
                "a row of scalars")
        require(0 <= entry["t_space"] < len(spaces) and 0 <= entry["x_space"] < len(spaces)
                and entry["start"] >= 0 and entry["count"] >= 0,
                "the spaces and the entries of a scalar")
        scalars.append({"key": (entry["j1"], entry["j2"]), "name": entry["name"],
                        "e": (entry["e0"], entry["e1"]), "kx": entry["kx"], "kq": entry["kq"],
                        "t_space": entry["t_space"], "x_space": entry["x_space"],
                        "start": entry["start"], "count": entry["count"]})
    return {"m": m, "beta_c": double_value(index["beta_c"]), "L0": double_value(index["L0"]),
            "rc": double_value(index["rc"]), "chi_m": chi, "spaces": spaces, "scalars": scalars}


def field_constants(root):
    constants = _json(os.path.join(root, ORBIT, "field_constants.json"), root)
    return {"Rm": double_value(constants["Rm"]), "fields_without": list(constants["fields_without"])}


def field_entries(root, name):
    _plain(name, "a field name")
    folder = os.path.join(root, ORBIT, "fields", name)
    row_numbers, column_numbers, values = (
        np.load(_opened(root, os.path.join(folder, part + ".npy")), mmap_mode="r", allow_pickle=False)
        for part in ("rows", "cols", "values"))
    require(row_numbers.dtype == np.int16 and column_numbers.dtype == np.int16
            and values.dtype == np.complex128 and row_numbers.ndim == 1
            and column_numbers.ndim == 1 and values.ndim == 1
            and len(row_numbers) == len(column_numbers) == len(values),
            "rows, cols, values of a field")
    return (row_numbers, column_numbers, values)


def _entries_of(arrays, sc):
    row_numbers, column_numbers, values = arrays
    first = sc["start"]
    end = first + sc["count"]
    require(end <= len(values), "the entries of a scalar lie in the file")
    return (np.array(row_numbers[first:end], dtype=np.int64),
            np.array(column_numbers[first:end], dtype=np.int64),
            np.array(values[first:end], dtype=np.complex128))


def _constants(ix):
    par = {"m": ix["m"], "beta": ix["beta_c"], "L0": ix["L0"], "rc": ix["rc"]}
    require(par["L0"] > 0 and par["rc"] > 0, "L0 > 0 and r_c > 0")
    cutoff = ix["chi_m"]
    chi = None if cutoff is None else {"KT": list(cutoff["knots"]), "d": int(cutoff["degree"]),
                                       "C": list(cutoff["coefficients"])}
    return (par, chi)


def _within(indices, size):
    return len(indices) == 0 or (0 <= int(indices.min()) and int(indices.max()) < size)


def _entities(sp, indices):


    if sp[0] == "bs":
        return tuple(np.zeros_like(indices) for _ in range(4))
    jet_count = sp[2]
    stride = sp[3] - 1
    cells = len(sp[1]) - 1
    cell = indices // stride
    slot = indices - cell * stride
    jet = slot < jet_count
    entity = (2 * cell + np.where(jet, 0, 1)).astype(np.int64)
    first_cell = np.clip(cell - np.where(jet, 1, 0), 0, cells - 1).astype(np.int64)
    last_cell = np.clip(cell, 0, cells - 1).astype(np.int64)
    polynomial_degree = np.where(jet, 2 * jet_count - 1, jet_count + slot).astype(np.int64)
    return (entity, first_cell, last_cell, polynomial_degree)


class _Family:


    def __init__(self, sig):
        self.signature = sig
        self.keys = []
        self.pieces = []

    def add(self, key, i, j, v):
        require(key not in self.keys, "a key occurs twice in one family of scalars")
        nonzero = v != 0
        t_index = np.asarray(i, dtype=np.int64)[nonzero]
        self.pieces.append((np.full(len(t_index), len(self.keys), dtype=np.int64), t_index,
                            np.asarray(j, dtype=np.int64)[nonzero], v[nonzero]))
        self.keys.append(key)

    def close(self):
        f, st, sx, e, k, ty = self.signature
        if self.pieces:
            key_number, t_index, x_index, values = (np.concatenate(column) for column in zip(*self.pieces))
        else:
            key_number, t_index, x_index = (np.zeros(0, dtype=np.int64) for _ in range(3))
            values = np.zeros(0, dtype=np.complex128)
        self.pieces = []
        t_size = basis_size(st)
        x_size = basis_size(sx)
        require(bool(np.all(np.isfinite(values.real))) and bool(np.all(np.isfinite(values.imag))),
                "the values of a field are finite")
        require(_within(t_index, t_size) and _within(x_index, x_size),
                "the indices of a field lie in its spaces")
        t_cells = len(st[1]) - 1
        x_cells = len(sx[1]) - 1
        x_entities = 2 * x_cells + 1
        t_entity, t_first_cell, t_last_cell, t_degree = _entities(st, t_index)
        x_entity, x_first_cell, x_last_cell, x_degree = _entities(sx, x_index)
        entity = t_entity * x_entities + x_entity
        key_total = len(self.keys)
        require((2 * t_cells + 1) * x_entities * key_total * t_size * x_size < 2 ** 62,
                "the sort key of a family fits in 63 bits")
        sort_key = ((entity * key_total + key_number) * t_size + t_index) * x_size + x_index
        permutation = np.argsort(sort_key, kind="stable")
        require(bool(np.all(np.diff(sort_key[permutation]) > 0)), "a coefficient is stored twice")
        entity_start = np.searchsorted(entity[permutation], np.arange((2 * t_cells + 1) * x_entities + 1),
                                       side="left").astype(np.int64)


        active = np.zeros((t_cells, x_cells, key_total), dtype=bool)
        degree_bound = np.zeros((2, t_cells * x_cells), dtype=np.int64)
        for t_cell in (t_first_cell, t_last_cell):
            for x_cell in (x_first_cell, x_last_cell):
                active[t_cell, x_cell, key_number] = True
                np.maximum.at(degree_bound[0], t_cell * x_cells + x_cell, t_degree)
                np.maximum.at(degree_bound[1], t_cell * x_cells + x_cell, x_degree)
        if len(t_index) and st[0] == "hs":
            order_origin = min(int(t_index.min()), st[2])
        else:
            order_origin = 0
        if f == "pressure" and ty == 0 and e[0] + order_origin == 0:

            at_zero = t_index == 0
            stride = sx[3] - 1
            require(bool(np.all(x_index[at_zero] % stride == 0)), "the pressure at t = 0 is constant in x")
            for number in np.unique(key_number[at_zero]):
                trace = values[at_zero & (key_number == number)]
                require(len(trace) == x_cells + 1 and bool(np.all(trace == trace[0])),
                        "the pressure at t = 0 is constant in x")
        return {"f": f, "st": st, "sx": sx, "e": e, "k": k, "ty": ty, "keys": list(self.keys),
                "order_origin": order_origin, "n": len(t_index),
                "K": key_number[permutation].astype(np.int32),
                "I": t_index[permutation].astype(np.int32),
                "J": x_index[permutation].astype(np.int32),
                "V": values[permutation], "ptr": entity_start, "act": active,
                "deg": degree_bound.reshape(2, t_cells, x_cells)}


def half_domain(root, name, extra_decay):







    index = field_index(root, name)
    par, chi = _constants(index)
    families = _half_families(index, field_entries(root, name), index["scalars"], extra_decay)
    return {"par": par, "form": "rot", "chi": chi, "families": families,
            "n": sum(family["n"] for family in families)}


def _alternating(slot, jet_count, jet):

    return np.where(jet, (-1.0) ** slot, (-1.0) ** (slot - jet_count))


def _parity(sign, offset):

    return sign * np.where(offset % 2 == 0, 1, -1)


def _half_families(ix, arrays, scalars, extra_decay):
    spaces = ix["spaces"]
    families = {}
    for sc in scalars:
        j1, j2 = sc["key"]
        key = (j1, j2)
        f = sc["name"]
        total = j1 + j2
        require(total > 0 or (total == 0 and j1 >= 0),
                "a stored key has j1 + j2 > 0, or j1 + j2 = 0 and j1 >= 0")
        require(f in SCALARS_OF_KEY[total != 0], "the scalars of a key")
        require(j1 >= j2, "only the member j1 >= j2 of a pair is stored")
        self_paired = j1 == j2 or total == 0
        t_basis = _t_space(spaces[sc["t_space"]])
        x_basis, cells_left = _x_half(spaces[sc["x_space"]])
        exponents = sc["e"]
        powers = (sc["kx"], sc["kq"])
        require(min(powers) >= 0 and exponents[0] >= 0, "the exponents of a scalar")
        t_index, x_index, values = _entries_of(arrays, sc)
        sign = FLIP_SIGN[f] * (-1) ** sc["kx"]
        signature = (f, t_basis, x_basis, exponents, powers, 1 if total != 0 else 0)
        family = families.setdefault(signature, _Family(signature))
        if x_basis[0] == "bs":
            require(f == "psi" and powers == (1, 0) and (key != (0, 0) or not np.any(values.imag != 0)),
                    "a scalar constant in x is the term alpha x g(t) of psi")
            family.add(key, t_index, x_index, values)
            continue
        require(t_basis[0] == "hs" and t_basis[2] >= MIN_ORDER[f][0] and x_basis[2] >= MIN_ORDER[f][1],
                "the smoothness of a scalar")
        jet_count = x_basis[2]
        stride = x_basis[3] - 1
        origin_index = cells_left * stride
        require(len(x_index) == 0
                or (x_index.min() >= 0 and x_index.max() < 2 * origin_index + jet_count),
                "the x indices of a scalar")
        right = x_index >= origin_index
        family.add(key, t_index[right], x_index[right] - origin_index, values[right])
        if self_paired:
            plane = right & (x_index < origin_index + jet_count)
            parity = _parity(sign, x_index[plane] - origin_index)
            on_plane = values[plane]
            if total == 0:
                symmetric = not np.any(on_plane[parity < 0] != 0)
            else:
                symmetric = (not np.any(on_plane[parity > 0].imag != 0)
                             and not np.any(on_plane[parity < 0].real != 0))
            require(symmetric, "the jets of a self-paired key on the plane x = 0")
            require(key != (0, 0) or not np.any(values.imag != 0), "the key (0, 0) is real")
        else:

            left = x_index < origin_index + jet_count
            cell, slot = np.divmod(x_index[left], stride)
            jet = slot < jet_count
            family.add((j2, j1), t_index[left],
                       np.where(jet, cells_left - cell, cells_left - 1 - cell) * stride + slot,
                       (sign * _alternating(slot, jet_count, jet)) * np.conj(values[left]))
    result = []
    for signature, family in families.items():
        closed = family.close()
        f, t_basis, x_basis, exponents, powers, ty = signature
        constant_x = x_basis[0] == "bs"
        if f == "pressure":
            decay = 2
        else:
            decay = (2 if f == "omega" else 1) + extra_decay
        require(exponents[1] >= decay, "the decay of a scalar at t = 1")
        origin_order = {"u_r": 2, "u_theta": 2, "psi": 2, "swirl": 2, "omega": 1, "pressure": ty}
        axis_order = {"u_r": 2, "u_theta": 2, "pressure": ty}
        require(exponents[0] + closed["order_origin"] >= (1 if constant_x else origin_order[f])
                and powers[1] >= axis_order.get(f, 0)
                and (not constant_x or t_basis[0] == "bs" or t_basis[2] == 3),
                "the order of vanishing at the origin and on the axis")
        result.append(closed)
    return result


def flip_map(sp, n):

    if sp[0] != "hs":
        return (np.arange(n)[::-1].copy(), np.ones(n, dtype=int))
    breaks = np.asarray(sp[1], dtype=float)
    scales = np.asarray(sp[4], dtype=float)
    jet_count = sp[2]
    stride = sp[3] - 1
    require(bool(np.all(breaks == -breaks[::-1])) and bool(np.all(scales == scales[::-1])),
            "breaks and scales of x are symmetric")
    cells = len(breaks) - 1
    basis = np.arange(n)
    cell = basis // stride
    slot = basis % stride
    jet = slot < jet_count
    image = np.where(jet, (cells - cell) * stride + slot, (cells - 1 - cell) * stride + slot)
    sign = np.where(jet, 1 - 2 * (slot % 2), 1 - 2 * (np.abs(slot - jet_count) % 2))
    return (image, sign)


def _coo(i, j, v, shape):
    permutation = np.lexsort((j, i))
    return {"shape": shape, "rows": i[permutation], "cols": j[permutation], "values": v[permutation]}


def full_domain(root, name):


    index = field_index(root, name)
    arrays = field_entries(root, name)
    spaces = index["spaces"]
    by_key = {}
    for sc in index["scalars"]:
        by_key.setdefault(sc["key"], []).append(sc)
    out = {}
    for (j1, j2), group in by_key.items():
        key = (j1, j2)
        axisymmetric = j1 + j2 == 0
        require(j1 + j2 > 0 or (axisymmetric and j1 >= 0), "a stored key")
        require(axisymmetric or j1 >= j2, "only the member j1 >= j2 of a pair is stored")
        stored = {}
        partner = {}
        for sc in group:
            f = sc["name"]
            w = j1 - j2
            require(f in SCALARS_OF_KEY[not axisymmetric], "the scalars of a key")
            t_basis = spaces[sc["t_space"]]
            x_basis = spaces[sc["x_space"]]
            require((t_basis[0] == "hs" or t_basis[1] == "t") and (x_basis[0] == "hs" or x_basis[1] == "x"),
                    "the axes of the spaces of a scalar")
            t_size = basis_size(t_basis)
            x_size = basis_size(x_basis)
            t_index, x_index, values = _entries_of(arrays, sc)
            require(_within(t_index, t_size) and _within(x_index, x_size), "the indices of a scalar")
            require(len(np.unique(t_index * x_size + x_index)) == len(t_index),
                    "an index of a scalar is repeated")
            require(bool(np.all(np.isfinite(values.real))) and bool(np.all(np.isfinite(values.imag))),
                    "the values of a scalar are finite")
            nonzero = values != 0
            t_index, x_index, values = t_index[nonzero], x_index[nonzero], values[nonzero]
            image, flip_sign = flip_map(x_basis, x_size)
            scalar_sign = FLIP_SIGN[f] * (-1) ** sc["kx"]

            def reflected(columns, coefficients, scalar_sign=scalar_sign, flip_sign=flip_sign):

                return (scalar_sign * flip_sign[columns]) * (
                    coefficients if axisymmetric else np.conj(coefficients))

            base = {"e": sc["e"], "kx": sc["kx"], "kq": sc["kq"], "t_space": t_basis, "x_space": x_basis,
                    "degrees": (degree(t_basis) if t_basis[0] == "hs" else 0,
                                degree(x_basis) if x_basis[0] == "hs" else 0)}
            if axisymmetric or j1 == j2:
                kept = image[x_index] <= x_index
                t_index, x_index, values = t_index[kept], x_index[kept], values[kept]
                fixed = image[x_index] == x_index
                require(bool(np.all(reflected(x_index[fixed], values[fixed]) == values[fixed])),
                        "the jets of a self-paired key on the plane x = 0")
                require(axisymmetric or w == 0, "a self-paired key has w = 0")
                require(key != (0, 0) or (w == 0 and not np.any(values.imag != 0)), "the key (0, 0) is real")
                moved = ~fixed
                stored.setdefault(f, []).append({**base, "w": w, **_coo(
                    np.concatenate((t_index, t_index[moved])),
                    np.concatenate((x_index, image[x_index[moved]])),
                    np.concatenate((values, reflected(x_index[moved], values[moved]))),
                    (t_size, x_size))})
            else:
                stored.setdefault(f, []).append({**base, "w": w, **_coo(t_index, x_index, values,
                                                                         (t_size, x_size))})
                partner.setdefault(f, []).append({**base, "w": -w, **_coo(
                    t_index, image[x_index], reflected(x_index, values), (t_size, x_size))})
        out[key] = stored
        if partner:
            out[(j2, j1)] = partner
    return out


def vanishing_order_at_origin(scalar):
    t_basis = scalar["t_space"]
    if t_basis[0] != "hs":
        return 0
    present = set(int(r) for r in np.unique(scalar["rows"]))
    order = 0
    while order < t_basis[2] and order not in present:
        order += 1
    return order


def dense_block(scalar, row_range, column_range):
    t_index = scalar["rows"]
    x_index = scalar["cols"]
    values = scalar["values"]
    inside = ((t_index >= row_range.start) & (t_index < row_range.stop)
              & (x_index >= column_range.start) & (x_index < column_range.stop))
    block = np.zeros((row_range.stop - row_range.start, column_range.stop - column_range.start),
                     dtype=values.dtype)
    block[t_index[inside] - row_range.start, x_index[inside] - column_range.start] = values[inside]
    return block


def check_cutoff(chi):
    knots = np.asarray(chi["knots"], dtype=float)
    spline_degree = chi["degree"]
    coefficients = np.asarray(chi["coefficients"], dtype=float)
    require(type(spline_degree) is int and knots.ndim == 1 and coefficients.ndim == 1
            and len(coefficients) == len(knots) - spline_degree - 1
            and bool(np.all(np.diff(knots) >= 0)) and bool(np.all(knots[:spline_degree + 1] == 0))
            and bool(np.all(knots[-spline_degree - 1:] == 1)) and knots[spline_degree + 1] > 0
            and knots[-spline_degree - 2] < 1,
            "the knots of chi_m: sorted, clamped, of the right number")
    require(bool(np.all((coefficients >= 0) & (coefficients <= 1))),
            "the coefficients of chi_m lie in [0, 1]")


def _jets_at_one(g):

    t_basis = g["st"]
    t_size = basis_size(t_basis)
    order = 0
    while order < t_basis[2] and not np.any(g["I"] == t_size - t_basis[2] + order):
        order += 1
    return order


def potentials(root, name, p_max=None):


    index = field_index(root, name)
    arrays = field_entries(root, name)
    par, chi = _constants(index)
    spaces = index["spaces"]
    velocity = [sc for sc in index["scalars"] if sc["name"] != "pressure"]
    degree_cap = [max([spaces[sc["t_space"]][3] for sc in velocity if spaces[sc["t_space"]][0] == "hs"] + [3]),
                  max([spaces[sc["x_space"]][3] for sc in velocity if spaces[sc["x_space"]][0] == "hs"] + [3])]
    require(not p_max or (degree_cap[0] <= p_max[0] and degree_cap[1] <= p_max[1]),
            "the degree of the potentials is at most p_max")
    degree_cap = list(p_max or degree_cap)
    families = {}
    pressures = []

    def family(component, signature_rest):
        signature = (component,) + signature_rest
        return families.setdefault(signature, _Family(signature))

    for sc in index["scalars"]:
        j1, j2 = sc["key"]
        key = (j1, j2)
        f = sc["name"]
        total = j1 + j2
        require((total > 0 and j1 >= j2) or (total == 0 and j1 >= 0), "a stored key of the potentials")
        if f == "pressure":
            pressures.append(sc)
            continue
        head, _, part = f.rpartition("_")
        require(head in POTENTIAL_ORDER and part in (("plus", "z") if total == 0 else ("plus", "minus", "z")),
                "a scalar of the potentials")
        t_basis = _t_space(spaces[sc["t_space"]])
        x_basis, cells_left = _x_half(spaces[sc["x_space"]])
        require(t_basis[0] == "hs" and x_basis[0] == "hs", "the potentials live on H(nl, p) bases in t and x")
        stride_given = (t_basis[3] - 1, x_basis[3] - 1)
        size_given = (basis_size(t_basis), 2 * cells_left * stride_given[1] + x_basis[2])
        t_basis = ("hs", t_basis[1], t_basis[2], degree_cap[0], t_basis[4])
        x_basis = ("hs", x_basis[1], x_basis[2], degree_cap[1], x_basis[4])
        exponents = sc["e"]
        powers = (0, sc["kq"])
        require(t_basis[2] >= POTENTIAL_ORDER[head][0] and x_basis[2] >= POTENTIAL_ORDER[head][1]
                and min(exponents) >= 0 and powers[1] >= 0 and sc["kx"] == 0,
                "the spaces and exponents of a potential")
        t_index, x_index, values = _entries_of(arrays, sc)
        require(_within(t_index, size_given[0]) and _within(x_index, size_given[1]),
                "the indices of a potential")

        t_index = (t_index // stride_given[0]) * (degree_cap[0] - 1) + t_index % stride_given[0]
        x_index = (x_index // stride_given[1]) * (degree_cap[1] - 1) + x_index % stride_given[1]
        jet_count = x_basis[2]
        stride = degree_cap[1] - 1
        origin_index = cells_left * stride
        require(len(x_index) == 0
                or (x_index.min() >= 0 and x_index.max() < 2 * origin_index + jet_count),
                "the x indices of a potential")
        right = x_index >= origin_index
        sign = (1 if part != "z" else -1) * (-1 if head == "flux_theta" else 1)
        signature_rest = (t_basis, x_basis, exponents, powers, 1 if total else 0)
        family(f, signature_rest).add(key, t_index[right], x_index[right] - origin_index, values[right])
        left = x_index < origin_index + jet_count
        cell, slot = np.divmod(x_index[left], stride)
        jet = slot < jet_count
        image_index = np.where(jet, cells_left - cell, cells_left - 1 - cell) * stride + slot
        image_values = (sign * _alternating(slot, jet_count, jet)) * values[left]
        plane = right & left
        parity = _parity(sign, x_index[plane] - origin_index)
        on_plane = values[plane]
        if j1 == j2 and (total != 0 or part == "plus"):
            require(not np.any(on_plane[parity > 0].imag != 0) and not np.any(on_plane[parity < 0].real != 0),
                    "the jets of a potential on the plane x = 0")
        if total == 0 and part == "z":
            require(not np.any(on_plane[parity < 0] != 0) and (key != (0, 0) or not np.any(values.imag != 0)),
                    "the jets of a potential on the plane x = 0")
        if total != 0 and j1 > j2:
            family(f, signature_rest).add((j2, j1), t_index[left], image_index, np.conj(image_values))
        if total == 0 and part == "plus":
            minus = head + "_minus"
            if key == (0, 0):
                family(minus, signature_rest).add(key, t_index[right], x_index[right] - origin_index,
                                                  np.conj(values[right]))
            else:
                family(minus, signature_rest).add(key, t_index[left], image_index, image_values)
    collected = []
    for signature, members in families.items():
        closed = members.close()
        closed["order_one"] = _jets_at_one(closed)
        f, t_basis, x_basis, exponents, powers, ty = signature
        require(exponents[1] + closed["order_one"] >= (1 if f.startswith("Phi") else 2)
                and (f.startswith("flux") or exponents[0] + closed["order_origin"] >= 2)
                and (ty == 0 or powers[1] >= 1 or not np.any(closed["act"][:, -1])),
                "the decay, the origin and the axis of a potential")
        collected.append(closed)
    pressure = _half_families(index, arrays, pressures, 0) if pressures else []
    return ({"par": par, "chi": chi, "families": collected},
            {"par": par, "form": "rot", "chi": chi, "families": pressure,
             "n": sum(g["n"] for g in pressure)})


HEXADECIMAL_DOUBLE = re.compile(r"[+-]?(0x[0-9a-fA-F]+(\.[0-9a-fA-F]*)?p[+-]?[0-9]+|inf|nan)")
RATIONAL = re.compile(r"-?[0-9]+/[0-9]+")
TUPLE_KEY = re.compile(r"-?[0-9]+(,-?[0-9]+)+")


def decode(x):

    if isinstance(x, dict):
        return {(tuple(int(part) for part in key.split(",")) if isinstance(key, str) and TUPLE_KEY.fullmatch(key)
                 else key): decode(value) for key, value in x.items()}
    if isinstance(x, list):
        return [decode(item) for item in x]
    if isinstance(x, str):
        if HEXADECIMAL_DOUBLE.fullmatch(x):
            return float.fromhex(x)
        if RATIONAL.fullmatch(x):
            return rational_value(x)
    return x


def _npz(path):
    with np.load(path, allow_pickle=False) as archive:
        return {member: archive[member] for member in archive.files}


def _harmonic(member):

    name, n, l = member.rsplit("_", 2)
    return (name, (int(n), int(l)))


def cell_name(cell):
    return "%d_%d_%d" % tuple(cell)


def _port_file_cell(folder, name):

    parts = name[:-4].split("_") if name.endswith(".npz") else []
    cell = (tuple(int(part) for part in parts)
            if len(parts) == 3 and all(re.fullmatch(r"-?[0-9]+", part) for part in parts) else None)
    require(cell is not None and cell_name(cell) + ".npz" == name and os.path.isfile(os.path.join(folder, name)),
            "a file of ports is named after its cell")
    return cell


def _port_ids(array):

    return [tuple(int(part) if part.removeprefix("-").isdigit() else part for part in entry.split(","))
            for entry in array.tolist()]


def _leaves(value):
    if isinstance(value, list):
        for item in value:
            yield from _leaves(item)
    else:
        yield value


def _exact(value):
    if isinstance(value, list):
        return [_exact(item) for item in value]
    return rational_value(value)


class Data:


    def __init__(self, root):
        self.root = root
        self._mesh = None
        self._port_names = None
        self._hold_names = None
        self.params = self._parameters()

    def _path(self, *parts):
        return os.path.join(self.root, *parts)



    def orbit_parameters(self):
        given = _json(self._path(ORBIT, "parameters.json"), self.root)
        k = given["k"]
        require(type(k) is int and k >= 1, "the number k of tangents")
        out = {"k": k, "da": _exact(given["da"]), "lambdabar": _exact(given["lambdabar"]),
               "lambdabar_0": _exact(given["lambdabar_0"]), "U": _exact(given["U"]), "s": _exact(given["s"]),
               "c": [[float(rational_value(y)) for y in row] for row in given["c"]],
               "c_exact": _exact(given["c"]), "kappa_bound": rational_value(given["kappa_bound"])}
        require(len(out["da"]) == k and len(out["lambdabar"]) == k
                and all(len(row) == k for row in out["lambdabar"]) and len(out["lambdabar_0"]) == k,
                "da and lambdabar have k entries")
        require(isinstance(out["c_exact"], list) and len(out["c_exact"]) == k
                and all(isinstance(row, list) and len(row) == k for row in out["c_exact"])
                and all(c == 0 or abs(c) >= Fraction(1, 2 ** 1022) for c in _leaves(out["c_exact"])),
                "the couplings are k rows of k entries, each 0 or at least 2^-1022 in size")
        return out

    def bubble_constants(self):
        given = _json(self._path(ORBIT, "bubble_constants.json"), self.root)
        return {int(key): doubles(value) for key, value in given.items() if key.isdigit()}

    def field_names(self):
        k = self.params["k"]
        expected = ["state", "surrogate"] + [role + "_%02d" % i
                                             for role in ("tangent", "force", "generator", "adjoint", "potentials")
                                             for i in range(1, k + 1)]
        listing = _visible(self._path(ORBIT, "fields"))
        require(sorted(listing) == sorted(expected),
                "the folder of the fields holds exactly the fields of the k tangents, forces, generators, adjoints "
                "and potentials, the state and the surrogate")
        require(all(os.path.isdir(self._path(ORBIT, "fields", name)) for name in listing),
                "an entry of the folder of the fields is a folder")
        return sorted(listing)

    def field_index(self, name):
        return field_index(self.root, name)

    def field_constants(self):
        return field_constants(self.root)

    def field_entries(self, name):
        return field_entries(self.root, name)

    def half_domain(self, name, extra_decay):
        return half_domain(self.root, name, extra_decay)

    def full_domain(self, name):
        return full_domain(self.root, name)

    def potentials(self, name, p_max=None):
        return potentials(self.root, name, p_max)



    def _count_json(self, name):
        return decode(_json(self._path(COUNT, name), self.root))

    def _count_npz(self, *parts):
        return _npz(_opened(self.root, self._path(COUNT, *parts)))

    def cells(self):
        given = self._count_json("cells.json")
        cells = {}
        for entry in given["cells"]:
            key = tuple(entry["id"])
            require(len(key) == 3 and all(type(part) is int for part in key) and key not in cells,
                    "a cell is (level, i, j), once")
            cells[key] = {name: value for name, value in entry.items() if name != "id"}
        out = {name: given[name] for name in ("H0", "Lmax", "q", "m", "a") if name in given}
        out["cells"] = cells
        return out

    def certificate_cells(self):
        c = self.cells()
        entries = [c["cells"][key] for key in sorted(c["cells"])]
        require(all(int(entry["J"]) == entry["J"] and all(float(y) == y for y in entry["box"])
                    and float(entry["taufac"]) == entry["taufac"] for entry in entries),
                "cells: J integral, box and taufac doubles")
        return {"box": np.array([[float(y) for y in entry["box"]] for entry in entries], dtype=np.float64),
                "J": np.array([int(entry["J"]) for entry in entries]),
                "fac": np.array([float(entry["taufac"]) for entry in entries], dtype=np.float64),
                "q": c["q"], "tl": [float(v) for v in self.params["tau_rows_projected"]]}

    def hold_error_modes(self):
        modes = self._count_json("hold_error_modes.json")["modes"]
        require(set(modes) == set(self.cells()["cells"])
                and all(type(bound) is int and bound >= 0 for bound in modes.values()),
                "one bound J' >= 0 for every cell")
        return modes

    def errors(self):
        d = self._count_json("errors.json")
        budget = d["cells"].values() if isinstance(d["cells"], dict) else d["cells"]
        require(not any(name in entry for entry in budget for name in ("lam", "g0", "gp")),
                "the budget file carries no suprema lam, g0, gp (the leaves compute them from the models)")
        folded_file = self._count_npz("errors_folded.npz")
        harmonics = [(int(row[0]), int(row[1])) for row in folded_file["harmonics"]]
        cells = sorted(self.cells()["cells"])
        folded = folded_file["folded"]
        require(folded.dtype == np.bool_ and folded.shape == (len(cells), len(harmonics)),
                "folded: cells x harmonics")
        d["W"] = harmonics
        d["fold"] = {cell: [harmonics[i] for i in np.flatnonzero(folded[row])] for row, cell in enumerate(cells)}
        return d

    def weights(self):









        d = self._count_json("weights.json")
        d.update(self._count_npz("weights.npz"))
        for given, name in (("lev", "levels"), ("DEP", "depths"), ("lmax", "top_block"),
                            ("corU", "grade_l"), ("corM", "grade_shift")):
            d[name] = d.pop(given)
        cells = list(self.cells()["cells"])
        require(cells == sorted(cells),
                "cells.json lists the cells in sorted order, the order of the last axis of the weights")
        n = len(cells)
        L = len(d["levels"]) + 1
        require(d["base"].shape == (5, L, L, n)
                and d["grade_l"].shape == d["grade_shift"].shape == (len(d["depths"]), 4, L, n)
                and d["top_block"].shape == (n,),
                "the shapes of the weights: base [5, L, L, cells], grades [depth classes, 4, L, cells], "
                "top block [cells], L = levels + 1")
        d["cell_column"] = {cell: position for position, cell in enumerate(cells)}
        return d

    def weights_low(self):
        d = self._count_json("weights_low.json")
        values = self._count_npz("weights_low.npz")["values"]
        cells = [tuple(cell) for cell in d["cells"]]
        require(values.dtype == np.float64 and values.ndim == 3 and values.shape[1] == 5
                and values.shape[2] == len(cells) and values.shape[0] == d["depth_cap"] + 1
                and len(set(cells)) == len(cells),
                "the low table of the weights")
        return {"values": values, "cell_column": {cell: position for position, cell in enumerate(cells)},
                "top_block": d["top_block"], "depth_cap": d["depth_cap"]}

    def leaf_ranges(self):
        ranges = _json(self._path(COUNT, "leaf_ranges.json"), self.root)["ranges"]
        require(all(entry["first"] <= entry["last"] for entry in ranges), "each range of blocks is ordered")
        result = []
        for entry in ranges:
            copy = dict(entry)
            copy["cells"] = None if entry["cells"] is None else [
                tuple(int(part) for part in cell.split(",")) for cell in entry["cells"]]
            result.append(copy)
        return result

    def block_runs(self):
        return [(entry["first"], entry["last"])
                for entry in _json(self._path(COUNT, "block_options.json"), self.root)["blocks"]]

    def block_options(self, block):
        runs = [entry for entry in _json(self._path(COUNT, "block_options.json"), self.root)["blocks"]
                if entry["first"] <= abs(block) <= entry["last"]]
        require(len(runs) == 1, "exactly one run of blocks covers each block")
        return {"options": dict(runs[0]["options"]), "hold_folders": runs[0]["hold_folders"],
                "port_folders": runs[0]["port_folders"]}

    def join_options(self):
        return self.block_options(0)["options"]

    def elimination_order(self, block):
        ranges = _json(self._path(COUNT, "elimination_order.json"), self.root)["ranges"]
        covering = [entry["tree"] for entry in ranges if entry["first"] <= abs(block) <= entry["last"]]
        require(len(covering) == 1, "exactly one elimination tree covers each block")
        return covering[0]

    def model_harmonics(self, cell):
        path = _opened(self.root, self._path(COUNT, "models", cell_name(cell) + ".npz"))
        with np.load(path, allow_pickle=False) as archive:
            return [(int(row[0]), int(row[1])) for row in archive["harmonics"]]

    def model(self, cell):
        members = self._count_npz("models", cell_name(cell) + ".npz")
        harmonics = [(int(row[0]), int(row[1])) for row in members.pop("harmonics")]
        out = {h: {} for h in harmonics}
        for member, value in members.items():
            f, h = _harmonic(member)
            require(f in ("W", "O", "S", "G") and h in out, "a member of a cell model")
            out[h][f] = value
        require(all(set(parts) == {"W", "O", "S", "G"} for parts in out.values()),
                "each kept harmonic has W, O, S, G")
        return out

    def _hold_path(self, cell):
        return self._path(COUNT, "holds", cell_name(cell) + ".npz")

    def _hold_listed(self, cell):
        if self._hold_names is None:
            names = {name for name in _visible(self._path(COUNT, "holds")) if name.endswith(".npz")}
            require(len(names) == HOLD_FILES, "the data hold %d files of cell columns" % HOLD_FILES)
            self._hold_names = names
        return cell_name(cell) + ".npz" in self._hold_names

    def hold_index(self, cell):
        path = self._hold_path(cell)
        if not self._hold_listed(cell):
            return None
        out = {"b": [], "Xb": [], "Xc": []}
        with np.load(_opened(self.root, path), allow_pickle=False) as archive:
            for member in archive.files:
                f, h = _harmonic(member)
                require(f in out and h not in out[f], "a member of a file of cell columns")
                out[f].append(h)
        return out

    def hold(self, cell):
        path = self._hold_path(cell)
        if not self._hold_listed(cell):
            return None
        out = {"b": {}, "Xb": {}, "Xc": {}}
        for member, value in self._count_npz("holds", cell_name(cell) + ".npz").items():
            f, h = _harmonic(member)
            require(f in out and h not in out[f], "a member of a file of cell columns")
            out[f][h] = value
        return out

    def hold_count(self, cell):

        path = self._hold_path(cell)
        if not self._hold_listed(cell):
            return 0
        counts = set()
        with zipfile.ZipFile(_opened(self.root, path)) as archive:
            for member in archive.namelist():
                with archive.open(member) as stream:
                    version = np.lib.format.read_magic(stream)
                    if version[0] == 1:
                        shape = np.lib.format.read_array_header_1_0(stream)[0]
                    else:
                        shape = np.lib.format.read_array_header_2_0(stream)[0]
                counts.add(shape[0])
        require(len(counts) == 1, "all arrays of a file of cell columns have the same number of forces")
        return counts.pop()

    def port_folders(self):
        total = 0
        for first, _ in self.block_runs():
            number = self.block_options(first)["port_folders"]
            require(isinstance(number, int) and not isinstance(number, bool) and number >= 0,
                    "the number of folders of ports of a run of blocks is an integer >= 0")
            total += number
        listing = _visible(self._path(COUNT, "ports"))
        require(sorted(listing) == ["%03d" % i for i in range(total)],
                "the folders of ports are numbered from 000 up to the number that the options of the blocks give")
        require(all(os.path.isdir(self._path(COUNT, "ports", name)) for name in listing),
                "an entry of the folder of ports is a folder")
        return sorted(listing)

    def port_cells(self, folder):
        _plain(folder, "a folder of ports")
        if self._port_names is None:
            folders = self._path(COUNT, "ports")
            names = {name: _visible(os.path.join(folders, name)) for name in _visible(folders)
                     if os.path.isdir(os.path.join(folders, name))}
            require(sum(len(listing) for listing in names.values()) == PORT_FILES,
                    "the data hold %d port files" % PORT_FILES)
            self._port_names = names
        listing = self._port_names[folder]
        cells = [_port_file_cell(self._path(COUNT, "ports", folder), name) for name in listing]
        if self._mesh is None:

            self._mesh = set(self.cells()["cells"])
        require(all(cell in self._mesh for cell in cells), "the port files belong to cells of the mesh")
        return sorted(cells)

    def port_index(self, folder, cell):
        _plain(folder, "a folder of ports")
        path = _opened(self.root, self._path(COUNT, "ports", folder, cell_name(cell) + ".npz"))
        out = {"ids": None, "wcol": {}, "ucol": {}}
        with np.load(path, allow_pickle=False) as archive:
            for member in archive.files:
                if member == "ids":
                    out["ids"] = _port_ids(archive[member])
                elif member.startswith("wcol_") or member.startswith("ucol_"):
                    f, h = _harmonic(member)
                    out[f][h] = archive[member]
        require(out["ids"] is not None, "a port file names its columns")
        return out

    def port(self, folder, cell):
        _plain(folder, "a folder of ports")
        members = self._count_npz("ports", folder, cell_name(cell) + ".npz")
        out = {"ids": _port_ids(members.pop("ids")), "w": {}, "u": {}}
        for member, value in members.items():
            f, h = _harmonic(member)
            if f in ("w", "u"):
                out[f].setdefault(h, [None, None])[0] = value
            else:
                require(f in ("wcol", "ucol"), "a member of a port file")
                out[f[0]].setdefault(h, [None, None])[1] = value
        require(all(pair[0] is not None and pair[1] is not None for f in ("w", "u") for pair in out[f].values()),
                "each matrix has its column positions")
        for f in ("w", "u"):
            out[f] = {h: (pair[0], pair[1]) for h, pair in out[f].items()}

        for f in ("w", "u"):
            for (n, l), (matrix, positions) in out[f].items():
                if l == 0 and n != 0:
                    require((-n, 0) in out[f], "block 0 holds both modes n and -n")
                    mirror_matrix, mirror_positions = out[f][(-n, 0)]
                    require(np.array_equal(positions, mirror_positions) and matrix.shape == mirror_matrix.shape
                            and bool(np.all(matrix == np.conj(mirror_matrix))),
                            "in block 0 the modes n and -n have the same columns with conjugate entries")
        return out

    def forcing_modes(self):
        path = _opened(self.root, self._path(COUNT, "hold_splines.npz"))
        with np.load(path, allow_pickle=False) as archive:
            modes = archive["modes"]
        require(modes.ndim == 2 and modes.shape[1] == 2 and np.issubdtype(modes.dtype, np.integer),
                "the modes of the forces are integer pairs")
        return [(int(row[0]), int(row[1])) for row in modes]

    def hold_splines(self):
        return self._count_npz("hold_splines.npz")

    def plane_credit(self):
        return self._count_npz("plane_credit.npz")

    def plane_credit_spec(self):
        path = _opened(self.root, self._path(COUNT, "plane_credit.npz"))
        with np.load(path, allow_pickle=False) as archive:
            return json.loads(str(archive["spec"]))

    def plane_credit_rows(self):
        return _json(self._path(COUNT, "plane_credit_rows.json"), self.root)

    def booking_rectangles(self):
        return self._count_json("booking_rectangles.json")

    def stage_parameters(self):
        return self._count_json("stage_parameters.json")

    def final_parameters(self):
        return self._count_json("final_parameters.json")

    def weight_functions(self):
        def arrays_of(value):
            if isinstance(value, dict):
                result = {}
                for key, item in value.items():
                    if key in ("C", "KT", "KX", "ZT", "ZX", "c") and isinstance(item, list):
                        require(all(type(leaf) is float for leaf in _leaves(item)),
                                "the coefficient and break arrays of the weights are doubles")
                        result[key] = np.array(item, dtype=np.float64)
                    else:
                        result[key] = arrays_of(item)
                return result
            if isinstance(value, list):
                return [arrays_of(item) for item in value]
            return value
        return arrays_of(self._count_json("weight_functions.json"))

    def _parameters(self):
        orbit = self.orbit_parameters()
        k = orbit["k"]
        out = {"k": k, "d_a": orbit["da"], "lambda_bar": orbit["lambdabar"],
               "lambda_bar_0": orbit["lambdabar_0"], "U": orbit["U"], "c_pins": orbit["c"],
               "c_pins_exact": orbit["c_exact"], "kappa_bound": orbit["kappa_bound"]}
        final = _json(self._path(COUNT, "final_parameters.json"), self.root)
        theorem = dict(final["par"])
        for given, name in (("c", "c"), ("c0", "c_form"), ("c_low", "c_low"), ("c_mu", "c_mu"),
                            ("mu", "mu_kappa"), ("w0", "w0"), ("tau", "tau_nominal"), ("tau_max", "tau"),
                            ("t", "t"), ("R_m", "R_m"), ("R_Pi", "R_Pi")):
            out[name] = rational_value(theorem.pop(given))
        require(theorem.pop("k") == k, "the number of tangents k is the same in both parameter files")
        m = theorem.pop("m")
        out["m"] = m
        out["l_star"] = theorem.pop("ls")
        out["tau_rows"] = [rational_value(v) for v in theorem.pop("tl")]
        out["tau_rows_projected"] = [rational_value(v) for v in theorem.pop("tl_xpi")]
        require(not any(name in out for name in theorem), "the parameters of the theorem are named once")
        out.update(theorem)
        radius = [rational_value(v) for v in final["radii"]]
        rho_shape = [rational_value(v) for v in final["rho_shape"]]
        s = [rational_value(v) for v in final["s"]]
        require(s == orbit["s"], "s is the same in both parameter files")
        out["radius"] = radius
        out["rho_shape"] = rho_shape
        out["s"] = s
        out["kappa_bound_adjoint"] = rational_value(final["kappa_bound"])
        out["eps_s"] = rational_value(final["eps_s"])
        J_a = [j - 1 for j in final["J_a"]]
        J_s = [j - 1 for j in final["J_s"]]
        require(len(radius) == k and len(s) == k and len(rho_shape) == k and sorted(J_a + J_s) == list(range(k)),
                "radii, s, rho for the k tangents; J_a and J_s split them")
        out["J_a"] = J_a
        out["J_s"] = J_s
        out["rows_with_sharper_drift"] = final["rows_with_sharper_drift"]
        out["m2_rows"] = list(final["m2_rows"])
        out["exact_pairs"] = list(final["exact_pairs"])
        out["breaks_t"] = doubles(final["breaks_t"])
        out["breaks_x"] = doubles(final["breaks_x"])
        require(all(len(b) >= 2 and all(math.isfinite(v) for v in b) and b[0] == 0 and b[-1] == 1
                    and all(a < c for a, c in zip(b, b[1:])) for b in (out["breaks_t"], out["breaks_x"])),
                "the breaks in t and in x are finite and increase strictly from 0 to 1")
        low, high = (rational_value(v) for v in final["Omega1_interval"])
        require(0 < low <= high, "the interval of Omega_1")
        out["omega1_low"] = low
        out["omega1_high"] = high

        out["a_lo"] = low / m
        out["a_hi"] = high / m
        if os.path.exists(self._path(COUNT, "stage_parameters.json")):
            extra = self.stage_parameters()
            require(not any(name in out for name in extra),
                    "the parameters of the stages do not rename parameters of the theorem")
            out.update(extra)
        return out


def open_data(root):
    require(os.path.isdir(os.path.join(root, ORBIT)), "DATA holds orbit/")
    return Data(root)

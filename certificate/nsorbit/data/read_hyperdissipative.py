


















import json
import os
import re
from fractions import Fraction

import numpy as np

from ..arith.checks import require
from .read import decode
from .exact import double_value

SCALARS = ("ur", "utheta", "psi", "swirl", "pressure")


PRESSURE_EXPONENTS = dict(axisymmetric=(0, 2), other=(1, 2), kq=1, sigma=2)
OPENED = set()


def _plain(name, what):

    require(isinstance(name, str) and name != "" and "/" not in name and "\\" not in name and not name.startswith("."),
            what + " is a plain name inside its folder")
    return name


def _open(root, *parts):
    path = os.path.join(root, *parts)
    OPENED.add(os.path.relpath(path, root))
    return path


def parameters(root):

    with open(_open(root, "parameters.json")) as f:
        return decode(json.load(f))


def field(root, name):

    folder = ("fields", _plain(name, "a field name"))
    with open(_open(root, *folder, "index.json")) as f:
        ix = json.load(f)
    arr = lambda n: np.load(_open(root, *folder, n + ".npy"), allow_pickle=False)
    out = dict(m=ix["m"], beta=double_value(ix["beta"]), eps=Fraction(ix["eps"]), L0=double_value(ix["L0"]), rc=double_value(ix["rc"]),
               nu=1.0, alpha=double_value(ix["alpha"]), p=ix["p"], p_pressure=ix["p_pressure"], extra_decay=ix["extra_decay"],
               t_breaks=arr("t_breaks"), x_breaks=arr("x_breaks"), t_scales=arr("t_scales"), x_scales=arr("x_scales"), blocks={})
    require(type(out["m"]) is int and type(out["p"]) is int and type(out["extra_decay"]) is int, "the integers of a field")
    for scalar, j, i0, j0, shape in ix["arrays"]:
        require(scalar in SCALARS and type(j) is int and j >= 0 and type(i0) is int and type(j0) is int and i0 >= 0 and j0 >= 0,
                "a block of a field")
        C = np.load(_open(root, *folder, "%s_j%02d.npy" % (scalar, j)), allow_pickle=False)
        require(C.dtype == np.complex128 and list(C.shape) == list(shape), "the block of a scalar")
        require(scalar not in out["blocks"].get(j, {}), "one block per harmonic and scalar")
        out["blocks"].setdefault(j, {})[scalar] = (i0, j0, C)
    if any("pressure" in b for b in out["blocks"].values()):
        require(type(out["p_pressure"]) is int, "a field with a pressure names its degree")
        e = ix.get("pressure_exponents")
        out["pressure_exponents"] = dict(PRESSURE_EXPONENTS) if e is None else dict(
            axisymmetric=tuple(e["axisymmetric"]), other=tuple(e["other"]), kq=e["kq"], sigma=e["sigma"])
        p = out["pressure_exponents"]
        require(all(type(v) is int and v >= 0 for v in p["axisymmetric"] + p["other"] + (p["kq"], p["sigma"])), "the exponents of a pressure are integers")
    return out


def aux_modes(root, name):

    folder = "aux_" + _plain(name, "a field name")
    names = [f for f in os.listdir(os.path.join(root, "aux", folder)) if not f.startswith(".")]
    harmonics = []
    for f in names:
        m = re.fullmatch(r"mode_([0-9]+)[.]npz", f)
        require(m is not None and f == "mode_%02d.npz" % int(m.group(1)) and os.path.isfile(os.path.join(root, "aux", folder, f)),
                "a file of the approximants is named after its harmonic")
        harmonics.append(int(m.group(1)))
    harmonics.sort()
    require(len(harmonics) >= 1 and harmonics == list(range(len(harmonics))), "the approximants of a field cover the harmonics 0 to n - 1")
    return harmonics


def aux(root, name, j, keys=None):

    require(type(j) is int and j >= 0, "a harmonic is an integer >= 0")
    with np.load(_open(root, "aux", "aux_" + _plain(name, "a field name"), "mode_%02d.npz" % j), allow_pickle=False) as z:
        out = {k: z[k] for k in (z.files if keys is None else set(keys) | {"j"})}
    require(int(out["j"]) == j, "a mode file holds its own harmonic")
    return out


def cells(root):

    with np.load(_open(root, "cells", "cells.npz"), allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def model(root, i):

    with np.load(_open(root, "cells", "models", "c%d.npz" % i), allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def elimination_order(root):
    with open(_open(root, "cells", "elimination_order.json")) as f:
        return json.load(f)


class Data:


    def __init__(self, root):
        self.root = root
        self.params = parameters(root)

    def field_names(self):

        p = self.params
        expected = [e["name"] for e in p.get("fields", [])] + list(p.get("forces", [])) + [e["name"] for e in p.get("generators", [])]
        for e in p.get("adjoints", []):
            expected += [e["name"]] + list(e.get("pressure_q", {}).values())
        expected += list(p.get("slots_fields", []))
        listing = [f for f in os.listdir(os.path.join(self.root, "fields")) if not f.startswith(".")]
        require(sorted(listing) == sorted(set(expected)) and len(set(expected)) == len(expected),
                "the folder of the fields holds exactly the fields that parameters.json names")
        require(all(os.path.isdir(os.path.join(self.root, "fields", f)) for f in listing), "an entry of the folder of the fields is a folder")
        return sorted(listing)

    def field(self, name):
        return field(self.root, name)

    def aux_modes(self, name):
        return aux_modes(self.root, name)

    def aux(self, name, j, keys=None):
        return aux(self.root, name, j, keys)

    def cells(self):
        return cells(self.root)

    def model(self, i):
        return model(self.root, i)

    def elimination_order(self):
        return elimination_order(self.root)


def open_data(root):
    require(os.path.isdir(os.path.join(root, "fields")) and os.path.isdir(os.path.join(root, "cells")), "DATA holds fields/ and cells/")
    return Data(root)

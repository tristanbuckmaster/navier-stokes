















import contextlib
import copy
import gc
import json
import math
import os
import select
import signal
import shutil
import sys
from collections import Counter
from fractions import Fraction

import numpy as np
import torch
from numpy.polynomial import legendre as legendre_series

from nsorbit.arith.backends import FloatBackend
from nsorbit.arith.checks import CheckFailed, require
from nsorbit.arith.residue_product import ArithmeticFault
from nsorbit.assembly.final_system import sweep_phase
from nsorbit.assembly.index_checks import (
    INDEX_CHECKS,
    IndexState,
    SKELETON_CHECKS,
    _skeleton_test,
    run_check,
)
from nsorbit.assembly.index_layout import index_of_run
from nsorbit.assembly.skeleton_data import book_tables
from nsorbit.cells import (
    block_leaves,
    block_zero,
    budgets,
    cell_geometry,
    columns,
    elimination,
    leaf_data,
)
from nsorbit.cells.cell_form import CellForm
from nsorbit.cells.charges import RemainderCharges
from nsorbit.cells.leaf_setup import binary32, leaf_setup_of
from nsorbit.cells.skeleton import block_numbering
from nsorbit.count.assembly import GROUP_BOUNDS, SHIFT, _blocks, _common, _decoded, _inputs
from nsorbit.driver.store import package_checksum

STAGE = "selftest"
UNIT_RESULT = "selftest_unit"

NOTE = ("evidence, not proof: the probe is a floating-point sample on a few "
        "cells and does not establish that the booked form is below the true "
        "form")


def _parts():

    return (("2", labels_part2, run_part2, NA_ALLOWED_PART2),
            ("3", labels_part3, run_part3, NA_ALLOWED_PART3),
            ("4", labels_part4, run_part4, NA_ALLOWED_PART4),
            ("5", labels_part5, run_part5, NA_ALLOWED_PART5),
            ("6", labels_part6, run_part6, NA_ALLOWED_PART6))


def _checks(ctx):

    checks = [(label, part, run_unit)
              for part, labels, run_unit, _ in _parts()
              for label in labels(ctx)]
    seen, repeated = set(), set()
    for label, _, _ in checks:
        if label in seen:
            repeated.add(label)
        seen.add(label)
    if repeated:
        raise CheckFailed("selftest: unit labels are not distinct: "
                          + ", ".join(sorted(repeated)))
    return checks


def units(ctx):
    runs = _option_sets(ctx)
    if len(runs) > 2:
        raise CheckFailed('selftest: the blocks have %d runs of options (first blocks %s); the stage covers two'
                          % (len(runs), runs))
    return [label for label, _, _ in _checks(ctx)]


def run(ctx, unit):
    for label, _, run_unit in _checks(ctx):
        if label == unit:
            result = run_unit(ctx, unit)
            _stop_unless_tested(result)
            result["package_sha256"] = package_checksum()
            ctx.store.put(UNIT_RESULT, summary=result)
            return None
    raise CheckFailed("selftest: no unit " + unit)


class _Stop:

    def __init__(self, text, kind):
        self.text, self.kind = text, kind

    def __str__(self):
        return self.text


def _stop_unless_tested(result):
    import re
    from ..driver.worker import kind_of_stop
    message = str(result.get("message", ""))
    if result["outcome"] == "error":
        raise RuntimeError("selftest: the unit %s gave no outcome of its test (not stored): %s" % (result["label"], message))
    stopped = ("fail", "refused", "refused-other") if result["kind"] == "base" else ("refused-other",)
    if result["outcome"] in stopped:
        numbers = result.get("numbers")
        kind = numbers.get("fault_kind") if isinstance(numbers, dict) else None
        pieces = set()
        for s in [0] + [m.end() for m in re.finditer(r": |; ", message)]:
            pieces.add(message[s:])
            e = message.find("; ", s)
            if e > s:
                pieces.add(message[s:e])
        if any(kind_of_stop(_Stop(piece, kind), "failed") in ("machine", "fault") for piece in pieces):
            raise RuntimeError("selftest: the unit %s was stopped by the machine (not stored): %s" % (result["label"], message))


def _is_expected(result, na_allowed):


    if result["kind"] == "base":
        return (result["outcome"] == "pass"
                or (na_allowed and result["outcome"] == "not applicable"))
    return result["outcome"] in ("refused", "not applicable")


def merge(ctx):
    package = package_checksum()
    checks = _checks(ctx)
    parts = {part: {"units": 0, "base": 0, "base_passed": 0, "faults": 0,
                    "faults_refused": 0, "not_applicable": 0, "errors": 0}
             for part, _, _, _ in _parts()}
    na_allowed = {part: allowed for part, _, _, allowed in _parts()}
    unexpected = []
    for label, part, _ in checks:
        try:
            result = ctx.store.get(STAGE, label, UNIT_RESULT)[1]
        except FileNotFoundError:
            raise CheckFailed("selftest: no result of unit " + label) from None
        if result.get("package_sha256") != package:
            raise CheckFailed("selftest: not the package of the run: " + label)
        tally = parts[part]
        tally["units"] += 1
        if result["kind"] == "base":
            tally["base"] += 1
            tally["base_passed"] += result["outcome"] == "pass"
        else:
            tally["faults"] += 1
            tally["faults_refused"] += result["outcome"] == "refused"
        tally["not_applicable"] += result["outcome"] == "not applicable"
        tally["errors"] += result["outcome"] == "error"
        if not _is_expected(result, label in na_allowed[part]):
            unexpected.append({"label": label,
                               "expected": result["expected"],
                               "outcome": result["outcome"],
                               "message": result["message"]})
    ran = {label for label, _, _ in checks}
    summary = {
        "parts": parts,
        "unexpected": unexpected,
        "optional_run": [label for label in OPTIONAL_PART5 if label in ran],
        "optional_not_run": [label for label in OPTIONAL_PART5
                             if label not in ran],
        "package_sha256": package,
        "note": NOTE,
        "tiers": list(_tiers_of(ctx)),
        "units": [label for label, _, _ in checks],
        "option_sets": _option_sets(ctx),
        "passed": not unexpected,
    }
    if unexpected:
        first = unexpected[0]
        raise CheckFailed("selftest: " + first["label"] + " expected "
                          + first["expected"] + ", got " + first["outcome"])
    return summary









NA_ALLOWED_PART2 = frozenset()
_CACHE_PART2 = {}

_CAPTURED = 'selftest: captured'
_CX = torch.complex128
_CARD = 'cuda'


def _probe_check(cell, LW, FW=None, PW=None, P=0, holds=False, ports=None, gp=0, band=False, bounds=True,
                 remainder=None, frequency=None, other=None, batch=False, fault=None):
    return dict(cell=cell, LW=LW, FW=FW, PW=PW, P=P, holds=holds, ports=ports, gp=gp, band=band, bounds=bounds,
                remainder=remainder, frequency=frequency, other=other, batch=batch, fault=fault)



_WITH_BAND = dict(holds=True, ports='full', gp=20, band=True)
_WITHOUT_BAND = dict(holds=True, ports='full', gp=20)


_PROBE_CHECKS = {
    'base01': _probe_check((14, 2, 9), (0, 7), (0, 3), (0, 3), 3, bounds=False, **_WITH_BAND),
    'base02': _probe_check((15, 0, 0), (0, 7), (0, 3), (0, 3), 6, bounds=False, **_WITHOUT_BAND),
    'base03': _probe_check((15, 1, 0), (0, 7), (0, 3), (0, 3), 5, bounds=False, **_WITH_BAND),
    'base04': _probe_check((14, 3, 0), (0, 6), (0, 2), (0, 2), 1, bounds=False, **_WITH_BAND),
    'base05': _probe_check((14, 4, 16), (0, 6), (0, 2), (0, 2), 1, bounds=False, **_WITHOUT_BAND),
    'base06': _probe_check((10, 7, 10), (0, 5), (0, 1), (0, 1), 2, bounds=False, **_WITHOUT_BAND),
    'base07': _probe_check((14, 4, 16), (7, 16), (11, 12), (11, 12), 1, bounds=False, ports='full'),
    'base08': _probe_check((15, 1, 0), (0, 7), (0, 3), (0, 3), 5, remainder=(0, 0, 1), **_WITH_BAND),
    'base09': _probe_check((15, 1, 0), (0, 7), (0, 3), (0, 3), 5, remainder=(0, 1, 1), **_WITH_BAND),
    'base10': _probe_check((14, 2, 9), (0, 7), (0, 3), (0, 3), 2, remainder=(0, 3, 1), **_WITHOUT_BAND),
    'base11': _probe_check((14, 4, 16), (33, 41), (33, 41), None, 3),
    'base12': _probe_check((14, 5, 18), (41, 46), (41, 46), None, 3),
    'base13': _probe_check((10, 7, 10), (38, 46), (38, 46), None, 3),
    'base14': _probe_check((14, 4, 16), (55, 60), (55, 60), None, 3),
    'base15': _probe_check((15, 0, 0), (33, 46), (33, 46), None, 8),
    'base16': _probe_check((14, 4, 13), (73, 78), (73, 78), None, 2),
    'base17': _probe_check((14, 2, 9), (33, 39), (33, 39), None, 9, other=36),
    'base18': _probe_check((7, 4, 5), (70, 78), (70, 78), None, 10, frequency=1),
    'base19': _probe_check((8, 1, 6), (8, 14), (8, 14), None, 10, frequency=-1),
    'base20': _probe_check((8, 4, 0), (73, 78), (73, 78), None, 6, frequency=1),
    'memo21': _probe_check((14, 2, 9), (0, 46), PW=(1, 6), holds=True, ports='random', batch=True),
    'memo22': _probe_check((15, 1, 0), (0, 46), PW=(1, 6), holds=True, ports='random', batch=True),
    'memo23': _probe_check((10, 7, 10), (20, 46), batch=True),
}
_PROBE_FAULTS = ('freq-sign', 'freq-l', 'field-conj', 'field-l', 'no-y', 'hold-b', 'hold-Xl', 'rows-weight',
                 'band-weight', 'mirror-conj', 'mirror-drop', 'no-source', 'no-closing', 'port-sign')
for _number, _fault in enumerate(_PROBE_FAULTS, 1):
    _PROBE_CHECKS['f%02d' % _number] = dict(_PROBE_CHECKS['base01'], fault=_fault)
_PROBE_CHECKS['f15'] = dict(_PROBE_CHECKS['base08'], remainder=(0, 0, 30))
_PROBE_CHECKS['f16'] = dict(_PROBE_CHECKS['base08'], remainder=(0, 1, 30))
_PROBE_CHECKS['f17'] = dict(_PROBE_CHECKS['base12'], fault='freq-sign')
_PROBE_FORCING_AB = ('no-source', 'no-closing', 'port-sign')


class _ProbeUnusable(Exception):
    pass


class _ProbeRefusal(Exception):
    pass


class _ProbeError(Exception):
    pass


def labels_part2(ctx):
    names = list(_PROBE_CHECKS)
    return [name + '-' + tier for tier in _tiers_of(ctx) for name in names]


def _option_sets(ctx):


    from nsorbit.cells.leaf_setup import option_sets
    return option_sets(ctx)


def _tiers_of(ctx):


    try:
        _block_of_other_options(ctx)
    except _ProbeUnusable:
        return ('m',)
    return ('m', 't')




def _legendre(x, n, h, k=0):

    out = np.empty((len(x), n))
    for j in range(n):
        e = np.zeros(j + 1)
        e[j] = 1.0
        out[:, j] = np.sqrt((2 * j + 1) / h) * (2 / h) ** k * legendre_series.legval(x, legendre_series.legder(e, k))
    return out


def _on_card(a):
    return torch.as_tensor(np.ascontiguousarray(a)).to(_CARD).to(_CX)


def _qf(A, B, w):

    a = A.reshape(-1, A.shape[-1])
    b = B.reshape(-1, B.shape[-1])
    weights = w.repeat(a.shape[0] // w.shape[0])
    return (a.conj() * weights[:, None]).transpose(0, 1) @ b


def _jm(u):

    return torch.stack([-u[1], u[0], torch.zeros_like(u[0])])


def _n1(u, k):

    return 1j * k * u + _jm(u)


def _curl(s):

    return torch.stack([s[2, 1] - s[1, 2], s[0, 2] - s[2, 0], s[1, 0] - s[0, 1]])


def _cross(a, b):

    return torch.linalg.cross(a, b, dim=0)


def _bracket(u):

    z = torch.zeros_like(u[0])
    return torch.stack([torch.stack([z, u[2], -u[1]]), torch.stack([-u[2], z, u[0]]), torch.stack([u[1], -u[0], z])])


class _Grid:



    def __init__(self, box, nq):
        self.box = box
        r1, r2, z1, _ = box
        self.h = h = r2 - r1
        self.axis = r1 == 0
        self.x, self.w = legendre_series.leggauss(nq)
        self.rho = r1 + h * (self.x + 1) / 2
        self.zeta = z1 + h * (self.x + 1) / 2
        w1 = np.kron(self.w, self.w) * h * h / 4
        self.r = _on_card(np.repeat(self.rho, nq)).real
        self.z = _on_card(np.tile(self.zeta, nq)).real
        self.w1 = _on_card(w1).real
        self.wR = self.w1 * self.r
        self.w1_r = self.w1 / self.r
        self._radial, self._plane = {}, {}

    def radial(self, n, k=0):


        B = _legendre(self.x, n, self.h, k)
        if not self.axis:
            return B
        if n not in self._radial:
            V = _legendre(self.x, n, self.h) * np.sqrt(self.w * self.h / 2 * self.rho)[:, None]
            R = np.linalg.qr(V, mode='r')
            self._radial[n] = R * np.sign(np.diag(R))[:, None]
        return np.linalg.solve(self._radial[n].T, B.T).T

    def plane(self, n, radial=False):


        if (n, radial) not in self._plane:
            Br = self.radial(n) if radial else _legendre(self.x, n, self.h)
            self._plane[n, radial] = _on_card(np.kron(Br, _legendre(self.x, n, self.h)))
        return self._plane[n, radial]

    def values(self, c):

        c = torch.as_tensor(c).to(_CARD).to(_CX)
        n = c.shape[-1]
        lead = c.shape[:-2]
        v = self.plane(n) @ c.reshape(-1, n * n).transpose(0, 1)
        return v.transpose(0, 1).reshape(*lead, -1)


class _Jet:



    def __init__(self, k, P, h, box, xr, xz):
        self.k, self.h = k, h
        n1 = P + 1
        self.N = n1 * n1
        xr, xz = np.asarray(xr, dtype=float), np.asarray(xz, dtype=float)
        self.n_points = len(xr) * len(xz)
        r1, _, z1, _ = box
        self.r = _on_card(np.repeat(r1 + h * (xr + 1) / 2, len(xz))).real[:, None]
        self._fr = {a: _legendre(xr, n1, h, a) for a in range(4)}
        self._fz = {b: _legendre(xz, n1, h, b) for b in range(4)}
        self._f, self._t, self._v = {}, {}, {}

    def f(self, a, b):
        if a < 0:
            return torch.zeros((self.n_points, self.N), dtype=_CX, device=_CARD)
        if (a, b) not in self._f:
            self._f[a, b] = _on_card(np.kron(self._fr[a], self._fz[b]))
        return self._f[a, b]

    def _zero(self):
        return torch.zeros((self.n_points, self.N), dtype=_CX, device=_CARD)

    def t(self, a, b):
        if a < 0:
            return torch.zeros((3, self.n_points, 2 * self.N), dtype=_CX, device=_CARD)
        if (a, b) not in self._t:
            f, r, k, Z = self.f, self.r, self.k, self._zero()
            if k:

                t_r = torch.cat([f(a, b), Z], 1)
                t_theta = (1j / k) * torch.cat([2 * f(a, b) + r * f(a + 1, b) + a * f(a, b),
                                                r * f(a, b + 1) + a * f(a - 1, b + 1)], 1)
                t_z = torch.cat([Z, f(a, b)], 1)
            else:
                t_r = torch.cat([-f(a, b + 1), Z], 1)
                t_theta = torch.cat([Z, f(a, b)], 1)
                t_z = torch.zeros_like(t_r)
            self._t[a, b] = torch.stack([t_r, t_theta, t_z])
        return self._t[a, b]

    def _pad(self, u):
        return torch.cat([u, torch.zeros(u.shape[:-1] + (self.N,), dtype=_CX, device=_CARD)], -1)

    def v(self, a, b):

        if (a, b) not in self._v:
            v = self.r * self.t(a, b) + a * self.t(a - 1, b)
            if not self.k:
                f = self.f
                v_z = torch.cat([2 * f(a, b) + self.r * f(a + 1, b) + a * f(a, b), self._zero()], 1)
                v = torch.stack([v[0], v[1], v[2] + v_z])
            self._v[a, b] = self._pad(v)
        return self._v[a, b]

    def th(self, a, b):

        t = self.t(a, b)
        return self._pad(1j * self.k * t + _jm(t))

    def s(self, a, b):

        return torch.stack([self.v(a + 1, b), self.th(a, b), self.v(a, b + 1)], 1)

    def p(self, a, b):
        Z = self._zero()
        return torch.cat([Z, Z, self.f(a, b) / self.h], 1)

    def psi(self):

        Z = self._zero()
        A = self.r * self.r * self.f(0, 0) if not self.k else Z
        return torch.cat([A, Z, Z], 1)


class _Harmonic:



    def __init__(self, grid, n, m, P, S, K, own, other):
        self.n = n
        k = self.k = n * m
        box, h = grid.box, grid.h
        jet = _Jet(k, P, h, box, grid.x, grid.x)
        self.nb = 3 * jet.N
        v = self.v = jet.v(0, 0)
        s = self.s = jet.s(0, 0)
        s_r, s_z = jet.s(1, 0), jet.s(0, 1)
        om = self.om = _curl(s)
        om_r, om_z = _curl(s_r), _curl(s_z)
        wR, w1_r = grid.wR, grid.w1_r
        Ns = _n1(s, k) + _jm(s.transpose(0, 1)).transpose(0, 1)
        N_om = _n1(om, k)
        self.E = [
            _qf(s_r, s_r, wR) + _qf(s_z, s_z, wR) + _qf(Ns, Ns, w1_r),
            _qf(om_r, om_r, wR) + _qf(om_z, om_z, wR) + _qf(N_om, N_om, w1_r),
            _qf(om, om, wR),
            _qf(s, s, wR),
            _qf(v, v, wR),
        ]
        if not own:
            return
        q, Q = S.q, S.Q_of[K]
        g = cell_geometry.geometry(FloatBackend(), box, k, q, Q)
        basis = grid.plane(Q + 1, radial=True)
        T = torch.stack([basis @ phi.to(_CX) for phi in g.rows['phi']])
        T = T / _qf(T, T, wR).diagonal().real.sqrt()
        U = torch.linalg.cholesky(_qf(T, T, wR), upper=True)
        T = self.T = torch.linalg.solve_triangular(U, T, upper=True, left=False)
        r, z = grid.r[:, None], grid.z[:, None]
        grad_p = torch.stack([jet.p(1, 0), 1j * k * jet.p(0, 0) / r, jet.p(0, 1)])

        X0 = (0.5 * v + 0.5 * (r * s[:, 0] + z * s[:, 2])
              - (s_r[:, 0] + s_z[:, 2] + (s[:, 0] + _n1(s[:, 1], k)) / r) + grad_p)
        self.R0 = _qf(T, X0, wR)
        self.RV = _qf(T, v, wR)
        u = self._volume_coefficients(grid, Q, s, v)
        x = self._skeleton_data(grid, k, P, q, box)
        self.n_x = x.shape[0]
        require(self.n_x == g.n_x == 24 * q + 42, 'selftest: the skeleton data of the probe count n_x')
        self.W = self._coordinates(g, u, x)
        self.W_other = self._coordinates(cell_geometry.geometry(FloatBackend(), box, k, q, Q, xq=1), u, x) \
            if other else None

    @staticmethod
    def _volume_coefficients(grid, Q, s, v):

        w = grid.wR if grid.axis else grid.w1
        Bs, Bv = grid.plane(Q + 1, radial=True), grid.plane(Q, radial=True)
        parts = [_qf(Bs, s[c, e], w) for c in range(3) for e in range(3)] + [_qf(Bv, v[c], w) for c in range(3)]
        return torch.cat(parts)

    @staticmethod
    def _skeleton_data(grid, k, P, q, box):

        h, xg = grid.h, grid.x
        ones = np.ones(1)
        leg = _on_card(_legendre(xg, q + 2, h) * (grid.w * h / 2)[:, None])
        leg_r = leg * _on_card(grid.rho)[:, None]

        def moments(basis, g, a):
            return basis[:, :a].transpose(0, 1) @ g

        pieces = []
        for xr in (-ones, ones):
            side = _Jet(k, P, h, box, xr, xg)
            v, s, p = side.v(0, 0), side.s(0, 0), side.p(0, 0)
            pieces += [moments(leg, v[c], q + 1) for c in range(3)]
            pieces += [moments(leg, s[1, 0], q + 1), moments(leg, s[2, 0], q + 1), moments(leg, p, q)]
        for xz in (-ones, ones):
            side = _Jet(k, P, h, box, xg, xz)
            v, s, p = side.v(0, 0), side.s(0, 0), side.p(0, 0)
            pieces += [moments(leg, v[c], q + 2) for c in range(3)]
            pieces += [moments(leg_r, s[0, 2], q + 1), moments(leg_r, s[1, 2], q + 1), moments(leg_r, p, q)]
        for xr, xz in ((-ones, -ones), (ones, -ones), (-ones, ones), (ones, ones)):
            corner = _Jet(k, P, h, box, xr, xz)
            v = corner.v(0, 0)
            pieces += [v[0], v[1], v[2], corner.psi()]
        return torch.cat(pieces)

    @staticmethod
    def _coordinates(g, u, x):

        Theta = torch.cat([g.S.to(_CX), g.V.to(_CX)])
        free = g.n_y + g.n_xi
        A, Ax = Theta[:, :free], Theta[:, free:]
        rhs = u - Ax @ x
        norms = A.abs().square().sum(0).sqrt()
        norms = torch.where(norms > 0, norms, torch.ones_like(norms))
        A = A / norms
        if A.shape[0] >= A.shape[1]:
            Qm, Rm = torch.linalg.qr(A)
            y = torch.linalg.solve_triangular(Rm, Qm.mH @ rhs, upper=True)
        else:
            y = torch.linalg.lstsq(A.cpu(), rhs.cpu(), driver='gelsd').solution.to(_CARD)
        y = y / norms[:, None]
        full = torch.cat([y, x])
        residual = (Theta @ full - u).abs().max() / u.abs().max()
        require(bool(residual < 1e-8), 'selftest: the probe fields lie in the span of Theta (residual %.3e)'
                % float(residual))
        return torch.cat([y[g.n_y:], x])


def _field_values(grid, fields):

    out = {}
    for alpha, F in fields.items():
        out[alpha] = dict(W=grid.values(F['W']).reshape(3, -1), O=grid.values(F['O']).reshape(3, -1),
                          S=grid.values(F['S']).reshape(3, 3, -1), G=grid.values(F['G']).reshape(3, 3, -1))
    return out




def _normal(gen, shape):
    return torch.randn(shape, dtype=_CX, generator=gen)


def _conj(t):
    return t.conj().resolve_conj()


def _real(t):
    return t.real.to(_CX)


def _random_holds(gen, J):

    D = torch.as_tensor(0.5 ** (np.arange(9)[:, None] + np.arange(9)[None, :]))
    holds = dict(k=3, b={}, Xl={}, Xh={})
    for part, width in (('b', 3), ('Xl', 9), ('Xh', 9)):
        for l in (0, 1, 2):
            for j in range(-J, J + 1):
                if abs(j) <= 1:
                    holds[part][j, l] = (_normal(gen, (3, width, 9, 9)) * D) * 0.1
    for part in ('b', 'Xl', 'Xh'):
        table = holds[part]
        for j in range(0, min(J, 1) + 1):
            if j == 0:
                table[0, 0] = _real(table[0, 0])
            else:
                table[-j, 0] = _conj(table[j, 0])
    return holds


def _random_ports(gen, S, K, box, J, PW):

    ids = [(l, kind, i) for l in PW for kind in ('w', 'u') for i in range(3)]
    tables = dict(w={}, u={})
    q, Q = S.q, S.Q_of[K]
    for l in PW:
        for j in range(J, -J - 1, -1):
            g = cell_geometry.geometry(FloatBackend(), box, j * S.m, q, Q)
            scale = (g.E.diagonal().abs().cpu() + 1e-3).rsqrt()
            drawn = dict(w=((_normal(gen, (g.n_vars, 3)) * scale[:, None]) * 0.1)[g.n_y:],
                         u=_normal(gen, (g.rows['Gamma'].shape[0], 3)) * 0.3)
            for kind in ('w', 'u'):
                table = tables[kind]
                positions = np.asarray([ids.index((l, kind, i)) for i in range(3)], dtype=np.int64)
                X = drawn[kind]
                if l == 0 and j == 0:
                    X = _real(X)
                elif l == 0 and j < 0:
                    X = _conj(table[-j, 0][0])
                table[j, l] = (X, positions)
    return dict(ids=ids, **tables)


def _full_ports(gen, harmonics, J, PW, gp, N):


    ids = [('R', i) for i in range(gp)]
    tables = dict(w={}, u={})
    for l in PW:
        for j in range(J, -J - 1, -1):
            for kind in ('w', 'u'):
                table = tables[kind]
                if l == 0 and j < 0:
                    X, positions = table[-j, 0]
                    table[j, 0] = (_conj(X), positions)
                    continue
                if kind == 'w':
                    X = harmonics[j].W[:, :2 * N].cpu()
                else:
                    X = torch.eye(harmonics[j].T.shape[-1], dtype=_CX)
                X = X[:, (X != 0).any(0)]
                X = X / torch.linalg.vector_norm(X, dim=0)
                if l == 0:
                    X = torch.cat([X, 1j * X], 1) if j else _real(X)
                first = len(ids)
                ids += [(l, kind, j, i) for i in range(X.shape[1])]
                Y = _normal(gen, (X.shape[1], gp))
                if (j, l) == (0, 0):
                    Y = _real(Y)
                positions = np.asarray(list(range(gp)) + [first + i for i in range(X.shape[1])], dtype=np.int64)
                table[j, l] = (torch.cat([X @ Y, X], 1), positions)
    return dict(ids=ids, **tables)


def _remainder_field(gen, n0, l0, f, bound):

    zero = (n0, l0) == (0, 0)
    u = _normal(gen, (3,))
    if zero:
        u = _real(u)
    u = u / torch.linalg.vector_norm(u)
    p = _normal(gen, ())
    p = torch.ones((), dtype=_CX) if zero else p / p.abs()
    e = torch.eye(3, dtype=_CX)
    X = dict(W=u * bound['eW'], O=u.flip(0) * bound['eO'],
             S=p * (torch.outer(e[0], e[1]) + torch.outer(e[1], e[0])) * bound['eS'],
             G=p * torch.outer(e[1], e[0]) * bound['eG'])
    return (f if zero else f / 2), X


class _ProbeColumns:


    def __init__(self, K, holds, ports):
        self.K, self._holds, self._ports = K, holds, ports

    def cells_of(self, name):
        return {self.K}

    def holds(self, K):
        return self._holds if K == self.K else None

    def hold_keys(self, K):
        if K != self.K or self._holds is None:
            return None
        h = self._holds
        return dict(k=h['k'], **{part: dict.fromkeys(h[part]) for part in ('b', 'Xl', 'Xh')})

    def port_folders(self, K):
        if K == self.K and self._ports is not None:
            x = self._ports
            yield dict(ids=list(x['ids']), w=dict(x['w']), u=dict(x['u']))

    def port_ids(self, K):
        if K == self.K and self._ports is not None:
            x = self._ports
            yield dict(ids=list(x['ids']), **{kind: {s: (None, pos) for s, (_, pos) in x[kind].items()}
                                               for kind in ('w', 'u')})


class _ChargesWithoutRemainder(RemainderCharges):


    def __init__(self, K, l_b):
        self.bounds = {'cells': {K: {'eb': 0.0, 'eX': 0.0, 'xD': 0.0}}}
        self.l_b = l_b

    def field_constants(self, cell, C, harmonics):
        return C

    def mode_charges(self, cell, box, n, l, m, Q, weights, lower_weight, C, ell, shares, tau):
        b = budgets.tail_budgets(box, n * m, Q, *[lower_weight(w) for w in weights], C, ell, shares)
        return b, {'a_om': weights[2], 'a_s': weights[3], 'a_v': weights[4]}

    def band_charges(self, cell, mode, ell):
        return (0., 0., 0.)

    def numbers_used(self, cell, holds=True):
        return None




def _fault_arguments(fault, am, modes, band, fields, opt, hold_cols):

    if fault == 'freq-sign':
        modes = [dict(x, omega=-x['omega']) for x in modes]
    elif fault == 'freq-l':
        if any(x['omega'] != 0 for x in modes):
            modes = [dict(x, omega=am * (x['l'] - x['n'])) for x in modes]
    elif fault == 'field-conj':
        fields = {(a0, a1): fields[-a0, -a1] for (a0, a1) in fields}
    elif fault == 'field-l':
        fields = {(a0, a1): fields[a0, -a1] if (a0, -a1) in fields
                  else {name: 0 * t for name, t in fields[a0, a1].items()} for (a0, a1) in fields}
    elif fault == 'no-y':
        modes = [dict(x, y_om=0.0, y_s=0.0, y_v=0.0) for x in modes]
    elif fault == 'hold-b' and hold_cols:
        hold_cols = dict(hold_cols, b={s: -t for s, t in hold_cols['b'].items()})
    elif fault == 'hold-Xl' and hold_cols:
        hold_cols = dict(hold_cols, Xl={s: 2 * t for s, t in hold_cols['Xl'].items()})
    elif fault == 'rows-weight':
        modes = [dict(x, tau=x['tau'] * 1.125) for x in modes]
    elif fault == 'band-weight':
        band = [dict(x, Lam_s=x['Lam_s'] * 1000) for x in band]
    if fault in _PROBE_FORCING_AB:
        opt = dict(opt, part='AB')
    return modes, band, fields, opt, hold_cols


def _herm_host(t):

    return (torch.tril(t) + torch.tril(t, -1).mH).to(_CX).cpu()


class _Replacements:


    def __init__(self):
        self._saved = []

    def set(self, owner, name, value):
        self._saved.append((owner, name, name in vars(owner), getattr(owner, name)))
        setattr(owner, name, value)

    def restore(self):
        while self._saved:
            owner, name, had, old = self._saved.pop()
            if had:
                setattr(owner, name, old)
            else:
                delattr(owner, name)


def _ignore(*args, **kwargs):
    return None


class _Capture:


    def __init__(self, fault, am, coupled, J):
        self.fault, self.am, self.coupled, self.J = fault, am, coupled, J
        self.leaves = []
        self.zero = []
        self.calls = 0
        self._replaced = _Replacements()

    def install(self, with_zero):
        put = self._replaced.set
        leaf_form, zero_form, block = block_leaves.cell_form, block_zero.cell_form, elimination.FrequencyForm.block
        capture = self

        def leaves_form(ar, box, m, modes, band, fields, opt, hold_cols=None, info=None, groups=None, ports=None):
            capture.calls += 1
            key = tuple(x['omega'] for x in modes if groups is None or x['l'] == groups['own'])
            args = _fault_arguments(capture.fault, capture.am, modes, band, fields, opt, hold_cols)
            out = leaf_form(ar, box, m, *args[:4], hold_cols=args[4], info=info, groups=groups, ports=ports)
            if opt.get('frequency_form') is not None:
                return out
            pair, index = out
            capture.leaves.append((key, _herm_host(pair[0]), int(index['n_xi']),
                                   int(index['n_x'] - int(index['off_x'][-1]))))
            raise CheckFailed(_CAPTURED)

        def frequency_block(form, omegas):
            key = tuple(omegas)
            w = list(omegas)
            if capture.fault == 'freq-sign':
                w = [-x for x in w]
            elif capture.fault == 'freq-l':
                J = (len(w) - 1) // 2
                w = [x - (x + capture.am * (i - J)) / 2 for i, x in enumerate(w)]
            pair = block(form, w)
            capture.leaves.append((key, _herm_host(pair[0]), int(form.n_xi), int(form.n_cols)))
            raise CheckFailed(_CAPTURED)

        def zero_cell_form(ar, box, m, modes, band, fields, opt, hold_cols=None, info=None, groups=None,
                           ports=None):
            args = _fault_arguments(capture.fault, capture.am, modes, band, fields, opt, hold_cols)
            M, index = zero_form(ar, box, m, *args[:4], hold_cols=args[4], info=info, groups=groups, ports=ports)
            js = [x['n'] for x in modes if x['l'] == 0]
            capture.zero.append((_herm_host(M[0]), dict(n_xi=int(index['n_xi']), off_xi=np.array(index['off_xi']),
                                                         off_x=np.array(index['off_x']), n_x=int(index['n_x'])),
                                 js, 2 * hold_cols['k'] if hold_cols else 0))
            seen = {n for _, _, x, _ in capture.zero for n in x}
            if capture.coupled or seen >= set(range(-capture.J, capture.J + 1)):
                raise CheckFailed(_CAPTURED)
            return M, index

        put(block_leaves, 'cell_form', leaves_form)
        put(elimination.FrequencyForm, 'block', frequency_block)
        if with_zero:
            put(block_zero, 'cell_form', zero_cell_form)
        self._plant_in_code()

    def _plant_in_code(self):
        put, fault = self._replaced.set, self.fault
        if fault in ('mirror-conj', 'mirror-drop'):
            data_of = leaf_data.column_data

            def column_data(S, c, L=None, ids_only=False):
                hold, ports = data_of(S, c, L, ids_only)
                if ports is None:
                    return hold, ports
                ports = dict(ports)
                for kind in ('w', 'u'):
                    ports[kind] = {s: [(X, pos, g) if g >= 0
                                       else (X, pos, 1) if fault == 'mirror-conj'
                                       else (None if X is None else 0 * X, pos, g) for X, pos, g in entries]
                                   for s, entries in ports[kind].items()}
                return hold, ports

            put(leaf_data, 'column_data', column_data)
        elif fault == 'no-source':
            row_terms = CellForm.row_terms

            def rows_without_source(form, i, g, md):
                form.subtract_square = _ignore
                try:
                    return row_terms(form, i, g, md)
                finally:
                    del form.subtract_square

            put(CellForm, 'row_terms', rows_without_source)
        elif fault == 'no-closing':
            row_terms = CellForm.row_terms

            def rows_without_closing(form, i, g, md):
                ar, rows = form.ar, form.ix_rows[i]
                accumulate = ar.accumulate

                def kept(S_, a, b, X, f=1, adjoint=False):
                    if a is rows and b is rows and type(f) is int and f == -1:
                        return None
                    return accumulate(S_, a, b, X, f, adjoint)

                ar.accumulate = kept
                try:
                    return row_terms(form, i, g, md)
                finally:
                    del ar.accumulate

            put(CellForm, 'row_terms', rows_without_closing)
        elif fault == 'port-sign':
            potentials = CellForm._own_and_cross_potentials

            def potentials_with_port_sign(form):
                add_col = form.add_col

                def signed(i, column_indices, B):
                    for j in range(len(form.modes)):
                        if not form.is_own[j] and j in form.port_w and torch.equal(column_indices, form.port_cols_w(j)):
                            B = form.ar.scale(-1, B)
                            break
                    return add_col(i, column_indices, B)

                form.add_col = signed
                try:
                    return potentials(form)
                finally:
                    del form.add_col

            put(CellForm, '_own_and_cross_potentials', potentials_with_port_sign)

    def restore(self):
        self._replaced.restore()




def _engine(ctx, K, l):

    for entry in ctx.data.leaf_ranges():
        if entry['first'] <= l <= entry['last'] and (entry['cells'] is None or K in entry['cells']):
            return entry['engine']
    raise _ProbeError('no leaf range holds block %d of the cell' % l)


def _identity_maps(J, n_x):
    T = [np.eye(n_x) for _ in range(J + 1)]
    return (T, [None] * (J + 1))


def _wait(out_l):


    if not isinstance(out_l, tuple):
        return list(out_l)
    parts, ready = out_l
    for event in ready:
        event.synchronize()
    return [(h, lo) if z is None else (h[z], lo[z]) for h, lo, z in parts]


def _mirror(var):
    return var if isinstance(var[0], str) else (-var[0], var[1])


def _hold_combinations(kk, k):
    if kk == 0:
        return []
    if kk != 2 * k:
        raise _ProbeRefusal('selftest: a leaf has %d hold columns, not 0 or %d' % (kk, 2 * k))
    return [[(('kappa', i), 1)] for i in range(k)] + [[(('zeta', i), 1)] for i in range(k)]


def _block_zero_combinations(ports):

    if not ports:
        return []
    out = []
    for i, real in zip(ports['ids'], ports['re']):
        out.append([((0, i), 1)] if real else [((1, i), 0.5), ((-1, i), 0.5)])
    for i, real in zip(ports['ids'], ports['re']):
        if not real:
            out.append([((1, i), -0.5j), ((-1, i), 0.5j)])
    return out


def _block_combinations(S, K, l, js, k):

    hold, ports = columns.column_data(S, K, l)
    keys = columns.column_keys(hold, ports, l, js)
    kk = sum(1 for key in keys if key[0] in ('kappa', 'zeta'))
    out = _hold_combinations(kk, k)
    for kind, i, sign in keys[kk:]:
        out.append([((0, i) if kind == 'eta_real' else (sign, i), 1)])
    return out


def _leaf(l, M, off_xi, off_x, js, combos, other):
    return dict(l=l, M=M, off_xi=off_xi, off_x=np.asarray(off_x, dtype=np.int64), js=list(js), combos=combos,
                other=other)


def _run_leaves(ctx, S, K, check, harmonics, fault, both, LW, holds):


    cell = S.cells['cells'][K]
    J, coupled = int(cell['J']), bool(cell['coupled'])
    n_x = 24 * S.q + 42
    k = holds['k'] if holds else 0
    fields = S.models(K)
    memory = _engine(ctx, K, LW[0])
    capture = _Capture(fault, Fraction(S.a) * S.m, coupled, J)
    other = check['other']
    maps = {l: _identity_maps(J, n_x) for l in LW if l >= 1 and l != other}
    R, out = {}, {}
    capture.install(with_zero=both)
    try:
        if both:
            zero = block_zero.RealBlockZero(S)
            limits = dict(memo_budget=block_leaves.memo_budget(S, K, [0], memory) * 1e9,
                          host_limit=memory['host'] * 1e9, snapshot_host_limit=memory['snapshot'] * 1e9)
            try:
                zero.cell(K, fields, None, limits)
            except CheckFailed as e:
                if str(e) != _CAPTURED:
                    raise
        if maps:
            R, out = block_leaves.task(S, None, K, maps, fields, memory)
        if other is not None and other in LW:
            extra = {other: _identity_maps(J, n_x)}
            leaves = block_leaves.CellLeaves(S, None, K, extra, fields)
            leaves.host_limit, leaves.snapshot_host_limit = memory['host'] * 1e9, memory['snapshot'] * 1e9
            R2, out2 = leaves.run([other], 1, block_leaves.memo_budget(S, K, [other], memory) * 1e9)
            R.update(R2)
            out.update(out2)
    finally:
        capture.restore()

    found = []
    if both:
        zero_ports = columns.column_data(S, K, None)[1]
        for M, index, js, kk in capture.zero:
            combos = _hold_combinations(kk, k) + _block_zero_combinations(zero_ports)
            found.append(_leaf(0, M, index['off_xi'], index['off_x'], js, combos, False))
    js_all = list(range(-J, J + 1))
    for l in LW:
        if l == 0:
            continue
        split = l == other
        xi = [(harmonics[n].W_other if split else harmonics[n].W).shape[0] - n_x for n in js_all]
        if coupled:
            key = tuple(Fraction(S.a) * S.m * (2 * l - n) for n in js_all)
            hits = [x for x in capture.leaves if x[0] == key]
            if len(hits) > 1:
                raise _ProbeError('selftest: block %d was captured twice' % l)
            if not hits:
                raise _ProbeRefusal('leaf failed: block %d: %s' % (l, R.get(l, (None, 'no leaf'))[1]))
            _, M, n_xi, n_cols = hits[0]
            combos = _block_combinations(S, K, l, js_all, k)
            if n_xi != sum(xi) or n_cols != len(combos):
                raise _ProbeRefusal('selftest: block %d: n_xi %d, n_cols %d, expected %d, %d'
                                    % (l, n_xi, n_cols, sum(xi), len(combos)))
            off_xi = np.r_[0, np.cumsum(xi)]
            found.append(_leaf(l, M, off_xi, n_xi + n_x * np.arange(2 * J + 2), js_all, combos, split))
        else:
            if l not in out:
                raise _ProbeRefusal('leaf failed: block %d: %s' % (l, R.get(l, (None, 'no leaf'))[1]))
            for n, (h, _) in zip(js_all, _wait(out[l])):
                combos = _block_combinations(S, K, l, [n], k)
                found.append(_leaf(l, _herm_host(h), None, [0, n_x], [n], combos, split))
    return found, fields




def _probe_check_run(ctx, check, first_block):
    torch.cuda.reset_peak_memory_stats()
    data = ctx.data
    S = leaf_setup_of(ctx, first_block, with_columns=False)
    K = check['cell']
    if K not in S.cells['cells']:
        raise _ProbeUnusable('selftest: the cell %s is not in the cells file' % (K,))
    cell = S.cells['cells'][K]
    J, box = int(cell['J']), tuple(float(y) for y in cell['box'])
    top = S.last_block(K)
    LW = [l for l in range(check['LW'][0], check['LW'][1] + 1) if l <= top]
    if not LW:
        raise _ProbeUnusable('selftest: the window of blocks is empty on the cell')
    FW = [l for l in range(check['FW'][0], check['FW'][1] + 1) if l in LW]
    PW = list(range(check['PW'][0], check['PW'][1] + 1)) if check['PW'] else []
    both = check['LW'][0] == 0
    if both:
        FWp = sorted(set(FW) | {-l for l in FW})
        rows_of = sorted(set(LW) | {-l for l in LW})
    else:
        if not FW or min(FW) <= max(cell['DL'], default=0) / 2:
            raise _ProbeError('selftest: the fields window does not clear half the largest shift')
        FWp, rows_of = FW, LW
    errors = data.errors()
    if not check['bounds']:
        S.eps = _ChargesWithoutRemainder(K, errors['lb'])
    elif check['holds']:
        eps = copy.copy(S.eps)
        eps.bounds = copy.deepcopy(S.eps.bounds)
        for name in ('eb', 'eX', 'xD'):
            eps.bounds['cells'][K].setdefault(name, 0.0)
        S.eps = eps

    fields = S.models(K)
    d = next(iter(fields.values()))['W'].shape[-1] - 1
    P = check['P']
    grid = _Grid(box, max(d, 14) + P + 8)
    e = 1 if check['band'] else 0
    na = list(range(-J - e, J + e + 1))
    H = {n: _Harmonic(grid, n, S.m, P, S, K, abs(n) <= J, check['other'] is not None) for n in na}
    nb = H[0].nb

    gen = torch.Generator().manual_seed(3)
    holds = _random_holds(gen, J) if check['holds'] else None
    ports = None
    if check['ports'] == 'full':
        ports = _full_ports(gen, H, J, PW, check['gp'], nb // 3)
    rem, f_rows = None, 0
    if check['remainder']:
        n0, l0, f = check['remainder']
        f2, X = _remainder_field(gen, n0, l0, f, errors['cells'][K])
        rem, f_rows = (n0, l0, f2, X), f
    elif check['frequency']:
        f_rows = check['frequency']
    if holds is not None or ports is not None:
        S.columns = _ProbeColumns(K, holds, ports)
        S.column_index = columns.ColumnIndex(S)
    hold_data = columns.column_data(S, K, None)[0] if holds is not None else None

    leaves, _ = _run_leaves(ctx, S, K, check, H, check['fault'], both, LW, hold_data)
    torch.cuda.empty_cache()


    k = hold_data['k'] if hold_data else 0
    hold_vars = [('kappa', i) for i in range(k)] + [('zeta', i) for i in range(k)]
    port_vars = set()
    for leaf in leaves:
        for combo in leaf['combos']:
            for var, _ in combo:
                if not isinstance(var[0], str):
                    port_vars.add(var)
                    if both:
                        port_vars.add(_mirror(var))
    variables = hold_vars + sorted(port_vars, key=str)
    pairs = [(n, l) for l in FWp for n in na]
    at = {s: i * nb for i, s in enumerate(pairs)}
    NT = len(pairs) * nb + len(variables)
    var_at = {v: len(pairs) * nb + i for i, v in enumerate(variables)}
    kappa = var_at[('kappa', 0)] if k else None

    def span(key):
        return slice(kappa, kappa + k) if key == 'kappa' else slice(at[key], at[key] + nb)

    true = torch.zeros((NT, NT), dtype=_CX, device=_CARD)
    norm = torch.zeros((NT, NT), dtype=_CX, device=_CARD)
    c, w_0 = S.opt.c_raise, S.opt.w0
    for n, l in pairs:
        w = list(S.weights(K, n, l) if l >= 0 else S.weights(K, -n, -l))
        if c != 0 and abs(l) <= S.opt.l_raise:
            w[0] += c
            w[3] += c * w_0
        block = span((n, l))
        Hn = H[n]
        true[block, block] += sum(float(wi) * Ei for wi, Ei in zip(w, Hn.E))
        norm[block, block] += Hn.E[0] + Hn.E[3]


    rows = {(n, l): {} for l in rows_of for n in range(-J, J + 1)}

    def add_row(target, key, X):
        table = rows[target]
        table[key] = table[key] + X if key in table else X

    am = float(Fraction(S.a) * S.m)
    ea = errors['ea']
    for n, l in pairs:
        if (n, l) in rows:
            Hn = H[n]
            add_row((n, l), (n, l), Hn.R0 + 1j * (am * (2 * l - n)) * Hn.RV)
            if f_rows:
                add_row((n, l), (n, l), 1j * (f_rows * ea * (2 * l - n)) * Hn.RV)


    values = _field_values(grid, fields)
    if rem is not None:
        n0, l0, f2, X = rem
        for alpha, Y in (((n0, l0), X), ((-n0, -l0), {name: _conj(t) for name, t in X.items()})):
            if alpha not in values:
                values[alpha] = dict(W=torch.zeros((3, grid.r.shape[0]), dtype=_CX, device=_CARD),
                                     O=torch.zeros((3, grid.r.shape[0]), dtype=_CX, device=_CARD),
                                     S=torch.zeros((3, 3, grid.r.shape[0]), dtype=_CX, device=_CARD),
                                     G=torch.zeros((3, 3, grid.r.shape[0]), dtype=_CX, device=_CARD))
            F = values[alpha]
            for name in ('W', 'O'):
                F[name] = F[name] + f2 * Y[name].to(_CARD)[:, None]
            for name in ('S', 'G'):
                F[name] = F[name] + f2 * Y[name].to(_CARD)[:, :, None]
            if (n0, l0) == (0, 0):
                break
    FWset = set(FWp)
    for (a0, a1), F in values.items():
        for n in na:
            if n + a0 not in H:
                continue
            Hn, Ht = H[n], H[n + a0]
            om, v = Hn.om, Hn.v
            S_om = torch.einsum('abp,bpc->apc', F['S'], om)
            G_v = torch.einsum('abp,bpc->apc', F['G'], v)

            Y = (_bracket(S_om) - _bracket(G_v)
                 + 0.5 * torch.einsum('kmpc,jmp->kjpc', _bracket(v), F['G']))
            coupling = _qf(Ht.s, Y, grid.wR)
            row = None
            if abs(n + a0) <= J:
                row = _qf(Ht.T, _cross(om, F['W'][:, :, None]) + _cross(F['O'][:, :, None], v), grid.wR)
            for l in FWp:
                if l + a1 in FWset:
                    true[span((n + a0, l + a1)), span((n, l))] += coupling
                if row is not None and (n + a0, l + a1) in rows:
                    add_row((n + a0, l + a1), (n, l), row)


    if hold_data is not None and both:
        zeta = kappa + k
        for part in ('b', 'Xl', 'Xh'):
            for (n, l), A in hold_data[part].items():
                Xv = grid.values(A).permute(1, 2, 0)
                for sign, Xs in ((1, Xv), (-1, _conj(Xv))):
                    if sign < 0 and l <= 0:
                        continue
                    s_n = (sign * n, sign * l)
                    if part == 'b':
                        if s_n in rows:
                            add_row(s_n, 'kappa', _qf(H[s_n[0]].T, Xs, grid.wR))
                    elif s_n in at:
                        X = _qf(Xs, H[s_n[0]].s.reshape(9, -1, nb), grid.wR)
                        first = kappa if part == 'Xl' else zeta
                        true[first:first + k, span(s_n)] += X if part == 'Xl' else 2 * X

    true = (true + true.mH) / 2
    row_factor = float(cell['taufac'])
    for (n, l), table in rows.items():
        tau = binary32(S.row_weight(l) * row_factor)
        for key_a, A in table.items():
            for key_b, B in table.items():
                X = tau * (A.mH @ B)
                true[span(key_a), span(key_b)] += X
                norm[span(key_a), span(key_b)] += X
    rows = values = None


    total = torch.zeros((NT, NT), dtype=_CX, device=_CARD)
    bound = torch.zeros((NT, NT), dtype=torch.float64, device=_CARD)
    pd = torch.zeros(NT, dtype=torch.float64, device=_CARD)
    for leaf in leaves:
        for sg in ((1, -1) if both and leaf['l'] > 0 else (1,)):
            _add_leaf(leaf, sg, H, FWset, at, var_at, total, bound, pd)

    asym = 0.0
    if both:
        perm = torch.empty(NT, dtype=torch.int64)
        for (n, l), i in at.items():
            perm[i:i + nb] = torch.arange(at[-n, -l], at[-n, -l] + nb)
        for v, i in var_at.items():
            perm[i] = var_at[_mirror(v)]
        perm = perm.to(_CARD)
        Y = total[perm][:, perm].conj()
        dA = bound.diagonal()
        scale = torch.sqrt(dA[:, None] * dA[None, :]) + 1e-30 * bound.max()
        asym = float(((Y - total).abs() / scale).max())
        total = (total + Y) / 2
        Y = None


    norm = norm + torch.diag(pd.to(_CX))
    dN = norm.diagonal().real
    dscale = torch.where(dN > 1e-22 * dN.max(), dN.clamp(min=1e-300).rsqrt(), torch.zeros_like(dN))
    e_N, V = torch.linalg.eigh(dscale[:, None] * norm * dscale[None, :])
    kept = e_N > 1e-5 * e_N.max()
    Xb = dscale[:, None].to(_CX) * V[:, kept] / e_N[kept].sqrt()
    norm = V = None
    D = true - (total + total.mH) / 2
    true = total = None
    y, U = torch.linalg.eigh(Xb.mH @ D @ Xb)
    lowest = Xb @ U[:, 0]
    a_v = lowest.abs()
    allowance = float(1e-10 + 4e-16 * (a_v @ bound @ a_v))
    y = y.cpu().numpy()
    passed = bool(y[0] >= -allowance and allowance < 1e-4)
    numbers = dict(cell=list(K), box=list(box), blocks=LW, fields=FW, variables=len(variables),
                   kept=int(kept.sum()), NT=NT, allowance=allowance, lowest=float(y[0]),
                   lowest_three=[float(t) for t in y[:3]], below_1e_6=int((y < 1e-6).sum()),
                   below_1e_3=int((y < 1e-3).sum()), highest=float(y[-1]), asym=asym,
                   card_gb=torch.cuda.max_memory_allocated() / 1e9,
                   window=dict(LW=LW, FW=FW, PW=PW))
    return passed, 'probe %s, lowest %.6e' % ('PASS' if passed else 'FAIL', y[0]), numbers


def _add_leaf(leaf, sg, H, FWset, at, var_at, total, bound, pd):


    M = leaf['M'].to(_CARD)
    if sg < 0:
        M = M.conj()
    l, off_xi, off_x, js = leaf['l'], leaf['off_xi'], leaf['off_x'], leaf['js']
    own = [i for i in range(len(off_x) - 1) if off_x[i + 1] > off_x[i]]
    if len(own) != len(js) or len(M) != off_x[-1] + len(leaf['combos']):
        raise _ProbeRefusal('selftest: the index of a leaf of block %d does not match its size' % l)
    pieces, entries = [], []
    for i, n in zip(own, js):
        pair = (sg * n, sg * l)
        if sg * l not in FWset:
            continue
        Hn = H[sg * n]
        W = Hn.W_other if leaf['other'] else Hn.W
        n_xi = W.shape[0] - Hn.n_x
        if int(off_x[i + 1] - off_x[i]) != Hn.n_x or (
                off_xi is not None and int(off_xi[i + 1] - off_xi[i]) != n_xi):
            raise _ProbeRefusal('selftest: the index of a leaf of block %d does not match W' % l)
        if off_xi is not None:
            pieces.append((int(off_xi[i]), at[pair], W[:n_xi]))
        pieces.append((int(off_x[i]), at[pair], W[n_xi:]))
    diag = M.diagonal().abs().real
    for r, combo in enumerate(leaf['combos']):
        for var, coefficient in combo:
            entries.append((int(off_x[-1]) + r, var_at[_mirror(var) if sg < 0 else var], coefficient))
    column_indices = sorted({c0 + t for _, c0, X in pieces for t in range(X.shape[1])} | {j for _, j, _ in entries})
    if not column_indices:
        return
    local = {c0: i for i, c0 in enumerate(column_indices)}
    Ws = torch.zeros((len(M), len(column_indices)), dtype=_CX, device=_CARD)
    for r0, c0, X in pieces:
        Ws[r0:r0 + X.shape[0], local[c0]:local[c0] + X.shape[1]] = X
    if entries:
        rows_e = torch.as_tensor([row for row, _, _ in entries], dtype=torch.long, device=_CARD)
        vars_e = torch.as_tensor([j for _, j, _ in entries], dtype=torch.long, device=_CARD)
        local_e = torch.as_tensor([local[j] for _, j, _ in entries], dtype=torch.long, device=_CARD)
        values_e = torch.as_tensor([complex(c) for _, _, c in entries], dtype=_CX, device=_CARD)
        Ws.index_put_((rows_e, local_e), values_e, accumulate=True)
        pd.index_put_((vars_e,), diag[rows_e], accumulate=True)
    index = torch.as_tensor(column_indices, dtype=torch.long, device=_CARD)
    grid = (index[:, None], index[None, :])
    total.index_put_(grid, Ws.mH @ M @ Ws, accumulate=True)
    Wa = Ws.abs()
    bound.index_put_(grid, Wa.transpose(0, 1) @ M.abs() @ Wa, accumulate=True)




def _batch_check_run(ctx, check, first_block):
    torch.cuda.reset_peak_memory_stats()
    S = leaf_setup_of(ctx, first_block, with_columns=False)
    K = check['cell']
    if K not in S.cells['cells']:
        raise _ProbeUnusable('selftest: the cell %s is not in the cells file' % (K,))
    cell = S.cells['cells'][K]
    J, coupled, box = int(cell['J']), bool(cell['coupled']), tuple(float(y) for y in cell['box'])
    top = S.last_block(K)
    LW = [l for l in range(check['LW'][0], check['LW'][1] + 1) if l <= top]
    L1 = [l for l in LW if l >= 1]
    if not L1:
        raise _ProbeUnusable('selftest: the window of blocks is empty on the cell')
    PW = list(range(check['PW'][0], check['PW'][1] + 1)) if check['PW'] else []
    if check['holds']:
        eps = copy.copy(S.eps)
        eps.bounds = copy.deepcopy(S.eps.bounds)
        for name in ('eb', 'eX', 'xD'):
            eps.bounds['cells'][K].setdefault(name, 0.0)
        S.eps = eps
    gen = torch.Generator().manual_seed(3)
    holds = _random_holds(gen, J) if check['holds'] else None
    ports = _random_ports(gen, S, K, box, J, PW) if check['ports'] == 'random' else None
    if holds is not None or ports is not None:
        S.columns = _ProbeColumns(K, holds, ports)
        S.column_index = columns.ColumnIndex(S)
    fields = S.models(K)
    memory = _engine(ctx, K, LW[0])
    n_x = 24 * S.q + 42
    maps = {l: _identity_maps(J, n_x) for l in L1}
    capture = _Capture(None, Fraction(S.a) * S.m, coupled, J)
    capture.install(with_zero=False)
    try:
        R, out = block_leaves.task(S, None, K, maps, fields, memory)
        classes = capture.calls
        batch = {}
        for key, M, _, _ in capture.leaves:
            if key in batch:
                raise _ProbeError('selftest: two leaves of the batch have one key')
            batch[key] = M
        pairs = {}
        agree = None if coupled else True
        for l in L1:
            capture.leaves = []
            R2, out2 = block_leaves.task(S, None, K, {l: maps[l]}, fields, memory)
            if coupled:
                for key, M, _, _ in capture.leaves:
                    if key not in batch:
                        raise _ProbeError('selftest: block %d has no leaf in the batch' % l)
                    pairs.setdefault(l, []).append((batch[key], M))
            elif l in out and l in out2:
                if R[l][1] != R2[l][1]:
                    raise _ProbeError('selftest: block %d has another tag alone' % l)
                agree = agree and R[l][2]['M'] == R2[l][2]['M'] and R[l][2]['K0'] == R2[l][2]['K0']
                pairs[l] = [(_herm_host(a[0]), _herm_host(b[0])) for a, b in zip(_wait(out[l]), _wait(out2[l]))]
    finally:
        capture.restore()
    if not pairs:
        raise _ProbeError('selftest: no block gives a leaf both in the batch and alone')
    largest, lowest = {}, {}
    for l, found in pairs.items():
        for a, b in found:
            a, b = a.to(_CARD), b.to(_CARD)
            d = b.diagonal().abs().sqrt()
            sc = (b - a) / (d[:, None] * d[None, :] + 1e-30 * d.max() ** 2)
            largest[l] = max(largest.get(l, 0.0), float(sc.abs().max()))
            lowest[l] = min(lowest.get(l, np.inf), float(torch.linalg.eigvalsh(sc)[0]))
    l_w = max(largest, key=largest.get)
    l_lo = min(lowest, key=lowest.get)
    passed = lowest[l_lo] > -1e-8
    numbers = dict(cell=list(K), classes=classes, largest=largest[l_w], largest_block=l_w,
                   blocks_above=[l for l in sorted(largest) if largest[l] > 1e-8], lowest=lowest[l_lo],
                   lowest_block=l_lo, keys_agree=agree, allowance=1e-8,
                   card_gb=torch.cuda.max_memory_allocated() / 1e9,
                   window=dict(LW=LW, FW=None, PW=PW))
    return passed, 'batch %s, lowest %.6e' % ('PASS' if passed else 'FAIL', lowest[l_lo]), numbers




def _block_of_other_options(ctx):

    key = ctx.data.root
    if key not in _CACHE_PART2:
        runs = _option_sets(ctx)
        _CACHE_PART2[key] = runs[1] if len(runs) > 1 else None
    if _CACHE_PART2[key] is None:
        raise _ProbeUnusable('selftest: every block has the options of block 0')
    return _CACHE_PART2[key]


def _settings_of_leaf_workers():

    saved = (torch.get_num_threads(), torch.are_deterministic_algorithms_enabled(),
             torch.is_deterministic_algorithms_warn_only_enabled(),
             torch.utils.deterministic.fill_uninitialized_memory, torch.backends.cuda.matmul.allow_tf32,
             torch.get_float32_matmul_precision())
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    torch.utils.deterministic.fill_uninitialized_memory = False
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.set_float32_matmul_precision('highest')
    return saved


def _restore_settings(saved):
    threads, deterministic, warn_only, fill, tf32, precision = saved
    torch.set_num_threads(threads)
    torch.use_deterministic_algorithms(deterministic, warn_only=warn_only)
    torch.utils.deterministic.fill_uninitialized_memory = fill
    torch.backends.cuda.matmul.allow_tf32 = tf32
    torch.set_float32_matmul_precision(precision)


def run_part2(ctx, label):
    name, options = label[:-2], label[-1]
    check = _PROBE_CHECKS[name]
    fault = name.startswith('f')
    result = dict(label=label, part=2, kind='fault' if fault else 'base', expected='refused' if fault else 'pass',
                  outcome='error', message='', numbers={}, blocks=[])
    saved = None
    try:
        saved = _settings_of_leaf_workers()
        overrides = [os.environ.get(name, '0') for name in ('NVIDIA_TF32_OVERRIDE', 'TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')]
        require(overrides == ['0', '0'] and not torch.backends.cuda.matmul.allow_tf32
                and torch.get_float32_matmul_precision() == 'highest', 'selftest: float32 products are exact')
        first_block = 0 if options == 'm' else _block_of_other_options(ctx)
        result['blocks'] = [first_block]
        run = _batch_check_run if check['batch'] else _probe_check_run
        passed, message, numbers = run(ctx, check, first_block)
        result['numbers'] = numbers
        result['message'] = message
        if fault:
            result['outcome'] = 'accepted' if passed else 'refused'
        else:
            result['outcome'] = 'pass' if passed else 'fail'
    except _ProbeUnusable as e:
        result['outcome'], result['message'] = ('error' if fault else 'fail'), str(e)
    except (_ProbeRefusal, CheckFailed, ArithmeticFault) as e:
        if isinstance(e, CheckFailed) and str(e) == _CAPTURED:
            result['outcome'], result['message'] = 'error', 'a captured leaf escaped'
        else:
            result['outcome'], result['message'] = ('refused-other' if fault else 'fail'), str(e)
    except Exception as e:
        result['outcome'], result['message'] = 'error', '%s: %s' % (type(e).__name__, e)
    finally:
        if saved is not None:
            _restore_settings(saved)
    return result














ZERO_CELLS = ((14, 2, 9), (14, 3, 0), (15, 1, 0), (15, 0, 0), (10, 7, 10), (14, 5, 18))
SCHUR_CELLS = ((14, 2, 9), (14, 3, 0), (14, 4, 16), (14, 5, 18), (15, 1, 0), (11, 8, 15), (12, 7, 0), (14, 5, 0))
ZERO_BLOCKS = (0, 1, 2)
SCHUR_BLOCK = 50


def _schur_block(first):




    return SCHUR_BLOCK if first == 0 else max(SCHUR_BLOCK, first)
BOUND = 1e-7
SEED = 5
FORCES = 3
HOLD_WIDTHS = (('b', 3), ('Xl', 9), ('Xh', 9))
PORT_COLUMNS = 4
NA_ALLOWED_PART3 = frozenset()


def labels_part3(ctx):

    return [f'{kind}-{i + 1}-{tier}' for tier in _tiers_of(ctx)
            for kind, cells in (('zero', ZERO_CELLS), ('schur', SCHUR_CELLS)) for i in range(len(cells))]


def _check_of(label):

    kind, number, tier = label.split('-')
    cells = ZERO_CELLS if kind == 'zero' else SCHUR_CELLS
    return kind, cells[int(number) - 1], tier


def _setup_block(ctx, tier):


    if tier == 'm':
        return 0
    try:
        return _block_of_other_options(ctx)
    except _ProbeUnusable as e:
        raise CheckFailed(str(e))


@contextlib.contextmanager
def _leaf_worker_settings():

    import torch
    import torch.utils.deterministic
    saved = (torch.get_num_threads(), torch.are_deterministic_algorithms_enabled(),
             torch.is_deterministic_algorithms_warn_only_enabled(), torch.utils.deterministic.fill_uninitialized_memory)
    try:
        torch.set_num_threads(1)
        torch.use_deterministic_algorithms(True)
        torch.utils.deterministic.fill_uninitialized_memory = False
        exact = (('reduced-precision products are off', not torch.backends.cuda.matmul.allow_tf32),
                 ('the float32 product precision is the highest', torch.get_float32_matmul_precision() == 'highest'),
                 ('no driver override', os.environ.get('NVIDIA_TF32_OVERRIDE', '0') == '0'),
                 ('no library override', os.environ.get('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE', '0') == '0'))
        failed = [name for name, ok in exact if not ok]
        require(not failed, 'float32 products are exact; failed: ' + ', '.join(failed))
        yield
    finally:
        threads, deterministic, warn_only, fill = saved
        torch.set_num_threads(threads)
        torch.use_deterministic_algorithms(deterministic, warn_only=warn_only)
        torch.utils.deterministic.fill_uninitialized_memory = fill


def run_part3(ctx, label):


    from nsorbit.arith.residue_product import ArithmeticFault
    result = dict(label=label, part=3, kind='base', expected='pass', outcome='error', message='',
                  numbers={}, blocks=[])
    try:
        kind, cell, tier = _check_of(label)
        check = _zero_check if kind == 'zero' else _schur_check
        with _leaf_worker_settings():
            first = _setup_block(ctx, tier)
            result['blocks'] = [first] if tier == 'm' else sorted({first, _schur_block(first)})
            numbers = check(ctx, cell, first)
        result['numbers'] = numbers
        e = numbers['e']
        passed = math.isfinite(e) and e < BOUND
        result.update(outcome='pass' if passed else 'fail', message='e = %.3e' % e)
    except (CheckFailed, ArithmeticFault) as error:
        result.update(outcome='fail', message=str(error))
    except Exception as error:
        result.update(outcome='error', message='%s: %s' % (type(error).__name__, error))
    finally:
        _free_card()
    return result


def _free_card():
    import gc
    import torch
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()




def _herm(t):

    import torch
    return torch.tril(t) + torch.tril(t, -1).mH


def _schur(M, k):

    import torch
    d = torch.abs(torch.diagonal(M)).clamp(min=1e-300).rsqrt()
    A = (M * d[:, None]) * d[None, :]
    try:
        S = A[k:, k:] - (A[k:, :k] @ torch.linalg.solve(A[:k, :k], A[:k, k:]))
    except torch.linalg.LinAlgError as error:
        raise CheckFailed('the float Schur complement: %s' % error)
    return (S / d[k:, None]) / d[None, k:]


def _scaled_difference(R, H, floor):

    import torch
    a = torch.abs(torch.diagonal(R))
    if floor:
        a = a.clamp(min=1e-30 * float(torch.abs(R).max()))
    s = a.rsqrt()
    return float(torch.abs(((R - H) * s[:, None]) * s[None, :]).max())


def _real_on_card(T):
    import torch
    return torch.as_tensor(np.asarray(T, dtype=np.float64)).cuda()


def _pairs(entry):

    if isinstance(entry, tuple):
        parts, events = entry
        for event in events:
            event.synchronize()
        return [(h, lo) if z is None else (h[z], lo[z]) for h, lo, z in parts]
    return list(entry)


def _has_ball_map(ball_maps):
    values = ball_maps.values() if isinstance(ball_maps, dict) else ball_maps
    return any(B is not None for B in values)


def _range_engine(ctx, l, c):

    for r in ctx.data.leaf_ranges():
        if r['first'] <= l <= r['last'] and (r['cells'] is None or c in r['cells']):
            return r['engine']
    raise CheckFailed('a leaf range holds block %d and the cell %s' % (l, c))




def _schur_check(ctx, c, first):

    import torch
    from nsorbit.arith import front
    from nsorbit.cells.block_leaves import task
    from nsorbit.cells.leaf_setup import leaf_setup_of
    from nsorbit.cells.skeleton import block_numbering
    l = _schur_block(first)
    S = leaf_setup_of(ctx, first, with_columns=False)
    cells = S.cells['cells']
    require(c in cells, 'the cell of the check is in the mesh')
    require(cells[c]['coupled'], 'the cell of the check is coupled')
    require(S.last_block(c) >= l, 'the cell of the check is active at block %d' % l)
    numbering = block_numbering(S, l)
    float_maps, ball_maps = numbering[1][c], numbering[2][c]
    J = cells[c]['J']
    seen = []
    eliminate = front.eliminate_front

    def eliminate_with_copy(h, lo, k, *args, **kwargs):

        seen.append((_herm(h), int(k)))
        return eliminate(h, lo, k, *args, **kwargs)

    front.eliminate_front = eliminate_with_copy
    try:
        made, out = task(S, None, c, {l: (float_maps, ball_maps)}, S.models(c), _range_engine(ctx, l, c))
    finally:
        front.eliminate_front = eliminate
    require(made[l][0] is not None, made[l][1])
    require(len(seen) == 1, 'one elimination expected')
    h = _pairs(out[l])[0][0].cuda()
    M, k = seen.pop()
    Sxi = _schur(M, k)
    maps = [float_maps[abs(j)] for j in range(-J, J + 1)]
    n_cols = len(M) - k - sum(np.asarray(T).shape[0] for T in maps)
    del M
    require(n_cols == 0, 'the form of the leaf has no columns')
    T = torch.block_diag(*[_real_on_card(T) for T in maps]).to(torch.complex128)
    R = (T.mT @ Sxi) @ T
    e = _scaled_difference(R, _herm(h), floor=False)
    return dict(e=e, J=int(J), coupled=True, hanging=_has_ball_map(ball_maps), tested_blocks=[l], n=int(R.shape[0]))




def _zero_check(ctx, c, first):

    import torch
    from nsorbit.cells import block_zero
    from nsorbit.cells.block_leaves import BlockRange, task
    from nsorbit.cells.columns import ColumnIndex
    from nsorbit.cells.leaf_setup import leaf_setup_of
    require(all(x in ctx.data.cells()['cells'] for x in ZERO_CELLS), 'the cells of the block 0 check are in the mesh')
    S = leaf_setup_of(ctx, first, with_columns=False)
    cells = S.cells['cells']
    holds, ports = _random_columns(S)[c]
    S.eps = copy.copy(S.eps)
    S.eps.bounds = copy.deepcopy(S.eps.bounds)
    for key in ('eb', 'eX', 'xD'):
        S.eps.bounds['cells'][c].setdefault(key, 0.0)
    S.columns = RandomColumns(c, holds, ports)
    S.column_index = ColumnIndex(S)
    rng = BlockRange(S, list(ZERO_BLOCKS))
    zero = rng.zero
    forms, failures = [], []
    assemble = block_zero.cell_form

    def assemble_with_reference(ar, box, m, modes, band, fields, opt, hold_cols=None, info=None, groups=None,
                                ports=None):

        try:
            copied = None if ports is None else dict(ports, w=dict(ports['w']), u=dict(ports['u']))
            M, index = assemble(_float_backend(), box, m, modes, band, fields, dict(opt, memo=None),
                                hold_cols=hold_cols, info={}, groups=groups, ports=copied)
            forms.append((M, index, [x['n'] for x in modes if x['l'] == 0]))
        except Exception as error:
            failures.append(error)
        return assemble(ar, box, m, modes, band, fields, opt, hold_cols=hold_cols, info=info, groups=groups,
                        ports=ports)

    block_zero.cell_form = assemble_with_reference
    try:
        made, out = task(S, zero, c, {l: rng.maps(l)(c) for l in ZERO_BLOCKS}, S.models(c), _range_engine(ctx, 0, c))
    finally:
        block_zero.cell_form = assemble
    if failures:
        error = failures[0]
        text = 'the float form: %s: %s' % (type(error).__name__, error)
        raise CheckFailed(text) if isinstance(error, (CheckFailed, torch.linalg.LinAlgError)) else RuntimeError(text)
    require(made[0][0] is not None, made[0][1])
    keys = [key for owner, key, _ in zero.leaves if owner == c]
    pairs = _pairs(out[0])
    require(0 < len(pairs) == len(keys), 'one real leaf of block 0 for each key of the cell')
    values = []
    for key, (h, _) in zip(keys, pairs):
        entry = zero.layout[(c, key)]
        n = entry['n']
        R = torch.zeros((n, n), dtype=torch.float64, device='cuda')
        for M, index, js in forms:
            if key == (0,) or abs(js[0]) == key[1]:
                nc = int(index['n_x']) - int(index['off_x'][-1])
                P = _real_to_complex(zero.maps[0][c], entry['pos'], js, nc, n)
                R = R + torch.real((P.mH @ _schur(M, int(index['n_xi']))) @ P)
        values.append(_scaled_difference(R, _herm(h.cuda()), floor=True))
    cell = cells[c]
    return dict(e=float(np.max(values)), J=int(cell['J']), coupled=bool(cell['coupled']),
                hanging=_has_ball_map(zero.maps[1][c]), tested_blocks=list(ZERO_BLOCKS), leaves=len(keys))


def _float_backend():
    from nsorbit.arith.backends import FloatBackend
    return FloatBackend()


def _real_to_complex(float_maps, pos, js, nc, n):



    import torch
    blocks = []
    for j in js:
        T = torch.as_tensor(np.asarray(float_maps[abs(j)], dtype=np.float64)).to(torch.complex128).cuda()
        Y = np.zeros((T.shape[1], n), dtype=np.complex128)
        for part, weight in ((0, 1), (1, 1j if j >= 0 else -1j)):
            a = pos.get((abs(j), 0, 'x', part))
            if a is not None:
                rows = np.nonzero(a >= 0)[0]
                Y[rows, a[rows]] = weight
        blocks.append(T @ torch.as_tensor(Y).cuda())
    if nc > 0:
        columns = np.asarray(pos['c'])
        Y = np.zeros((nc, n), dtype=np.complex128)
        Y[np.arange(nc), columns[len(columns) - nc:]] = 1
        blocks.append(torch.as_tensor(Y).cuda())
    return torch.cat(blocks)




def _deep_trees():

    from nsorbit.count.tree_stage import RECURSION_DEPTH
    sys.setrecursionlimit(max(sys.getrecursionlimit(), RECURSION_DEPTH))


class RandomColumns:




    port_sets = ()

    def __init__(self, c, holds, ports):
        self.c, self._holds, self._ports = c, holds, ports

    def cells_of(self, name):
        return set()

    def holds(self, K):
        return self._holds if K == self.c else None

    def hold_keys(self, K):
        if K != self.c:
            return None
        return dict(k=self._holds['k'], **{part: dict.fromkeys(self._holds[part]) for part, _ in HOLD_WIDTHS})

    def port_folders(self, K):
        if K == self.c:
            yield self._ports

    def port_ids(self, K):
        if K == self.c:
            yield dict(ids=self._ports['ids'],
                       **{kind: {s: (None, at) for s, (_, at) in self._ports[kind].items()} for kind in ('w', 'u')})


def _random_columns(S):

    import torch
    g = torch.Generator().manual_seed(SEED)
    return {c: (_random_block_holds(S, c, g), _random_block_ports(S, c, g)) for c in ZERO_CELLS}


def _random_block_holds(S, c, g):


    import torch
    J = S.cells['cells'][c]['J']
    top = min(1, J)
    D = torch.tensor([[0.5 ** (a + b) for b in range(9)] for a in range(9)], dtype=torch.float64)
    holds = dict(k=FORCES)
    for part, width in HOLD_WIDTHS:
        members = {}
        for l in ZERO_BLOCKS:
            for j in range(-top, top + 1):
                members[(j, l)] = torch.randn((FORCES, width, 9, 9), dtype=torch.complex128, generator=g) * D * 0.1
        for j in range(1, top + 1):
            members[(-j, 0)] = members[(j, 0)].conj().resolve_conj()
        members[(0, 0)] = torch.real(members[(0, 0)]).to(torch.complex128)
        holds[part] = members
    return holds


def _random_block_ports(S, c, g):



    import torch
    from nsorbit.cells.cell_geometry import geometry
    cell = S.cells['cells'][c]
    J, box = cell['J'], cell['box']
    ids = [('R', 0), ('R', 1)] + [(l, kind, i) + tuple(c) for l in ZERO_BLOCKS for kind in ('w', 'u') for i in (0, 1)]
    ports = dict(ids=ids, w={}, u={})
    for l in ZERO_BLOCKS:
        for j in range(J, -J - 1, -1):
            geo = geometry(_float_backend(), box, j * S.m, S.q, S.Q_of[c])
            w = torch.randn((geo.n_vars, PORT_COLUMNS), dtype=torch.complex128, generator=g)
            w = ((w * (torch.abs(torch.diagonal(geo.E)).cpu() + 1e-3).rsqrt()[:, None]) * 0.1)[geo.n_y:]
            u = torch.randn((geo.rows['Gamma'].shape[0], PORT_COLUMNS), dtype=torch.complex128, generator=g) * 0.3
            for kind, X in (('w', w), ('u', u)):
                if l == 0 and j == 0:
                    X = torch.real(X).to(torch.complex128)
                elif l == 0 and j < 0:
                    X = ports[kind][(-j, 0)][0].conj().resolve_conj()
                at = np.array([0, 1, ids.index((l, kind, 0) + tuple(c)), ids.index((l, kind, 1) + tuple(c))],
                              dtype=np.int64)
                ports[kind][(j, l)] = (X, at)
    return ports








_CACHE_PART4 = {}


NA_ALLOWED_PART4 = frozenset()


class _NothingToChange(Exception):
    pass





def _assembled_index(ctx, folder, workers):

    l_star = int(ctx.params["l_star"])
    setup = leaf_setup_of(ctx, 0)
    _deep_trees()
    blocks = _blocks(ctx)
    cfg = {
        "work": folder,
        "L": l_star,
        "group_bounds": GROUP_BOUNDS,
        "real_roots": {0: blocks[0]["root"]},
        "block_roots": {l: blocks[l]["root"] for l in range(1, l_star + 1)},
        "global_leaf": ctx.store.checked("global_leaf", "all", "global_leaf.npz"),
        "credits": ctx.store.checked("plane_patches", None, "credits.npz"),
        "delta": SHIFT,
    }
    last_front = sweep_phase(cfg, "table")
    cells = {K: dict(v, shifts=v.get("DL")) for K, v in setup.cells["cells"].items()}

    def numbering_of(a):
        return block_numbering(setup, a, gauges=True)

    skeletons, surrogate = book_tables(
        numbering_of,
        setup.last_block,
        cells,
        dict(setup.Q_of),
        setup.q,
        setup.m,
        setup.cells.get("Lmax"),
        setup.cells["H0"],
        l_star,
        ctx.data,
        workers=workers,
    )
    labels = [
        _decoded(ctx.store.get("weights", "all", "pointwise_entries")[1]),
        _decoded(ctx.store.get("exterior", "all", "labels")[1]),
    ]
    patches = ctx.store.summary("plane_patches")
    plane_credit = {
        "summary": _decoded(ctx.store.get("exterior", "all", "plane_credit_rows")[1]),
        "spec": _decoded(patches["spec"]),
        "segments": _decoded(patches["segments"]),
    }
    tables = {
        "skeletons": skeletons,
        "surrogate": surrogate,
        "final": last_front,
        "plane_credit": plane_credit,
        "label_summaries": labels,
    }
    return index_of_run(
        _common(ctx, setup), blocks, {l: _inputs(ctx, l) for l in blocks}, tables
    )


def _checked_state(index):


    state = IndexState(index)
    for name, method in SKELETON_CHECKS:
        status, reason = run_check(_skeleton_test(state, method, name == "data shared"))
        if status != "passed":
            return state, f"{name}: {status}: {reason}"
    for name, method in INDEX_CHECKS:
        status, reason = run_check(getattr(state, method))
        if status != "passed":
            return state, f"{name}: {status}: {reason}"
    return state, None


def _entry_with_book(index, state):


    for key, entry in index["summaries"].items():
        book = entry.get("book")
        if book is not None and book.get("beta") and state.shifts.get(key[0]):
            return key
    return None


def _prepared(ctx):

    if "setup" not in _CACHE_PART4:
        folder = os.path.join(ctx.store.open_dir(), "tables")
        os.makedirs(folder, exist_ok=True)
        workers = min(8, os.cpu_count() or 1)
        try:
            index = _assembled_index(ctx, folder, workers)
        finally:
            shutil.rmtree(folder, ignore_errors=True)
        state, unchanged = _checked_state(index)
        blocks = index["blocks"]
        _CACHE_PART4["setup"] = {
            "index": index,
            "state": state,
            "unchanged": unchanged,
            "L1": min(blocks) if blocks else None,
            "Lmax": max(blocks) if blocks else None,
            "E": None if unchanged else _entry_with_book(index, state),
        }
    return _CACHE_PART4["setup"]





def _put(container, key, value):

    old = container[key]
    container[key] = value

    def undo():
        container[key] = old

    return undo


def _without(mapping, key):

    items = list(mapping.items())
    del mapping[key]

    def undo():
        mapping.clear()
        mapping.update(items)

    return undo


def _like(old, items):

    if isinstance(old, np.ndarray):
        return np.array(items, dtype=old.dtype)
    return tuple(items) if isinstance(old, tuple) else list(items)


def _first_key(mapping, what):
    if not mapping:
        raise _NothingToChange(f"{what} is empty")
    return next(iter(mapping))


def _first_changed(mapping, what, change):

    k = _first_key(mapping, what)
    new = dict(mapping)
    new[k] = change(mapping[k])
    return new


def _needs(s, name):
    if s[name] is None:
        if name == "E":
            raise _NothingToChange(
                "no entry has a book with beta and a cell with a shift"
            )
        raise _NothingToChange("no complex block")
    return s[name]


def _book(s):
    return s["index"]["summaries"][_needs(s, "E")]["book"]


def _entry(s):
    return s["index"]["summaries"][_needs(s, "E")]


def _sibling_entry(s):

    E = _needs(s, "E")
    if not any(key[0] == E[0] and key != E for key in s["index"]["summaries"]):
        raise _NothingToChange(f"cell {E[0]} has one entry only")
    return s["index"]["summaries"][E]


def _complex_block(s, part):
    return s["index"]["blocks"][_needs(s, "L1")][part]


def _plane_of(s):

    at = s["state"].at(_needs(s, "L1"))
    return at["n"], at["on_plane"]


def _leaf_layout_changed(s, change):
    block0 = s["index"]["block0"]
    layout = block0["leaf_layout"]
    return _put(
        block0,
        "leaf_layout",
        _first_changed(layout, "leaf layout", lambda v: change(dict(v))),
    )


def _final_rows(s):

    rows = s["index"]["final"]["keys"]
    if len(rows) == 0:
        raise _NothingToChange("no rows of final ids")
    return rows


def _with_row(rows, i, row):
    new = list(rows)
    new[i] = row
    return _like(rows, new)


def _first_paired_row(rows):

    count = Counter(r[3] for r in rows)
    for i, r in enumerate(rows):
        if r[3] >= 0 and count[r[3]] == 2:
            return i
    raise _NothingToChange("no final id occurs twice")


def _first_kept_below_n(kept, n):
    for i, g in enumerate(kept):
        if g < n:
            return i
    raise _NothingToChange(f"no kept id below n = {n}")





def _beta_doubled(s):
    book = _book(s)
    beta = book["beta"]
    if Fraction(beta[_first_key(beta, "beta")]) == 0:
        raise _NothingToChange("the first beta is zero")
    return _put(book, "beta", _first_changed(beta, "beta", lambda v: str(2 * Fraction(v))))


def _own_share_one(s):
    return _put(_book(s), "own_share", "1")


def _tau_huge(s):
    book = _book(s)
    return _put(book, "tau", _first_changed(book["tau"], "tau", lambda v: "100000"))


def _band_mode_dropped(s):
    book = _book(s)
    modes = book["band_modes"]
    if not modes:
        raise _NothingToChange("no band modes")
    return _put(book, "band_modes", list(modes[1:]))


def _closing_key_changed(s):
    for entry in s["index"]["summaries"].values():
        closings = entry.get("closings")
        if closings:
            return _put(
                entry,
                "closings",
                _first_changed(closings, "closings", lambda v: "x" + str(v)),
            )
    raise _NothingToChange("no entry has closings")


def _w_alpha_times_40(s):
    book = _book(s)
    w = book["w_alpha"]
    if not w:
        raise _NothingToChange("w_alpha is empty")



    largest = max(w[0], key=lambda a: Fraction(w[0][a]))
    first = dict(w[0])
    first[largest] = str(Fraction(w[0][largest]) * 40)
    return _put(book, "w_alpha", [first] + list(w[1:]))


def _leaf_ids_changed(s):
    leaves = _complex_block(s, "leaves")
    if not leaves:
        raise _NothingToChange("block L1 has no leaves")
    K, k, ids = leaves[0]
    if len(ids) < 2 or ids[0] == ids[1]:
        raise _NothingToChange("the first leaf of block L1 has fewer than two distinct leading ids")


    new_ids = list(ids)
    new_ids[0] = new_ids[1]
    leaf = _like(leaves[0], (K, k, _like(ids, new_ids)))
    return _put(s["index"]["blocks"][s["L1"]], "leaves", [leaf] + list(leaves[1:]))


def _kept_order_swapped(s):
    kept = _complex_block(s, "kept")
    if len(kept) < 2:
        raise _NothingToChange("block L1 keeps fewer than two ids")
    new = list(kept)
    new[0], new[1] = new[1], new[0]
    return _put(s["index"]["blocks"][s["L1"]], "kept", _like(kept, new))


def _block0_kept_short(s):
    block0 = s["index"]["block0"]
    kept = block0["kept"]
    if len(kept) == 0:
        raise _NothingToChange("block 0 keeps no ids")
    return _put(block0, "kept", _like(kept, kept[:-1]))


def _sign_flipped(s):
    rows = _final_rows(s)
    i = _first_paired_row(rows)
    r = rows[i]
    row = _like(r, (*r[:4], -r[4], *r[5:]))
    return _put(s["index"]["final"], "keys", _with_row(rows, i, row))


def _cell_J_changed(s):
    cells = s["index"]["cells"]
    cell = cells[min(cells)] if cells else None
    if cell is None:
        raise _NothingToChange("no cells")
    return _put(cell, "J", cell["J"] + 1)


def _harmonic_unpaired(s):
    surrogate = s["index"]["surrogate"]
    cells = surrogate["cells"]
    pairs = cells.items() if isinstance(cells, dict) else enumerate(cells)
    for where, cell in pairs:
        if len(cell["harmonics"]) > 1:
            changed = dict(cell)
            changed["harmonics"] = list(cell["harmonics"]) + [(97, 0)]
            new_cells = dict(cells) if isinstance(cells, dict) else list(cells)
            new_cells[where] = changed
            new = dict(surrogate)
            new["cells"] = new_cells
            return _put(s["index"], "surrogate", new)
    raise _NothingToChange("no cell has two harmonics")


def _block0_count_changed(s):
    block0 = s["index"]["block0"]
    return _put(block0, "gid_count", block0["gid_count"] + 1)


def _leaf_without_layout(s):
    block0 = s["index"]["block0"]
    layout = block0["leaf_layout"]
    k = _first_key(layout, "leaf layout")
    return _put(block0, "leaf_layout", {a: v for a, v in layout.items() if a != k})


def _leaf_size_changed(s):
    def change(leaf):
        leaf["size"] = leaf["size"] + 1
        return leaf

    return _leaf_layout_changed(s, change)


def _first_cut_moved(s):
    def change(leaf):
        cuts = leaf["cuts"]
        if not cuts:
            raise _NothingToChange("the first leaf has no cuts")
        first = cuts[0]
        leaf["cuts"] = [_like(first, (1, *first[1:]))] + list(cuts[1:])
        return leaf

    return _leaf_layout_changed(s, change)


def _free_count_changed(s):
    def change(leaf):
        leaf["free"] = leaf["free"] + 1
        return leaf

    return _leaf_layout_changed(s, change)


def _kappa_kind_changed(s):
    block0 = s["index"]["block0"]
    groups = block0["column_groups"]
    other = {"free": "slaved", "slaved": "free"}
    if not any(g[0] == "kappa" for g in groups):
        raise _NothingToChange("no kappa group")
    new = [
        _like(g, (g[0], other.get(g[1], g[1]), *g[2:])) if g[0] == "kappa" else g
        for g in groups
    ]
    return _put(block0, "column_groups", new)


def _last_block_missing(s):
    return _without(s["index"]["blocks"], _needs(s, "Lmax"))


def _raise_above_c(s):
    block = s["index"]["blocks"][_needs(s, "L1")]
    options = dict(block["options"])
    options["c_raise"] = "1"
    return _put(block, "options", options)


def _off_plane_kept(s):
    kept = _complex_block(s, "kept")
    n, on_plane = _plane_of(s)
    for g in range(n):
        if not on_plane[g]:
            return _put(s["index"]["blocks"][s["L1"]], "kept", _like(kept, (*kept, g)))
    raise _NothingToChange(f"every id below n = {n} of block L1 is on the plane")


def _entry_missing(s):
    entries = s["index"]["summaries"]
    return _without(entries, _first_key(entries, "the list of entries"))


def _book_J_changed(s):
    book = _book(s)
    return _put(book, "J", book["J"] + 1)


def _Q_changed(s):
    entry = _entry(s)
    return _put(entry, "Q", entry["Q"] + 1)


def _data_key_changed(s):
    entry = _sibling_entry(s)
    return _put(entry, "data_key", str(entry["data_key"]) + "x")


def _weights_changed(s):
    entry = _sibling_entry(s)
    book = entry["book"]

    def change(v):
        if isinstance(v, (tuple, list)):
            return tuple(x + 1 if isinstance(x, (int, float)) else x for x in v)
        return "x"

    return _put(book, "weights", _first_changed(book["weights"], "weights", change))


def _mode_key_changed(s):
    entry = _sibling_entry(s)
    book = entry["book"]
    return _put(
        book, "mode_keys", _first_changed(book["mode_keys"], "mode keys", lambda v: "x")
    )


def _plane_datum_one_side(s):
    kept = _complex_block(s, "kept")
    n, _ = _plane_of(s)
    i = _first_kept_below_n(kept, n)
    new = list(kept[:i]) + list(kept[i + 1 :])
    return _put(s["index"]["blocks"][s["L1"]], "kept", _like(kept, new))


def _largest_front_misreported(s):
    tree = s["index"]["trees"][_needs(s, "L1")]
    counts = tree["counts"]
    passes = counts["passes"]
    if not passes:
        raise _NothingToChange("no elimination passes")
    fronts, largest = passes[0]
    new = dict(counts)
    new["passes"] = [_like(passes[0], (fronts, largest + 1))] + list(passes[1:])
    return _put(tree, "counts", new)


def _closed_shift_twice(s):
    book = _book(s)
    closed = book["closed_shifts"]
    for k, shifts in closed.items():
        if shifts:
            new = dict(closed)
            new[k] = _like(shifts, (*shifts, shifts[0]))
            return _put(book, "closed_shifts", new)
    raise _NothingToChange("no closed shifts")


def _final_ids_merged(s):
    rows = _final_rows(s)
    ids = [i for i, r in enumerate(rows) if r[3] >= 0]
    if not ids:
        raise _NothingToChange("no final id >= 0")
    i = ids[0]
    others = [j for j in ids if rows[j][3] != rows[i][3]]
    if not others:
        raise _NothingToChange("only one final id >= 0")
    r = rows[i]
    row = _like(r, (*r[:3], rows[others[0]][3], *r[4:]))
    return _put(s["index"]["final"], "keys", _with_row(rows, i, row))


def _final_pair_split(s):
    rows = _final_rows(s)
    i = _first_paired_row(rows)
    r = rows[i]
    row = _like(r, (*r[:3], max(q[3] for q in rows) + 1, *r[4:]))
    return _put(s["index"]["final"], "keys", _with_row(rows, i, row))


def _final_row_missing(s):
    rows = _final_rows(s)
    return _put(s["index"]["final"], "keys", _like(rows, rows[1:]))


def _column_group_twice(s):
    block0 = s["index"]["block0"]
    groups = block0["column_groups"]
    if not groups:
        raise _NothingToChange("no column groups")
    return _put(block0, "column_groups", list(groups) + [_like(groups[0], groups[0])])



_FAULTS = (
    ("IX-01", "beta-doubled", "check_summaries_closed",
     "y falls short of the bound from the closed shifts", _beta_doubled),
    ("IX-02", "own-share-one", "check_summaries_shares", "shares", _own_share_one),
    ("IX-03", "tau-huge", "check_summaries_tau", "tau value", _tau_huge),
    ("IX-04", "band-mode-dropped", "check_summaries_band",
     "band modes not equal to the computed set", _band_mode_dropped),
    ("IX-05", "closing-key-changed", "check_summaries_closings",
     "closing matrix: target and source disagree, or -iota does not give the conjugate",
     _closing_key_changed),
    ("IX-06", "w-alpha-times-40", "check_summaries_w_alpha", "w_alpha total",
     _w_alpha_times_40),
    ("IX-07", "leaf-ids-changed", "check_block_leaves", "leaf ids", _leaf_ids_changed),
    ("IX-08", "kept-order-swapped", "check_last_front_inputs",
     "wrong block number, plane list or kept order", _kept_order_swapped),
    ("IX-09", "block0-kept-short", "check_block0_kept",
     "kept set differs from plane data partnered beyond block 0 together with columns",
     _block0_kept_short),
    ("IX-10", "sign-flipped", "check_final_keys",
     "relative signs disagree with the definitions", _sign_flipped),
    ("IX-11", "cell-J-changed", "check_skeleton_cells",
     "a cell of the skeleton differs from the cells file", _cell_J_changed),
    ("IX-12", "harmonic-unpaired", "check_harmonics", "asymmetric harmonics",
     _harmonic_unpaired),
    ("IX-13", "block0-count-changed", "check_block0_head", "block 0 index header",
     _block0_count_changed),
    ("IX-14", "leaf-without-layout", "check_block0_leaves", "layout keys versus leaves",
     _leaf_without_layout),
    ("IX-15", "leaf-size-changed", "check_block0_interior", "leaf length mismatch",
     _leaf_size_changed),
    ("IX-16", "first-cut-moved", "check_block0_cuts",
     "cuts leave gaps or overlaps in the leaf", _first_cut_moved),
    ("IX-17", "free-count-changed", "check_block0_free", "free count of a leaf is wrong",
     _free_count_changed),
    ("IX-18", "kappa-kind-changed", "check_columns",
     "column names, kinds or sizes wrong", _kappa_kind_changed),
    ("IX-19", "last-block-missing", "check_blocks_complete", None, _last_block_missing),
    ("IX-20", "raise-above-c", "check_block_options", "dc", _raise_above_c),
    ("IX-21", "off-plane-kept", "check_block_kept", "kept", _off_plane_kept),
    ("IX-22", "entry-missing", "check_summaries_complete", None, _entry_missing),
    ("IX-23", "book-J-changed", "check_summaries_harmonics",
     "leaf job: wrong harmonics, J or neighbour blocks", _book_J_changed),
    ("IX-24", "Q-changed", "check_summaries_Q", "Q disagrees with the table", _Q_changed),
    ("IX-25", "data-key-changed", "check_summaries_data_key",
     "blocks disagree on data key or length", _data_key_changed),
    ("IX-26", "weights-changed", "check_summaries_weights", "weights disagree",
     _weights_changed),
    ("IX-27", "mode-key-changed", "check_summaries_mode_keys",
     "jobs disagree on a mode's coefficients", _mode_key_changed),
    ("IX-28", "plane-datum-one-side", "check_keys",
     "datum kept on one side but closed on its partner side", _plane_datum_one_side),
    ("IX-29", "largest-front-misreported", "check_elimination_counts",
     "elimination counts of block", _largest_front_misreported),
    ("IX-30", "closed-shift-twice", "check_summaries_closed",
     "closed shifts disagree with the generated ones", _closed_shift_twice),
    ("IX-31", "final-ids-merged", "check_final_keys",
     "ids are matched otherwise than defined", _final_ids_merged),
    ("IX-32", "final-pair-split", "check_final_keys",
     "ids are matched otherwise than defined", _final_pair_split),
    ("IX-33", "final-row-missing", "check_final_keys", "row count", _final_row_missing),
    ("IX-34", "column-group-twice", "check_columns",
     "column names, kinds or sizes wrong", _column_group_twice),
)

_FAULT_OF = {f[0]: f for f in _FAULTS}


_MARGIN_DEPENDENT = ("IX-01", "IX-06")


def _groups_of(faults, sizes):


    groups, at = [], 0
    for size in sizes:
        labels = tuple(f[0] for f in faults[at:at + size])
        groups.append((labels[0] + "-" + labels[-1][len("IX-"):], labels))
        at += size
    if at != len(faults):
        raise ValueError("the groups of part 4 hold %d of its %d faults" % (at, len(faults)))
    return tuple(groups)



GROUPS_PART4 = _groups_of(_FAULTS, (9, 9, 8, 8))
_GROUP_OF = dict(GROUPS_PART4)


CHILDREN_PART4 = 3
CHILD_MINUTES_PART4 = 60


def labels_part4(ctx):

    return [group for group, _ in GROUPS_PART4]


def _planted(s, label, name, method, expected, change):


    try:
        change(s)
    except _NothingToChange as why:
        return "not applicable", f"{name}: {why}"
    status, reason = run_check(getattr(s["state"], method))
    if status == "passed":
        if label in _MARGIN_DEPENDENT:
            return "accepted", f"{name}: not refused; entry {s['E']!r}"
        return "accepted", f"{name}: not refused"
    if expected is None:
        if status == "not run":
            return "refused", f"{name}: not run: {reason}"
        return "refused-other", f"{name}: {status}: {reason}"
    if status == "failed" and expected in str(reason):
        return "refused", f"{name}: {reason}"
    return "refused-other", f"{name}: {status}: {reason}"


def _fork_fault(s, label):


    _, name, method, expected, change = _FAULT_OF[label]
    r, w = os.pipe()
    try:
        pid = os.fork()
    except BaseException:
        os.close(r)
        os.close(w)
        raise
    if pid == 0:
        try:
            os.close(r)
            try:
                outcome, message = _planted(s, label, name, method, expected, change)
            except Exception as exc:
                outcome, message = "error", f"{name}: {type(exc).__name__}: {exc}"
            data = json.dumps({"outcome": outcome, "message": message}).encode()
            while data:
                data = data[os.write(w, data):]
        finally:
            os._exit(0)
    os.close(w)
    return pid, r


def _child_result(data, status, label):

    try:
        result = json.loads(data.decode())
        ok = (status == 0 and isinstance(result, dict)
              and isinstance(result.get("outcome"), str) and isinstance(result.get("message"), str))
    except ValueError:
        ok = False
    if not ok:
        return "error", "the child of %s ended without a result (status %d)" % (label, status)
    return result["outcome"], result["message"]


def _run_children(s, faults, results):


    waiting = list(faults)
    running = {}
    quiet = {}
    gc.freeze()
    try:
        while waiting or running:
            while waiting and len(running) < CHILDREN_PART4:
                label = waiting.pop(0)
                try:
                    pid, r = _fork_fault(s, label)
                except Exception as exc:
                    results[label] = "error", f"{_FAULT_OF[label][1]}: {type(exc).__name__}: {exc}"
                    continue
                running[r] = (label, pid, [])
                quiet[r] = 0
            if not running:
                continue
            ready, _, _ = select.select(list(running), [], [], 60)
            for r in list(running):
                if ready:
                    continue
                quiet[r] += 1
                if quiet[r] >= CHILD_MINUTES_PART4:
                    label, pid, _ = running.pop(r)
                    os.kill(pid, signal.SIGKILL)
                    os.close(r)
                    os.waitpid(pid, 0)
                    results[label] = "error", f"the child of {label} gave nothing for {CHILD_MINUTES_PART4} minutes and was stopped"
            for r in ready:
                label, pid, chunks = running[r]
                data = os.read(r, 65536)
                if data:
                    chunks.append(data)
                    continue
                del running[r]
                os.close(r)
                _, status = os.waitpid(pid, 0)
                results[label] = _child_result(b"".join(chunks), status, label)
    finally:
        for r, (label, pid, _) in running.items():
            os.kill(pid, signal.SIGKILL)
            os.close(r)
            os.waitpid(pid, 0)
        gc.unfreeze()


def run_part4(ctx, label):


    faults = _GROUP_OF[label]
    results = {}
    try:
        s = _prepared(ctx)
    except Exception as exc:
        for fault in faults:
            results[fault] = "error", f"{_FAULT_OF[fault][1]}: {type(exc).__name__}: {exc}"
    else:
        if s["unchanged"] is not None:
            for fault in faults:
                results[fault] = "error", f"the unchanged index does not pass: {s['unchanged']}"
        elif torch.cuda.is_initialized():
            for fault in faults:
                results[fault] = "error", "selftest: part 4 forks only before any card use"
        else:
            try:
                _run_children(s, faults, results)
            except Exception as exc:
                for fault in faults:
                    results.setdefault(
                        fault, ("error", f"{_FAULT_OF[fault][1]}: {type(exc).__name__}: {exc}"))
    numbers = [{"label": fault, "outcome": results[fault][0], "message": results[fault][1]}
               for fault in faults]
    first = next((n for n in numbers if n["outcome"] not in ("refused", "not applicable")), None)
    if first is None:
        outcome, message = "refused", "all %d refused or not applicable" % len(numbers)
    else:
        outcome, message = first["outcome"], first["label"] + ": " + first["message"]
    return {
        "label": label,
        "part": 4,
        "kind": "fault",
        "expected": "refused",
        "outcome": outcome,
        "message": message,
        "numbers": {"faults": numbers},
        "blocks": [0],
    }





OPTIONAL_PART5 = ("fin-ties", "fin-glob")


NA_ALLOWED_PART5 = frozenset()

_LABELS_PART5 = (
    "fin-sign", "fin-conj", "fin-order", "fin-groups", "fin-table", "fin-complement",
    "fin-word", "fin-diag", "fin-factor", "fin-aid", "fin-b", "fin-lc", "fin-shared",
    "fin-ties", "fin-glob",
    "sk-kinds", "sk-blkonce", "sk-axismode", "sk-slot", "sk-mode", "sk-plane", "sk-planemode",
    "sk-gauge", "sk-gaugedrop", "sk-J", "sk-H", "sk-cell", "sk-key", "sk-ext", "sk-axis",
    "sk-psi", "sk-degrees",
)

_CACHE_PART5 = {}


_CARD_BYTES = 8e9
_HOST_BYTES = 16e9

_MAP_DIFFERS = ("a part is deleted that is not zero, or a zero part is kept",
                "identification differs from the definitions")


class _UnchangedDiffers(Exception):
    pass


def labels_part5(ctx):


    full = bool(ctx.store.plan("selftest").get("options", {}).get("selftest_full", False))
    return [x for x in _LABELS_PART5 if full or x not in OPTIONAL_PART5]


def run_part5(ctx, label):

    try:
        if label in _SKELETON_FAULTS:
            outcome, message, numbers = _skeleton_fault(ctx, label)
        else:
            outcome, message, numbers = _FINAL_FAULTS[label](ctx, label)
    except _UnchangedDiffers as failure:
        outcome, message, numbers = "error", "unchanged input: " + str(failure), {}
    except _NoPlace as missing:
        outcome, message, numbers = "error", "no entry for the fault: " + str(missing), {}
    except Exception as failure:
        outcome, message, numbers = "error", "%s: %s" % (type(failure).__name__, failure), {}
    return dict(label=label, part=5, kind="fault", expected="refused", outcome=outcome,
                message=message, numbers=numbers,
                blocks=[0] if label in _SKELETON_FAULTS else [])




def _run_inputs(ctx):


    if "inputs" not in _CACHE_PART5:
        from nsorbit.count import assembly
        l_star = int(ctx.params["l_star"])
        _deep_trees()
        blocks = assembly._blocks(ctx)
        _, stored = ctx.store.get("assembly", "all", "assembly")
        bounds = list(assembly.GROUP_BOUNDS)
        index_check = dict(b=stored["index"]["b"], L=l_star, lc=bounds[1] - 1, group_bounds=bounds,
                           shared=blocks[0]["index"]["extra"]["shared"],
                           passed=stored["index"]["outcome"] == "PASS")
        cfg = dict(work=ctx.store.unit_dir("assembly", "all"), L=l_star, group_bounds=bounds,
                   real_roots={0: blocks[0]["root"]},
                   block_roots={l: blocks[l]["root"] for l in range(1, l_star + 1)},
                   global_leaf=ctx.store.checked("global_leaf", "all", "global_leaf.npz"),
                   credits=ctx.store.checked("plane_patches", None, "credits.npz"),
                   delta=assembly.SHIFT, index_check=index_check)
        _CACHE_PART5["inputs"] = (cfg, stored["final"])
    return _CACHE_PART5["inputs"]


def _final(ctx):

    if "final" not in _CACHE_PART5:
        from nsorbit.assembly import final_system as fs
        cfg, _ = _run_inputs(ctx)
        try:
            _CACHE_PART5["final"] = fs.final_system(cfg, True)
        except CheckFailed as refusal:
            raise _UnchangedDiffers("the final system refuses: %s" % refusal)
    return _CACHE_PART5["final"]


def _card():

    if "card" not in _CACHE_PART5:
        from nsorbit.elimination import stored_forms as sf
        ranks = sf.Ranks()
        _CACHE_PART5["card"] = (ranks, sf.Arena(ranks.device, _CARD_BYTES, _HOST_BYTES))
    return _CACHE_PART5["card"]


def _private(cfg, folder):

    return dict(cfg, work=folder, card_budget=_CARD_BYTES, host_budget=_HOST_BYTES)


class _Folder:


    def __init__(self, ctx, label):
        require(label in _LABELS_PART5 and os.sep not in label and not label.startswith("."),
                "a unit folder is named by a label of this part")
        self.path = os.path.join(ctx.unit_folder(), label)

    def __enter__(self):
        os.makedirs(self.path, exist_ok=True)
        return self.path

    def __exit__(self, *exc):
        shutil.rmtree(self.path, ignore_errors=True)
        return False


class _ColumnRuleKept:


    def __enter__(self):
        from nsorbit.elimination import stored_forms as sf
        self.saved = list(sf.COLUMN_RULE)
        return self

    def __exit__(self, *exc):
        from nsorbit.elimination import stored_forms as sf
        sf.COLUMN_RULE[:] = self.saved
        return False


def _refusal(call, texts):


    try:
        call()
    except CheckFailed as refusal:
        message = str(refusal)
        return ("refused" if any(t in message for t in texts) else "refused-other"), message
    return "accepted", "the planted fault went through"


def _released(arena, call):

    arena.journal = []
    try:
        return call()
    finally:
        for buffer in list(arena.journal):
            arena.release(buffer)
        arena.journal = None


def _form(F, d, rows, factor, chunk):


    from nsorbit.assembly import final_system as fs
    ranks, arena = _card()
    m = sum(1 for x in rows if x is not None)
    ids = np.arange(m)
    return lambda: _released(
        arena, lambda: fs.real_form(ranks, arena, d, rows, ids, ids, factor, chunk).free(arena))


def _real_root_unchanged(ctx):

    F = _final(ctx)
    if "real root" not in _CACHE_PART5:
        try:
            _form(F, F.real_roots[0], F.ident.real_groups[0], 1, 8192)()
        except CheckFailed as refusal:
            raise _UnchangedDiffers("real root 0: %s" % refusal)
        _CACHE_PART5["real root"] = True
    return F




def _fin_sign(ctx, label):
    from nsorbit.assembly import final_map, final_system as fs
    cfg, _ = _run_inputs(ctx)
    _final(ctx)
    true_sign = final_map.plane_sign

    def flipped(slot, on_segment, q):

        s = true_sign(slot, on_segment, q)
        return -s if on_segment and slot == 3 * (q + 2) else s

    final_map.plane_sign = flipped
    try:
        return _refusal(lambda: fs.final_system(cfg, True), _MAP_DIFFERS) + ({},)
    finally:
        final_map.plane_sign = true_sign


def _fin_conj(ctx, label):
    from nsorbit.assembly import final_map, final_system as fs
    cfg, _ = _run_inputs(ctx)
    if _final(ctx).ident.first_complex > cfg["L"]:
        return "not applicable", "no complex block", {}
    identification = final_map.Identification
    true_datum = identification.datum

    def unconjugated(self, n, l, slot, a, b):

        key, s, c = true_datum(self, n, l, slot, a, b)
        return (key, s, 1) if c < 0 and l >= self.first_complex else (key, s, c)

    identification.datum = unconjugated
    try:
        return _refusal(lambda: fs.final_system(cfg, True), _MAP_DIFFERS) + ({},)
    finally:
        identification.datum = true_datum


def _fin_order(ctx, label):
    from nsorbit.assembly import final_system as fs
    F = _final(ctx)
    l = max(F.block_roots)

    def system(block_roots):
        return fs.FinalSystem(F.real_roots, block_roots, F.L, F.bounds, F.glob, None, False)

    try:
        system(F.block_roots)
    except CheckFailed as refusal:
        if "kept variables of block " in str(refusal):
            raise _UnchangedDiffers(str(refusal))
    reversed_roots = dict(F.block_roots)
    reversed_roots[l] = dict(F.block_roots[l], kept=np.asarray(F.block_roots[l]["kept"])[::-1].copy())
    text = "kept variables of block %d: its plane data, then all its columns in order" % l
    return _refusal(lambda: system(reversed_roots), (text,)) + ({"block": l},)


def _fin_groups(ctx, label):
    from nsorbit.assembly import final_system as fs
    F = _final(ctx)
    text = "one real group, the blocks 0 .. lc (several real groups are not supported)"
    return _refusal(lambda: fs.FinalSystem(F.real_roots, F.block_roots, F.L, [0, 1, 2], F.glob,
                                           None, False), (text,)) + ({},)


def _fin_table(ctx, label):
    from nsorbit.assembly import final_system as fs
    cfg, _ = _run_inputs(ctx)
    F = _final(ctx)
    table = ctx.store.checked("assembly", "all", fs.TABLE)
    if not fs._same_table(table, F.table):
        raise _UnchangedDiffers("the table of the count is not the table of F")
    with _Folder(ctx, label) as folder, _ColumnRuleKept():
        with np.load(table, allow_pickle=False) as z:
            arrays = {name: z[name] for name in z.files}

        K = arrays["K"].copy()
        K[0, -1] += 1
        arrays["K"] = K
        changed = os.path.join(folder, fs.TABLE)
        np.savez(changed, **arrays)
        if fs._same_table(changed, F.table):
            return "accepted", "the changed table is taken as the table of the index check", {}
        text = "the table of the count is the table that the index check read"
        return _refusal(lambda: fs.sweep_phase(_private(cfg, folder), "complex"), (text,)) + ({},)


def _fin_complement(ctx, label):
    from nsorbit.assembly import final_system as fs
    cfg, _ = _run_inputs(ctx)
    if not _final(ctx).ident.C:
        return "not applicable", "no complex stage", {}
    with _Folder(ctx, label) as folder, _ColumnRuleKept():
        shutil.copyfile(ctx.store.checked("assembly", "all", fs.TABLE), os.path.join(folder, fs.TABLE))
        with np.load(ctx.store.checked("assembly", "all", fs.COMPLEMENT), allow_pickle=False) as z:
            arrays = {name: z[name] for name in z.files}

        arrays["first_independent"] = arrays["first_independent"] + 1
        np.savez(os.path.join(folder, fs.COMPLEMENT), **arrays)
        text = "the complement belongs to these blocks, this identification and this shift"
        return _refusal(lambda: fs.sweep_phase(_private(cfg, folder), "real"), (text,)) + ({},)


def _fin_word(ctx, label):
    F = _real_root_unchanged(ctx)
    d = dict(F.real_roots[0])
    panels = list(d["panels"])
    panel = panels[0].clone()
    w = len(panel) // 3
    panel[w] = panel[w] ^ 4
    panels[0] = panel
    d["panels"] = panels
    text = "checksum of the words of a stored form"
    return _refusal(_form(F, d, F.ident.real_groups[0], 1, 8192), (text,)) + ({},)


def _fin_diag(ctx, label):
    F = _real_root_unchanged(ctx)
    d = dict(F.real_roots[0])
    diag = d["diag"].clone()
    diag[len(diag) // 2] = float("inf")
    d["diag"] = diag
    text = "the diagonal entries times 2^(2 e_i) are finite"
    return _refusal(_form(F, d, F.ident.real_groups[0], 1, 8192), (text,)) + ({},)


def _fin_factor(ctx, label):
    F = _final(ctx)
    blocks = F.ident.real_blocks
    if not blocks:
        return "not applicable", "no complex block below l_1", {}
    l = min(blocks, key=lambda b: (len(F.block_roots[b]["ids"]), b))
    d, rows = F.block_roots[l], blocks[l]
    try:
        _form(F, d, rows, 2, 4096)()
    except CheckFailed as refusal:
        raise _UnchangedDiffers("block %d with factor 2: %s" % (l, refusal))

    text = "probe: the real form equals 2 Re z^H S z"
    return _refusal(_form(F, d, rows, 1, 4096), (text,)) + ({"block": l},)


def _fin_aid(ctx, label):
    cfg, _ = _run_inputs(ctx)
    F = _final(ctx)
    ranks, arena = _card()
    aided = copy.copy(F)
    aided.real_roots = dict(F.real_roots)

    aided.real_roots[0] = dict(F.real_roots[0], aid_counts=[1, 1, 1, 1], aid_beta=0.5)
    text = ("the counts c_i of a term beta c_i |x_i|^2 on the columns of a real root "
            "come with beta = 0 (beta != 0 is not supported)")
    with _Folder(ctx, label) as folder, _ColumnRuleKept():
        return _refusal(lambda: aided.real_stage(ranks, arena, float(cfg["delta"]), folder),
                        (text,)) + ({},)


def _aid_ok(F):

    return all(not np.asarray(x.get("aid_counts", []), dtype=np.int64).any()
               or x.get("aid_beta") is not None for x in F.real_roots.values())


def _consistent(index, F):

    roots = list(F.real_roots.values()) + list(F.block_roots.values())
    shared = {x.get("shared") for x in roots}
    return (index.get("passed") is True and index.get("L") == F.L
            and index.get("lc") == F.bounds[1] - 1
            and list(index.get("group_bounds", [])) == F.bounds
            and len(shared) == 1 and None not in shared and index.get("shared") in shared)


def _decision(ctx):


    from nsorbit.assembly import final_system as fs
    cfg, summary = _run_inputs(ctx)
    F = _final(ctx)
    aid_ok = _aid_ok(F)

    def decide(consistent, b_index):
        return fs.outcome(summary["n_neg"], summary["b"], b_index, consistent,
                          summary["global_leaf"], aid_ok, summary["map_checked"])

    unchanged = decide(summary["index_consistent"], summary["b_index"])
    if unchanged != summary["outcome"]:
        raise _UnchangedDiffers("outcome %s, the summary has %s" % (unchanged, summary["outcome"]))
    return summary, cfg["index_check"], F, decide


def _fin_b(ctx, label):
    summary, _, _, decide = _decision(ctx)
    got = decide(summary["index_consistent"], summary["b_index"] + 1)
    return ("refused" if got == "REFUSED" else "accepted"), "outcome " + got, {}


def _changed_index(ctx, change):
    summary, index, F, decide = _decision(ctx)
    consistent = _consistent(dict(index, **change), F)
    if consistent:
        return "accepted", "the index check is taken as consistent", {}
    if summary["outcome"] != "PASS":
        return "refused", "not consistent", {}
    got = decide(False, summary["b_index"])
    return ("refused" if got == "INCOMPLETE" else "accepted"), "not consistent, outcome " + got, {}


def _fin_lc(ctx, label):
    index = _run_inputs(ctx)[0]["index_check"]
    return _changed_index(ctx, dict(lc=index["lc"] + 1))


def _fin_shared(ctx, label):
    index = _run_inputs(ctx)[0]["index_check"]
    return _changed_index(ctx, dict(shared=str(index["shared"]) + "*"))


def _fin_ties(ctx, label):
    from nsorbit.assembly import final_map, final_system as fs
    cfg, summary = _run_inputs(ctx)
    F = _final(ctx)
    ranks, arena = _card()
    untied = copy.copy(F)
    untied.ident = copy.copy(F.ident)

    untied.ident.ties = []
    t_c, free_c, complement = 0, 0, None
    if F.ident.C:
        complement = fs.read_form(ctx.store.checked("assembly", "all", fs.COMPLEMENT))
        t_c = int(complement["n_neg"])
        free_c = sum(1 for key in F.ident.X if F.ident.X[key] is None and final_map.is_free(key[0]))
    with _Folder(ctx, label) as folder, _ColumnRuleKept():
        try:
            t_r, _, _, _, free_r, aid_ok = untied.real_stage(ranks, arena, float(cfg["delta"]),
                                                             folder, complement)
        except CheckFailed as refusal:
            return "refused-other", str(refusal), {}
    negatives, b = untied.count(t_c, free_c, t_r, free_r)
    got = fs.outcome(negatives, b, summary["b_index"], summary["index_consistent"],
                     F.glob is not None, aid_ok, F.n_map)
    numbers = {"n_neg": negatives, "b": b}
    return ("refused" if got in ("REFUSED", "FAIL") else "accepted"), "outcome " + got, numbers


def _fin_glob(ctx, label):
    from nsorbit.assembly import final_system as fs
    cfg, _ = _run_inputs(ctx)
    with _Folder(ctx, label) as folder, _ColumnRuleKept():
        without = dict(cfg, global_leaf=None, work=folder)
        try:
            fs.sweep_phase(without, "table")
            fs.sweep_phase(without, "complex")
            summary = fs.sweep_phase(without, "real")
        except CheckFailed as refusal:
            return "refused-other", str(refusal), {}
    got = summary["outcome"]
    numbers = {"n_neg": summary["n_neg"], "b": summary["b"]}
    return ("refused" if got == "INCOMPLETE" else "accepted"), "outcome " + got, numbers


_FINAL_FAULTS = {
    "fin-sign": _fin_sign, "fin-conj": _fin_conj, "fin-order": _fin_order,
    "fin-groups": _fin_groups, "fin-table": _fin_table, "fin-complement": _fin_complement,
    "fin-word": _fin_word, "fin-diag": _fin_diag, "fin-factor": _fin_factor, "fin-aid": _fin_aid,
    "fin-b": _fin_b, "fin-lc": _fin_lc, "fin-shared": _fin_shared, "fin-ties": _fin_ties,
    "fin-glob": _fin_glob,
}




def _index_of_run(ctx):

    from nsorbit.assembly import final_system as fs
    from nsorbit.assembly.index_layout import index_of_run
    from nsorbit.assembly.skeleton_data import book_tables
    from nsorbit.cells.leaf_setup import leaf_setup_of
    from nsorbit.cells.skeleton import block_numbering
    from nsorbit.count import assembly
    l_star = int(ctx.params["l_star"])
    setup = leaf_setup_of(ctx, 0)
    _deep_trees()
    blocks = assembly._blocks(ctx)
    cells = {K: dict(v, shifts=v.get("DL")) for K, v in setup.cells["cells"].items()}
    skeletons, surrogate = book_tables(lambda a: block_numbering(setup, a, gauges=True), setup.last_block,
                                       cells, dict(setup.Q_of), setup.q, setup.m, setup.cells.get("Lmax"),
                                       setup.cells["H0"], l_star, ctx.data,
                                       workers=min(8, os.cpu_count() or 1))
    with np.load(ctx.store.checked("assembly", "all", fs.TABLE), allow_pickle=False) as z:
        final_table = {name: z[name] for name in z.files}
    labels = [assembly._decoded(ctx.store.get("weights", "all", "pointwise_entries")[1]),
              assembly._decoded(ctx.store.get("exterior", "all", "labels")[1])]
    patches = ctx.store.summary("plane_patches")
    plane_credit = {"summary": assembly._decoded(ctx.store.get("exterior", "all", "plane_credit_rows")[1]),
                    "spec": assembly._decoded(patches["spec"]),
                    "segments": assembly._decoded(patches["segments"])}
    tables = {"skeletons": skeletons, "surrogate": surrogate, "final": final_table,
              "plane_credit": plane_credit, "label_summaries": labels}
    return index_of_run(assembly._common(ctx, setup), blocks,
                        {l: assembly._inputs(ctx, l) for l in blocks}, tables)


def _skeleton(ctx):

    if "skeleton" not in _CACHE_PART5:
        from nsorbit.assembly.index_checks import IndexState
        state = IndexState(_index_of_run(ctx))
        _CACHE_PART5["skeleton"] = state.level[state.starts[0]]["booking"]
    return _CACHE_PART5["skeleton"]


def _planted_booking(B, plant):

    from nsorbit.assembly.skeleton import SkeletonBooking
    index = copy.deepcopy(B.index)
    data = dict(B.data)
    plane = None if B.plane is None else dict(B.plane)
    plant(index, data, plane)
    return SkeletonBooking(index, data, plane)


def _skeleton_checks(booking):

    from nsorbit.assembly.index_checks import SKELETON_CHECKS
    from nsorbit.assembly.skeleton import run_check
    out = []
    for name, method in SKELETON_CHECKS:
        shared = name == "data shared"

        def test(method=method, shared=shared):
            check = getattr(booking, method)
            r = check(shared=True) if shared else check()
            if method == "check_balance" and r is None:
                booking.read_mode_sets()
            return r

        status, reason = run_check(test)
        out.append(("check_incidence(shared=True)" if shared else method, status, reason))
    return out


def _skeleton_unchanged(ctx):

    B = _skeleton(ctx)
    if "skeleton unchanged" not in _CACHE_PART5:
        results = _skeleton_checks(_planted_booking(B, lambda index, data, plane: None))
        _CACHE_PART5["skeleton unchanged"] = [r for r in results if r[1] != "passed"]
    differs = _CACHE_PART5["skeleton unchanged"]
    if differs:
        raise _UnchangedDiffers("; ".join("%s %s: %s" % r for r in differs))
    return B


class _NoPlace(Exception):
    pass


def _changed(arrays, name):

    arrays[name] = np.array(arrays[name], copy=True)
    return arrays[name]


def _plant_kinds(index, data, plane):
    _changed(data, "datum_kind")[0] = 3


def _plant_block_twice(index, data, plane):
    key, cell = _changed(data, "block_key"), _changed(data, "block_cell")
    key[1], cell[1] = key[0], cell[0]


def _plant_axis_mode(index, data, plane):
    for cell, entry in zip(index["mesh"]["cells"], index["cells"]):
        if int(cell[1]) == 0 and "J" in entry:
            entry["J"] = 1
            return
    raise _NoPlace("no axis cell with J")


def _plant_slot(index, data, plane):
    slot = _changed(data, "datum_slot")
    slot[len(slot) // 2] ^= 1


def _plant_mode(index, data, plane):
    mode = _changed(data, "datum_mode")
    mode[len(mode) // 3] += 1


def _plant_plane_short(index, data, plane):
    for name in list(plane):
        plane[name] = plane[name][:-1]


def _plant_plane_mode(index, data, plane):
    mode = _changed(plane, "mode")
    mode[3] = -mode[3]


def _plant_gauge(index, data, plane):
    gauge = index["gauge"]
    pins = gauge["p"] if len(gauge.get("p", [])) else gauge["pz"]
    pins[0] = [pins[0][0] + 1] + list(pins[0][1:])


def _plant_gauge_drop(index, data, plane):
    index["gauge"]["p"] = list(index["gauge"]["p"])[:-1]


def _plant_J(index, data, plane):
    for entry in index["cells"]:
        if "J" in entry and int(entry["J"]) > 0:
            entry["J"] += 1
            return
    raise _NoPlace("no cell with J > 0")


def _plant_H(index, data, plane):
    from nsorbit.assembly.skeleton import EXTERIOR
    exterior = index["exterior"]
    for t, x in enumerate(exterior):
        if x[0] == 0 and x[1] == 0 and x[2] == EXTERIOR:
            exterior[t] = list(x[:3]) + ["1"] + list(x[4:])
            return
    raise _NoPlace("no exterior class (0, 0)")


def _plant_cell_twice(index, data, plane):
    index["mesh"]["cells"].append(copy.deepcopy(index["mesh"]["cells"][0]))
    index["cells"].append(copy.deepcopy(index["cells"][0]))


def _plant_key(index, data, plane):
    _changed(data, "block_key")[0] += 7


def _plant_exterior_short(index, data, plane):
    index["exterior"] = list(index["exterior"])[:-1]


def _plant_axis_datum(index, data, plane):
    from nsorbit.assembly.skeleton import R_SEGMENT
    key = _changed(data, "datum_key")
    i = int(np.flatnonzero(key[:, 0] == R_SEGMENT)[0])
    key[i, 1] = 0


def _plant_psi(index, data, plane):
    gauge = index["gauge"]
    psi = list(gauge.get("psi", []))
    if psi:
        gauge["psi"] = psi + [copy.deepcopy(psi[0])]
    else:
        gauge["psi"] = [int(np.flatnonzero(np.asarray(data["datum_kind"]) == 1)[0])]


def _plant_degrees(index, data, plane):
    for entry in index["cells"]:
        if "Q" in entry:
            entry["Q"] = 1
            return
    raise _NoPlace("no cell with Q")


def _has_p_pins(B):
    return len(B.index.get("gauge", {}).get("p", [])) > 0




_SKELETON_FAULTS = {
    "sk-kinds": (_plant_kinds, "check_kinds", "kinds of the data", (), None),
    "sk-blkonce": (_plant_block_twice, "check_blocks_once", None,
                   ("check_sides_data", "check_block_modes", "check_incidence",
                    "check_incidence(shared=True)"), None),
    "sk-axismode": (_plant_axis_mode, "check_axis_modes", None,
                    ("check_sides_data", "check_block_modes"), None),
    "sk-slot": (_plant_slot, "check_data_slots", None, ("check_unique_data",), None),
    "sk-mode": (_plant_mode, "check_data_slots", None, ("check_unique_data",), None),
    "sk-plane": (_plant_plane_short, "check_plane_list",
                 "plane list differs from the data with n != 0 at z = 0", (), None),
    "sk-planemode": (_plant_plane_mode, "check_plane_list", "entries of the plane list", (), None),
    "sk-gauge": (_plant_gauge, "check_gauge", None, (), None),
    "sk-gaugedrop": (_plant_gauge_drop, "check_gauge", None, (), _has_p_pins),
    "sk-J": (_plant_J, "check_sides_data", None,
             ("check_block_modes", "check_incidence(shared=True)"), None),
    "sk-H": (_plant_H, "check_exterior_constant",
             "H = 1 is too large for the class (0, 0), which contains k = 0", (), None),
    "sk-cell": (_plant_cell_twice, "check_triples", "a cell occurs twice",
                ("check_cover", "check_sides_data", "check_block_modes",
                 "check_incidence(shared=True)", "check_staircase"), None),
    "sk-key": (_plant_key, "check_block_modes", None, (), None),
    "sk-ext": (_plant_exterior_short, "check_exterior_cover", None, (), None),
    "sk-axis": (_plant_axis_datum, "check_data_slots", "a datum on the axis",
                ("check_sides_data", "check_incidence"), None),
    "sk-psi": (_plant_psi, "check_gauge", None, (), None),
    "sk-degrees": (_plant_degrees, "check_degrees", None, (), None),
}


def _skeleton_fault(ctx, label):
    plant, named, text, also, admits = _SKELETON_FAULTS[label]
    B = _skeleton_unchanged(ctx)
    if admits is not None and not admits(B):
        return "not applicable", "the skeleton has no entry for this fault", {}
    booking = _planted_booking(B, plant)
    results = _skeleton_checks(booking)
    failed = [check for check, status, _ in results if status == "failed"]
    others = sorted(set(failed) - {named})
    numbers = {"failed": ", ".join(failed),
               "others": "as expected" if others == sorted(also)
               else "expected %s" % (", ".join(also) or "none")}
    status, reason = next((s, r) for check, s, r in results if check == named)
    if (status == "failed" and not reason.startswith("exception: ")
            and (text is None or text in reason)):
        return "refused", reason, numbers
    if failed:
        return "refused-other", "; ".join("%s: %s" % (c, r) for c, s, r in results if s == "failed"), numbers
    return "accepted", "every check passed", numbers




NA_ALLOWED_PART6 = frozenset()
_NEG_ORDER, _NEG_PIVOTS, _NEG_TILE, _NEG_BLOCK, _NEG_SHIFT = 2000, 1400, 1024, 512, 1e-19
_NEG_NEGATIVE = (10, 30, 20)
_LABELS_PART6 = {"neg-real": (0, None), "neg-complex": (1, None),
                 "neg-real-sign": (0, "sign"), "neg-complex-sign": (1, "sign"),
                 "neg-real-moved": (0, "moved"), "neg-complex-moved": (1, "moved"),
                 "neg-real-exact": (0, "exact"), "neg-complex-exact": (1, "exact")}


def labels_part6(ctx):
    return list(_LABELS_PART6)


def _neg_rounded(a, bits):
    c = (2.0 ** (53 - bits) + 1) * a
    return c - (c - a)


def _neg_parts(A):
    if np.iscomplexobj(A):
        re, im = _neg_parts(A.real), _neg_parts(A.imag)
        return [re[0] + 1j * im[0], re[1] + 1j * im[1]]
    first = _neg_rounded(A, 26) / 2
    return [first, A - first]


def _neg_made_up(cx, plant):
    n, k, block = _NEG_ORDER, _NEG_PIVOTS, _NEG_BLOCK
    in_tile, rest, tail = _NEG_NEGATIVE
    g = np.random.default_rng(11 + cx)
    L = g.standard_normal((n, n))
    if cx:
        L = L + 1j * g.standard_normal((n, n))
    L = np.tril(L, -1) * (0.3 / np.sqrt(n)) + np.eye(n)
    d = g.uniform(0.5, 2.0, n)
    neg = np.concatenate([g.choice(block, in_tile, replace=False), block + g.choice(k - block, rest, replace=False)])
    d[neg] *= -1
    d[k + g.choice(n - k, tail, replace=False)] *= -1
    if plant == "sign":
        d[min(set(range(block, k)) - set(int(x) for x in neg))] *= -1
    grade = g.integers(-12, 13, n)
    A = (L * d) @ L.conj().T
    A = (A + A.conj().T) / 2
    A = np.ldexp(1.0, grade)[:, None] * A * np.ldexp(1.0, grade)[None, :]
    np.fill_diagonal(A, A.diagonal().real)
    A = _neg_rounded(A.real, 40) + 1j * _neg_rounded(A.imag, 40) if cx else _neg_rounded(A, 40)
    parts = _neg_parts(A)
    if plant == "moved":
        parts[0][1600, 1300] += parts[0][1500, 1200]
        parts[0][1300, 1600] = np.conj(parts[0][1600, 1300])
        parts[0][1500, 1200] = parts[0][1200, 1500] = 0
    C = (L[k:, k:] * d[k:]) @ L[k:, k:].conj().T
    C = np.ldexp(1.0, grade[k:])[:, None] * C * np.ldexp(1.0, grade[k:])[None, :]
    blocks = np.bincount(np.asarray(neg) // block, minlength=-(-k // block))
    return parts, A, C, grade, blocks


def _neg_route(cx, parts, packed, dump):
    from nsorbit.elimination import numeric
    from nsorbit.elimination import stored_forms as sf
    n, k = _NEG_ORDER, _NEG_PIVOTS
    ranks = sf.Ranks(single=True)
    arena = sf.Arena(ranks.device, 6e9, 1e9)
    ids = np.arange(n)
    dtype = torch.complex128 if cx else torch.float64
    cards = [torch.from_numpy(np.ascontiguousarray(P)).to(dtype).to(ranks.device) for P in parts]
    S, report = numeric.eliminate_fronts([(None, None, ids) for _ in parts], lambda i: (cards[i], None),
                                         [(ids, k, [("leaf", i) for i in range(len(parts))])], ids, arena, cx,
                                         card_group=ranks, delta=_NEG_SHIFT, dense_limit=1000 if packed else None,
                                         tiles={"tile": _NEG_TILE} if packed else None, dump=dump)
    torch.cuda.synchronize()
    Q = sf.form_to_dense(S, True)
    out = dict(report=report, hi=np.tril(Q[0].cpu().numpy()), lo=np.tril(Q[1].cpu().numpy()),
               expo=S.expo.cpu().numpy().astype(np.int64), sur=S.sur.cpu().numpy())
    S.free(arena)
    return out


def _neg_faults(parts, A, C, grade, blocks, plant):
    from nsorbit.elimination import stored_forms as sf
    k = _NEG_PIVOTS
    front = {}

    def dump(f, ids, kk, M0, M, p, res):
        front.update(front_hi=M0[0].cpu().numpy(), front_lo=M0[1].cpu().numpy(),
                     factor_hi=M[0][:, :kk].cpu().numpy(), factor_lo=M[1][:, :kk].cpu().numpy(),
                     complement_hi=M[0][kk:, kk:].cpu().numpy(), complement_lo=M[1][kk:, kk:].cpu().numpy(),
                     expo=np.asarray(torch.as_tensor(res["expo"]).cpu()), neg=np.asarray(res["neg"], dtype=np.int64),
                     k=kk, block=_NEG_BLOCK, delta=np.asarray(torch.as_tensor(res["delta"]).cpu()))

    cx = int(np.iscomplexobj(A))
    saved = list(sf.COLUMN_RULE)
    sf.COLUMN_RULE[:] = [1 << 62, 0]
    try:
        P = _neg_route(cx, parts, True, None)
        D = _neg_route(cx, parts, False, (_NEG_ORDER, dump))
    finally:
        sf.COLUMN_RULE[:] = saved
    faults = []
    total = int(blocks.sum())
    counts = (int(P["report"]["n_neg"]), int(D["report"]["n_neg"]))
    if counts != (total, total):
        faults.append("negative pivots: packed %d, dense %d, by construction %d" % (counts + (total,)))
    found = np.bincount(np.asarray(front.get("neg", []), dtype=np.int64) // _NEG_BLOCK, minlength=len(blocks))
    if not np.array_equal(found, blocks):
        faults.append("negative columns of the dense engine in each block %s, by construction %s"
                      % (found.tolist(), blocks.tolist()))
    T = P["sur"] * np.ldexp(1.0, 2 * P["expo"]) + D["sur"] * np.ldexp(1.0, 2 * D["expo"])
    shift = sum(f[5] * 4.0 ** (f[6] + 1) for f in P["report"]["fronts"] + D["report"]["fronts"])
    X = np.abs(np.linalg.solve(A[:k, :k], A[:k, k:]))
    bound = np.tril(8 * np.sqrt(np.outer(T, T)) + (X * (shift * np.abs(A.diagonal()[:k].real))[:, None]).T @ X)
    difference = np.abs((P["hi"] - D["hi"]) + (P["lo"] - D["lo"]))
    ratio = float((difference / np.maximum(bound, 1e-300)).max())
    if not ratio <= 1:
        faults.append("the packed and dense complements differ by %.3g of the surplus bound" % ratio)
    unit = np.ldexp(1.0, -grade[k:])
    built = float((np.abs(P["hi"] + P["lo"] - np.tril(C)) * unit[:, None] * unit[None, :]).max())
    scale = float((np.abs(C) * unit[:, None] * unit[None, :]).max())
    if not built <= 1e-9 * scale:
        faults.append("the packed complement differs from the construction by %.3g of %.3g" % (built, scale))
    numbers = {"negative_packed": counts[0], "negative_dense": counts[1], "by_construction": total,
               "difference_over_bound": ratio, "from_construction": built, "scale": scale}
    if plant in (None, "exact") and not faults:
        from nsorbit.checks.fronts_exact import check_front
        if plant == "exact":
            front["neg"] = front["neg"][1:]
        summary = check_front(front)
        numbers["exact_dominant"] = summary["dominant"]
        if not summary["dominant"] or (plant is None and summary["negative_columns"] != total):
            faults.append("the exact check of the dense front: dominant %s, %d negative columns"
                          % (summary["dominant"], summary["negative_columns"]))
    return faults, numbers


def run_part6(ctx, label):
    cx, plant = _LABELS_PART6[label]
    kind, expected = ("base", "pass") if plant is None else ("fault", "refused")
    try:
        parts, A, C, grade, blocks = _neg_made_up(cx, plant)
        faults, numbers = _neg_faults(parts, A, C, grade, blocks, plant)
        outcome, message = ("refused", faults[0]) if faults else ("pass", "counts, complements and exact check agree")
    except (CheckFailed, ArithmeticFault) as refusal:
        outcome, message = "refused", "%s: %s" % (type(refusal).__name__, refusal)
        numbers = {"fault_kind": getattr(refusal, "kind", None)}
    return dict(label=label, part=6, kind=kind, expected=expected, outcome=outcome, message=message,
                numbers=numbers, blocks=[])

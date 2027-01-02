










import math

import numpy as np
import torch

from ..arith import range_monitor_torch as monitor
from ..arith.checks import require
from .fields import C128, F64, to_card

INFLATE = 1e-13
DISC_INFLATION = 4e-15
DISC_FLOOR = 1e-140


def boundary_value(kind, c, v):
    if kind == 0:
        return c
    if kind == 1:
        return c * v
    return math.sqrt(c * c - v * v) if c > v else -math.inf


def boundary_value_shifted(kind, c, v, sign):


    if kind < 2:
        return boundary_value(kind, c, v)
    radicand = c * c - v * v + sign * 1e-15 * c * c
    return math.sqrt(radicand) if radicand > 0 else -math.inf


def boundary_crossing(f, g):

    (k1, c1), (k2, c2) = sorted([f, g])
    if (k1, k2) == (0, 1):
        return c1 / c2 if c2 > 0 else None
    if (k1, k2) == (0, 2):
        return math.sqrt(c2 * c2 - c1 * c1) if c2 > c1 else None
    if (k1, k2) == (1, 2):
        return c2 / math.sqrt(1 + c1 * c1)
    return None


def _origin_pieces(i, j, x_a, x_b, outer, r2, z2, out):

    lo, hi = math.asin(x_a) - INFLATE, math.asin(x_b) + INFLATE
    marks = [lo, hi, math.atan2(z2, r2)]
    if r2 < outer:
        marks.append(math.acos(r2 / outer))
    if z2 < outer:
        marks.append(math.asin(z2 / outer))
    marks = sorted(e for e in set(marks) if lo <= e <= hi)
    for e0, e1 in zip(marks, marks[1:]):
        mid = (e0 + e1) / 2
        limit = min([(outer, 0, outer), (r2 / math.cos(mid), 3, r2), (z2 / math.sin(mid) if mid > 0 else math.inf, 4, z2)])
        out.append((i, j, 2, e0, e1, 0, 0., limit[1], limit[2] * (1 + INFLATE)))


def pieces(mesh, box, cover_ends="single"):






    require(cover_ends in ("single", "slivers"), "cover_ends is single or slivers")
    require(all(v == 0 or 1e-12 <= abs(v) <= 1e12 for v in (*box, *mesh.r_knots[:-1], *mesh.x_knots, *(1 - mesh.x_knots))),
            "box and knots are 0 or in [1e-12, 1e12]")
    r1, r2, z1, z2 = box
    r_lo, r_hi = math.hypot(r1, z1) * (1 - INFLATE), math.hypot(r2, z2) * (1 + INFLATE)
    x_lo, x_hi = (z1 / math.hypot(r2, z1)) * (1 - INFLATE), (z2 / math.hypot(r1, z2)) * (1 + INFLATE)
    out = []
    require(r_hi < mesh.r_knots[-2], "the box lies inside the last radial knot")
    for i in range(max(np.searchsorted(mesh.r_knots, r_lo) - 1, 0), np.searchsorted(mesh.r_knots, r_hi)):
        inner, outer = mesh.r_knots[i] * (1 - INFLATE), mesh.r_knots[i + 1] * (1 + INFLATE)
        require(outer <= 200 * (r2 + z2), "radial cell at most 200 times the box")
        for j in range(max(np.searchsorted(mesh.x_knots, x_lo) - 1, 0), min(np.searchsorted(mesh.x_knots, x_hi), mesh.n_x)):
            x_a, x_b = mesh.x_knots[j], mesh.x_knots[j + 1]
            sin_a = math.sqrt((1 - x_a) * (1 + x_a))
            sin_b = math.sqrt((1 - x_b) * (1 + x_b))
            if i == 0 and r1 == 0 and z1 == 0:
                _origin_pieces(i, j, x_a, x_b, outer, r2, z2, out)
                continue
            if x_a + x_b < 2 ** .5:
                kind = 0
                lower = [(0, r1), (1, sin_b / x_b * (1 - INFLATE))]
                upper = [(0, r2), (2, outer)] + ([(1, sin_a / x_a * (1 + INFLATE))] if x_a > 0 else [])
                v_start, v_end = max(z1, inner * x_a * (1 - INFLATE)), min(z2, outer * x_b * (1 + INFLATE))
            else:
                kind = 1
                lower = [(0, z1), (1, x_a / sin_a * (1 - INFLATE))]
                upper = [(0, z2), (2, outer)] + ([(1, x_b / sin_b * (1 + INFLATE))] if sin_b > 0 else [])
                v_start, v_end = max(r1, inner * sin_b * (1 - INFLATE)), min(r2, outer * sin_a * (1 + INFLATE))
            require(x_b <= .87 if kind == 0 else x_a >= .5, "polar cells narrow enough for the error bound of the circles")
            if inner > 0:
                lower.append((2, inner))
            if v_start > v_end:
                continue
            marks = {v_start, v_end} | ({inner} if v_start < inner < v_end else set())
            curves = lower + upper
            for f in curves:
                for g in curves:
                    meet = boundary_crossing(f, g) if f[0] < g[0] else None
                    if meet is not None and v_start < meet < v_end:
                        marks.add(meet)
            marks = sorted(marks)
            sliver = 1e-10 * (r2 + z2)
            if len(marks) == 1:
                marks = marks * 2
            for a, b in zip(marks, marks[1:]):
                _cover_interval(out, i, j, kind, a, b, lower, upper, sliver, 1e-13 * (r2 + z2), cover_ends)
    P = np.array(out, float)

    return np.c_[P, np.zeros(len(P)), np.ones(len(P))]


def _cover_interval(out, i, j, kind, a, b, lower, upper, sliver, tol, cover_ends):
    mid = (a + b) / 2
    lo = max(lower, key=lambda f: boundary_value(*f, mid))
    hi = min(upper, key=lambda f: boundary_value(*f, mid))

    def gap(v):
        below, above = boundary_value_shifted(*lo, v, -1), boundary_value_shifted(*hi, v, 1)
        return -math.inf if below == -math.inf else below - above
    if gap(a) > tol and gap(b) > tol:
        return
    row = lo + hi
    if gap(mid) <= 0 or b - a <= 4 * sliver:
        out.append((i, j, kind, a, b) + row)
        return
    if cover_ends == "single":
        if gap(a) <= tol:
            out.append((i, j, kind, a, a + sliver) + row)
            a += sliver
        if gap(b) <= tol:
            out.append((i, j, kind, b - sliver, b) + row)
            b -= sliver
        require(gap(a) > tol and gap(b) > tol, "cover of the interval")
        return
    width_a = width_b = sliver
    while gap(a) <= tol and a < b:
        end = min(a + width_a, b)
        out.append((i, j, kind, a, end) + row)
        a = end
        width_a *= 8
    while gap(b) <= tol and a < b:
        end = max(b - width_b, a)
        out.append((i, j, kind, end, b) + row)
        b = end
        width_b *= 8
    require(a >= b or (gap(a) > tol and gap(b) > tol), "cover of the interval")


class Disc:





    def __init__(self, centre, radius):
        size = centre.abs()
        monitor.disc(size)
        self.centre = centre
        self.radius = (radius + DISC_INFLATION * size) * (1 + DISC_INFLATION) + DISC_FLOOR

    def __add__(self, o):
        if isinstance(o, Disc):
            return Disc(self.centre + o.centre, self.radius + o.radius)
        return Disc(self.centre + o, self.radius)

    def __sub__(self, o):
        if isinstance(o, Disc):
            return Disc(self.centre - o.centre, self.radius + o.radius)
        return Disc(self.centre - o, self.radius)

    def __mul__(self, o):
        if isinstance(o, Disc):
            return Disc(self.centre * o.centre,
                        (self.centre.abs() * o.radius + o.centre.abs() * self.radius + self.radius * o.radius) * (1 + 1e-14))
        monitor.disc(abs(o))
        return Disc(self.centre * o, self.radius * abs(o) * (1 + 1e-14))

    def inv(self):
        size = self.centre.abs() * (1 - 2e-15)
        monitor.disc(size, True)
        apart = size > self.radius * (1 + 1e-9)
        return Disc(1 / self.centre, torch.where(apart, self.radius / (size * (size - self.radius)) * (1 + 1e-13), math.inf))

    def sqrt(self):

        size = self.centre.abs()
        monitor.disc(size, True)
        right = self.centre.real > self.radius * (1 + 1e-9)
        root = self.centre.sqrt()
        spread = root.abs() * (1 - (1 - (self.radius / size).clamp(max=1)).sqrt()) * (1 + 1e-9) + 1e-14 * root.abs()
        return Disc(root, torch.where(right, spread, math.inf))

    def cos_sin(self):
        size = self.centre.abs()
        monitor.disc(size, True)
        err = (self.radius + 1e-15) * torch.cosh(self.centre.imag.abs() + self.radius) * (1 + 1e-13)
        c, s = torch.cos(self.centre), torch.sin(self.centre)
        finite_in = torch.isfinite(self.centre) & torch.isfinite(self.radius) & torch.isfinite(err)
        c_ok, s_ok = finite_in & torch.isfinite(c), finite_in & torch.isfinite(s)
        zero = torch.zeros_like(c)
        return (Disc(torch.where(c_ok, c, zero), torch.where(c_ok, err, math.inf)),
                Disc(torch.where(s_ok, s, zero), torch.where(s_ok, err, math.inf)))

    def upper(self):

        return (self.centre.abs() + self.radius) * (1 + 1e-14)

    def ellipse(self):

        half_sum = (((self.centre - 1).abs() + (self.centre + 1).abs()) / 2 + self.radius) * (1 + 1e-14)
        return half_sum + (half_sum * half_sum - 1).clamp(min=0).sqrt()

    def _select(mask, a, b):
        out = Disc.__new__(Disc)
        out.centre, out.radius = torch.where(mask, a.centre, b.centre), torch.where(mask, a.radius, b.radius)
        return out

    select = staticmethod(_select)


def param_map(P, s1, s2, disc):


    def col(k):
        return P[:, k:k + 1]
    outer = s1 * ((col(4) - col(3)) / 2) + (col(4) + col(3)) / 2
    inner = s2 * ((col(10) - col(9)) / 2) + (col(10) + col(9)) / 2
    polar = col(2) == 2
    if disc:
        cos, sin = outer.cos_sin()
        pick = Disc.select

        def const(a):
            return outer * 0. + a

        def root(a):
            return a.sqrt()

        def recip(a):
            return a.inv()
    else:
        cos, sin = torch.cos(outer), torch.sin(outer)
        pick = torch.where

        def const(a):
            return outer * 0 + a
        root = torch.sqrt

        def recip(a):
            return 1 / a
    one = const(1.)

    def curve(kind, c):
        return pick(kind == 0, const(c),
                    pick(kind == 1, outer * c,
                         pick(kind == 2, root(pick(kind == 2, const(c * c) - outer * outer, one)),
                              pick(kind == 3, recip(pick(kind == 3, cos, one)) * c, recip(pick(kind == 4, sin, one)) * c))))
    lo, hi = curve(col(5), col(6)), curve(col(7), col(8))
    w = lo + (hi - lo) * inner
    rho, z = pick(polar, w * cos, pick(col(2) == 0, w, outer)), pick(polar, w * sin, pick(col(2) == 0, outer, w))
    r = pick(polar, w, root(pick(polar, one, rho * rho + z * z)))
    return rho, z, r, (cos, sin, polar)


ELLIPSES = (1.6, 2.2, 3.2, 5., 8., 14.)
CHECK_FILL = (10, 5)
BOUNDARY_POINTS = 28
CHECK_SEGMENT = 4
BOUND_SEGMENT = 8
POLAR_RHO = 2.2
POLAR_CHECK_FILL = (6, 3)
POLAR_BOUNDARY_POINTS = 24

GRID_TABLE = tuple([("fill", rho, CHECK_FILL) for rho in ELLIPSES]
                   + [("boundary", rho, (BOUNDARY_POINTS,)) for rho in ELLIPSES]
                   + [("segment", None, (CHECK_SEGMENT,)), ("segment", None, (BOUND_SEGMENT,)),
                      ("fill_mirrored", POLAR_RHO, POLAR_CHECK_FILL), ("full", POLAR_RHO, (POLAR_BOUNDARY_POINTS,))])


def ellipse_boundary(rho, n):

    theta = (np.arange(n) + .5) * np.pi / n
    a, b = (rho + 1 / rho) / 2, (rho - 1 / rho) / 2
    return a * np.cos(theta) + 1j * b * np.sin(theta), np.full(n, a * np.pi / n / 2 * (1 + 1e-12))


def ellipse_fill(rho, nx, ny):

    a, b = (rho + 1 / rho) / 2, (rho - 1 / rho) / 2
    half_x, half_y = a / nx, b / ny / 2
    real_parts = (np.arange(nx) + .5) * 2 * a / nx - a
    gx, gy = np.meshgrid(real_parts, (np.arange(ny) + .5) * b / ny)
    radius = math.hypot(half_x, half_y) * (1 + 1e-12)

    keep = (np.maximum(abs(gx) - half_x, 0) / a) ** 2 + (np.maximum(gy - half_y, 0) / b) ** 2 <= 1
    return (gx + 1j * gy)[keep], np.full(keep.sum(), radius)


def segment(n):

    return (np.arange(n) + .5) * 2 / n - 1 + 0j, np.full(n, (1 + 1e-12) / n)


def ellipse_full(rho, n):

    centres, radii = ellipse_boundary(rho, n)
    return np.r_[centres, centres.conj()], np.r_[radii, radii]


_grids = {}


def grids(axis, rho, polar, check):



    key = (axis, rho, polar, check)
    if key not in _grids:
        ell = ellipse_fill(rho, *CHECK_FILL) if check else ellipse_boundary(rho, BOUNDARY_POINTS)
        seg = segment(CHECK_SEGMENT if check else BOUND_SEGMENT)
        if polar and axis == 0:
            if check:
                centres, radii = ellipse_fill(POLAR_RHO, *POLAR_CHECK_FILL)
                seg = (np.r_[centres, centres.conj()], np.r_[radii, radii])
            else:
                seg = ellipse_full(POLAR_RHO, POLAR_BOUNDARY_POINTS)
        c1, c2 = np.meshgrid(ell[0], seg[0], indexing="ij")
        r1, r2 = np.meshgrid(ell[1], seg[1], indexing="ij")
        pair = [(to_card(c.ravel(), C128)[None], to_card(r.ravel())[None]) for c, r in ((c1, r1), (c2, r2))]
        _grids[key] = pair if axis == 0 else pair[::-1]
    return _grids[key]


def clear_caches():
    _grids.clear()

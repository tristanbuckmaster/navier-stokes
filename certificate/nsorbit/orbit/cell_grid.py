






import math

import numpy as np
import torch
from flint import arb_poly, fmpq_poly

from nsorbit.arith.balls import Ball, BandTable
from nsorbit.arith.precision import working_precision
from nsorbit.data import require
from nsorbit.orbit import tables
from nsorbit.orbit.polynomials import (
    TABLE_REL_ERR,
    balls_of_arbs,
    inner_knot_multiplicity,
    refine_breaks,
    spline_pieces,
)


def on_card(a, dtype=None):

    return torch.as_tensor(np.ascontiguousarray(a), dtype=dtype).cuda(non_blocking=True)


def ball_on_card(hi, lo, rad):

    hi, lo, rad = map(np.asarray, (hi, lo, rad))
    require(
        hi.dtype == lo.dtype == rad.dtype == np.float64
        and np.isfinite(hi).all()
        and (abs(lo) <= 2.0**-53 * abs(hi)).all()
        and (rad >= 0).all(),
        "ball data: finite normalised pairs, radii >= 0",
    )
    return Ball.leaf(*on_card(np.stack([hi, lo, rad])))


def radial_node_values(job):






    a, b, n_nodes, L0, rc, beta = job
    with working_precision(tables.PRECISION):
        t_nodes = tables.gauss_nodes(a, b, n_nodes)[0]
        L0, rc, beta = (tables.exact_arb(v) for v in (L0, rc, beta))
        R = [L0 * t / (1 - t) for t in t_nodes]
        chi_c = [r * r / (r * r + rc * rc) for r in R]
        chi_complement = [rc * rc / (r * r + rc * rc) for r in R]
        node_values = dict(
            r=R,
            K=[beta * c for c in chi_c],
            K1=[beta * 2 * c * e for (c, e) in zip(chi_c, chi_complement)],
            K2=[beta * 4 * (e - c) * c * e for (c, e) in zip(chi_c, chi_complement)],
            Z0=[beta * c for c in chi_complement],
        )
        return {
            name: np.array([tables.arb_to_ball(v) for v in values]).T
            for (name, values) in node_values.items()
        }


class CellGrid:









    def __init__(self, par, fields, chi=None, ratio=1.5, nw=8, nq=4):
        self.par = par
        self.m = par["m"]
        self.weight_degree_inner = nw
        self.nq = nq
        space_pairs = [f.sig[1:3] for F in fields for f in F["families"].values()]
        chi_knots = [float(v) for v in chi["KT"]] if chi else []
        self.t_breaks = refine_breaks(
            sorted(set().union(*[t_space[1] for (t_space, _) in space_pairs], chi_knots)), ratio
        )
        self.x_breaks = sorted(set().union(*[x_space[1] for (_, x_space) in space_pairs]))
        self.t_cells = list(zip(self.t_breaks[:-1], self.t_breaks[1:]))
        self.x_cells = list(zip(self.x_breaks[:-1], self.x_breaks[1:]))
        require(
            self.t_breaks[0] == 0 == self.x_breaks[0]
            and self.t_breaks[-1] == 1 == self.x_breaks[-1]
            and len(self.t_cells) > 1,
            "meshes cover [0,1] in t and in x, with two radial cells at least",
        )
        self.cache = {}
        self.jobs = {}
        self.dry = True
        self.chi = chi
        self.chi_degree = 0
        self.chi_class = [0] * len(self.t_cells)
        if chi:
            d = self.chi_degree = int(chi["d"])
            knots = [float(v) for v in chi["KT"]]
            require(
                knots == sorted(knots)
                and knots[: d + 1] == [0.0] * (d + 1)
                and knots[-d - 1 :] == [1.0] * (d + 1)
                and 0 < knots[d + 1]
                and knots[-d - 2] < 1,
                "chi_m: clamped knots in [0,1]",
            )
            require(
                inner_knot_multiplicity(chi["KT"], d) <= d - 2
                and all(0 <= v <= 1 for v in np.ravel(chi["C"])),
                "chi_m: of class C^2, coefficients in [0,1]",
            )
            chi_on = spline_pieces(chi)
            self.chi_pieces = [chi_on(a, b) for (a, b) in self.t_cells]
            self.chi_class = [0 if p == 0 else 1 if p == 1 else 2 for p in self.chi_pieces]
            require(
                self.chi_class[0] == 0
                and self.chi_class[-1] == 1
                and self.chi_class == sorted(self.chi_class, key=lambda v: (0, 2, 1)[v]),
                "chi_m: 0 near t = 0, 1 on the last cell, monotone classes",
            )

    def at_cell(self, i, j, N=None, slab=None):

        last = len(self.t_cells) - 1
        self.nw = self.weight_degree_inner * (2 if i == last else 1)
        self.i, self.j = i, j
        self.at_ends = (i == 0, i == last)
        self.N = N
        self.slab = slab or (0, N[0] if N else 0)
        self.nt = self.slab[1] - self.slab[0]
        return self

    def locate(self, sp, axis):

        key = ("loc", sp, axis, self.i if axis == "t" else self.j)
        if key not in self.cache:
            cell = self.t_cells[self.i] if axis == "t" else self.x_cells[self.j]
            self.cache[key] = tables.locate_cell(sp, *cell)
        return self.cache[key]

    def job(self, fn, arg):

        if self.dry:
            self.jobs[(fn, arg)] = None
            return None
        if self.jobs.get((fn, arg)) is None:
            self.jobs[(fn, arg)] = fn(arg)
        return self.jobs[(fn, arg)]

    def fill(self):

        pending = [key for (key, value) in self.jobs.items() if value is None]
        for fn in {f for (f, _) in pending}:
            args = [a for (f, a) in pending if f is fn]
            if fn is radial_node_values:
                results = map(fn, args)
            else:
                results = tables.table_pool().map(fn, args, 1)
            self.jobs.update(zip([(fn, a) for a in args], results))
        self.dry = False

    def table(self, axis, sp, e, orders):




        if axis == "t":
            cell, n = self.t_cells[self.i], self.N[0]
        else:
            cell, n = self.x_cells[self.j], self.N[1]
        key = (axis, sp, e) + cell + (n,)
        raw = self.job(tables.basis_table_on_cell, key)
        if raw is not None and (key, orders) not in self.cache:
            b = raw[:, list(orders)]
            full = BandTable.__new__(BandTable)
            self.cache[(key, orders)] = full
            full.hi, full.lo, _ = ball_on_card(*b).args
            full.start = on_card(np.zeros(n, np.int32))
            full.kappa = TABLE_REL_ERR

            beyond = np.maximum(b[2] - TABLE_REL_ERR * abs(b[0]) * (1 - 2.0**-50), 0)
            full.eta = float(beyond.max()) * (1 + 2.0**-50)
            full.stop = b.shape[2]
        full = self.cache.get((key, orders))
        if full is None or axis == "x" or self.nt == n:
            return full
        a, z = self.slab
        part = BandTable.__new__(BandTable)
        part.hi = full.hi[:, :, a:z].contiguous()
        part.lo = full.lo[:, :, a:z].contiguous()
        part.start = full.start[: self.nt]
        part.kappa = full.kappa
        part.eta = full.eta
        part.stop = full.stop
        return part

    def node_ball(self, name):






        on_x = name in ("x", "q")
        key = ("node", name, self.j if on_x else self.i, self.N[on_x])
        if key not in self.cache:
            if on_x:
                with working_precision(tables.PRECISION):
                    xs = tables.gauss_nodes(*self.x_cells[self.j], self.N[1])[0]
                    v = balls_of_arbs(xs if name == "x" else [1 - x * x for x in xs]).view(
                        lambda a: a.view(1, -1, 1)
                    )
            elif name == "bb":
                v = ball_on_card(
                    np.full((1, 1, 1), getattr(self, "kappa_centre", 0.0)),
                    np.zeros((1, 1, 1)),
                    np.full((1, 1, 1), self.kappa_bound),
                )
            elif name[0] == "c":
                p = self.chi_pieces[self.i]
                t_one_minus_t = fmpq_poly([0, 1]) * fmpq_poly([1, -1])
                d_chi = t_one_minus_t * p.derivative()
                with working_precision(tables.PRECISION):
                    h = arb_poly((p, d_chi, t_one_minus_t * d_chi.derivative(), 1 - p)[int(name[1])])
                    v = balls_of_arbs(
                        [h(t) for t in tables.gauss_nodes(*self.t_cells[self.i], self.N[0])[0]]
                    ).view(lambda a: a.view(-1, 1, 1))
            else:
                p = self.par
                node_values = self.job(
                    radial_node_values, self.t_cells[self.i] + (self.N[0], p["L0"], p["rc"], p["beta"])
                )
                v = ball_on_card(*node_values[name]).view(lambda a: a.view(-1, 1, 1))
            self.cache[key] = v
        v = self.cache[key]
        if on_x or name == "bb":
            return v
        return v[self.slab[0] : self.slab[1]]

    def forget_kappa_ball(self):

        for key in [k for k in self.cache if k[:2] == ("node", "bb")]:
            del self.cache[key]

    def weight_rule(self, deg):





        nt, pt, ps, pd, nx, py, pv = deg
        pt += 2
        ps -= 4
        mt = (max(-pt, 0), max(-ps, 0), pd)
        mx = (max(-py, 0), max(-pv, 0))
        require(
            pd >= 0
            and not (mt[0] and self.at_ends[0])
            and not (mt[1] and self.at_ends[1])
            and not (mx[0] and self.j == len(self.x_cells) - 1),
            "integrand singular on the cell",
        )
        need = (
            nt + max(pt, 0) + max(ps, 0) + (self.nw if any(mt) else 0),
            nx + max(py, 0) + max(pv, 0) + (self.nw if any(mx) else 0),
        )
        return mt, mx, need

    def weights(self, deg, signed=0):

        mt, mx, need = self.weight_rule(deg)
        N = self.N
        require(
            2 * N[0] - 1 >= need[0] and 2 * N[1] - 1 >= need[1],
            "Gauss rule too short for the degrees",
        )
        p = self.par
        w_t = self.job(
            tables.radial_weights_on_cell,
            self.t_cells[self.i] + (N[0], mt, p["L0"], p["rc"], self.nw, signed),
        )
        w_x = self.job(tables.angular_weights_on_cell, self.x_cells[self.j] + (N[1], mx, self.nw, signed))
        if self.dry:
            return None, 0.0
        a, z = self.slab
        w = (ball_on_card(*w_t[0][:, a:z])[:, None] * ball_on_card(*w_x[0])[None, :]).evaluate()
        require(math.isfinite(w_t[1]) and math.isfinite(w_x[1]) and w_t[1] >= 0 and w_x[1] >= 0,
                "errors of the weights on the cell finite and not negative")
        return w.view(lambda u: u.reshape(-1, 1)), (w_t[1] + w_x[1] + w_t[1] * w_x[1]) * (1 + 2.0**-50)

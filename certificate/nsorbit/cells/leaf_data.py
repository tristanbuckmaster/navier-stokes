







import functools
import hashlib
from fractions import Fraction

import numpy as np

from nsorbit.cells import budgets, closing
from nsorbit.cells.columns import HOLD_PARTS, column_data
from nsorbit.cells.leaf_setup import UP, binary32, shade_down
from nsorbit.data import require

K9 = 3 / 8 ** .5 * UP


BUDGET_KEYS = (('a_vK', 'a_v_K'), ('lam_s', 'lambda_s'), ('lam_v', 'lambda_v'), ('A_om', 'A_omega'), ('A_s', 'A_s'),
               ('A_v', 'A_v'), ('beta_s', 'beta_s'), ('beta_v', 'beta_v'), ('gamma', 'gamma_s'))
BASE_KEYS = ('e', 'e_omega', 'a_vK', 'A_om', 'A_s', 'A_v')
LOWERED_MODE = ('lam_s', 'lam_v', 'beta_s', 'beta_v')
LOWERED_BAND = ('Lam_s', 'Lam_v')
OUT_OF_MODE_TAG = ('k0_base', 'omega', 'omega_ref', 'n', 'l', 'y_port')


def short_tag(x):

    return hashlib.blake2b(repr(x).encode()).hexdigest()[:16]


def summary_tag(numbers, skip):

    return short_tag(sorted((k, v) for k, v in numbers.items() if k not in skip))


def lowered_within(own, low):

    for key, v in low.items():
        if own[key] is None or v is None:
            if not (own[key] is None and v is None):
                return False
        elif not (0 < v <= own[key] or own[key] == v == 0):
            return False
    return True


def cell_suprema(box, fields, oversampling, with_classes):


    from nsorbit.cells.suprema import CellSuprema
    shifts = sorted({k[1] for k in fields if k[1] != 0})
    bounds = CellSuprema(box, fields, oversampling)
    C = bounds.constants()
    C['lambda'] = max(C['lambda'], 0.)
    sup = {d: [bounds.sup_complex(name, d) for name in 'SGW'] for d in shifts if d > 0}
    classes = {}
    if with_classes:
        for d in shifts:
            if d > 0:
                part = CellSuprema(box, {k: v for k, v in fields.items() if abs(k[1]) == d}, oversampling)
                classes[d] = [part.sup(part.coefficients(name)) for name in 'SGWO'] + [part.kappa]
    return C, sup, classes


class CellBlock:


    def __init__(self, S, c, L, fields, real=False):
        opt = S.opt
        cell = S.cells['cells'][c]
        self.S, self.c, self.L, self.real, self.opt = S, c, L, real, opt
        self.box, self.J, self.coupled, self.row_factor = cell['box'], cell['J'], cell['coupled'], cell['taufac']
        self.harmonics = list(fields)
        require(self.coupled or all(a[0] == 0 for a in self.harmonics),
                'an uncoupled cell carries only n = 0 in its field')
        self.shifts = sorted({a[1] for a in self.harmonics if a[1] != 0})
        self.split_verdicts = {}
        C, self.su, self.de = S.suprema[c]
        require(set(self.de) == {d for d in self.shifts if d > 0},
                'one class of deactivated modes for each shift d > 0 of the field')
        self.C = S.eps.field_constants(c, C, self.harmonics)
        self.top_block = S.last_block(c)
        self.beta = {d: Fraction(binary32(min(opt.beta_max, opt.beta_gain * self.su[abs(d)][2]
                                                  + (opt.beta_add or opt.beta_max / 4))))
                     for d in self.shifts}
        self.own = 1 - sum(self.beta.values())
        require(self.resolved(L), 'the block is resolved on the cell')
        self.blocks = [L + d for d in [0] + self.shifts if self.resolved(L + d)]
        self._lengths()
        self.groups = self._groups() if self.shifts else None
        hold, self.ports = column_data(S, c, None if real else L)
        here = 0 if real else L
        if hold and not any(s[1] == here for part in HOLD_PARTS for s in hold[part]):
            hold = None
        self.hold = hold
        self.extra_modes = []
        if self.ports:
            pair_sums = {a + b for a in self.shifts for b in self.shifts}
            self.extra_modes = sorted(x for x in set(self.ports['w']) | set(self.ports['u'])
                                      if x[1] not in self.blocks and self.resolved(x[1]) and x[1] - L in pair_sums)
        if self.groups:
            self.groups['closing'] = self.closing_terms

    def resolved(self, l):
        return abs(l) <= self.top_block

    def crossing(self, l, d):

        return self.resolved(l + d)



    def _lengths(self):
        opt, su = self.opt, self.su
        strain = .02 * max(self.C['lambda'], 0.)
        total = K9 * sum(su[abs(d)][1] for d in self.shifts) + 1e-300

        def length(margin):
            if not (opt.eta_gain and self.shifts):
                return opt.eta_floor
            r1, r2, z1, z2 = self.box
            size = opt.eta_gain * float(np.hypot(r1 + r2, z1 + z2)) / 2
            return binary32(max(opt.eta_floor, min(size, (opt.eta_margin + margin) / total)))
        self.eta = length(strain)
        self.eta_low = length(min(strain, opt.eta_cap[0])) if opt.eta_cap else self.eta

    def eta_of(self, a, b):

        cap = self.opt.eta_cap
        return self.eta_low if cap and max(abs(a), abs(b)) <= cap[1] else self.eta

    def yg(self, l, shifts=None, eta=None):

        eta = eta or self.eta_of
        on = [d for d in (self.shifts if shifts is None else shifts) if self.crossing(l, d)]
        su = self.su
        y_omega = sum(su[abs(d)][0] for d in on)
        y_s = sum(K9 * su[abs(d)][1] * eta(l, l + d) for d in on)
        y_v = sum(K9 * su[abs(d)][1] / eta(l, l + d) for d in on)
        return [y_omega * UP, y_s * UP, y_v * UP]

    def yg_split(self, l):

        near_shifts = [d for d in self.shifts if self.S.ports_near(l, l + d)]
        far_shifts = [d for d in self.shifts if not self.S.ports_near(l, l + d)]
        near = self.yg(l, near_shifts)
        total = [(u + v) * (1 + 2. ** -50) for u, v in zip(near, self.yg(l, far_shifts))]
        if l not in self.split_verdicts:
            self.split_verdicts[l] = self.split_bounds_sums(l, near_shifts, far_shifts, total, near)
        require(self.split_verdicts[l], 'the near and far parts of y bound their sums')
        return total, near

    def split_bounds_sums(self, l, near_shifts, far_shifts, total, near):

        if not np.isfinite(total + near).all():
            return False
        su, eta = self.su, self.eta_of

        def sums(shifts):
            on = [d for d in shifts if self.crossing(l, d)]
            s0 = [Fraction(float(su[abs(d)][0])) for d in on]
            s1 = [Fraction(float(su[abs(d)][1])) for d in on]
            e = [Fraction(float(eta(l, l + d))) for d in on]
            return (sum(s0, Fraction(0)), sum((a * b for a, b in zip(s1, e)), Fraction(0)),
                    sum((a / b for a, b in zip(s1, e)), Fraction(0)))

        def bound(y, s):
            return (y[0] >= s[0] and y[1] >= 0 and 8 * y[1] ** 2 >= 9 * s[1] ** 2
                    and y[2] >= 0 and 8 * y[2] ** 2 >= 9 * s[2] ** 2)

        y_near = [Fraction(float(v)) for v in near]
        y_far = [Fraction(float(u)) - v for u, v in zip(total, y_near)]
        return min(y_near) >= 0 and bound(y_near, sums(near_shifts)) and bound(y_far, sums(far_shifts))

    def upsilon(self, a, b):

        opt = self.opt
        return binary32(min(opt.upsilon_gain * self.S.row_weight(a) * self.row_factor,
                            opt.upsilon_strain * max(self.C['lambda'], .25) / self.su[abs(a - b)][2] ** 2))



    def _groups(self):
        J, L = self.J, self.L

        def raw(s, g):
            return self.own if s[1] == g else self.beta.get(g - s[1], 0)

        @functools.cache
        def reaches(n, d):
            return any(a[1] == d and abs(n + a[0]) <= J for a in self.harmonics)

        @functools.cache
        def seers(s):
            return [s[1] + d for d in [0] + self.shifts if self.resolved(s[1] + d) and reaches(s[0], d)]

        @functools.cache
        def share(s, g):
            seeing = seers(s)
            if g not in seeing:
                return Fraction(0)
            return raw(s, g) / sum(raw(s, x) for x in seeing)

        def total_share(s):
            return sum(share(s, x) for x in seers(s))

        def designated(s):
            return L == min([x for x in seers(s) if x == L])

        self.share = share
        return dict(group_of=lambda g: g, own=L, upsilon=self.upsilon, share=share, with_cols=False,
                    total_share=total_share, designated=designated)



    def _closing_base(self, a, b):
        C = self.C
        return tuple(closing.closing_coefficients(a, b, self.row_factor, C['lambda'], self.yg(a)[0],
                                                  self.su[abs(a - b)][2], len(self.shifts)))

    def _closing_capped(self, a, b):
        x = self._closing_base(a, b)
        far, d = self.opt.closing_far, abs(a - b)
        if not far or d < 3 or max(abs(a), abs(b)) > far[1]:
            return x
        S, p = self.S, far[0]
        t = S.row_weight(a) * self.row_factor
        y = 400 / (p * S.row_weight(a) * self.row_factor * {3: 1., 4: 6.}.get(d, 30.))
        if self.opt.closing_far_root:
            root = (t * max(self.C['lambda'], .25) / (11 if abs(a) <= 4 else 21)) ** .5 / self.su[d][2]
            y = max(y, 1 / max(t / 2, root))
        else:
            y = max(y, 0)
        low = max(x[0], y)
        return (low, max(x[0] + x[1] - low, 0.)) + x[2:]

    def closing_terms(self, a, b, row):

        return (self._closing_capped(a, b) + (0., 0.))[:6] + (0., 1.)



    def degree(self):
        return self.S.Q_of[self.c]

    def start_degree(self, Q, cache):

        S, opt, c, box = self.S, self.opt, self.c, self.box
        self.Q = Q
        self.ell = binary32((box[1] - box[0]) / 2 / np.sqrt(opt.Q * (opt.Q + 1)))
        self._k0 = {}
        self._bands = {}
        self.lowering_top = min(opt.lowering_reach, self.top_block)
        self.lowered = cache.setdefault((c, Q), {})
        for key in [k for k in cache if k[0] != c]:
            del cache[key]
        self.default_weights = (opt.theta - opt.c, 1 - opt.theta, Fraction(0), Fraction(1, 4) - opt.c * opt.w0,
                                Fraction(0))
        if self.groups:
            self.groups['band_weight'] = self.band_weight

    def weights_of_band(self, s):

        S = self.S
        lowered_weights = [shade_down(w) for w in S.weights(self.c, *s)]
        return budgets.band_weights(self.box, s[0] * S.m, *lowered_weights, self.C, self.ell,
                                    S.eps.band_charges(self.c, s, self.ell))

    def _band_own(self, s):
        w = self.weights_of_band(s)
        require(w is not None, 'band weights exist for the band mode ' + repr(s))
        return dict(n=s[0], l=s[1], Lam_s=w[0], Lam_v=w[1])

    def _band_or_none(self, n, l):
        w = self.weights_of_band((n, l))
        return w and dict(Lam_s=w[0], Lam_v=w[1])

    def band(self, s):
        if s not in self._bands:
            self._bands[s] = self.lower(s[0], s[1], self._band_own(s), LOWERED_BAND, self._band_or_none)
        return self._bands[s]

    def band_weight(self, s, lr=0):

        opt, far = self.opt, abs(s[0]) > self.J
        if opt.closing_base_from and abs(lr) >= opt.closing_base_from:
            if not far:
                return None
            w = budgets.band_weights(self.box, s[0] * self.S.m, *[shade_down(x) for x in self.default_weights],
                                     self.C, self.ell)
            return w[0] if w else None
        return self.band(s)['Lam_s'] if far and self.resolved(s[1]) else None

    def lower(self, n, l, own, keys, numbers_of):

        if abs(l) > self.lowering_top:
            return own
        key = (abs(n), keys)
        if key not in self.lowered:
            top = self.lowering_top
            found = [z for sign in (1, -1) for t in range(-top, top + 1) for z in [numbers_of(sign * n, t)] if z]
            self.lowered[key] = {k: None if found[0][k] is None else min(z[k] for z in found) for k in keys}
        low = self.lowered[key]
        require(lowered_within(own, low), 'lowered numbers are positive and at most the own numbers')
        return {**own, **low}



    def shares_of(self, l):
        opt = self.opt
        return opt.shares_low if opt.shares_low and abs(l) <= opt.l_shares_low else opt.shares

    def charges(self, n, l):

        S = self.S
        return S.eps.mode_charges(self.c, self.box, n, l, S.m, self.Q, S.weights(self.c, n, l), shade_down, self.C,
                                  self.ell, self.shares_of(l), binary32(S.row_weight_nominal(l) * self.row_factor))

    def budgets_of(self, n, l):
        b = self.charges(n, l)[0]
        return None if b is None else {name: b[budget] for name, budget in BUDGET_KEYS}

    def k0_numbers(self, n):

        if abs(n) not in self._k0:
            w = self.default_weights
            b = budgets.tail_budgets(self.box, n * self.S.m, self.Q, *[shade_down(x) for x in w], self.C, self.ell,
                                     tuple(self.opt.shares))
            numbers = {name: b[budget] if b else 0. for name, budget in (BUDGET_KEYS[0],) + BUDGET_KEYS[3:6]}
            self._k0[abs(n)] = dict(e=w[0], e_omega=w[1], a_om=w[2], a_s=w[3], a_v=w[4], valid=bool(b), **numbers)
        return self._k0[abs(n)]

    def mode(self, n, l, raised=True):

        opt = self.opt
        x = self.lower(n, l, self._mode(n, l, raised), LOWERED_MODE, self.budgets_of)
        if not (raised and opt.c_raise and abs(l) <= opt.l_raise):
            return x
        base = x.get('closing_base') or {k: x[k] for k in BASE_KEYS}
        return dict(x, e=Fraction(x['e']) + opt.c_raise, a_s=Fraction(x['a_s']) + opt.c_raise * opt.w0,
                    closing_base=base)

    def _mode(self, n, l, raised):
        S, opt, de = self.S, self.opt, self.de
        w = S.weights(self.c, n, l)
        b, extra = self.charges(n, l)
        require(b is not None, '(M2) holds for the mode ' + repr((n, l)))
        split = self.ports and max(self.shifts) > opt.port_reach
        if opt.eta_cap and not raised:
            y = self.yg(l, eta=lambda *pair: self.eta)
        elif raised and split:
            y = self.yg_split(l)[0]
        else:
            y = self.yg(l)
        off = [d for d in de if abs(l) + d > self.top_block]
        if off:
            beta, ell = S.rule.beta, self.ell
            added = dict(x_om=sum(beta * de[d][0] for d in off),
                         x_s=sum(beta * .5 * de[d][4] * de[d][1] * ell for d in off),
                         x_v=sum(beta * .5 * de[d][4] * de[d][1] / ell for d in off),
                         ups=len(off) / S.rule.upsilon)
            for k, v in added.items():
                extra[k] = (extra.get(k, 0.) + v) * UP
        k0 = self.k0_numbers(n)
        top = opt.closing_base_from
        base = top and abs(l) >= top
        if base:
            lr = top if l > 0 else -top
        else:
            lr = l if top or l == 0 else S.run_of(l)[0]
        a = Fraction(S.a) * S.m
        out = {}
        if base and k0['valid']:
            out['closing_base'] = k0
        out.update(k0_base=k0, omega_ref=a * (2 * lr - n), n=n, l=l, omega=a * (2 * l - n), has_rows=True,
                   tau=binary32(S.row_weight(l) * self.row_factor), e=w[0], e_omega=w[1])
        out.update(extra)
        if split:
            out['y_port'] = tuple(self.yg_split(l)[1])
        out.update(y_om=y[0], y_s=y[1], y_v=y[2])
        out.update({name: b[budget] for name, budget in BUDGET_KEYS})
        return out



    def band_of(self, js):

        J, L = self.J, self.L
        reach = 2 * max(self.shifts + [0])
        near = {(n, l) for l in range(L - reach, L + reach + 1) if self.resolved(l) for n in range(-J, J + 1)}
        images = {(n + a[0], L + a[1]) for n in js for a in self.harmonics}
        images |= {(n - a[0], L - a[1]) for n in js for a in self.harmonics}
        return [self.band(s) for s in sorted(images) if s not in near and self.resolved(s[1])]

    def hold_columns(self, js):

        hold = self.hold
        if not hold:
            return None
        degree = max(t.shape[-1] for part in HOLD_PARTS for t in hold[part].values()) - 1
        here = {part: {s: v for s, v in hold[part].items() if s[1] == self.L and s[0] in js} for part in HOLD_PARTS}
        if not any(here.values()):
            return None
        return dict(k=hold['k'], d=degree, **here)

    def tag(self):

        return short_tag((sorted(self.C.items()), sorted(self.su.items()), sorted(self.de.items()), self.top_block,
                          sorted(self.beta.items()), self.ell, self.row_factor, self.J, self.Q,
                          self.S.eps.numbers_used(self.c, holds=False)))

    def share_summary(self, band, info):

        if not self.groups:
            return {}
        J, L, share = self.J, self.L, self.share
        patterns, which = [], {}
        sources = [(n, l) for l in self.blocks for n in range(-J, J + 1)] + sorted(band)
        for s in sources:
            values = [(d, share(s, s[1] + d)) for d in [0] + self.shifts if self.resolved(s[1] + d)]
            total = sum(v for _, v in values)
            require((all(v >= 0 for _, v in values) and total == 1) or (total == 0 == share(s, L)),
                    'the shares of the source ' + repr(s) + ' are >= 0 and add up to 1')
            pattern = tuple((d, str(v)) for d, v in values if v)
            if pattern not in patterns:
                patterns.append(pattern)
            which[s] = patterns.index(pattern)
        crossing_shifts = [d for d in self.shifts if self.crossing(L, d)]
        pairs = [(L, L + d) for d in crossing_shifts]
        pairs += [(b, a) for a, b in pairs]
        terms = {}
        for a, b in pairs:
            if (b, a) < (0, 0):
                a, b = -a, -b
            row = dict(tau=binary32(self.S.row_weight(a) * self.row_factor))
            terms[a, b] = repr(self.groups['closing'](a, b, row))
        return dict(shp=patterns, sh=which, bpc=info.get('band_port_coefficients') or {}, dp=self.opt.port_reach,
                    bp=self.opt.band_ports, beta={d: 1. for d in crossing_shifts}, yg=self.yg(L), su=self.su,
                    term=terms)

    def free_data_table(self, band, info):

        S, opt, J, L = self.S, self.opt, self.J, self.L
        modes = [(n, l) for l in self.blocks for n in range(-J, J + 1)]
        band_modes = sorted(band)
        table = opt.row_weights
        return dict(wa=info.get('shares'),
                    wt={s: repr(S.weights(self.c, *s)) for s in modes + band_modes},
                    last_block=self.top_block, closing_rule=2,
                    mdh={s: summary_tag(self.mode(*s, raised=False), OUT_OF_MODE_TAG) for s in modes},
                    bdh={s: summary_tag(self.band(s), ('n', 'l')) for s in band_modes},
                    remainder_tag=short_tag(S.eps.numbers_used(self.c)),
                    **self.share_summary(band, info),
                    l=L, lc=0 if self.real else -1, W=sorted(self.harmonics), DL=self.shifts,
                    be={d: str(v) for d, v in self.beta.items()}, own=str(self.own), G=self.blocks,
                    cl={l: [d for d in self.shifts if self.crossing(l, d)] for l in self.blocks},
                    ey={d: self.eta_of(L, L + d) for d in self.shifts if self.crossing(L, d)},
                    band=band_modes,
                    tau={l: binary32(S.row_weight(l) * self.row_factor) for l in self.blocks},
                    Q=self.Q, ell=self.ell, J=J, exact_groups=0,
                    column_sources=sorted(info.get('column_sources') or []),
                    lp3=(opt.port_reach_low, opt.l_ports_low), dc=(str(opt.c_raise), opt.l_raise),
                    tlo=','.join('%d:%g' % (a, tau) for a, tau in table) if table else '')

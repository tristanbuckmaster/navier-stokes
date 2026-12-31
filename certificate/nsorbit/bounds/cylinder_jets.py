






from math import comb

from ..arith.balls import Ball, Exact
from ..arith.checks import require

ZERO = Exact(0, 0, True)


def axis_symbol(name, along_x):

    return Ball('symbol', ((name,),), False, (5,) if along_x else (3,))


class RhoJets:


    def __init__(self, p, table):
        self.p = p
        self.F = table
        self.order = len(table) - 1

    def build(self, entry, order):
        return RhoJets(self.p, [[entry(a, b) for b in range(order + 1 - a)] for a in range(order + 1)])

    def times_x(self, x):
        F = self.F
        return self.build(lambda a, b: x * F[a][b] + (b * F[a][b - 1] if b else ZERO), self.order)

    def times_q(self, x, q):
        F = self.F
        return self.build(lambda a, b: q * F[a][b] - (2 * b * (x * F[a][b - 1]) if b else ZERO)
                          - (b * (b - 1) * F[a][b - 2] if b > 1 else ZERO), self.order)

    def times_r_power(self, n, r_n):

        F = self.F
        return self.build(lambda a, b: r_n * sum((comb(a, c) * n ** (a - c) * F[c][b] for c in range(a + 1)), ZERO),
                          self.order)

    def shifted_D(self):
        F = self.F
        return self.build(lambda a, b: F[a + 1][b], self.order - 1)

    def shifted_x(self):
        F = self.F
        return self.build(lambda a, b: F[a][b + 1], self.order - 1)

    def scaled(self, c):
        F = self.F
        return self.build(lambda a, b: c * F[a][b], self.order)


class CylinderCalculus:


    def __init__(self):
        self.x = axis_symbol('x', True)[None, :]
        self.q = axis_symbol('q', True)[None, :]
        r, inv_r = axis_symbol('r', False)[:, None], axis_symbol('ri', False)[:, None]
        self.r_power = {1: r, 2: r * r, -1: inv_r, -2: inv_r * inv_r}
        self.rho_power = {1: r * axis_symbol('Q', True)[None, :], -1: inv_r * axis_symbol('iQ', True)[None, :]}

    def add(self, f, g, c=1):

        while f.p > g.p:
            f = RhoJets(f.p - 2, f.times_q(self.x, self.q).times_r_power(2, self.r_power[2]).F)
        while g.p > f.p:
            g = RhoJets(g.p - 2, g.times_q(self.x, self.q).times_r_power(2, self.r_power[2]).F)
        require(f.p == g.p, "summands with the same parity of the power of rho")
        return f.build(lambda a, b: f.F[a][b] + c * g.F[a][b], min(f.order, g.order))

    def d_rho(self, f):

        g = self.add(f.shifted_D(), f.shifted_x().times_x(self.x), -1)
        g = RhoJets(f.p + 1, g.times_r_power(-2, self.r_power[-2]).F)
        return self.add(g, RhoJets(f.p - 1, f.scaled(f.p).F)) if f.p else g

    def d_z(self, f):

        return self.add(f.shifted_D().times_x(self.x), f.shifted_x().times_q(self.x, self.q)).times_r_power(-1, self.r_power[-1])

    def gradient(self, v, i_mu):


        if not (isinstance(i_mu, Exact) and i_mu.zero()):
            azimuthal = [self.add(v[0].scaled(i_mu), v[1], -1), self.add(v[1].scaled(i_mu), v[0]), v[2].scaled(i_mu)]
        else:
            azimuthal = [v[1].scaled(-1), v[0], v[2].scaled(i_mu)]
        return [[self.d_rho(v[a]), RhoJets(azimuthal[a].p - 1, azimuthal[a].F), self.d_z(v[a])] for a in range(3)]

    def value(self, f):

        v = f.F[0][0]
        for _ in range(abs(f.p)):
            v = v * self.rho_power[1 if f.p > 0 else -1]
        return v

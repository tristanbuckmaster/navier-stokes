






from fractions import Fraction

import numpy as np

from ..arith.checks import require

TINY = Fraction(1, 10 ** 15)
PERPENDICULAR_PARTS = ("pW", "pO", "pS", "pG", "pX")


def _near_above(x, y):
    return 0 <= Fraction(x) - y < TINY


def _shares_ok(shares):
    s = [Fraction(float(x)) for x in shares]
    return len(s) == 6 and min(s) >= 0 and 0 < sum(s) <= 1 + TINY and s[0] > 0 and s[1] > 0


def _rows_ok(row_weights):
    return row_weights is None or (row_weights == sorted(row_weights) and all(t >= 0 for _, t in row_weights))


def _far_ok(closing_far):
    return closing_far is None or Fraction(closing_far[0]) > 0


def mode_rule_tests(table, cells, harmonics, eps_cells, join, other_runs, ported_runs, d8):





    T = {}
    shift_max = max(max(list(v["DL"]) + [0]) for v in cells.values())
    l_star = join.l_star
    reach = max(v["J"] for v in cells.values()) + max(abs(n) for n, _ in harmonics)
    columns = [table.cell_column[k] for k in sorted(cells)]
    low = np.full(5, np.inf)
    for a in range(l_star + 1):
        for b in range(l_star + reach + 1):
            v = table.all_cells(a, b)[:, columns]
            low = np.minimum(low, np.where(np.isfinite(v).all(1), v.min(1), -np.inf))
    T["e > 0, a_omega >= 0, finite"] = bool(low[0] > 0 and low[2] >= 0 and np.isfinite(low).all())
    T["e_omega >= 0 before any clamp"] = bool(low[1] >= 0)
    depths = [int(x) for x in table.depths]
    T["depths, levels"] = (depths[0] == 0 and depths == sorted(set(depths)) and table.levels == sorted(set(table.levels))
                           and table.levels[-1] == l_star and all(table.last_block(k) in table.levels for k in cells)
                           and set(cells) <= set(table.cell_column))
    T["c, w0 of the tables at or just above those of the forms"] = _near_above(table.c, join.c) and _near_above(table.w0, join.w0)
    T["theta"] = abs(Fraction(table.theta) - join.theta) < TINY and join.c < join.theta < 1
    T["beta, upsilon > 0"] = table.beta > 0 and table.upsilon > 0
    T["shares"] = all(map(_shares_ok, [join.shares] + ([join.shares_low] if join.shares_low else [])))
    T["band share and beta"] = (0 < join.theta_B < 1 and min(join.beta_max, join.beta_gain, join.beta_add) >= 0
                                and join.beta_max > 0 and join.beta_gain > 0)
    T["shifts below the closing base; positive lengths"] = (shift_max < join.closing_base_from
                                                             and min(join.eta_floor, join.eta_gain, join.eta_margin, d8) > 0)
    T["no ports on the band"] = all(o.band_ports == 0 for o in [join] + list(other_runs))
    T["row weights, far closings, reach, low shares"] = (all(_rows_ok(o.row_weights) and _far_ok(o.closing_far)
                                                              for o in [join] + list(other_runs))
                                                          and join.port_reach >= 0 and join.l_shares_low >= 0
                                                          and join.common_part in (0, 1))
    T["low reach of the ports equal in every run with ports"] = all((z.port_reach_low, z.l_ports_low) == (join.port_reach_low, join.l_ports_low)
                                                                    for z in ported_runs)
    T["no perpendicular parts in the error data"] = not any(x.get(k) for x in eps_cells.values() for k in PERPENDICULAR_PARTS)
    failed = [k for k, v in T.items() if not v]
    return dict(tests={k: bool(v) for k, v in T.items()}, minima=dict(zip(("e", "e_omega", "a_omega", "a_s", "a_v"), map(float, low))),
                failed=failed, passed=not failed)

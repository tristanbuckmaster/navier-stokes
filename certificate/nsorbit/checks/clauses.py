





import math
import sys
from fractions import Fraction

import numpy as np
from flint import arb

from .. import final
from ..arith.precision import working_precision
from ..data import require

WEIGHT_MAX = Fraction(39, 50)
LARGEST = Fraction(sys.float_info.max)


INSTANCE_VALUES = {"tau": Fraction(400), "c": Fraction(3, 50), "t": Fraction(1000), "c_mu": Fraction(1, 10),
                   "mu": Fraction(1), "k": Fraction(48), "m": Fraction(19)}


FIXED_INSTANCE = {"supBound": Fraction(1137, 100000), "sizeBound": Fraction(59, 250000)}


STATED = {"omega_low": Fraction("17.4245481"), "omega_high": Fraction("17.4245483"), "x_star": Fraction("6.452e-6"),
          "x_pi": Fraction("2.473e-5"), "form_bound": Fraction("635.4"), "rho": Fraction("2.321e-4"),
          "r_inf": Fraction("7.1e-3")}




def dyadic(x):

    mantissa, exponent = (int(v) for v in x.man_exp())
    return Fraction(mantissa * 2 ** exponent) if exponent >= 0 else Fraction(mantissa, 2 ** -exponent)


def up(b):

    return dyadic(b.upper())


def upper_end(x):
    return x if isinstance(x, Fraction) else up(x)


def lower_end(x):
    return x if isinstance(x, Fraction) else dyadic(x.lower())


def double_above(x):

    if x > LARGEST:
        return math.inf
    if x < -LARGEST:
        return -sys.float_info.max
    d = float(x)
    return d if Fraction(d) >= x else math.nextafter(d, math.inf)


def double_below(x):

    return -double_above(-x)


def outcome(holds, left, right):

    return {"holds": bool(holds),
            "left": None if left is None else double_above(upper_end(left)),
            "right": None if right is None else double_below(lower_end(right))}


def at_most(left, right, strict=False):

    return outcome(left < right if strict else left <= right, left, right)


def not_negative(value, strict=False):

    return at_most(Fraction(0), value, strict)


def over_components(relations):

    worst, worst_key = None, None
    for left, right, _ in relations:
        low = lower_end(right)
        key = (1, 0) if low <= 0 else (0, upper_end(left) / low)
        if worst_key is None or key > worst_key:
            worst, worst_key = (left, right), key
    result = outcome(all(holds for _, _, holds in relations), *worst)
    result["components"] = len(relations)
    return result


def signs_over_components(values):

    smallest = min(values)
    result = outcome(all(v >= 0 for v in values), Fraction(0), smallest)
    result["components"] = len(values)
    return result




def agmon_factor(w):

    return (2 * arb.pi()).rsqrt() * (2 * w.sqrt()).rsqrt()


def coercive_l2_side(eps_sup, eps_grad_sup, ratio, weight, coercivity, c_mu):

    return ((1 + eps_sup + eps_grad_sup / weight.sqrt()) ** 2 / coercivity + ratio / c_mu).sqrt() / coercivity.sqrt()





THETA, PHI, FLUX, REMAINDER, ROUNDING, GROWTH = 0, 1, 2, 3, 4, 5
VALUE, GRADIENT, SHARP, SHARP_ROUNDING = 6, 7, 8, 9
NORM_COLUMNS = 10
ADJOINT_UP = 1 + 1e-9
AZIMUTHAL = Fraction(9, 5)
CONTROL = Fraction(1, 10 ** 8)


def adjoint_defects(norms, params, factor, sharp_divisor):




    radius = [Fraction(v) for v in params["radius"]]
    rho = [Fraction(v) for v in params["rho_shape"]]
    m = int(params["m"])
    n_sharp = int(params["rows_with_sharper_drift"])
    require(len(rho) == len(radius) == len(params["d_a"]) and min(rho) > 0 and n_sharp <= len(norms),
            "one weight and one drift for every radius; the sharper bound only for adjoints that exist")
    w0 = final.ball(Fraction(params["w0"]))
    up_factor = final.ball(Fraction(ADJOINT_UP))
    spread = final.ball(sum(r * r / q for r, q in zip(radius, rho))).sqrt()
    shift = final.ball(sum(abs(2 * m * Fraction(d) * r) for d, r in zip(params["d_a"], radius)) / 2)
    out = []
    for j, row in enumerate(norms):
        require(len(row) == NORM_COLUMNS and all(v >= 0 for v in row), "the norms of an adjoint are not negative")
        N = [final.ball(v) for v in row]
        remainder, growth, sharp = factor * N[REMAINDER], factor * N[GROWTH], factor * N[SHARP]
        linear = w0 * N[PHI] + N[FLUX] + remainder + N[ROUNDING]
        base = (N[THETA] ** 2 + linear ** 2 / w0).sqrt() * up_factor
        gradient = 2 * N[GRADIENT]
        if j < n_sharp:
            gradient = gradient.min(((sharp + N[SHARP_ROUNDING]) ** 2 + (N[GRADIENT] / sharp_divisor) ** 2).sqrt())
        box = (spread * (N[VALUE] + gradient) + shift * growth) / w0.sqrt()
        out.append((base + box) * up_factor)
    return out


def inclusions(quad, defect, error, offset, scale, radius, indices, rho, mw):

    relations = []
    for n, j in enumerate(indices):
        left = (ball_of(quad[n]) * (2 * rho) ** 2
                + 2 * rho * (ball_of(defect[n]) ** 2 + (ball_of(error[n]) / mw) ** 2).sqrt() + ball_of(offset[n]))
        right = abs(ball_of(scale[j])) * ball_of(radius[j])
        relations.append((left, right, left <= right))
    return relations


def ball_of(x):

    return final.ball(x) if isinstance(x, Fraction) else x


def largest_ratio(relations):

    ratios = [upper_end(left) / lower_end(right) if lower_end(right) > 0 else math.inf for left, right, _ in relations]
    return double_above(max(ratios)) if all(r != math.inf for r in ratios) else math.inf


def certificate(ctx):

    from ..driver.stages import BY_NAME
    read = [stage for stage, _ in final.SOURCES.values()] + final.CONSISTENCY_SUMMARIES + list(BY_NAME["final"].reads)
    summaries = {stage: ctx.store.summary(stage) for stage in dict.fromkeys(read)}
    final.stages_passed(summaries)
    q = final.gather(summaries)
    p = final.parameters(ctx.params)
    final.check_consistency(q, p)
    require(ctx.store.summary("final").get("passed") is True, "the last inequalities hold")
    params = ctx.params
    exact, ball = final.exact, final.ball
    count, weights = q["summaries"]["count"], q["summaries"]["weights"]

    with working_precision(final.PRECISION):
        S = 2 / arb(3).sqrt()
        _, _, chain_tests, parts = final.last_inequalities(q, p, sobolev=S, details=True)
        components = parts["components"]


        weight, coercivity, pin_weight = exact(count["w0"]), exact(count["c"]), exact(count["t"])
        c_mu, multiplier_weight, twist = exact(p["c_mu"]), exact(p["mu"]), Fraction(2)
        radius, scale = [exact(v) for v in p["radius"]], [exact(v) for v in p["s"]]
        stiff_radius, stiff_offset, stiff_norm, target_gap = exact(params["eps_s"]), Fraction(0), Fraction(0), Fraction(0)
        eps_sup, eps_grad_sup, ratio = (exact(weights[name]) for name in ("sup_epsilon", "sup_grad_epsilon", "varkappa"))
        coercive_l2_left = coercive_l2_side(ball(eps_sup), ball(eps_grad_sup), ball(ratio), ball(weight),
                                            ball(coercivity), ball(c_mu))
        coercive_pin_left = (ball(pin_weight) / ball(coercivity)).sqrt()
        coercive_l2, coercive_pin = up(coercive_l2_left), up(coercive_pin_left)
        row_bound, transfer_loss = up(parts["K_pi_undivided"]), up(parts["eta"])
        coercive_total = (coercive_l2 + row_bound) / (1 - transfer_loss) if transfer_loss < 1 else None
        gap_size, form_shift = up(parts["epsilon"]), up(parts["epsilon_prime"])
        model_form_bound, form_bound = up(parts["model_form"]), up(parts["M_minus"])
        actuator_bound, defect_max = up(parts["beta_norm"]), up(parts["x_star"])
        defect_row_bound = up((1 - parts["eta"]) * parts["N_prime"])
        size_bound, sup_bound, period_max = up(parts["rho"]), up(parts["r_inf"]), up(2 * parts["P_half"])
        adjoint_l2 = [up(v) for v in parts["zeta_L2_sup"]]
        adjoint_quad = [up(row["ell"]) for row in components]

        plain_defect = [up(row["adjoint_defect"]) for row in components]
        adjoint = summaries["adjoint"]
        require(isinstance(adjoint.get("norms"), list) and len(adjoint["norms"]) == len(adjoint["delta_adj"]),
                "the adjoint summary keeps the norms of every adjoint")
        norms = [[exact(v) for v in row] for row in adjoint["norms"]]
        m = int(params["m"])
        formed = adjoint_defects(norms, params, ball(Fraction(1)), ball(Fraction(2 * m - 1, 2)))
        stored = [exact(v) for v in adjoint["delta_adj"]]
        deviations = [up(abs(f - ball(s))) for f, s in zip(formed, stored)]
        azimuthal = adjoint_defects(norms, params, ball(AZIMUTHAL).sqrt(), ball((m - 1) ** 2 + Fraction(1, 4)).sqrt())
        w_count = ball(weight)
        adjoint_defect = [up(azimuthal[j] + ball(final.FLOOR) + final.pin_charge(q, p, n, w_count))
                          for n, j in enumerate(row["component"] - 1 for row in components)]
        adjoint_offset = [up(row["offset"]) for row in components]
        error_bound = [up(row["error"]) for row in components]
        indices = [row["component"] - 1 for row in components]


        w, mw, tw = ball(weight), ball(multiplier_weight), ball(twist)
        rho, r_sup, period, form = ball(size_bound), ball(sup_bound), ball(period_max), ball(form_bound)
        actuator, agmon = ball(actuator_bound), agmon_factor(ball(weight))
        half_turn = ball(period_max) / tw

        clauses = {}
        clauses["radius_nonneg"] = signs_over_components([radius[j] for j in p["J_a"]])
        clauses["stiffRadius_nonneg"] = not_negative(stiff_radius)
        clauses["scale_ne_zero"] = outcome(all(v != 0 for v in scale), Fraction(0), min(abs(v) for v in scale))
        clauses["scale_ne_zero"]["components"] = len(scale)
        clauses["multiplierWeight_pos"] = not_negative(multiplier_weight, strict=True)
        clauses["coerciveL2_nonneg"] = not_negative(coercive_l2)
        clauses["coercivePin_nonneg"] = not_negative(coercive_pin)
        clauses["rowBound_nonneg"] = not_negative(row_bound)
        clauses["gapSize_nonneg"] = not_negative(gap_size)
        clauses["formShift_nonneg"] = not_negative(form_shift)
        clauses["transfer_lt"] = at_most(transfer_loss, Fraction(1), strict=True)
        if coercive_total is None:
            for key in ("coerciveTotal_ge", "coerciveTotal_pos"):
                clauses[key] = outcome(False, None, None)
        else:
            clauses["coerciveTotal_ge"] = at_most(coercive_l2 + row_bound, (1 - transfer_loss) * coercive_total)
            clauses["coerciveTotal_pos"] = not_negative(coercive_total, strict=True)
        clauses["actuatorBound_nonneg"] = not_negative(actuator_bound)
        clauses["modelFormBound_nonneg"] = not_negative(model_form_bound)
        clauses["formBound_ge"] = at_most(ball(model_form_bound) + ball(form_shift), form)
        clauses["sizeBound_nonneg"] = not_negative(size_bound)
        clauses["supBound_pos"] = not_negative(sup_bound, strict=True)
        frequency = parts["omega_c"] - parts["d_omega"]
        if frequency > 0:
            clauses["period_le"] = at_most(2 * arb.pi() / frequency, period)
        else:
            clauses["period_le"] = outcome(False, None, period)
        clauses["twist_pos"] = not_negative(twist, strict=True)
        clauses["twist_mem"] = outcome(twist == 2 and params["twisted"] is True, twist, Fraction(2))
        clauses["defect_nonneg"] = outcome(defect_max >= 0 and defect_row_bound >= 0, Fraction(0),
                                           min(defect_max, defect_row_bound))
        clauses["size"] = at_most(ball(coercive_l2) * ball(defect_max) + ball(defect_row_bound)
                                  + ball(coercive_pin) * 0, (1 - ball(transfer_loss)) * rho)
        if coercive_total is None:
            for key in ("small_first", "small_second"):
                clauses[key] = outcome(False, None, None)
        else:
            total = ball(coercive_total)
            clauses["small_first"] = at_most(2 * total * agmon * r_sup, arb(1), strict=True)
            clauses["small_second"] = at_most(4 * rho ** 2 * ((1 / w + 2 * half_turn * form)
                                                              + 2 * half_turn * (actuator / mw) + 2 * half_turn / total),
                                              r_sup ** 2)
        clauses["small_third"] = at_most(4 * (1 / w + 2 * half_turn * form) * rho ** 2
                                         + 4 * half_turn * rho * (ball(defect_max) + 2 * agmon * rho * r_sup
                                                                  + 2 * (actuator / mw) * rho), r_sup ** 2)
        clauses["frame_unit"] = at_most(parts["u"], arb(1), strict=True)


        sup_fixed, size_fixed = ball(FIXED_INSTANCE["supBound"]), ball(FIXED_INSTANCE["sizeBound"])
        clauses["fixed_supBound_ge"] = at_most(parts["r_inf"], sup_fixed)
        clauses["fixed_sizeBound_ge"] = at_most(parts["rho"], size_fixed)
        if coercive_total is None:
            for key in ("fixed_small_first", "fixed_small_second"):
                clauses[key] = outcome(False, None, None)
        else:
            total = ball(coercive_total)
            clauses["fixed_small_first"] = at_most(2 * total * agmon * sup_fixed, arb(1), strict=True)
            clauses["fixed_small_second"] = at_most(4 * size_fixed ** 2 * ((1 / w + 2 * half_turn * form)
                                                                          + 2 * half_turn * (actuator / mw)
                                                                          + 2 * half_turn / total), sup_fixed ** 2)
        fixed_relations = inclusions(adjoint_quad, adjoint_defect, error_bound, adjoint_offset, scale, radius,
                                     indices, size_fixed, mw)
        clauses["fixed_adjoint_inclusion"] = over_components(fixed_relations)
        clauses["fixed_adjoint_inclusion"]["largest_ratio"] = largest_ratio(fixed_relations)
        clauses["fixed_small_third"] = at_most(4 * (1 / w + 2 * half_turn * form) * size_fixed ** 2
                                               + 4 * half_turn * size_fixed * (ball(defect_max)
                                                                               + 2 * agmon * size_fixed * sup_fixed
                                                                               + 2 * (actuator / mw) * size_fixed),
                                               sup_fixed ** 2)
        clauses["adjointL2_nonneg"] = signs_over_components(adjoint_l2)
        clauses["adjointDefect_nonneg"] = signs_over_components(adjoint_defect)
        clauses["adjointNorms_agree"] = outcome(len(formed) == len(stored)
                                                and all(d <= CONTROL * s for d, s in zip(deviations, stored)),
                                                max(d / s if s > 0 else (Fraction(0) if d == 0 else LARGEST)
                                                    for d, s in zip(deviations, stored)),
                                                CONTROL)
        clauses["adjointQuad_nonneg"] = signs_over_components(adjoint_quad)
        weighted_relations = inclusions(adjoint_quad, adjoint_defect, error_bound, adjoint_offset, scale, radius,
                                        indices, rho, mw)
        clauses["adjoint_inclusion"] = over_components(weighted_relations)
        clauses["adjoint_inclusion"]["largest_ratio"] = largest_ratio(weighted_relations)
        plain_relations = inclusions(adjoint_quad, plain_defect, error_bound, adjoint_offset, scale, radius, indices,
                                     rho, mw)
        clauses["adjointPlainWeights_inclusion"] = over_components(plain_relations)
        clauses["adjointPlainWeights_inclusion"]["largest_ratio"] = largest_ratio(plain_relations)
        clauses["stiffNorm_nonneg"] = not_negative(stiff_norm)
        clauses["stiff_norm"] = outcome(params["J_s"] == [] and stiff_norm >= 0, Fraction(0), stiff_norm)
        clauses["stiff_inclusion"] = at_most(2 * rho * ball(stiff_norm) / mw + ball(stiff_offset), ball(stiff_radius))
        clauses["weight_le_weightMax"] = outcome(exact(count["w0"]) == WEIGHT_MAX and exact(p["w0"]) == WEIGHT_MAX
                                                 and weight <= WEIGHT_MAX, weight, WEIGHT_MAX)
        clauses["coerciveL2_ge"] = at_most(coercive_l2_left, ball(coercive_l2))
        clauses["coercivePin_ge"] = at_most(coercive_pin_left, ball(coercive_pin))
        clauses["transferLoss_ge"] = at_most((coercive_l2 + row_bound) * gap_size, transfer_loss)


        values = {"tau": [exact(p["tau"]), exact(count["tau"])], "c": [exact(p["c"]), exact(count["c"])],
                  "t": [exact(p["t"]), exact(count["t"])], "c_mu": [exact(p["c_mu"]), exact(count["c_mu"])],
                  "mu": [exact(p["mu"]), exact(count["mu"])],
                  "k": [Fraction(len(p["radius"])), Fraction(count["k"]), Fraction(params["k"])],
                  "m": [Fraction(p["m"]), Fraction(count["m"])]}
        for name, found in values.items():
            differing = [v for v in found if v != INSTANCE_VALUES[name]]
            clauses[name + "_value"] = outcome(not differing, differing[0] if differing else found[0],
                                               INSTANCE_VALUES[name])


        numbers, _, _, sharp = final.last_inequalities(q, p, details=True)
        stated = {name: ball(value) for name, value in STATED.items()}
        c_ball, floor = ball(count["c"]), ball(final.FLOOR)
        x_s, form_s, rho_s, r_s = stated["x_star"], stated["form_bound"], stated["rho"], stated["r_inf"]
        K_N, L1_w, P_half, beta = numbers["K_N"], numbers["L1_w"], numbers["P_half"], numbers["beta"]
        m_stated = 1 / w + 2 * P_half * form_s
        clauses["stated_omegaMinus_ge"] = at_most(stated["omega_low"], sharp["omega_c"] - sharp["d_omega"])
        clauses["stated_omegaPlus_le"] = at_most(sharp["omega_c"] + sharp["d_omega"], stated["omega_high"])
        clauses["stated_defectMax_ge"] = at_most(numbers["x_star"], x_s)
        clauses["stated_projectedDefect_ge"] = at_most(c_ball.sqrt() * (1 - numbers["eta"]) * numbers["N_prime"],
                                                       stated["x_pi"])
        clauses["stated_formBound_ge"] = at_most(numbers["M_minus"], form_s)
        clauses["stated_sizeBound_ge"] = at_most(numbers["K_0"] * x_s + numbers["N_prime"]
                                                 + numbers["K_2"] * ball(q["d_sup"]) + floor, rho_s)
        clauses["stated_transfer_lt"] = at_most(numbers["eta"], arb(1), strict=True)
        clauses["stated_small_first"] = at_most(2 * K_N * L1_w * r_s, arb(1), strict=True)
        clauses["stated_small_second"] = at_most(4 * rho_s ** 2 * (m_stated + 2 * P_half * beta + 2 * P_half / K_N),
                                                 r_s ** 2)
        clauses["stated_small_third"] = at_most(4 * m_stated * rho_s ** 2
                                                + 4 * P_half * rho_s * (x_s + 2 * L1_w * rho_s * r_s
                                                                        + 2 * beta * rho_s), r_s ** 2)
        clauses["stated_gradient_lower"] = at_most(2 * rho_s / w.sqrt() + floor, ball(q["gradW_lower"]), strict=True)
        stated_relations = []
        for row in sharp["components"]:
            left = (row["ell"] * (2 * rho_s) ** 2
                    + 2 * rho_s * final.root_up(final.square_up(row["adjoint_defect"])
                                                + final.square_up(row["error"] / mw))
                    + row["offset"])
            stated_relations.append((left, row["right"], left <= row["right"]))
        clauses["stated_inclusion"] = over_components(stated_relations)
        clauses["stated_inclusion"]["largest_ratio"] = largest_ratio(stated_relations)

    instance = dict(
        weight=weight, coercivity=coercivity, pinWeight=pin_weight, c_mu=c_mu, multiplierWeight=multiplier_weight,
        twist=twist, radius=radius, scale=scale, stiffRadius=stiff_radius, stiffOffset=stiff_offset,
        coerciveL2=coercive_l2, coercivePin=coercive_pin, rowBound=row_bound, transferLoss=transfer_loss,
        coerciveTotal=coercive_total, gapSize=gap_size, formShift=form_shift, modelFormBound=model_form_bound,
        formBound=form_bound, actuatorBound=actuator_bound, defectMax=defect_max, defectRowBound=defect_row_bound,
        sizeBound=size_bound, supBound=sup_bound, periodMax=period_max, adjointL2=adjoint_l2, adjointQuad=adjoint_quad,
        adjointDefect=adjoint_defect, adjointDefectPlainWeights=plain_defect, adjointOffset=adjoint_offset,
        errorBound=error_bound, stiffNorm=stiff_norm,
        weightMax=WEIGHT_MAX, targetGap=target_gap)
    chain = {name: bool(holds) for name, holds in chain_tests.items()}
    summary = dict(clauses)
    summary["instance"] = {name: None if v is None else [double_above(x) for x in v] if isinstance(v, list)
                           else double_above(v) for name, v in instance.items()}
    summary["instance_rounding"] = "up"
    summary["sobolev"] = "2/3^(1/2)"
    summary["stated"] = {name: str(value) for name, value in STATED.items()}
    summary["chain_tests"] = chain
    summary["passed"] = all(result["holds"] for result in clauses.values()) and all(chain.values())
    return summary




FACTOR = 1011 / 1000


def weights_run(ctx, factor=None):


    from ..arith import range_monitor_numpy as monitor
    from ..bounds import bernstein
    from ..cells import mode_weights
    from ..weights import class_certificates, functions, tail
    require(monitor.active() and all(monitor.rewritten(module) for module in
                                     (tail, functions, class_certificates, bernstein, mode_weights)),
            "the tests of the weights run under the range monitor")
    data, par = ctx.data, ctx.params
    arrays, _ = ctx.store.get("bounds_second_model", "all", "potentials")
    scalars = ctx.store.summary("bounds_second_model")
    potentials = dict(arrays, L0=float.fromhex(scalars["L0"]), r_c=float.fromhex(scalars["r_c"]), m=int(scalars["m"]),
                      a_frame=float.fromhex(scalars["a_frame"]))
    if factor is not None:
        potentials["gradomega_unscaled"] = factor * arrays["gradomega_unscaled"]
    tree, _ = ctx.store.get("cell_suprema", "all", "deactivated_charges")
    enc = tail.tail_enclosures(data.weight_functions(), potentials, forcing_modes=data.forcing_modes(),
                               a_lo=float(par["omega1_low"] / par["m"]), a_hi=float(par["omega1_high"] / par["m"]),
                               c0=float(par["c_form"]))
    cc = tail.certificate_cells(enc, tree, data.weights(), data.cells())
    low_table = data.weights_low()
    summary, _ = tail.tail_tests(enc, cc, low_table=low_table, c_theorem=float(par["c"]))
    return enc, cc, low_table, summary


def table_gaps(enc, cc, low_table):



    from ..weights import tail
    from ..weights.class_certificates import tail_classes
    closure = set(enc.harmonics) | {(-n, -l) for n, l in enc.harmonics}
    member = {}
    for side, form in ((1, (0, 1)), (-1, (-1, 1))):
        classes, _ = tail_classes(enc.levels, form, closure)
        require(len(classes) == enc.n_classes, "one class of labels for each v")
        member[side] = [any(bool(cls["member"]) for cls in per_level) for per_level in classes]
    low_column = np.array([low_table["cell_column"].get(cc.cell_keys[p], -1) for p in cc.column])
    low_cells = low_column >= 0
    for v_l in range(enc.n_classes):
        a = enc.level(v_l)
        for v_shift in range(enc.n_classes):
            th_c, margin, a_omega, a_s, _, B_scaled = cc.coefficient_bounds(v_l, v_shift)
            active = cc.zone > a
            if not active.any():
                continue
            min_v = cc.cell_min(B_scaled)

            def against(row):
                return np.stack([cc.cell_min(th_c) - row[0], cc.cell_min(margin) - row[1], row[2],
                                 tail._pair_test(cc, a_omega, a_s, row), min_v - row[4]])

            gaps = against(cc.table.all_cells(v_l, v_shift)[:, cc.column])
            require(np.isfinite(gaps).all(), "finite gaps of the tables")
            low_gaps = None
            if v_l <= low_table["top_block"]:
                row = np.full((5, len(cc.box)), -1e30)
                row[2] = 0
                row[:, low_cells] = low_table["values"][min(v_shift, tail.DEPTH_CAP)][:, low_column[low_cells]]
                low_gaps = against(row)[:, low_cells]
                require(np.isfinite(low_gaps).all(), "finite gaps of the low table")
            yield member[1][v_l] or member[-1][v_shift], gaps[:, active], low_gaps


def failures(enc, cc, low_table, rows):


    count = {"table": 0, "low_table": 0}
    smallest = {"table": 9., "low_table": 9.}
    for in_piece, gaps, low_gaps in table_gaps(enc, cc, low_table):
        judged = rows(in_piece)
        if not judged:
            continue
        for name, g in (("table", gaps), ("low_table", low_gaps)):
            if g is None:
                continue
            g = g[judged]
            count[name] += int((g < 0).any(0).sum())
            smallest[name] = min(smallest[name], float(g.min()))
    return count, smallest


ALL_GAPS = [0, 1, 2, 3, 4]


def exterior_labels_run(ctx, enc):


    from ..arith import range_monitor_numpy as monitor
    from ..exterior import labels as labels_module
    require(monitor.active() and monitor.rewritten(labels_module), "the labels run under the range monitor")
    par = dict(ctx.params, **ctx.data.stage_parameters())
    suprema, _ = ctx.store.get("cell_suprema", "all", "deactivated_charges")
    charges, charges_summary = ctx.store.get("global_leaf", "all", "global_charges")
    labels = labels_module.exterior_labels(enc, ctx.data.cells(), ctx.data.weights(), suprema,
                                           dict(charges, lb=int(charges_summary["lb"])),
                                           a_lo=par["a_lo"], a_hi=par["a_hi"], kappa=par["kappa_deactivated"])
    import json
    stored = ctx.store.get("exterior", "all", "labels")[1]["entries"]
    formed = json.loads(json.dumps(labels["entries"]))
    differing = sum(formed.get(key) != value for key, value in stored.items()) + len(set(formed) - set(stored))
    return labels["passed"] is True, differing


def first_radial_row(ctx):







    from ..arith import range_monitor_numpy as monitor
    arrays, _ = ctx.store.get("bounds_second_model", "all", "potentials")
    t_1 = Fraction(float(arrays["t_grid"][1]))
    covered = 1 / (1 - t_1) ** 2
    factor_lowered = Fraction(FACTOR) * (1 - Fraction(1, 2 ** 53))
    factor_covers = outcome(factor_lowered >= covered, covered, factor_lowered)
    factor_covers["first_row_factor"] = double_above(covered)
    first_row = np.asarray(arrays["gradomega_unscaled"], dtype=np.float64)
    nonzero = np.abs(first_row[first_row != 0])
    first_row_normal = {"holds": bool(np.isfinite(first_row).all() and (nonzero >= 2.0 ** -1000).all()),
                        "least_nonzero": float(nonzero.min()) if nonzero.size else None}

    enc, cc, low_table, scaled = weights_run(ctx, FACTOR)
    count_factor, smallest_factor = failures(enc, cc, low_table, lambda in_piece: ALL_GAPS if in_piece else ALL_GAPS[:4])
    pointwise = scaled["pointwise"]["passed"] is True
    labels_passed, labels_differing = exterior_labels_run(ctx, enc)

    enc, cc, low_table, plain = weights_run(ctx)
    count_plain, smallest_plain = failures(enc, cc, low_table, lambda in_piece: [] if in_piece else ALL_GAPS[4:])
    holds = bool(factor_covers["holds"] and pointwise and count_factor["table"] == 0 and count_factor["low_table"] == 0
                 and count_plain["table"] == 0 and count_plain["low_table"] == 0)
    count_all, smallest_all = failures(enc, cc, low_table, lambda in_piece: ALL_GAPS)
    tests = plain["tests"]
    agrees = (count_all["table"] == tests["table_failures"] and count_all["low_table"] == tests["low_table_failures"]
              and smallest_all["table"].hex() == tests["table_margin"]
              and smallest_all["low_table"].hex() == tests["low_table_margin"])
    stored = ctx.store.summary("weights")["tests"]
    weights_agrees = bool(tests == stored)
    events = monitor.report()["events"]

    summary = {
        "factor_covers_first_cell": factor_covers,
        "labels_at_factor": {"holds": labels_passed and labels_differing == 0, "differing_cells": labels_differing},
        "firstRow_normal": first_row_normal,
        "supGradVort_ge": {"holds": holds},
        "ampGradVort_ge": {"holds": holds},
        "plain_run_agrees": {"holds": bool(agrees)},
        "weights_stage_agrees": {"holds": weights_agrees},
        "range_events": {"holds": events == 0, "events": events},
        "failures": {"factor": dict(count_factor, pointwise=scaled["tests"]["pointwise_failures"],
                                    thetahat_margin=scaled["tests"]["thetahat_margin"],
                                    smallest_gap=smallest_factor),
                     "plain_av": dict(count_plain, smallest_gap=smallest_plain)},
    }
    summary["passed"] = all(summary[key]["holds"] for key in ("factor_covers_first_cell", "labels_at_factor",
                                                             "firstRow_normal", "supGradVort_ge", "ampGradVort_ge",
                                                             "plain_run_agrees", "weights_stage_agrees", "range_events"))
    return summary




CHARGE_PRECISION = 200
MESH_ARRAYS = ("lam", "omega_sup", "gradomega_sup", "gradomega_nonmean_sup", "g0", "V_plus", "V_minus", "strain_opnorm",
               "W_sup", "gradomega_unscaled", "Xbar_W", "Xbar_gradW", "Xbar_omega", "Xbar_gradomega")


def upper_double(b):

    return double_above(up(b)) if b.is_finite() else math.inf


def beyond_square(t_grid, x_grid, L0, H0):



    r_up = np.concatenate((L0 * t_grid[1:-1] / (1 - t_grid[1:-1]), [np.inf]))
    x_lo, x_up = x_grid[:-1], x_grid[1:]
    with np.errstate(invalid="ignore"):
        rho_up = np.nan_to_num(np.outer(r_up, np.sqrt(1 - x_lo * x_lo)), nan=np.inf, posinf=np.inf) * (1 + 1e-12)
        z_up = np.nan_to_num(np.outer(r_up, x_up), nan=0, posinf=np.inf) * (1 + 1e-12)
    return (rho_up >= H0) | (z_up >= H0)


def formed_charges(arrays, L0, harmonics, n_t, n_x):



    t_grid = arrays["t_grid"]
    t_lo, t_up = t_grid[:-1, None], t_grid[1:, None]
    s_up = 1 - t_lo
    first = (t_lo == 0) + np.zeros((n_t, n_x), bool)
    inverse_t = np.where(t_lo == 0, 0, 1 / np.where(t_lo == 0, 1, t_lo))

    def area(h):
        return s_up ** 2 * h / L0

    def gradient(h):
        return np.where(first, arrays["gradomega_unscaled"], s_up ** 3 * h * inverse_t / L0 ** 2)

    return {"area of lam": area(arrays["lam"]), "area of omega_sup": area(arrays["omega_sup"]),
            "gradient of gradomega_sup": gradient(arrays["gradomega_sup"]),
            "gradient of gradomega_nonmean_sup": gradient(arrays["gradomega_nonmean_sup"]),
            "gradient of g0": gradient(arrays["g0"]),
            "velocity of Xbar_W": t_up * s_up * arrays["Xbar_W"].reshape(harmonics, n_t, n_x),
            "area of Xbar_gradW": area(arrays["Xbar_gradW"].reshape(harmonics, n_t, n_x))}


def exterior_charges(ctx):





    arrays, _ = ctx.store.get("bounds_second_model", "all", "potentials")
    weight_functions = ctx.data.weight_functions()
    L0, c_ex = final.exact(weight_functions["L0"]), final.exact(weight_functions["cex"])
    H0 = float(ctx.data.cells()["H0"])
    t_grid, x_grid = arrays["t_grid"], arrays["x_grid"]
    n_t, n_x = len(t_grid) - 1, len(x_grid) - 1
    outside = beyond_square(t_grid, x_grid, float(L0), H0)
    require(not outside[0].any(), "the first radial ring of the mesh lies inside [0, H0]^2")
    harmonics = len(arrays["modes"])
    area = arrays["Xbar_gradW"].reshape(harmonics, n_t, n_x)
    nonmean = arrays["gradomega_nonmean_sup"].reshape(-1, n_t, n_x)
    require(all(t_grid[i] > 0 for i in np.nonzero(outside)[0]), "the cells beyond the square lie off t = 0")
    times_length, over_length, area_times_length, area_over_length = [], [], [], []
    with working_precision(CHARGE_PRECISION):
        length, radial = final.ball(c_ex), final.ball(L0)
        for i, j in zip(*np.nonzero(outside)):
            t_lo = arb(float(t_grid[i]))
            s_up = 1 - t_lo
            for value in nonmean[:, i, j]:
                h = arb(float(value))
                times_length.append(upper_double(s_up ** 2 * h * length / (t_lo * radial ** 2)))
                over_length.append(upper_double(s_up ** 4 * h / (t_lo * radial ** 2 * length)))
            for value in area[:, i, j]:
                h = arb(float(value))
                area_times_length.append(upper_double(s_up * h * length / radial))
                area_over_length.append(upper_double(s_up ** 3 * h / (radial * length)))
    formed = formed_charges(arrays, float(L0), harmonics, n_t, n_x)
    finite = {name: bool(np.isfinite(values.reshape(-1, n_t, n_x)[:, outside]).all())
              for name, values in [(name, arrays[name]) for name in MESH_ARRAYS] + list(formed.items())}
    bounded = (all(math.isfinite(v) for v in times_length + over_length + area_times_length + area_over_length)
               and all(finite.values()))
    sup_times, sup_over = max(times_length), max(over_length)
    c = max(sup_times, sup_over)
    return {"charges_bounded": {"holds": bounded, "left": c, "right": None},
            "gradient_times_length": sup_times, "gradient_over_length": sup_over, "c": c, "finite": finite,
            "area_times_length": max(area_times_length), "area_over_length": max(area_over_length),
            "cells": int(outside.sum()), "harmonics": harmonics, "passed": bounded}




def root_constants(params):

    from ..cells import charges, leaf_data, suprema
    from ..exterior import labels
    from ..weights import tail
    seven_halves, nine_eighths, nine_halves = Fraction(7, 2), Fraction(9, 8), Fraction(9, 2)
    return {"labelsSqrtSevenHalves": (labels.SQRT_7_2, seven_halves),
            "tailSqrtSevenHalves": (tail.SQRT_7_2, seven_halves),
            "supremaKappaTraceFree": (suprema.KAPPA_TRACE_FREE, seven_halves),
            "chargesKappaSeven": (charges.KAPPA_7, seven_halves),
            "kappaDeactivated": (float(params["kappa_deactivated"]), seven_halves),
            "leafKappaNine": (leaf_data.K9, nine_eighths),
            "chargesKappaNine": (charges.KAPPA_9, nine_eighths),
            "supremaKappaGeneral": (suprema.KAPPA_GENERAL, nine_halves)}


def psi_e1(plain):

    return next((sc["e"][1] for sc, _ in plain if sc["name"] == "psi"), None)


def field_format_faults(root, names):






    from ..data.read import field_entries, field_index
    faults = []
    for name in names:
        index = field_index(root, name)
        rows = np.asarray(field_entries(root, name)[0])
        spaces = index["spaces"]
        by_key = {}
        for sc in index["scalars"]:
            if sc["name"] != "pressure":
                by_key.setdefault(sc["key"], []).append(sc)
        first_spaces = set()
        for key, scalars in sorted(by_key.items()):
            on_rows = [rows[sc["start"]:sc["start"] + sc["count"]] for sc in scalars]
            plain = [(sc, r) for sc, r in zip(scalars, on_rows) if sc["kx"] != 1]
            alpha = [(sc, r) for sc, r in zip(scalars, on_rows) if sc["kx"] == 1]
            kinds = sorted(sc["name"] for sc, _ in plain)
            if key[0] + key[1] != 0:
                ok = (not alpha and kinds == ["u_r", "u_theta"] and plain[0][0]["e"] == plain[1][0]["e"]
                      and all(sc["e"][0] >= 2 and sc["kq"] == 2 and sc["kx"] == 0 for sc, _ in plain))
            else:
                ok = (kinds == ["psi", "swirl"] and plain[0][0]["e"][1] == plain[1][0]["e"][1]
                      and all(sc["e"][0] == 1 and sc["kq"] == 0 and sc["kx"] == 0 and not (r == 0).any()
                              for sc, r in plain)
                      and len(alpha) <= 1
                      and all(sc["name"] == "psi" and sc["kq"] == 0 and spaces[sc["x_space"]] == ("const", "x")
                              and sc["e"] == (1, psi_e1(plain)) and len(r) > 0 and bool((r == 0).all())
                              for sc, r in alpha))
            if not ok:
                terms = " ".join("%s%s kx%d kq%d" % (sc["name"], sc["e"], sc["kx"], sc["kq"]) for sc in scalars)
                faults.append("%s %s: %s" % (name, key, terms))
            for sc, _ in alpha:
                space = spaces[sc["t_space"]]
                first_spaces.add(None if space[0] != "hs" else (space[1][1], space[2]))
        if any(sc["name"] == "omega" for sc in index["scalars"]):
            faults.append("%s: a scalar omega" % name)
        if len(first_spaces) > 1 or any(s is None or s[1] != 3 for s in first_spaces):
            spread_out = sorted(map(str, first_spaces))
            faults.append("%s: the terms with kx = 1 and their spaces in t: %s" % (name, spread_out))
    return faults


def hold_faults(data, cells):




    mirror_faults, wide, members = [], [], 0
    for cell in sorted(cells):
        hold = data.hold(cell)
        if hold is None:
            continue
        for kind, by_mode in hold.items():
            for (n, l), value in by_mode.items():
                members += 1
                if np.iscomplexobj(value) and value.dtype != np.complex64:
                    wide.append([list(cell), kind, n, l])
                if l != 0:
                    continue
                mirror = by_mode.get((-n, 0))
                if mirror is None or (n >= 0 and not (mirror.shape == value.shape
                                                      and bool(np.array_equal(value, np.conj(mirror), equal_nan=True)))):
                    mirror_faults.append([list(cell), kind, n])
    return mirror_faults, wide, members


def side_conditions(ctx):
























    from ..cells.leaf_setup import leaf_options_for_block, leaf_setup_of
    from ..cells.mode_weights import ModeWeights
    from ..count.assembly import _decoded
    data = ctx.data
    params = dict(ctx.params, **data.stage_parameters())
    clauses = {}
    for name, (value, square) in root_constants(params).items():
        require(isinstance(value, float) and math.isfinite(value), "a constant of the package is a finite double")
        clauses[name + "_ge"] = at_most(square, Fraction(value) ** 2)

    cells = {k: dict(DL=v["DL"], J=v["J"]) for k, v in data.cells()["cells"].items()}
    shift_max = max(max(list(v["DL"]) + [0]) for v in cells.values())
    closing_base = leaf_options_for_block(ctx, 0).closing_base_from
    table = ModeWeights(data.weights())
    last_blocks = [table.last_block(k) for k in cells]
    l_star = int(params["l_star"])
    clauses["shift_lt_closingBase"] = at_most(Fraction(shift_max), Fraction(closing_base), strict=True)
    clauses["closingBase_le_lastBlock"] = at_most(Fraction(closing_base), Fraction(min(last_blocks)))
    clauses["lastBlock_eq_lStar"] = outcome(min(last_blocks) == max(last_blocks) == l_star,
                                            Fraction(max(last_blocks)), Fraction(l_star))
    clauses["lastBlock_eq_lStar"]["least"] = min(last_blocks)

    final_system = _decoded(ctx.store.summary("assembly"))["final"]
    copies = final_system.get("copies")
    require(isinstance(copies, int), "the final system of the assembly gives its number of copies")
    clauses["copies_zero"] = outcome(copies == 0, Fraction(copies), Fraction(0))


    info = _decoded(ctx.store.summary("assembly"))["index"]["info"]
    trees = {name: int(value["largest"]) for name, value in info.items()
             if name.startswith("tree") and isinstance(value, dict) and "largest" in value}
    require(len(trees) > 0 and isinstance(final_system.get("largest"), int),
            "the assembly gives the largest front of every tree and of the final system")
    clauses["treeOrder_le"] = at_most(Fraction(max(trees.values())), Fraction(70568))
    clauses["treeOrder_le"]["orders"] = trees
    clauses["joinOrder_le"] = at_most(Fraction(final_system["largest"]), Fraction(152642))
    axis_band = info.get("axis_band_cells")
    require(isinstance(axis_band, int), "the index data count the cells of the band on the axis")
    clauses["axisBandCells_zero"] = outcome(axis_band == 0, Fraction(axis_band), Fraction(0))

    levels = ctx.store.summary("conformity")["levels"]
    deleted = [levels[level].get("psi") for level in sorted(levels)]
    require(len(deleted) > 0 and all(isinstance(v, int) for v in deleted),
            "every level of the conformity test gives its number of deleted psi")
    clauses["deletedPsi_zero"] = outcome(max(deleted) == 0, Fraction(max(deleted)), Fraction(0))
    clauses["deletedPsi_zero"]["levels"] = len(deleted)

    join = leaf_options_for_block(ctx, 0)
    shares = [join.shares] + ([join.shares_low] if join.shares_low else [])
    clauses["shares_pos"] = outcome(all(Fraction(float(s[2])) > 0 and Fraction(float(s[3])) > 0 for s in shares),
                                    Fraction(0), min(Fraction(float(s[i])) for s in shares for i in (2, 3)))
    l_b = ctx.store.summary("count")["l_b"]
    require(isinstance(l_b, int), "the count gives l_b")
    low = [(first, leaf_options_for_block(ctx, first)) for first, _ in data.block_runs() if first <= l_b]
    low_ok = [o.shares_low is not None and len(o.shares_low) >= 5 and Fraction(float(o.shares_low[4])) > 0
              and o.l_shares_low >= l_b for _, o in low]
    clauses["lowShares_pos"] = outcome(bool(low) and all(low_ok), Fraction(low_ok.count(False)), Fraction(0))
    clauses["lowShares_pos"].update(runs=[first for first, _ in low], l_b=l_b)

    theorem = ctx.params
    m_sym = int(theorem["m"])
    a_lo, a_hi = float(theorem["omega1_low"] / theorem["m"]), float(theorem["omega1_high"] / theorem["m"])
    clauses["frameLow_le"] = at_most(Fraction(a_lo) * m_sym, final.exact(theorem["omega1_low"]))
    clauses["frameHigh_ge"] = at_most(final.exact(theorem["omega1_high"]), Fraction(a_hi) * m_sym)
    free = leaf_setup_of(ctx, 0, with_columns=False).eps
    upsilon = [Fraction(float(free.free_numbers(k).upsilon)) for k in sorted(cells)]
    clauses["upsilon_pos"] = outcome(min(upsilon) > 0, Fraction(0), min(upsilon))
    clauses["upsilon_pos"]["cells"] = len(upsilon)

    arrays, _ = ctx.store.get("bounds_second_model", "all", "potentials")
    t_1 = Fraction(float(arrays["t_grid"][1]))
    first_ring = final.exact(data.weight_functions()["L0"]) * t_1 / (1 - t_1) * (1 + Fraction(1, 10 ** 12))
    inner = min(Fraction(float(v["box"][0])) for v in data.cells()["cells"].values() if float(v["box"][0]) > 0)
    clauses["firstRing_lt_cells"] = at_most(first_ring, inner, strict=True)
    clauses["harmonics_le"] = at_most(Fraction(len(arrays["modes"])), Fraction(1200))
    c_mu_file = data.weight_functions()["c_mu"]
    clauses["cMu_le"] = outcome(Fraction(float(c_mu_file)) <= Fraction(9, 10)
                                and final.exact(params["c_mu"]) <= Fraction(9, 10),
                                max(Fraction(float(c_mu_file)), final.exact(params["c_mu"])), Fraction(9, 10))
    interior = [Fraction(float(x)) for x in arrays["x_grid"] if 0 < float(x) < 1]
    clauses["xBreaks_away_from_poles"] = at_most(Fraction("4e-4"), min(1 - x * x for x in interior))

    theta = data.weight_functions()["th"]
    least_theta = min(Fraction(float(np.min(function["C"]))) for function in theta.values())
    clauses["theta_ge_c"] = at_most(final.exact(params["c"]), least_theta)
    clauses["theta_ge_cForm"] = at_most(final.exact(params["c_form"]), least_theta)

    from ..orbit import bases
    bubbles = data.bubble_constants()
    unequal = []
    for nl, row in sorted(bubbles.items()):
        for j, value in enumerate(row):
            normaliser = bases.normaliser(j, 2 * nl)
            if Fraction(float(value)) != Fraction(int(normaliser.p), int(normaliser.q)):
                unequal.append([nl, j])
    shape = sorted(bubbles) == [0, 1, 2, 3] and all(len(row) == 48 for row in bubbles.values())
    clauses["bubbleConstants_eq"] = outcome(shape and not unequal, Fraction(len(unequal)), Fraction(0))
    clauses["bubbleConstants_eq"]["unequal"] = unequal[:5]

    from ..data.format import field_names
    names = [name for name, role in field_names(int(params["k"]))
             if role in ("state", "surrogate", "tangent", "adjoint")]
    faults = field_format_faults(data.root, names)
    clauses["fieldFormat"] = outcome(not faults, Fraction(len(faults)), Fraction(0))
    clauses["fieldFormat"].update(fields=len(names), faults=faults[:5])

    mirror_faults, wide, members = hold_faults(data, data.cells()["cells"])
    clauses["holdMirror"] = outcome(not mirror_faults, Fraction(len(mirror_faults)), Fraction(0))
    clauses["holdMirror"].update(members=members, faults=mirror_faults[:5])
    clauses["holdComplex64"] = outcome(not wide, Fraction(len(wide)), Fraction(0))
    clauses["holdComplex64"]["faults"] = wide[:5]
    forcing = data.forcing_modes()
    clauses["forcingModes_upper"] = outcome(all(l > 0 or (l == 0 and n >= 0) for n, l in forcing),
                                            Fraction(sum(l < 0 or (l == 0 and n < 0) for n, l in forcing)),
                                            Fraction(0))
    clauses["forcingModes_upper"]["modes"] = len(forcing)


    front_faults, fronts_seen = [], 0
    for unit in sorted(ctx.store.summary("trees")["blocks"]):
        for front in ctx.store.get("trees", unit, "block")[1]["fronts"]:
            n, k = int(front[1]), int(front[2])
            fronts_seen += 1
            if not ((n - k <= 65536 or k >= 5723) and n < 2 ** 18):
                front_faults.append([unit, int(front[0]), n, k])
    clauses["frontSizes"] = outcome(fronts_seen > 0 and not front_faults, Fraction(len(front_faults)), Fraction(0))
    clauses["frontSizes"].update(fronts=fronts_seen, faults=front_faults[:5])


    budget = data.errors()["cells"]
    many_parts = [list(cell) for cell, entry in budget.items() if len(entry.get("hi", [])) > 1]
    with_classes = [list(cell) for cell, entry in budget.items() if entry.get("cls")]
    clauses["errorParts_le_one"] = outcome(not many_parts, Fraction(len(many_parts)), Fraction(0))
    clauses["errorParts_le_one"].update(cells=len(budget), faults=many_parts[:5])
    clauses["errorClasses_empty"] = outcome(not with_classes, Fraction(len(with_classes)), Fraction(0))
    clauses["errorClasses_empty"]["faults"] = with_classes[:5]

    geometries_mode = ctx.store.summary("geometries").get("mode")
    clauses["geometries_all"] = outcome(geometries_mode == "all", None, None)
    clauses["geometries_all"]["mode"] = geometries_mode

    from ..holds.stage import FAMILIES, PARTS
    parts = {(family, i): ctx.store.get("holds", "%s_%d" % (family, i), "part")[0]
             for family in FAMILIES for i in range(PARTS)}
    radii = [float(part["radius"]) for part in parts.values()]
    r_inner = final.exact(ctx.store.summary("count")["r_inner"])
    clauses["holdRadius_le_rInner"] = at_most(max(Fraction(r) for r in radii), r_inner)


    gram = ctx.store.summary("holds")["pin_gram"]["GH"]
    trace = sum(final.exact(row[i]) for i, row in enumerate(gram))
    clauses["gramTrace_gt"] = at_most(Fraction("1.8e-4"), trace, strict=True)
    gram_parts = [part for (family, _), part in parts.items() if family == "X"]
    n_1 = max(int(part["gram_length"]) for part in gram_parts)
    n_2 = sum(int(part["gram_additions"]) for part in gram_parts) + len(gram_parts)
    clauses["gramTerms_le"] = at_most((n_1 + n_2 + 1) * Fraction(1, 2 ** 53), Fraction("5.2e-11"))

    summary = dict(clauses)
    summary["shift_max"], summary["closing_base"], summary["l_star"] = int(shift_max), int(closing_base), l_star
    summary["passed"] = all(result["holds"] for result in clauses.values())
    return summary







UNITS_OF_STAGE = {
    "clauses": {"certificate": certificate, "first_radial_row": first_radial_row, "exterior_charges": exterior_charges},
    "side_conditions": {"side_conditions": side_conditions},
}


def units(ctx):
    return list(UNITS_OF_STAGE[ctx.stage])


def run(ctx, unit):

    summary = UNITS_OF_STAGE[ctx.stage][unit](ctx)
    ctx.store.put(unit, summary=summary)
    failed = [key for key, value in summary.items() if isinstance(value, dict) and value.get("holds") is False]
    require(summary["passed"] is True,
            "the clauses of %s: %s" % (unit, failed[0] if failed else "the tests of the chain"))


CLAUSES = {"certificate": 64, "first_radial_row": 8, "exterior_charges": 1}
CHAIN_TESTS = 54


def merge(ctx):
    merged = {unit: ctx.store.get(ctx.stage, unit, unit)[1] for unit in units(ctx)}
    counts = {unit: sum(1 for value in summary.values() if isinstance(value, dict) and "holds" in value)
              for unit, summary in merged.items()}
    require(all(summary.get("passed") is True for summary in merged.values()), "every unit of %s passed" % ctx.stage)
    require(counts == CLAUSES, "the units of %s hold %s clauses, not %s" % (ctx.stage, counts, CLAUSES))
    if "certificate" in merged:
        require(len(merged["certificate"].get("chain_tests") or {}) == CHAIN_TESTS, "the certificate holds its 54 chain tests")
    merged["clauses"] = counts
    merged["passed"] = True
    return merged

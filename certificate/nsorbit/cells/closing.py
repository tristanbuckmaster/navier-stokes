







ROW_WEIGHT_FROM = (10, 7, 5, 0)
ROW_WEIGHT = (40., 60., 100., 200.)


LOW_TEST_FROM = (12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 0)
LOW_TEST_WEIGHT = (10., 12., 14., 17., 22., 28., 36., 50., 90., 150., 200.)


CAP_FACTOR = {1: 1., 2: .25, 3: .01}
CAP_FACTOR_FAR = .001
DISTANCE_FACTOR = {1: 1., 2: 6., 3: 30.}
DISTANCE_FACTOR_FAR = 300.


def _step(thresholds, values, l):
    return next(v for t, v in zip(thresholds, values) if abs(l) >= t)


def row_weight(l):
    return _step(ROW_WEIGHT_FROM, ROW_WEIGHT, l)


def low_test_weight(l):
    return _step(LOW_TEST_FROM, LOW_TEST_WEIGHT, l)


def closing_coefficients(l_row, l_source, cell_factor, strain_sup, omega_coeff, cross_sup, n_shifts=2):




    d = abs(l_row - l_source)
    sigma = max(strain_sup, .25) + omega_coeff
    cap = CAP_FACTOR.get(d, CAP_FACTOR_FAR)
    weight = DISTANCE_FACTOR.get(d, DISTANCE_FACTOR_FAR) * cell_factor
    p_low = low_test_weight(l_row) * weight

    p_weak = min(2000. * cell_factor * n_shifts / 2, .03 * max(1., sigma) / cross_sup ** 2)
    cap *= min(1., p_low / p_weak)
    p_low = max(p_low, p_weak)
    p_high = min(p_low, 1.2 * sigma * (1. if d == 1 else .15) / cross_sup ** 2)
    scale = min(max(.01 * cross_sup, 2e-3), .04 if d == 1 else .01)
    return 1 / p_low, 1 / p_high - 1 / p_low, .45 * sigma ** .5, 2. * cap, 2. * cap, 2. * cap / scale

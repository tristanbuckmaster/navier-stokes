#!/usr/bin/env python3
from fractions import Fraction as F

def pairing_power(d, beta):
    if d < 2:
        raise ValueError('dimension must be at least two')
    return F(d - 1, 2) - F(beta)

def time_integrable(d, beta):
    return pairing_power(d, beta) < 0

def residual_to_signal_power(d, beta):
    return F(d, 2) - F(beta)

def main():
    for d in range(2, 9):
        bt, bs = F(d - 1, 2), F(d, 2)
        assert not time_integrable(d, bt)
        assert time_integrable(d, bt + F(1, 100))
        assert residual_to_signal_power(d, bs) == 0
        assert residual_to_signal_power(d, bs + F(1, 100)) < 0
        assert residual_to_signal_power(d, bs - F(1, 100)) > 0
    assert time_integrable(3, F(5, 4))
    assert residual_to_signal_power(3, F(5, 4)) == F(1, 4)
    assert residual_to_signal_power(3, F(3, 2)) == 0
    assert residual_to_signal_power(3, F(2)) == F(-1, 2)
    try:
        pairing_power(1, F(2))
    except ValueError:
        pass
    else:
        raise AssertionError('dimension one must be rejected')
    print('PASS: dimension-dependent moving-annulus thresholds')
    for d in range(2, 9):
        print(f'd={d}: time-integrability beta>{F(d - 1, 2)}, signal-negligibility beta>{F(d, 2)}')

if __name__ == '__main__':
    main()

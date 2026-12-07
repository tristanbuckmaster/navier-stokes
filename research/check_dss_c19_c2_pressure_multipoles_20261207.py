#!/usr/bin/env python3
"""Exact coefficient-level selection-rule regression for C19 and Rx(pi)."""

def c19_allowed(l, m):
    return abs(m) <= l and m % 19 == 0

def half_turn_relation(l, c_m, c_minus_m):
    # Rx(pi): Y_l^m(theta,phi) -> (-1)^l Y_l^{-m}(theta,phi)
    return c_m == ((-1) ** l) * c_minus_m

def main():
    for l in range(0, 80):
        for m in range(-l, l + 1):
            if not c19_allowed(l, m):
                continue
            if m == 0:
                # A lone m=0 coefficient is invariant iff l is even.
                assert (l % 2 == 0) == half_turn_relation(
                    l, 1, 1)
            else:
                # A nonzero pair survives with c_m=(-1)^l c_-m.
                partner = (-1) ** l
                assert half_turn_relation(l, partner, 1)
                assert not half_turn_relation(l, 1, 1) if l % 2 else True
    for l in range(19):
        assert not c19_allowed(l, 1) if l >= 1 else True
        assert c19_allowed(l, 0)
        if l % 2:
            assert not half_turn_relation(l, 1, 1)
    assert not c19_allowed(18, 19)
    assert c19_allowed(19, 19)
    assert c19_allowed(19, -19)
    assert half_turn_relation(19, -1, 1)
    assert half_turn_relation(20, 1, 1)
    print("PASS: C19 modes and Rx(pi) coefficient pairing through degree 79")
    print("PASS: scalar dipole forbidden; axisymmetric quadrupole allowed")
    print("PASS: degree-19 modes enter only as paired +/-19 coefficients")

if __name__ == "__main__":
    main()

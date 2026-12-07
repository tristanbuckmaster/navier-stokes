#!/usr/bin/env python3
"""Exact finite-group regression for rotation-plus-mirror inversion closure."""


def test_even_orders_generate_inversion():
    for m in range(4, 40, 2):
        k = m // 2
        assert (2 * k) % (2 * m) == m
        assert 2 * k == m


def test_odd_orders_do_not_generate_inversion():
    for m in range(3, 40, 2):
        assert all((2 * k) % (2 * m) != m for k in range(m))


def main():
    test_even_orders_generate_inversion()
    test_odd_orders_do_not_generate_inversion()
    print("PASS: every tested even cyclic order generates the half-turn")
    print("PASS: no tested odd cyclic order generates the half-turn")
    print("SCOPE: finite-group arithmetic only; no certificate order inspected")


if __name__ == "__main__":
    main()

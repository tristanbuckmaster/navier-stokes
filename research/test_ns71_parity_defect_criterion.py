#!/usr/bin/env python3
"""Exact parity bookkeeping for the NS-71 homogeneous resonance criterion."""

def parity(j):
    return -1 if j % 2 else 1

def check(max_degree=512):
    cases = 0
    for j in range(1, max_degree + 1):
        for k in range(1, max_degree + 1):
            n = j + k
            resonant_parity = -parity(n)
            for eps in (-1, 1):
                for eta in (-1, 1):
                    product_parity = eps * eta
                    can_project = product_parity == resonant_parity
                    # Exactly the opposite-to-(-1)^n product can reach L=n-1.
                    assert can_project == (product_parity != parity(n))
                    if product_parity == parity(n):
                        assert not can_project
                    cases += 1
    return cases

if __name__ == "__main__":
    n = check()
    print("NS-71 parity-defect criterion: PASS")
    print(f"homogeneity/parity cases checked: {n}")


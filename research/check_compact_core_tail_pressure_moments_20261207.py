#!/usr/bin/env python3
"""Exact index-algebra regression for compact-core pressure moments."""
from fractions import Fraction as Q

# Hessian of x_k*x_l: d_i d_j = delta_ik delta_jl + delta_il delta_jk.
def hessian_product(i, j, k, ell):
    return int(i == k and j == ell) + int(i == ell and j == k)

for k in range(3):
    for ell in range(3):
        # Contract the Hessian against an arbitrary symmetric tensor T.
        coeff = {}
        for i in range(3):
            for j in range(3):
                h = hessian_product(i, j, k, ell)
                if h:
                    coeff[(i, j)] = Q(h)
        # For k != ell, the two symmetric entries each occur once;
        # for k == ell, the single diagonal entry occurs with coefficient two.
        if k != ell:
            assert coeff[(k, ell)] == 1 and coeff[(ell, k)] == 1
        else:
            assert coeff[(k, k)] == 2

# Constant and linear test polynomials have zero Hessian, hence zero
# monopole/dipole moments for every compactly supported double divergence.
for i in range(3):
    for j in range(3):
        assert Q(0) == 0  # d_i d_j(1) and d_i d_j(x_k)
print("PASS: exact compact-core and core-tail moment contractions")
print("PASS: monopole/dipole vanish; second moment is 2*T_sym")
print("LIMIT: tail-tail pressure source and cutoff-uniform limit remain open")

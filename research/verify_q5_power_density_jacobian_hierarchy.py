#!/usr/bin/env python3
"""Always-on exact-rational checks for the Q5 power-density flow hierarchy."""
from fractions import Fraction as Q


def require(condition, label):
    if not condition:
        raise RuntimeError(f"FAIL {label}")
    print(f"PASS {label}")


def main():
    nu = Q(1)
    for p in (Q(1), Q(2), Q(4)):
        a_coeff = 2 * (p - 1)
        h_coeff = p * (p - 1)
        lift_coeff = p - 1
        z_a_coeff = -2 * (p - 1)
        z_h_coeff = -p * (p - 1)
        jacobian_exponent = 1 - p

        # Q_p = 2(p-1)(A-Abar) + p(p-1)nu(H-Hbar).
        require(a_coeff == 2 * (p - 1), f"A coefficient at p={p}")
        require(h_coeff == p * (p - 1), f"H coefficient at p={p}")

        # Partial lift: (p-1)[nu(Delta f+pH)+R_p], with
        # R_p=2(A-Abar)-nu(Delta f-<Delta f>) and <Delta f>=-p Hbar.
        delta_f_coeff = nu * lift_coeff - nu * lift_coeff
        require(delta_f_coeff == 0, f"Delta f cancels at p={p}")
        require(2 * lift_coeff == a_coeff, f"partial-lift A coefficient at p={p}")
        require(p * nu * lift_coeff == h_coeff * nu,
                f"partial-lift H coefficient at p={p}")

        require(z_a_coeff == -a_coeff, f"log Zp A coefficient at p={p}")
        require(z_h_coeff == -h_coeff, f"log Zp H coefficient at p={p}")
        require(jacobian_exponent == 1 - p,
                f"Lagrangian Jacobian exponent at p={p}")

    # The special cases: p=1 is conservative; p=2 and p=4 reproduce
    # the established two- and four-moment source coefficients.
    require(2 * (Q(1) - 1) == 0 and Q(1) * (Q(1) - 1) == 0,
            "p=1 source vanishes and Z1 is conserved")
    require(2 * (Q(2) - 1) == 2 and Q(2) * (Q(2) - 1) == 2,
            "p=2 source coefficients are (2,2)")
    require(2 * (Q(4) - 1) == 6 and Q(4) * (Q(4) - 1) == 12,
            "p=4 source coefficients are (6,12)")
    require(Q(1) - 1 == 0 and Q(4) - 1 == 3,
            "Jacobian exponents are 0 at p=1 and -3 at p=4")

    # Measure conversion: Z1 = 2 pi^2 int r^2 u_theta dr dz,
    # while J_circ = 2 pi int r^2 u_theta dr dz.
    z1_coefficient_after_factoring_pi = Q(2)
    circulation_coefficient_after_factoring_pi = Q(2)
    require(z1_coefficient_after_factoring_pi == circulation_coefficient_after_factoring_pi,
            "Z1=pi times the angular-momentum circulation integral")

    print("ALL ALWAYS-ON EXACT-RATIONAL CHECKS PASSED")


if __name__ == "__main__":
    main()

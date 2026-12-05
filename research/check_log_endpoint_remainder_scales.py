#!/usr/bin/env python3
"""Exact-rational scaling checks for the 3D logarithmic-tail exclusion."""
from fractions import Fraction as F


def main() -> None:
    d = F(3)
    alpha = F(3, 2)
    grad_alpha = alpha + 1
    q_alpha = 2 * alpha

    energy_power = d - 2 * alpha
    viscosity_radial_power = d - 1 - 2 * grad_alpha
    viscous_boundary_power = d - 2 * alpha - 2
    cubic_boundary_power = d - 3 * alpha - 1
    pressure_boundary_power = d - q_alpha - alpha - 1
    drift_log_coefficient = (2 - d) / 4

    assert energy_power == 0  # logarithmic radial energy
    assert viscosity_radial_power == -3  # integrable at infinity
    assert viscous_boundary_power == -2
    assert cubic_boundary_power == F(-5, 2)
    assert pressure_boundary_power == F(-5, 2)
    assert drift_log_coefficient == F(-1, 4)

    print(f"energy radial power = {energy_power} (logarithmic)")
    print(f"viscosity radial power = {viscosity_radial_power} (integrable)")
    print(f"viscous boundary power = {viscous_boundary_power}")
    print(f"convection boundary power = {cubic_boundary_power}")
    print(f"pressure boundary power = {pressure_boundary_power}")
    print(f"drift/log(R) coefficient = {drift_log_coefficient}")
    print("PASS: all non-drift terms are bounded under the stated tails")


if __name__ == "__main__":
    main()

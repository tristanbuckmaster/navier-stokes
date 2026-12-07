"""Retained-variance curvature bounds for integrated signed Picone budgets.

Every input mass is a time integral on one cell, not a source density.
No trajectory, quadrature, or PDE envelope is verified by this adapter.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json

from q5_curvature_optimized import SourceEnclosure, optimized_source_enclosure
from signed_picone import MAX_CELLS, rational
from signed_picone_integrated import check_integrated_witness


@dataclass(frozen=True)
class IntegratedCurvatureBudget:
    source_formula: SourceEnclosure
    negative_mass_upper: F
    effective_pressure_mass_lower: F

    def as_dict(self):
        return {
            "signed_mass_lower": str(self.source_formula.lower),
            "optimized_mass_formula_enclosure": self.source_formula.as_dict(),
            "negative_mass_upper": str(self.negative_mass_upper),
            "effective_pressure_mass_lower": str(self.effective_pressure_mass_lower),
            "source_data_are_integrated_masses": True,
        }


def integrated_variance_budget(pressure_mass_lower, pressure_negative_cap,
                               curvature_mass_upper, viscosity,
                               variance_mass_lower=0, *, bits=64):
    """Return conservative signed/negative masses of P+7v+V on one cell.

    Positive and negative budgets need not be jointly sharp. In particular,
    the variance lower bound improves signed mass but does not reduce the
    independent negative-mass cap without further temporal information.
    """
    p, n, h, nu, s = map(rational, (pressure_mass_lower, pressure_negative_cap,
                                   curvature_mass_upper, viscosity,
                                   variance_mass_lower))
    if min(n, h, nu, s) < 0:
        raise ValueError("negative caps, curvature, viscosity and variance must be nonnegative")
    # Integral P >= -integral P_- is an additional consequence of the cap.
    p = max(p, -n)
    source = optimized_source_enclosure(p, h, nu, s, bits=bits)
    return IntegratedCurvatureBudget(source, n + nu * nu * h / 28, p)


def check_integrated_variance_witness(
        times, pressure_mass_lower, pressure_negative_cap, curvature_mass_upper,
        viscosity, values, initial_lower, *, variance_mass_lower=None, bits=64):
    """Check a supplied P1 witness using independent time-cell mass caps."""
    count = len(pressure_mass_lower)
    if not 1 <= count <= MAX_CELLS:
        raise ValueError("time-cell count outside supported range")
    if variance_mass_lower is None:
        variance_mass_lower = [0] * count
    if any(len(items) != count for items in (pressure_negative_cap,
                                             curvature_mass_upper,
                                             variance_mass_lower)):
        raise ValueError("one pressure, negative, curvature and variance budget per cell required")
    budgets = tuple(integrated_variance_budget(p, n, h, viscosity, s, bits=bits)
                    for p, n, h, s in zip(pressure_mass_lower, pressure_negative_cap,
                                         curvature_mass_upper, variance_mass_lower))
    receipt = check_integrated_witness(
        times, [1] * count, [b.source_formula.lower for b in budgets],
        [b.negative_mass_upper for b in budgets], values, initial_lower)
    return {
        "task": "NS-11-CURVATURE-INTEGRATED-VARIANCE-20261207",
        "scope": "conditional integrated mass adapter; separate cell budgets",
        "cell_budgets": [b.as_dict() for b in budgets],
        "witness_receipt": receipt.as_dict(),
        "pressure_mass_bounds_verified": False,
        "pressure_negative_caps_verified": False,
        "curvature_mass_bounds_verified": False,
        "variance_mass_bounds_verified": False,
        "same_trajectory_envelopes_verified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps({
        "example_only": True,
        "description": "synthetic two-cell integrated budgets, not a PDE trajectory",
        "result": check_integrated_variance_witness(
            [0, "1/2", 1], [0, 0], [0, 0], [28, 0], 1,
            [1, "1/2", 0], "3/2", variance_mass_lower=[1, 0], bits=32),
    }, indent=2, sort_keys=True))

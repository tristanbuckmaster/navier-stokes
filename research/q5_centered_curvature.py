"""Conditional Q5 curvature-debt envelopes for exact Picone witnesses.

Inputs are unverified same-trajectory bounds, never sampled PDE evidence.
The module performs exact rational scalar arithmetic only.
"""
import json

if __package__:
    from .signed_picone_escape import rational, construct_witness, MAX_CELLS
else:
    from signed_picone_escape import rational, construct_witness, MAX_CELLS


def source_lower_bound(pressure_swirl_lower, curvature_upper, viscosity,
                       *, theta=7, variance_lower=0):
    """Return P_lower + (7-theta)*variance_lower - nu^2*H_upper/(4*theta).

    Here H=Z^-1 integral W^2, W=12|grad eta|^2+8 eta Delta eta+12 I eta^2.
    The zero-viscosity limit is accepted as an algebraic consistency check.
    """
    pressure = rational(pressure_swirl_lower)
    curvature = rational(curvature_upper)
    nu = rational(viscosity)
    weight = rational(theta)
    variance = rational(variance_lower)
    if nu < 0 or curvature < 0 or variance < 0:
        raise ValueError("viscosity and moment bounds must be nonnegative")
    if not 0 < weight <= 7:
        raise ValueError("theta must lie in (0,7] to use a variance lower bound")
    return pressure + (7 - weight) * variance - nu * nu * curvature / (4 * weight)


def evaluate_cell_envelopes(times, pressure_swirl_lower, curvature_upper,
                            viscosity, initial_lower, *, theta=7,
                            variance_lower=None):
    """Combine conditional source bounds with the exact signed P1 receiver."""
    count = len(pressure_swirl_lower)
    if not 1 <= count <= MAX_CELLS or len(curvature_upper) != count:
        raise ValueError("pressure and curvature cell counts are invalid")
    if variance_lower is None:
        variance_lower = [0] * count
    if len(variance_lower) != count:
        raise ValueError("variance and pressure cell counts disagree")
    source = tuple(source_lower_bound(p, h, viscosity, theta=theta,
                                      variance_lower=v)
                   for p, h, v in zip(pressure_swirl_lower, curvature_upper,
                                      variance_lower))
    receipt = construct_witness(times, [1] * count, source, initial_lower)
    return {
        "task": "NS-11-CENTERED-CURVATURE-20261207",
        "scope": "conditional exact scalar envelope receiver",
        "viscosity": str(rational(viscosity)),
        "theta": str(rational(theta)),
        "source_lower_bounds": [str(x) for x in source],
        "witness_receipt": receipt.as_dict(),
        "pressure_swirl_bounds_verified": False,
        "curvature_bounds_verified": False,
        "variance_bounds_verified": False,
        "same_trajectory_envelopes_verified": False,
        "navier_stokes_blowup_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps({
        "example_only": True,
        "description": "synthetic P>=4, H<=28, nu=1; no PDE trajectory",
        "result": evaluate_cell_envelopes([0, 1], [4], [28], 1, "1/2"),
    }, indent=2, sort_keys=True))

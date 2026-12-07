"""Independent rational certificates for overlapping Picone source budgets.

This verifies a finite scalar lower bound. It never certifies source estimates
on a Navier--Stokes trajectory, or finite-time PDE blow-up.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import argparse
import hashlib
import json
from pathlib import Path

from signed_picone import MAX_CELLS, WitnessReceipt, rational, witness_cost
from signed_picone_integrated import p1_square_range

MAX_BUDGETS = 4096
MAX_NONZEROS = 65536
MAX_JSON_BYTES = 16 * 1024 * 1024
PROBLEM_SCHEMA = "ns.picone.joint-source-budget.v1"
CERTIFICATE_SCHEMA = "ns.picone.joint-source-certificate.v1"


def _budgets(rows, n):
    """Parse sparse nonnegative rows; duplicate indices are an error."""
    if not isinstance(rows, (list, tuple)) or not 1 <= len(rows) <= MAX_BUDGETS:
        raise ValueError("budget row count outside supported range")
    result, nonzeros = [], 0
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"weights", "upper"}:
            raise ValueError("budget must contain exactly weights and upper")
        upper = rational(row["upper"])
        if upper < 0:
            raise ValueError("budget upper bound must be nonnegative")
        if not isinstance(row["weights"], (list, tuple)):
            raise ValueError("sparse weights must be a list")
        weights, seen = [], set()
        for pair in row["weights"]:
            nonzeros += 1
            if nonzeros > MAX_NONZEROS:
                raise ValueError("too many sparse budget entries")
            if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                raise ValueError("weight must be an index/value pair")
            index, value = pair
            if type(index) is not int or not 0 <= index < n or index in seen:
                raise ValueError("invalid or duplicate budget index")
            value = rational(value)
            if value <= 0:
                raise ValueError("sparse budget weights must be positive")
            weights.append((index, value))
            seen.add(index)
        result.append((tuple(weights), upper))
    return tuple(result)


@dataclass(frozen=True)
class JointSourceReceipt:
    lower_bound: F
    effective_prices: tuple
    multipliers: tuple
    negative_masses: tuple | None
    primal_value: F | None
    primal_dual_gap: F | None

    def as_dict(self):
        return {
            "weighted_source_lower_bound": str(self.lower_bound),
            "effective_cell_prices": [str(x) for x in self.effective_prices],
            "dual_multipliers": [str(x) for x in self.multipliers],
            "negative_mass_allocation": (
                None if self.negative_masses is None
                else [str(x) for x in self.negative_masses]),
            "feasible_primal_value": (
                None if self.primal_value is None else str(self.primal_value)),
            "primal_dual_gap": (
                None if self.primal_dual_gap is None else str(self.primal_dual_gap)),
            "finite_dual_bound_verified": True,
            "finite_optimality_certified": self.primal_dual_gap == 0,
            "same_trajectory_source_constraints_verified": False,
            "navier_stokes_blowup_proved": False,
        }


def check_joint_source_bound(weight_lower, weight_upper, signed_mass_lower,
                             budgets, multipliers, negative_masses=None):
    """Verify a lower bound independently of the method that found multipliers.

    If N_i is the source's negative mass, the hypotheses are C N <= D and
    integral(cell_i, source) >= L_i. For nonnegative lambda with
    d=C^T lambda >= upper-lower, the certified bound is

      sum lower_i*max(0,L_i) - lambda.D
          - sum max(0,-L_i)*max(0,upper_i-d_i).

    An optional feasible allocation proves optimality only if its exact
    primal value equals the dual bound. A positive gap remains a valid bound.
    """
    lower = tuple(rational(x) for x in weight_lower)
    upper = tuple(rational(x) for x in weight_upper)
    mass = tuple(rational(x) for x in signed_mass_lower)
    n = len(lower)
    if not 1 <= n <= MAX_CELLS or len(upper) != n or len(mass) != n:
        raise ValueError("weight/mass dimensions outside supported range")
    if any(lo < 0 or hi < lo for lo, hi in zip(lower, upper)):
        raise ValueError("weights must satisfy 0 <= lower <= upper")
    rows = _budgets(budgets, n)
    lam = tuple(rational(x) for x in multipliers)
    if len(lam) != len(rows) or any(x < 0 for x in lam):
        raise ValueError("one nonnegative multiplier required per budget")
    prices = [F(0)] * n
    for (weights, _), multiplier in zip(rows, lam):
        # Every row was validated above and still constrains an optional
        # primal allocation below. Only its zero dual contribution is skipped.
        if not multiplier:
            continue
        for i, value in weights:
            prices[i] += multiplier * value
    if any(d < hi - lo for d, hi, lo in zip(prices, upper, lower)):
        raise ValueError("dual prices do not cover every unbounded marginal")
    dual = sum((lo * max(F(0), bound) for lo, bound in zip(lower, mass)), F(0))
    dual -= sum((multiplier * cap for (_, cap), multiplier in zip(rows, lam)), F(0))
    dual -= sum((max(F(0), -bound) * max(F(0), hi - d)
                 for bound, hi, d in zip(mass, upper, prices)), F(0))

    negative = primal = gap = None
    if negative_masses is not None:
        negative = tuple(rational(x) for x in negative_masses)
        if len(negative) != n or any(x < 0 for x in negative):
            raise ValueError("negative-mass allocation is invalid")
        for weights, cap in rows:
            if sum((weight * negative[i] for i, weight in weights), F(0)) > cap:
                raise ValueError("negative-mass allocation violates a joint budget")
        primal = sum((lo * max(F(0), bound + neg) - hi * neg
                      for lo, hi, bound, neg in zip(lower, upper, mass, negative)), F(0))
        gap = primal - dual
        if gap < 0:
            raise ArithmeticError("negative primal-dual gap")
    return JointSourceReceipt(dual, tuple(prices), lam, negative, primal, gap)


def check_joint_witness(times, coefficient_lower, signed_mass_lower, budgets,
                        values, initial_lower, multipliers, negative_masses=None):
    """Evaluate one P1 witness with a certified joint-budget source bound."""
    times = tuple(rational(x) for x in times)
    coefficients = tuple(rational(x) for x in coefficient_lower)
    values = tuple(rational(x) for x in values)
    kinetic = witness_cost(times, coefficients, [0] * len(coefficients), values)
    ranges = tuple(p1_square_range(values[i], values[i + 1])
                   for i in range(len(coefficients)))
    source = check_joint_source_bound(
        [lo for lo, _ in ranges], [hi for _, hi in ranges], signed_mass_lower,
        budgets, multipliers, negative_masses)
    initial = rational(initial_lower)
    cost = kinetic - source.lower_bound
    receipt = WitnessReceipt(initial, cost, initial - cost).as_dict()
    receipt.update({
        "kinetic_cost": str(kinetic),
        "joint_source_certificate": source.as_dict(),
        "source_data_are_integrated_masses": True,
        "pde_realizability_of_extremizers_verified": False,
    })
    return receipt


def _reject_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def load_json(path):
    with Path(path).open("rb") as stream:
        data = stream.read(MAX_JSON_BYTES + 1)
    if len(data) > MAX_JSON_BYTES:
        raise ValueError("JSON input exceeds size limit")
    def reject_constant(value):
        raise ValueError("nonfinite JSON number")
    return json.loads(data, object_pairs_hook=_reject_duplicates,
                      parse_constant=reject_constant)


def problem_digest(problem):
    """Canonical value digest; not an authorship or PDE-truth attestation."""
    data = json.dumps(problem, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(data).hexdigest()


def verify_certificate(problem, certificate):
    problem_keys = {"schema", "times", "coefficient_lower", "signed_mass_lower",
                    "budgets", "initial_lower"}
    certificate_keys = {"schema", "problem_sha256", "values", "multipliers"}
    if not isinstance(problem, dict) or set(problem) != problem_keys:
        raise ValueError("invalid problem fields")
    if not isinstance(certificate, dict) or not (
            set(certificate) == certificate_keys
            or set(certificate) == certificate_keys | {"negative_masses"}):
        raise ValueError("invalid certificate fields")
    if problem["schema"] != PROBLEM_SCHEMA or certificate["schema"] != CERTIFICATE_SCHEMA:
        raise ValueError("unsupported schema")
    for key in ("times", "coefficient_lower", "signed_mass_lower", "budgets"):
        if not isinstance(problem[key], list):
            raise ValueError("problem array fields must be JSON lists")
    for key in ("values", "multipliers", "negative_masses"):
        if key in certificate and not isinstance(certificate[key], list):
            raise ValueError("certificate array fields must be JSON lists")
    digest = problem_digest(problem)
    if certificate["problem_sha256"] != digest:
        raise ValueError("certificate is bound to a different problem")
    receipt = check_joint_witness(
        problem["times"], problem["coefficient_lower"], problem["signed_mass_lower"],
        problem["budgets"], certificate["values"], problem["initial_lower"],
        certificate["multipliers"], certificate.get("negative_masses"))
    return {"task": "NS-PNP-PICONE", "problem_sha256": digest, **receipt}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem")
    parser.add_argument("certificate")
    args = parser.parse_args()
    try:
        result = verify_certificate(load_json(args.problem), load_json(args.certificate))
    except (ArithmeticError, KeyError, OSError, TypeError, ValueError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps({"valid": True, **result}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

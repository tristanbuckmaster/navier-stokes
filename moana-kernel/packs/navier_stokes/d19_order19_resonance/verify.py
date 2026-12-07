#!/usr/bin/env python3
"""Exact-rational aggregator for the D19 (k,l,|m|,n)=(19,39,38,0) source channel.

This computes a supplied finite mode-pair sum and compares it with a supplied
absolute tail-error bound. It does not derive coupling integrals or validate
profile coefficients/completeness evidence.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

CERTIFICATE_ID = "ns.dss.d19-order19-pressure-resonance.v1"
SCHEMA_VERSION = "moana.kernel.certificate.v1"
RATIONAL_RE = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$")
HASH_RE = re.compile(r"^[a-f0-9]{64}$")
TARGET = {"radial_order": 19, "ell": 39, "m": 38, "n": 0}


def parse_q(value: Any, field: str, *, nonnegative: bool = False) -> Fraction:
    if not isinstance(value, str) or not RATIONAL_RE.fullmatch(value):
        raise ValueError(f"{field} must be a canonical rational string")
    q = Fraction(value)
    if str(q) != value:
        raise ValueError(f"{field} must use reduced canonical rational syntax")
    if nonnegative and q < 0:
        raise ValueError(f"{field} must be nonnegative")
    return q


def parse_gaussian(value: Any, field: str) -> tuple[Fraction, Fraction]:
    # Keep exact Gaussian rationals as a pair of Fractions, not Python complex.
    if not isinstance(value, dict) or set(value) != {"real", "imag"}:
        raise ValueError(f"{field} must contain exactly real and imag")
    return (parse_q(value["real"], field + ".real"),
            parse_q(value["imag"], field + ".imag"))


def gadd(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]):
    return (x[0] + y[0], x[1] + y[1])


def gmul(x: tuple[Fraction, Fraction], y: tuple[Fraction, Fraction]):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def gscale(x: tuple[Fraction, Fraction], q: Fraction):
    return (x[0] * q, x[1] * q)


def gaussian_text(x: tuple[Fraction, Fraction]) -> dict[str, str]:
    return {"real": str(x[0]), "imag": str(x[1])}


def validate_mode(mode: Any, field: str) -> dict[str, int]:
    if not isinstance(mode, dict) or set(mode) != {"ell", "m", "n"}:
        raise ValueError(f"{field} must contain exactly ell, m, n")
    out = {}
    for key in ("ell", "m", "n"):
        if type(mode[key]) is not int:
            raise ValueError(f"{field}.{key} must be an integer")
        out[key] = mode[key]
    if out["ell"] < 0 or abs(out["m"]) > out["ell"]:
        raise ValueError(f"{field} violates ell >= |m| >= 0")
    j, rem = divmod(out["m"], 19)
    if rem != 0:
        raise ValueError(f"{field}.m must be a multiple of 19")
    if (out["n"] - j) % 2:
        raise ValueError(f"{field} violates the D19 screw rule n == m/19 (mod 2)")
    return out


def validate_certificate(data: Any) -> dict[str, Any]:
    required = {
        "schema_version", "certificate_id", "domain_id", "target",
        "pair_contributions", "tail_error_bound", "complete_mode_set",
        "evidence", "example_only",
    }
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError(f"certificate keys must be exactly {sorted(required)}")
    if data["schema_version"] != SCHEMA_VERSION:
        raise ValueError("unsupported schema_version")
    if data["certificate_id"] != CERTIFICATE_ID or data["domain_id"] != "pde.navier-stokes":
        raise ValueError("unsupported certificate identity")
    if type(data["example_only"]) is not bool or type(data["complete_mode_set"]) is not bool:
        raise ValueError("example_only and complete_mode_set must be booleans")
    if not isinstance(data["target"], dict) or data["target"] != TARGET:
        raise ValueError(f"target must equal {TARGET}")
    tail = parse_q(data["tail_error_bound"], "tail_error_bound", nonnegative=True)
    evidence = data["evidence"]
    evidence_keys = {"profile_coefficients_sha256", "angular_couplings_sha256",
                     "tail_bound_sha256", "method", "precision_bits"}
    if not isinstance(evidence, dict) or set(evidence) != evidence_keys:
        raise ValueError("evidence fields are incomplete or unknown")
    for key in ("profile_coefficients_sha256", "angular_couplings_sha256", "tail_bound_sha256"):
        if not isinstance(evidence[key], str) or not HASH_RE.fullmatch(evidence[key]):
            raise ValueError(f"{key} must be a SHA-256 digest")
    if type(evidence["precision_bits"]) is not int or evidence["precision_bits"] < 1:
        raise ValueError("precision_bits must be a positive integer")
    method = evidence["method"]
    if data["example_only"]:
        if method != "synthetic-example":
            raise ValueError("example_only requires synthetic-example")
    elif method != "exact-rational":
        raise ValueError("only exact-rational evidence is supported by this pack")

    rows = data["pair_contributions"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("pair_contributions must be a nonempty array")
    ids: set[str] = set()
    total = (Fraction(0), Fraction(0))
    normalized = []
    for i, row in enumerate(rows):
        field = f"pair_contributions[{i}]"
        keys = {"pair_id", "a", "b", "mode_a", "mode_b", "coupling",
                "amplitude_a", "amplitude_b"}
        if not isinstance(row, dict) or set(row) != keys:
            raise ValueError(f"{field} must contain exactly {sorted(keys)}")
        pair_id = row["pair_id"]
        if not isinstance(pair_id, str) or not pair_id or pair_id in ids:
            raise ValueError(f"{field}.pair_id must be nonempty and unique")
        ids.add(pair_id)
        if type(row["a"]) is not int or type(row["b"]) is not int or min(row["a"], row["b"]) < 0:
            raise ValueError(f"{field} radial orders must be nonnegative integers")
        if row["a"] + row["b"] != TARGET["radial_order"]:
            raise ValueError(f"{field} radial orders must sum to 19")
        ma = validate_mode(row["mode_a"], field + ".mode_a")
        mb = validate_mode(row["mode_b"], field + ".mode_b")
        if ma["m"] + mb["m"] != TARGET["m"]:
            raise ValueError(f"{field} azimuthal indices must sum to 38")
        if ma["n"] + mb["n"] != TARGET["n"]:
            raise ValueError(f"{field} log-frequency indices must sum to zero")
        coupling = parse_gaussian(row["coupling"], field + ".coupling")
        amp_a = parse_gaussian(row["amplitude_a"], field + ".amplitude_a")
        amp_b = parse_gaussian(row["amplitude_b"], field + ".amplitude_b")
        contribution = gmul(gmul(coupling, amp_a), amp_b)
        total = gadd(total, contribution)
        normalized.append({"pair_id": pair_id, "a": row["a"], "b": row["b"],
                           "mode_a": ma, "mode_b": mb,
                           "contribution": gaussian_text(contribution)})
    return {"sum": total, "tail_error": tail, "complete_mode_set": data["complete_mode_set"],
            "example_only": data["example_only"], "rows": normalized,
            "evidence": evidence}


def verify_certificate(data: Any) -> dict[str, Any]:
    p = validate_certificate(data)
    re, im = p["sum"]
    modulus_squared = re * re + im * im
    tail_squared = p["tail_error"] * p["tail_error"]
    margin_squared = modulus_squared - tail_squared
    conditional_nonzero = (not p["example_only"] and p["complete_mode_set"] and margin_squared > 0)
    return {
        "schema_version": "moana.kernel.certificate-result.v1",
        "certificate_id": CERTIFICATE_ID,
        "status": "example-only-computed" if p["example_only"] else "conditional-exact-sum-computed",
        "target": TARGET,
        "pair_count": len(p["rows"]),
        "source_sum_exact": gaussian_text(p["sum"]),
        "source_modulus_squared_exact": str(modulus_squared),
        "tail_error_bound": str(p["tail_error"]),
        "nonzero_margin_squared_exact": str(margin_squared),
        "complete_mode_set_claim_recorded": p["complete_mode_set"],
        "conditional_nonzero_from_supplied_bounds": conditional_nonzero,
        "example_partial_sum_nonzero": modulus_squared > 0,
        "profile_coefficients_independently_validated": False,
        "angular_coupling_integrals_independently_validated": False,
        "mode_set_completeness_independently_validated": False,
        "tail_error_bound_independently_validated": False,
        "certificate_signature_verified": False,
        "blowup_claim": False,
        "notes": [
            "Computes only the supplied exact Gaussian-rational finite mode-pair sum.",
            "Each row's coupling is assumed to be the already symmetrized angular projection coefficient.",
            "A nonzero conclusion is conditional on completeness and the supplied absolute tail-error bound.",
            "The pack does not derive coupling integrals, verify profile coefficients, or prove mode-set completeness.",
            "No external certificate or finite-time blow-up theorem is verified."
        ],
        "contributions": p["rows"],
    }


def example_certificate() -> dict[str, Any]:
    # Synthetic single-pair witness based on the exact NS-07 D19 model coupling.
    return {
        "schema_version": SCHEMA_VERSION,
        "certificate_id": CERTIFICATE_ID,
        "domain_id": "pde.navier-stokes",
        "target": dict(TARGET),
        "pair_contributions": [{
            "pair_id": "synthetic-a9-b10-l19-l20",
            "a": 9, "b": 10,
            "mode_a": {"ell": 19, "m": 19, "n": 1},
            "mode_b": {"ell": 20, "m": 19, "n": -1},
            "coupling": {"real": "6403/210", "imag": "0"},
            "amplitude_a": {"real": "1", "imag": "0"},
            "amplitude_b": {"real": "1", "imag": "0"},
        }],
        "tail_error_bound": "0",
        "complete_mode_set": True,
        "evidence": {
            "profile_coefficients_sha256": "0" * 64,
            "angular_couplings_sha256": "1" * 64,
            "tail_bound_sha256": "2" * 64,
            "method": "synthetic-example",
            "precision_bits": 256,
        },
        "example_only": True,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    try:
        if args.self_test:
            report = verify_certificate(example_certificate())
        elif args.certificate:
            report = verify_certificate(json.loads(Path(args.certificate).read_text()))
        else:
            parser.error("provide a certificate path or --self-test")
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0 if report["status"] in {"conditional-exact-sum-computed", "example-only-computed"} else 1
    except (OSError, json.JSONDecodeError, ValueError, ArithmeticError) as exc:
        print(json.dumps({"status": "invalid-certificate", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Exact-rational scalar consequence of a conditional C2 DSS pressure-tail bound."""
from __future__ import annotations
import argparse, json, re, sys
from fractions import Fraction
from pathlib import Path
from typing import Any

CERTIFICATE_ID = "ns.dss.c2-pressure-tail-constant.v1"
SCHEMA_VERSION = "moana.kernel.certificate.v1"
HASH_RE = re.compile(r"^[a-f0-9]{64}$")
RATIONAL_RE = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$")
RATIONAL_COEFFICIENT_UPPER = Fraction(21, 4)  # 3*sqrt(3) < 21/4

def parse_rational(value: Any, field: str, *, positive=False, nonnegative=False) -> Fraction:
    if not isinstance(value, str) or not RATIONAL_RE.fullmatch(value):
        raise ValueError(f"{field} must be a canonical rational string")
    try: result = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc: raise ValueError(f"{field} is invalid") from exc
    if str(result) != value: raise ValueError(f"{field} must use reduced canonical rational syntax")
    if positive and result <= 0: raise ValueError(f"{field} must be positive")
    if nonnegative and result < 0: raise ValueError(f"{field} must be nonnegative")
    return result

def validate_certificate(data: Any) -> dict[str, Any]:
    expected={"schema_version","certificate_id","domain_id","period","radius_lower","delta","seminorm_bounds","evidence","example_only"}
    if not isinstance(data,dict) or set(data)!=expected: raise ValueError(f"certificate keys must be exactly {sorted(expected)}")
    if data["schema_version"]!=SCHEMA_VERSION or data["certificate_id"]!=CERTIFICATE_ID or data["domain_id"]!="pde.navier-stokes":
        raise ValueError("unsupported certificate identity")
    if type(data["example_only"]) is not bool: raise ValueError("example_only must be boolean")
    period=parse_rational(data["period"],"period",positive=True)
    radius=parse_rational(data["radius_lower"],"radius_lower",positive=True)
    if radius<1: raise ValueError("radius_lower must be at least 1")
    delta=parse_rational(data["delta"],"delta",positive=True)
    names=("K0","K1","K2","M0","M1","M2")
    raw=data["seminorm_bounds"]
    if not isinstance(raw,dict) or set(raw)!=set(names): raise ValueError(f"seminorm_bounds must contain exactly {list(names)}")
    bounds={n:parse_rational(raw[n],f"seminorm_bounds.{n}",nonnegative=True) for n in names}
    evidence=data["evidence"]
    keys={"profile_sha256","remainder_sha256","bound_method","precision_bits"}
    if not isinstance(evidence,dict) or set(evidence)!=keys: raise ValueError("evidence fields are incomplete or unknown")
    for key in ("profile_sha256","remainder_sha256"):
        if not isinstance(evidence[key],str) or not HASH_RE.fullmatch(evidence[key]): raise ValueError(f"{key} must be a SHA-256")
    if type(evidence["precision_bits"]) is not int or evidence["precision_bits"]<1: raise ValueError("precision_bits must be positive integer")
    method=evidence["bound_method"]
    if data["example_only"]:
        if method!="synthetic-example": raise ValueError("example_only requires synthetic-example")
    elif method not in {"exact-analytic","arb-interval","flint-interval"}: raise ValueError("unsupported bound_method")
    return {"period":period,"radius":radius,"delta":delta,"bounds":bounds,"example_only":data["example_only"]}

def source_constant(b: dict[str,Fraction]) -> Fraction:
    k0,k1,k2=(b[f"K{i}"] for i in range(3)); m0,m1,m2=(b[f"M{i}"] for i in range(3))
    return 2*k1*m1+k2*m0+k0*m2+m1*m1+m0*m2

def verify_certificate(data: Any) -> dict[str,Any]:
    p=validate_certificate(data); c1=source_constant(p["bounds"])
    upper=RATIONAL_COEFFICIENT_UPPER*c1; exponent=Fraction(4)+p["delta"]
    return {
      "schema_version":"moana.kernel.certificate-result.v1","certificate_id":CERTIFICATE_ID,
      "status":"example-only-bound-computed" if p["example_only"] else "conditional-bound-computed",
      "period":str(p["period"]),"radius_lower":str(p["radius"]),"delta":str(p["delta"]),
      "decay_exponent":str(exponent),"C1_exact":str(c1),"coefficient_upper_rational":str(upper),
      "coefficient_upper_formula":"(21/4)*C1, using 3*sqrt(3) < 21/4",
      "pointwise_bound":f"|h_a(s,r)| <= {upper} * r^(-{exponent}) for r >= {p['radius']}",
      "input_seminorm_bounds_independently_validated":False,"relative_dss_orthogonality_independently_validated":False,
      "profile_hypotheses_verified":False,"pde_residual_verified":False,"blowup_claim":False,
      "notes":["Only the exact-rational scalar consequence of supplied K_j and M_j bounds is computed.",
      "K_j=sup r^(1+j)|nabla^j W0| and M_j=sup r^(1+delta+j)|nabla^j R| over one period and r>=radius_lower.",
      "Assumes radius_lower>=1, delta>0, and an exact orthogonal relative-DSS recurrence.",
      "21/4 is a strict rational upper bound for 3*sqrt(3).",
      "Input bounds, profile regularity, recurrence, and source hypotheses are not independently validated.",
      "No profile existence, certificate validity, or finite-time blow-up is verified."]}

def example_certificate():
    return {"schema_version":SCHEMA_VERSION,"certificate_id":CERTIFICATE_ID,"domain_id":"pde.navier-stokes",
      "period":"2","radius_lower":"1","delta":"1",
      "seminorm_bounds":{"K0":"2","K1":"3","K2":"5","M0":"7","M1":"11","M2":"13"},
      "evidence":{"profile_sha256":"0"*64,"remainder_sha256":"1"*64,"bound_method":"synthetic-example","precision_bits":128},
      "example_only":True}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("certificate",nargs="?"); parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args(argv)
    try:
        if args.self_test: report=verify_certificate(example_certificate())
        elif args.certificate: report=verify_certificate(json.loads(Path(args.certificate).read_text()))
        else: parser.error("provide a certificate path or --self-test")
        print(json.dumps(report,indent=2,sort_keys=True)); return 0 if report["status"] in {"conditional-bound-computed","example-only-bound-computed"} else 1
    except (OSError,json.JSONDecodeError,ValueError,ArithmeticError) as exc:
        print(json.dumps({"status":"invalid-certificate","error":str(exc)}),file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())

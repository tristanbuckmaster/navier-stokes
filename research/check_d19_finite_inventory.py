#!/usr/bin/env python3
"""Check D19 pair coverage relative to a separate finite, typed mode inventory.

This checks combinatorial coverage and row-to-inventory binding only. It does
not certify that the inventory describes an actual PDE profile, that it is a
complete profile expansion, or that supplied angular couplings/tails are valid.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys

TARGET = {"radial_order": 19, "ell": 39, "m": 38, "n": 0}
INVENTORY_SCHEMA = "ns.d19.finite-mode-inventory.v1"
BINDING_SCHEMA = "ns.d19.pair-inventory-binding.v1"
MAX_MODES = 4096
MAX_PAIRS = 100000
MAX_JSON_BYTES = 16 * 1024 * 1024
LABEL = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")
RATIONAL = re.compile(r"^-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?$")
HASH = re.compile(r"^[a-f0-9]{64}$")
MODE_KEYS = {"mode_id", "family", "radial_order", "ell", "m", "n", "amplitude"}
ROW_KEYS = {"pair_id", "a", "b", "mode_a", "mode_b", "coupling",
            "amplitude_a", "amplitude_b"}


def exact_keys(value, keys, name):
    if not isinstance(value, dict) or set(value) != keys:
        raise ValueError(f"{name}: expected exactly {sorted(keys)}")


def label(value, name):
    if not isinstance(value, str) or not LABEL.fullmatch(value):
        raise ValueError(f"{name}: expected a bounded ASCII identifier")
    return value


def strict_int(value, name):
    if type(value) is not int:
        raise ValueError(f"{name}: expected an integer, not bool or float")
    return value


def target(value):
    exact_keys(value, set(TARGET), "target")
    if any(strict_int(value[k], "target." + k) != v for k, v in TARGET.items()):
        raise ValueError("unsupported target")


def gaussian(value, name):
    exact_keys(value, {"real", "imag"}, name)
    result = []
    for part in ("real", "imag"):
        raw = value[part]
        if (not isinstance(raw, str) or len(raw) > 256
                or not RATIONAL.fullmatch(raw)):
            raise ValueError(f"{name}.{part}: expected bounded rational text")
        q = Fraction(raw)
        if str(q) != raw:
            raise ValueError(f"{name}.{part}: rational must be reduced and canonical")
        result.append(q)
    return tuple(result)


def canonical_sha256(value):
    """Digest deterministic JSON values; a content binding, not authenticity."""
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True, allow_nan=False).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


def read_json(path):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON object key: {key}")
            result[key] = value
        return result
    with Path(path).open("rb") as stream:
        raw = stream.read(MAX_JSON_BYTES + 1)
    if len(raw) > MAX_JSON_BYTES:
        raise ValueError("input exceeds JSON byte limit")
    return json.loads(raw, object_pairs_hook=unique_object,
                      parse_constant=lambda s: (_ for _ in ()).throw(
                          ValueError("nonfinite JSON number: " + s)))


def parse_inventory(inventory):
    exact_keys(inventory, {"schema_version", "target", "basis_convention", "modes"},
               "inventory")
    if inventory["schema_version"] != INVENTORY_SCHEMA:
        raise ValueError("unsupported inventory schema")
    target(inventory["target"])
    label(inventory["basis_convention"], "basis_convention")
    modes = inventory["modes"]
    if not isinstance(modes, list) or not 1 <= len(modes) <= MAX_MODES:
        raise ValueError(f"inventory requires 1..{MAX_MODES} modes")
    by_id, identities = {}, set()
    for mode in modes:
        exact_keys(mode, MODE_KEYS, "mode")
        mode_id = label(mode["mode_id"], "mode_id")
        family = label(mode["family"], "family")
        if mode_id in by_id:
            raise ValueError("duplicate mode_id")
        r, ell, m, n = (strict_int(mode[k], k)
                        for k in ("radial_order", "ell", "m", "n"))
        if r < 0 or ell < abs(m) or ell < 0:
            raise ValueError("mode violates radial_order >= 0 or ell >= |m|")
        if m % 19 or (n - m // 19) % 2:
            raise ValueError("mode violates D19 screw selection")
        identity = (family, r, ell, m, n)
        if identity in identities:
            raise ValueError("duplicate typed mode under different mode_id")
        identities.add(identity)
        gaussian(mode["amplitude"], "mode.amplitude")
        by_id[mode_id] = mode
    return by_id


def expected_pairs(by_id):
    """Enumerate all unordered pairs obeying r+r'=19, m+m'=38, n+n'=0.

    No angular zero-coupling assumption removes a pair. Such pairs must be
    represented explicitly, possibly with a supplied zero coupling.
    """
    buckets = defaultdict(list)
    for key, mode in by_id.items():
        buckets[(mode["radial_order"], mode["m"], mode["n"])].append(key)
    result = set()
    for key, mode in by_id.items():
        complement = (19 - mode["radial_order"], 38 - mode["m"], -mode["n"])
        for other in buckets.get(complement, ()):
            if key <= other:
                result.add((key, other))
                if len(result) > MAX_PAIRS:
                    raise ValueError("expected pair count exceeds resource limit")
    return result


def verify_inventory_binding(inventory, certificate, binding):
    by_id = parse_inventory(inventory)
    expected = expected_pairs(by_id)
    exact_keys(binding, {"schema_version", "inventory_sha256",
                         "certificate_sha256", "pairs"}, "binding")
    if binding["schema_version"] != BINDING_SCHEMA:
        raise ValueError("unsupported binding schema")
    for field, value in (("inventory_sha256", inventory),
                         ("certificate_sha256", certificate)):
        digest = binding[field]
        if (not isinstance(digest, str) or not HASH.fullmatch(digest)
                or digest != canonical_sha256(value)):
            raise ValueError(field + " does not bind the supplied JSON values")
    if not isinstance(certificate, dict):
        raise ValueError("certificate must be an object")
    if (certificate.get("schema_version") != "moana.kernel.certificate.v1"
            or certificate.get("certificate_id") !=
            "ns.dss.d19-order19-pressure-resonance.v1"
            or certificate.get("domain_id") != "pde.navier-stokes"):
        raise ValueError("unsupported aggregate certificate identity")
    target(certificate.get("target"))
    rows = certificate.get("pair_contributions")
    if not isinstance(rows, list) or len(rows) > MAX_PAIRS:
        raise ValueError("pair_contributions must be a bounded array")
    by_pair = {}
    for row in rows:
        exact_keys(row, ROW_KEYS, "aggregate row")
        pair_id = label(row["pair_id"], "pair_id")
        if pair_id in by_pair:
            raise ValueError("duplicate aggregate pair_id")
        gaussian(row["coupling"], "coupling")
        by_pair[pair_id] = row
    links = binding["pairs"]
    if not isinstance(links, list) or len(links) > MAX_PAIRS:
        raise ValueError("binding pairs must be a bounded array")
    bound_ids, actual = set(), set()
    for link in links:
        exact_keys(link, {"pair_id", "mode_a_id", "mode_b_id"}, "pair binding")
        pair_id = label(link["pair_id"], "pair_id")
        if pair_id not in by_pair or pair_id in bound_ids:
            raise ValueError("binding pair_id must name one unbound aggregate row")
        bound_ids.add(pair_id)
        left = label(link["mode_a_id"], "mode_a_id")
        right = label(link["mode_b_id"], "mode_b_id")
        if left not in by_id or right not in by_id:
            raise ValueError("pair binding references an unknown mode_id")
        pair = tuple(sorted((left, right)))
        if pair in actual:
            raise ValueError("duplicate unordered typed pair")
        actual.add(pair)
        row = by_pair[pair_id]
        for suffix, mode_id, radial_key in (("a", left, "a"), ("b", right, "b")):
            mode = by_id[mode_id]
            if strict_int(row[radial_key], radial_key) != mode["radial_order"]:
                raise ValueError("row radial order differs from inventory")
            metadata = row["mode_" + suffix]
            exact_keys(metadata, {"ell", "m", "n"}, "row mode")
            if any(strict_int(metadata[k], k) != mode[k] for k in metadata):
                raise ValueError("row mode labels differ from inventory")
            if (gaussian(row["amplitude_" + suffix], "row amplitude")
                    != gaussian(mode["amplitude"], "inventory amplitude")):
                raise ValueError("row amplitude differs from inventory")
    if bound_ids != set(by_pair):
        raise ValueError("every aggregate row requires a pair binding")
    missing, unexpected = sorted(expected - actual), sorted(actual - expected)
    complete = not missing and not unexpected
    return {
        "schema_version": "ns.d19.finite-pair-coverage-result.v1",
        "status": "finite-inventory-covered" if complete else "finite-inventory-not-covered",
        "inventory_sha256": binding["inventory_sha256"],
        "certificate_sha256": binding["certificate_sha256"],
        "mode_count": len(by_id),
        "expected_pair_count": len(expected),
        "supplied_pair_count": len(actual),
        "missing_pairs": [list(p) for p in missing],
        "unexpected_pairs": [list(p) for p in unexpected],
        "finite_pair_coverage_verified": complete,
        "numeric_pair_fields_match_inventory": True,
        "basis_family_semantics_verified": False,
        "profile_inventory_completeness_verified": False,
        "coupling_integrals_verified": False,
        "tail_error_bound_verified": False,
        "aggregate_arithmetic_replayed": False,
        "blowup_claim": False,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory")
    parser.add_argument("certificate")
    parser.add_argument("binding")
    args = parser.parse_args(argv)
    try:
        result = verify_inventory_binding(read_json(args.inventory),
                                          read_json(args.certificate),
                                          read_json(args.binding))
        print(json.dumps(result, sort_keys=True, indent=2))
        return 0 if result["finite_pair_coverage_verified"] else 1
    except (OSError, UnicodeError, ValueError, ArithmeticError, RecursionError) as exc:
        print(json.dumps({"status": "invalid-input", "error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

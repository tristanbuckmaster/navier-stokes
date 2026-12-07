# Exact-rational arithmetic declarations in Moana interval receipts

Task: `NS-MOANA-EXACT-ARITHMETIC-20261207-0634`.
Base: `cc98af01ac7c15e974cd477c48376a6aba55cbba`.
Scope: a backwards-compatible result-metadata extension, not a mathematical
theorem, new scheduler, certificate verifier, or fleet deployment.

## Observed limitation

The existing `research/moana_contracts.py` validator requires
`interval_precision_bits` to be a positive integer for every
`interval-validated` result. The exact D19 frequency-interval checker in
`research/d19_floquet_interval.py` instead derives and encloses its polynomial
with `fractions.Fraction`: its rational arithmetic has no floating precision
to declare. Supplying a fictitious value would misdescribe the calculation.
Using zero, null, or an infinity sentinel is both ambiguous and rejected by
the old contract.

## Small extension to the existing schema

`moana-result-v1` keeps its current fields and classifications. Inside
`proof_artifacts`, the optional `interval_arithmetic_kind` distinguishes two
cases when `proof_status` is `interval-validated`:

| Arithmetic kind | Precision rule | Other interval evidence |
| --- | --- | --- |
| Field omitted | Legacy behavior: positive integer `interval_precision_bits` required | Existing certificate digest and proof-test gates |
| `finite-precision` | Positive integer `interval_precision_bits` required | Same existing gates |
| `exact-rational` | `interval_precision_bits` must be absent | Same existing gates |

Unknown strings and non-string kind values reject; there is no coercion or
inference from certificate names. For exact-rational receipts, **any presence**
of the precision field rejects, including null, zero, a positive integer,
a float, or an infinity/exact sentinel. For finite-precision receipts,
booleans, floats, strings and nonpositive integers remain invalid precisions.

The following is a schematic exact-rational proof-artifact object; the digest
placeholder must be replaced by the actual certificate's SHA-256:

```json
{
  "interval_certificate_sha256": "<actual 64-character lowercase SHA-256>",
  "interval_arithmetic_kind": "exact-rational"
}
```

This extends the result declaration only. The task still pins its code and
kernel revision, inputs, proof obligations, result schema and transport.
All existing checks remain: task validity, matching task/kernel/input identity,
integer zero exit code, numeric resource observations, valid output records,
certificate digest, and nonempty tests with every proof-grade test passing.
The result classifier is unchanged. Adding an arithmetic field cannot turn
an `exploratory` or `numerical` result into an interval claim or a theorem.
Lean and independent-proof modes still require their separate evidence.

Old receipts that omit the new field and supply a valid positive precision
continue to validate. Old consumers reject the new exact-rational receipts
because precision is absent; they do not silently accept a downgraded proof
contract. Upgrade the receipt consumer before using the new mode. This does
not change numerical-only or exploratory validation behavior.

## What an accepted declaration establishes

The pure metadata validator checks the declaration's structure and existing
bindings. It does **not** load the output artifact, recompute its digest,
execute its checker, inspect its numeric inputs, validate outward enclosures,
or prove the arithmetic declaration true. The trusted controller must obtain
the actual hashed certificate and run the pinned domain verifier. A SHA-256
string without that independent artifact checking does not authenticate a
calculation. The existing `interval-validated` classification must be read
with this structural boundary.

Exact rational arithmetic is exact for the rational operands actually used.
It does not establish that they equal unknown real PDE quantities. In
particular, converting a binary float into a `Fraction` preserves that float's
rational value, not the decimal or continuum value a caller may have intended;
see Python's primary [Fraction documentation](https://docs.python.org/3/library/fractions.html).
The domain checker must enforce canonical rational input syntax and reject
float endpoints where its certificate requires exact rational text. This
metadata validator has no certificate payload to parse and supplies no new
numeric parser.

For D19, the finite polynomial range proof remains separate from the origin
of the modes/amplitudes, a valid uniform omitted-mode tail, existence of the
profile, and its PDE implications. The arithmetic tag cannot discharge those
obligations. The Gaussian evolution probe remains a floating, periodic,
exploratory calculation; changing its metadata cannot make it exact-rational
or whole-space certified.

## Validation

```sh
python3 -B research/test_moana_contracts.py
python3 -B research/test_moana_exact_arithmetic.py
python3 -B -O research/test_moana_exact_arithmetic.py
python3 -B -OO research/test_moana_exact_arithmetic.py
git diff --check
```

The new tests cover acceptance without invented precision, the unchanged
legacy path, explicit finite precision, unknown/non-string kinds, absent
certificate evidence, precision-field conflicts including nonfinite floats,
failed/skipped/missing tests, execution and identity mismatch, invalid task
transport, and unchanged exploratory/numerical/Lean/independent-proof gates.
The 19 existing contract tests and ten new tests passed. The new suite also
passed under `-O` and `-OO`; each run took less than 0.02 seconds locally.
They exercise receipt semantics only. No live worker or numerical search is
started, and no certificate or PDE truth is inferred from these tests.

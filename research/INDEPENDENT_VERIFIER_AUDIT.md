# Independent verifier audit: certificate checker coverage and soundness

**Date:** 2026-12-05  
**Upstream repository:** tristanbuckmaster/navier-stokes  
**Verifier repository inspected:** JCMax1A1/ns-cert-verifier  
**Verifier revision:** 6a7d031790627cfe888615526d04f6445b752c85  
**Status:** Static code audit only; no certificate available and no claim that the blow-up theorem is false.

## 1. Current public artifact state

GitHub REST issue snapshots inspected on 2026-12-05:
- Upstream issue #7 remains open and describes an independent Arb/FLINT verifier.
- Issue #8 remains open and requests the hash algorithm, exact byte serialization, complete file list, per-file hashes and verifier source.
- Issue #9 remains open and asks for the certificate release timeline and data format.
- The upstream README says the certificate and its 128-bit Arb/FLINT verification are not included in the Navier-Stokes repository.

The verifier repository is therefore an independent proposed verification tool, not a run against the actual proof certificate.

## 2. What the verifier currently checks

The inspected verifier registers eight groups:
1. B1 symmetry: checks kappa >= 3 and presence of two named symmetry generators.
2. B1 field form: checks that seven field names exist.
3. B2 multiplier: checks M > 0 and, only if supplied, multiplier_min > 0.
4. B3 cell bounds: checks lower <= value <= upper for each supplied cell.
5. B3 tree condition: checks that tree.nodes exist and each node has an N_matrix key.
6. B4 norm bounds: checks three displayed scalar inequalities.
7. B4 adjoint bounds: checks one scalar inequality per supplied adjoint field.
8. B4 signs/weights: checks w = w_star, omega > 0, M > 0, d_j != 0, a supplied V_invertible boolean, and S values in a stated interval.

The structural check only verifies eleven top-level keys. The schema describes several nested fields but is not loaded by verify_certificate.py itself.

## 3. Concrete audit findings

### 3.1 Equality converts interval values to binary floating point

Iv.__eq__ compares endpoints using float(self.lo) and float(self.hi). This discards the Arb precision and enclosure semantics. Distinct high-precision intervals can map to the same IEEE-754 binary64 value and be treated as equal. This is not a valid basis for a rigorous equality check such as w == w_star.

Required correction: define interval equality only through exact input identity when appropriate, or through rigorous Arb containment/overlap/point-equality predicates with explicitly documented semantics. Do not convert to float in any proof-critical comparison.

### 3.2 Interval multiplication uses Python min/max

Iv.__mul__ computes four endpoint products and selects min(c), max(c) using Python ordering. If the Arb endpoint balls overlap or their order is indeterminate, Python's comparison protocol may not provide a rigorous endpoint selection. The implementation must use a mathematically justified outward-rounded interval hull operation, and it must fail closed when ordering cannot be decided.

### 3.3 Several checks establish presence, not the mathematical condition

- B1 symmetry checks generator labels but does not verify the group action on every data field.
- B1 field form checks key presence only.
- B3 tree condition checks that N_matrix exists, not its entries, dimensions, symmetry, positive-semidefinite/order bounds, or relation to the tree inequalities.
- V_invertible is accepted as a boolean assertion from the input; no determinant, interval nonsingularity, or lower singular-value check is performed.
- d_j != 0 and S bounds are checked, but the full S dictionary, d_j provenance, and coupling constraints are not reconciled with the Lean structures.
- The structural key check does not prove the values satisfy the corresponding hypotheses.

These checks may be useful preliminary guards, but their labels must not be mistaken for full verification of the associated Appendix B group.

### 3.4 Test execution unavailable in this environment

- Python byte-compilation of verify_certificate.py, apply_conditions.py and check_release.py succeeded.
- unittest discovery failed because pytest is not installed.
- python-flint is not installed, so the Arb arithmetic path could not be executed.
- No actual certificate bytes are available; dummy-certificate success cannot establish the theorem's numerical hypotheses.

## 4. Recommended remediation before calling this a rigorous verifier

1. Remove all binary-float conversions from proof-critical code.
2. Replace endpoint arithmetic with Arb's supported outward-rounded interval operations and prove/test enclosure invariants.
3. Add tests for overlapping and undecidable interval comparisons, near-equal high-precision endpoints, overflow, NaN/infinity, reversed intervals, and malformed serialized intervals.
4. Validate every nested schema field and reject unknown/missing fields unless explicitly permitted.
5. Replace presence-only checks with direct numerical checks of the corresponding matrix, tree, symmetry, residual, decay, closure, and invertibility conditions.
6. Map every check to the exact Appendix B equation and Lean proposition; distinguish asserted metadata from independently verified inequalities.
7. Use field-specific negative tests, not merely a mutation that happens to make a check fail.
8. Pin python-flint/FLINT versions and the exact arithmetic semantics.
9. Obtain the actual certificate, hash algorithm, serialization and complete file manifest before running the definitive verification.
10. Publish a machine-readable coverage report listing every certificate field, the check that consumes it, the mathematical condition discharged, and any unchecked dependencies.

## 5. Mathematical conclusion

The independent verifier is useful as a starting point and contains several substantive scalar checks, but the inspected revision is not yet sufficient to certify all Appendix B hypotheses. In particular, float-based equality is incompatible with a rigorous interval-equality claim, and several structural checks only test field presence or accept assertions supplied by the certificate.

This is a tool audit, not a refutation of the Navier-Stokes blow-up construction. The theorem remains conditional on the complete certificate-to-profile chain until the actual artifact and all checks are independently validated.

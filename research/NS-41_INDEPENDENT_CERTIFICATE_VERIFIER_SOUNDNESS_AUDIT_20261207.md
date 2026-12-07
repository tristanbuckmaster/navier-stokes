# Independent audit of the Alpoge–Buckmaster certificate verifier

Date: 2026-12-07
Target: `JCMax1A1/ns-cert-verifier`, inspected at upstream commit `6a7d031`.
Evidence: R2 static audit of the verifier implementation and its published coverage artifacts. This is not a verdict on the underlying Navier–Stokes theorem.

## Executive result

The independent verifier is a useful partial implementation and a valuable failure-probe project, but its current public snapshot is not yet a complete independent checker of the certificate conditions described in Appendix B. Its own transcription worksheet lists 15 condition rows, all still marked TODO; the Python verifier exposes eight grouped checks, and its tests explicitly record several uncovered fields. A passing run of this verifier must therefore not be described as verification of all Appendix B conditions.

## Concrete soundness issue: binary64 equality inside a 128-bit interval checker

In `verify_certificate.py`, `Iv.__eq__` compares endpoints using `float(self.lo) == float(o.lo)` and the analogous upper-endpoint comparison. This projects Arb endpoints to binary64 before deciding exact equality. Distinct high-precision decimal endpoints can map to the same binary64 value, so a condition such as `w == w_star` can accept unequal high-precision intervals. This is incompatible with a rigorous 128-bit certificate check.

The companion regression demonstrates the collision using two distinct Decimal values separated well below binary64 resolution. It also statically checks that the inspected verifier revision contains the float projection in `Iv.__eq__`. A repair should compare the Arb interval endpoints with an exact, fail-closed equality predicate that is valid for the endpoint representation; it must not compare midpoints or convert to float.

## Coverage gaps visible in the public snapshot

1. `b1_field_form` checks that seven top-level field names exist; it does not validate their required field representation or the Appendix B constraints on those fields.
2. `b3_tree_condition` checks only that each tree node contains an `N_matrix` key; it does not verify the matrix inequalities, tree assembly, pivot coverage, or the Appendix B.3 conditions.
3. `b4_signs_weights` treats `V_invertible` as a Boolean assertion supplied by the certificate. It does not prove invertibility from the supplied matrix data.
4. The schema's required-key checks establish presence, not the analytic inequalities represented by residual, decay, multiplier-density, contraction, fixed-point, weak-closure, or symmetry data.
5. The test suite's coverage map explicitly lists uncovered fields, including residual norm/threshold, decay, gradient decay, layer decomposition, multiplier density, contraction ratio, fixed-point ball, weak-topology closure, symmetries, S, adjoint fields, the actual `N_matrix` contents, and `d_j`.

These may be deliberate placeholders while the certificate remains unpublished. They nevertheless prevent treating the current verifier as a completed end-to-end checker.

## Reproducibility / CI issue

The checked-in GitHub Actions workflow installs `pytest` but does not install `python-flint`, while the verifier's numerical checks require `python-flint`. The test suite contains tests that exercise the interval implementation and positive certificate checks. CI should install and pin the required Arb/FLINT dependency, record its version, and fail closed if it is absent rather than treating skipped interval tests as a successful numerical verification.

## Recommended acceptance gates

- Replace float-based equality with an Arb-native exact/overlap-aware endpoint comparison and add adversarial high-precision near-equality tests.
- Validate the serialized certificate against a strict schema with exact field paths and types.
- Implement every Appendix B condition from the paper/Lean interface; publish a machine-readable condition-to-code map with no TODO rows.
- Verify matrix/tree inequalities from data rather than accepting Boolean declarations such as `V_invertible`.
- Pin python-flint/FLINT and precision in CI; test positive certificates, negative mutations, and interval boundary cases.
- When the genuine certificate is released, verify the precise byte serialization and SHA-256 before running the complete checker.

## Scope and conclusion

This audit concerns the independent verifier implementation at the recorded commit. It does not show that the Alpöge–Buckmaster construction is false, and it does not resolve the paper's theorem. It shows that the public verifier snapshot is currently a partial checker with at least one non-rigorous equality path. The certificate remains unavailable in the inspected upstream repository, so no genuine certificate verification has been performed.

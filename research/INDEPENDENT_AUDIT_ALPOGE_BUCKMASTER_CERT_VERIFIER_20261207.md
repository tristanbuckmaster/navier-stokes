[Reading 63 lines from start (total: 63 lines, 0 remaining)]

# Independent audit of the public Alpöge–Buckmaster certificate verifier

**Date:** 2026-12-07 UTC  
**External repository reviewed:** `JCMax1A1/ns-cert-verifier`, default branch snapshot.  
**Purpose:** identify what can and cannot be trusted before the real certificate is released. This is a source audit, not a statement about the correctness of the authors' theorem.

## 1. Public status

The upstream Navier–Stokes repository says the certificate and the 128-bit Arb/FLINT computation are not included; only the certificate SHA-256 is published. The independent verifier repository's README describes itself as ready for the release, but its own manuscript explicitly says Proposition B.1 is not fully transcribed and the real certificate may need a format converter.

The repository issue requesting the certificate timeline (#9, opened 1 December) has no maintainer response/comments in the inspected snapshot.

## 2. A concrete non-rigorous equality check

In `verify_certificate.py`, the custom interval wrapper implements:
```python
def __eq__(self, o):
    ...
    return float(self.lo) == float(o.lo) and float(self.hi) == float(o.hi)
```
This converts 128-bit Arb endpoint balls to Python binary64 floats before deciding equality. Binary64 has only 53 bits of significand. Distinct high-precision endpoints can therefore compare equal after conversion. For example, the distinct decimal rationals
[
1.0000000000000000\ne1.0000000000000001
]
both round to the same binary64 value. The verifier uses this equality in the B4 `w == w_star` check. Thus that check is not a rigorous 128-bit equality proof and can accept unequal high-precision inputs.

A regression probe is included in `audit_float_equality.py`. It demonstrates the exact binary64 collision with Python's Decimal and float conversions. It does not require python-flint.

## 3. Interval wrapper risks

The wrapper stores each interval endpoint as an Arb ball, then computes interval multiplication by forming four Arb products and selecting `min(c)`/`max(c)` using Python ordering. If endpoint balls overlap, a Boolean ordering comparison may not establish which product has the smaller lower bound or larger upper bound. A rigorous implementation must compare certified outward endpoints, or avoid the custom endpoint wrapper and perform arithmetic directly with one Arb ball enclosing the whole input interval.

The parser also does not explicitly validate that an input `[lo, hi]` is ordered. A malformed/reversed interval must be rejected before any inequality checks.

These are source-level risks; the exact behavior should be confirmed against the pinned python-flint version and a small adversarial Arb test before classifying the multiplication path as definitively unsound.

## 4. Coverage is materially incomplete

The verifier's eight named groups are not eight complete Appendix B proofs:

- B1 symmetry: checks `kappa` and the presence of two generator labels.
- B1 field form: checks that seven keys exist, not the required harmonic/field relations.
- B2 multiplier: checks positivity of `M` and optional `multiplier_min`; it does not transcribe the full Proposition B.1 multiplier inequality. The accompanying manuscript admits this.
- B3 cell bounds: checks generic `lower <= value <= upper` containment, not the full per-cell coercivity inequalities of Proposition B.4.
- B3 tree condition: checks only that every node has an `N_matrix` key; it does not verify the matrix-tree inequalities of Lemmas B.7–B.8.
- B4 norm bounds: checks three displayed inequalities (B.48a–c).
- B4 adjoint bounds: checks a formula selected by a free `norm` string; unknown values fall through to the non-L3 branch rather than being rejected.
- B4 signs/weights: checks positivity/nonzero assertions and the user-supplied Boolean `V_invertible`; it does not independently prove matrix invertibility.

The dummy certificate is intentionally synthetic and cannot establish coverage of the actual certificate format. The failure probe corrupts a handful of fields, but does not prove every Appendix B condition is implemented.

## 5. Recommended repair sequence

1. Replace the float-based equality with exact rational/string identity where the condition is exact, or a mathematically correct interval equality proof. Never use float conversion in a proof-critical predicate.
2. Replace the custom interval wrapper with a single Arb ball per interval, or use exact outward lower/upper endpoint comparisons for every operation.
3. Validate every input interval has ordered finite endpoints and reject unknown enum strings.
4. Transcribe every Appendix B condition, mapping each formula to the paper and Lean declaration, with a coverage matrix and test per condition.
5. Prove the failure probe isolates each individual condition, not just a sample of fields.
6. Run the verifier on the released certificate and verify the exact published SHA-256 before interpreting any PASS as evidence.

## 6. Classification

The public verifier is useful preparatory infrastructure, but the inspected source does not justify treating it as a complete independent certificate verifier. The float-based equality is a concrete proof-critical weakness; the B2/B3 checks are explicitly partial. The external certificate remains unavailable, so no claim about the actual candidate profile can be verified from this repository snapshot.
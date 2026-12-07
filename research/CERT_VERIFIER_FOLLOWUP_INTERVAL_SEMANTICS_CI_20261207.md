[Reading 54 lines from start (total: 54 lines, 0 remaining)]

# Certificate-verifier audit follow-up: current source, interval defects, and CI

**Date:** 2026-12-07 UTC  
**Reviewed verifier HEAD:** `JCMax1A1/ns-cert-verifier@6a7d031790627cfe888615526d04f6445b752c85`.  
**Scope:** follow-up to `INDEPENDENT_AUDIT_ALPOGE_BUCKMASTER_CERT_VERIFIER_20261207.md` and the existing upstream discussion. This records the current state; it does not claim that the unpublished certificate is defective.

## 1. Constructor bug status

The earlier non-point constructor-collapse defect was fixed in commit `6a7d031` ("fix Iv constructor (preserve distinct hi); non-point interval tests; coverage map"). The current constructor has a separate `hi is None` branch and preserves a supplied Arb-valued `hi`. Do not continue reporting the constructor collapse as a current-main defect.

## 2. Current proof-critical interval issues

The following remain in the reviewed `verify_certificate.py`:

1. **Lossy equality:** `Iv.__eq__` compares `float(self.lo)` and `float(self.hi)`. Distinct 128-bit endpoint values can collapse to one binary64 value. This is used by the B4 `w == w_star` check.
2. **Multiplication hull:** `Iv.__mul__` selects `min(c)` and `max(c)` from four Arb product balls using Python ordering. Arb comparisons are certainty predicates; overlapping balls are not totally ordered. This is not a certified outward hull operation and can under-enclose the product.
3. **Nonzero versus zero-exclusion:** B4 checks `arb(dj) != 0`. An interval such as ([-1,1]) is unequal to the zero singleton but contains zero. A rigorous nonzero condition must prove the enclosure excludes zero.
4. **Invertibility assertion:** `V_invertible` remains a Boolean supplied by the certificate, not a matrix invertibility proof.

These points were already raised in the upstream discussion by the research branch author on issue #7 (comments 7457371704 and 7467900267). They are retained here so the fork's research record stays synchronized with the current upstream source.

## 3. Appendix B coverage and representation obligations

- B1 field form currently checks required key presence; it does not verify the field/harmonic relations.
- B2 checks positivity of (M) and optional `multiplier_min`, not the complete multiplier relation.
- B3 cell bounds checks generic interval containment, not the full fifteen-condition cell-system predicate.
- B3 tree checks only that `N_matrix` exists on each node.
- B4 adjoint bounds treats every norm label other than `L3` as the alternate branch; unknown labels should be rejected.
- The exact-zero/nonzero decisions used by `modelLabels`, `group_link`, `groups_cover`, and `bandSlack=0` need a reproducible exact representation. An interval that merely contains zero cannot establish exact vanishing.
- The paper/Lean correspondence requires the (D_\iota) and (Z_\iota) pieces to join across (y_3=0) at the required order. A kink can create a plane-supported distributional term; the eventual certificate/verifier must check the matching conditions, not only bulk cell inequalities.
- Hash provenance remains unresolved: the paper's published digest does not by itself specify algorithm, canonical serialization, and the complete file set. A SHA-256 of one JSON file is not yet shown to be the authors' intended digest.

See upstream issues #2, #3, #7 and #8 for the detailed source locations and concrete examples.

## 4. CI is currently red for a separate dependency reason

The current `.github/workflows/ci.yml` installs only `pytest`, although `README.md` says the verifier requires `python-flint`. The latest push run for `6a7d031` is GitHub Actions run `46947719828` and failed at `pytest -q`: **7 failed, 18 passed, 1 skipped**. The five interval-backed checks fail because the fallback `arb()` raises `RuntimeError("python-flint not installed")`.

This is an actionable CI configuration defect: install a pinned, supported `python-flint` version (and its platform dependency) before running the tests, then rerun the full suite. The current failure is not evidence that the arithmetic checks themselves failed; they did not execute.

## 5. Repair/acceptance gates

1. Replace float equality with exact rational identity or a sound interval predicate.
2. Replace `min/max` over Arb balls with certified endpoint extraction or a single-Arb enclosure.
3. Use a true excludes-zero test for every (d_j).
4. Compute matrix invertibility from the serialized matrix, not a Boolean assertion.
5. Complete B1–B4 coverage, including interface plane joins and exact-zero decisions.
6. Pin/install python-flint in CI and require all tests to pass.
7. Specify digest algorithm, canonical serialization, and file list.
8. Only run the verifier on the actual released certificate after matching the published digest.

## 6. Conclusion

The constructor issue is fixed, but the verifier remains a partial prototype with proof-critical interval semantics and coverage gaps, and its current CI is red because python-flint is not installed. This does not imply that the Alpöge–Buckmaster certificate is wrong; it means no PASS from this verifier should yet be treated as independent validation of the full certificate.
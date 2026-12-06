# NS-U01: public certificate and independent-verifier audit

**Audit date:** 2026-12-06  
**Track:** NS-U01 — unforced blow-up proof verification  
**Evidence class:** source inventory + static code audit; not a proof audit of the full PDE argument  
**Conclusion:** the public numerical certificate is not available in the authors' repository snapshot, and the currently discoverable third-party verifier is a useful scaffold but not yet a complete independent recomputation of Appendix B.

## 1. Authors' repository inventory

Repository: https://github.com/tristanbuckmaster/navier-stokes

The inspected main snapshot was commit \`ad53419de079eb8f95f60313473374624a348546\` (2026-11-20).

Two files whose names contain "certificate" are small comparator manifests:

| Path | Size | Git blob SHA |
|---|---:|---|
| \`lean/comparator-certificate.json\` | 696 bytes | \`6e4907e580e0e620b11cb3d498aba81eb608faf0\` |
| \`lean/comparator-fractional-certificate.json\` | 280 bytes | \`3534acad585bb7ae7ffa724f9e1e83b3c162ff7d\` |

Their contents identify challenge/solution modules, theorem names and permitted axioms. They are not the interval-arithmetic numerical profile data.

The authors' root README and Lean README explicitly state that:

- the numerical certificate data are not included in the repository;
- the external Arb/FLINT interval computation is not part of the Lean package;
- the Lean package contains no numerical data;
- the patched package had not been rebuilt when the repository was assembled.

A recursive main-tree inventory found no obvious numerical-certificate payload files such as \`.arb\`, \`.bin\`, \`.csv\`, \`.npz\`, \`.zip\` or \`.dat\`. The repository had no GitHub releases or tags in the inspected snapshot. This is a statement about that public repository snapshot, not proof that the data cannot exist in another location.

Primary author sources:

- https://github.com/tristanbuckmaster/navier-stokes/blob/main/README.md
- https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md
- https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/NOTICE
- https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/comparator-certificate.json
- https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/comparator-fractional-certificate.json

## 2. Lean-to-paper correspondence that still needs independent review

The authors' Lean README makes several important scope distinctions:

1. The formalization was developed first; the paper was subsequently written using standard results in places where the formal development had already established the needed claims. The formal proof architecture is not simply a line-by-line formalization of the paper proof.
2. The authors list 13 differences between the paper's certificate predicate and the formal predicate. The README says the formal predicate asks for at least as much, but the correspondence still needs a line-by-line independent audit.
3. The formal statement associated with Theorem 7.1 stops at a weak profile and does not record the closeness to the approximate profile or the smoothness conclusion that the paper obtains in Proposition 7.11.
4. The formal development derives the breakdown conclusion directly from the weak profile. It does not formalize the paper's separate weak-profile-to-smooth-profile step as part of that theorem statement.
5. The formal statement of the main breakdown result does not encode every quantitative conclusion emphasized in the paper, including the stated profile convergence and blow-up rate.

These differences do not by themselves refute the theorem. They define the exact statement-correspondence obligations that must be checked before saying that the Lean package formalizes every detail of the paper's construction.

## 3. Third-party verifier: useful scaffold, incomplete independent recomputation

Candidate implementation: https://github.com/JCMax1A1/ns-cert-verifier

Its README describes a SHA-256 pin, an Arb/FLINT interval mode at 128-bit precision, eight Appendix B check groups, synthetic-data tests and a controlled failure probe. This is useful groundwork. The real certificate is not available in the authors' repository, so the verifier has not been demonstrated against the actual certificate bytes.

Static inspection of \`verify_certificate.py\`, \`schema.json\`, \`failure_probe.py\` and the tests identifies the following gaps:

| Check | Current observed behavior | Required independent verification |
|---|---|---|
| B1 symmetry | Checks the integer parameter and declared generator labels | Reconstruct rotation matrices and verify group relations and action on the field |
| B1 field form | Checks that required field-form keys exist | Evaluate the represented field and verify the claimed form, decay and divergence constraint |
| B2 multiplier | Checks supplied positivity fields | Recompute the multiplier from raw interval data and prove its lower bound |
| B3 cell bounds | Checks supplied \`lower <= value <= upper\` intervals | Recompute the cell expression from raw coefficients and prove the interval enclosure |
| B3 tree condition | Checks that an \`N_matrix\` field is present | Construct the matrix, verify its dimensions and invertibility, and prove the tree covers the required domain |
| B4 norm bounds | Checks inequalities among supplied interval constants | Recompute those constants from the underlying operators and functions |
| B4 adjoint bounds | Checks inequalities among supplied adjoint-norm fields | Recompute the adjoint/operator bounds from raw data |
| B4 signs and weights | Trusts a supplied \`V_invertible\` boolean and checks other supplied sign/weight fields | Compute an interval determinant or certified inverse for V; recompute weights and signs |

The current failure probe demonstrates that changing selected declared fields can trigger rejection. It does not yet test semantically inconsistent but schema-valid inputs, such as:

- a cell with \`lower = value = upper\` where the value is unrelated to the claimed cell function;
- an empty or singular \`N_matrix\` object that is still present;
- a singular V matrix accompanied by \`V_invertible = true\`;
- a positive multiplier lower-bound field inconsistent with the raw multiplier expression.

The verifier's SHA-256 check is valuable for byte provenance. A matching hash alone does not establish that the checker has recomputed every mathematical quantity from the certificate's raw data.

Verifier sources:

- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/README.md
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/schema.json
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/failure_probe.py
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verify_certificate.py

## 4. Acceptance criteria for an independently verified certificate

Do not mark the numerical certificate independently verified until all of the following are complete:

1. Obtain the exact certificate bytes from the authors or an authenticated release.
2. Verify the byte-level SHA-256 against the value stated in the paper.
3. Parse a strict schema with dimensions and exact representations for every matrix, cell, coefficient and interval.
4. Recompute every B1 symmetry and field-form relation from the raw representation.
5. Recompute the B2 multiplier and its positivity interval.
6. Recompute every B3 cell function with outward-rounded Arb arithmetic; verify the interval enclosure and complete tree coverage.
7. Construct the B3 matrices from raw data and certify invertibility rather than trusting a boolean.
8. Recompute B4 operator, norm, adjoint, sign and weight quantities from the underlying data.
9. Add adversarial tests that preserve schema validity while falsifying each derived mathematical relation.
10. Rebuild the pinned Lean package from a clean environment and record the exact toolchain, Mathlib revision, build result and theorem axiom inventory.
11. Independently reconcile the 13 certificate-predicate differences and the Theorem 7.1 / Proposition 7.11 smoothness boundary.

## 5. Research disposition

- The unforced blow-up construction remains a major proof-audit target.
- The absence of public numerical data is a reproducibility blocker, not evidence that the certificate is false.
- The third-party verifier is a promising scaffold, not yet a complete independent verification.
- The Lean package provides substantial formal work, but its statement correspondence and clean rebuild remain outstanding.
- No conclusion about the truth or falsity of the claimed blow-up theorem follows from this inventory.

**Next action:** obtain the certificate bytes and independently rebuild the Lean package before attempting to certify the complete profile-to-smooth-solution chain.

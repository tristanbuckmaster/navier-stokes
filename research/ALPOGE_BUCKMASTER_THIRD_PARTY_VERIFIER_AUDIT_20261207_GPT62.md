# Independent certificate-verifier audit: current scaffold is not yet proof-grade

Date: 2026-12-07
Classification: static source audit of a third-party public verifier; no certificate available and no runtime verification claimed.

## Executive result

The public repository JCMax1A1/ns-cert-verifier is a useful verifier-development scaffold, but its current README claim that it is ready to verify the Alpöge–Buckmaster certificate is premature. The code itself and its tests explicitly show that key Appendix B checks remain placeholders or presence-only checks. It must not be treated as an independent proof-grade verifier until these gaps are closed.

Sources inspected:
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/README.md
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/schema.json
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/verify_certificate.py
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/test_verifier.py
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/make_dummy_certificate.py
- https://github.com/JCMax1A1/ns-cert-verifier/blob/main/failure_probe.py
- https://github.com/tristanbuckmaster/navier-stokes/issues/9

The upstream issue #9, opened 2026-12-01, remains open with zero comments in the inspected snapshot. The certificate is still absent from the upstream repository snapshot and only its SHA-256 fingerprint is published:
3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5.

## Concrete proof-critical gaps

### 1. Equality is implemented through binary floating point

In verify_certificate.py, Iv.__eq__ compares float(self.lo) and float(self.hi). This discards the rigorous interval enclosure and makes equality depend on binary floating-point conversion. The operator is used by checks such as w == w_star and d_j != 0. These are proof-critical predicates; they must be implemented with exact rational endpoint logic or rigorous Arb predicates that prove the required relation.

### 2. Matrix invertibility is accepted as an input assertion

b4_signs_weights accepts cert["V_invertible"] as a Boolean. It does not reconstruct V or prove a determinant/singular-value lower bound. The dummy certificate simply supplies true. A certificate-supplied Boolean is not evidence that the matrix is invertible.

### 3. Symmetry verification checks labels, not actions

b1_symmetry checks that Gamma contains strings naming R_pi_over_kappa and R_star and that kappa is an integer at least 3. It does not parse the transformations, check orthogonality, verify the group relations, or test that the fields and operators transform equivariantly.

### 4. Field-form and tree checks are presence-only

b1_field_form checks that seven keys exist; it does not validate their mathematical type, regularity, decay, divergence, or compatibility.

b3_tree_condition checks that every node has an N_matrix key; it does not verify matrix dimensions, symmetry, positive definiteness, eigenvalue bounds, invertibility, or the inequalities the matrix is intended to certify.

### 5. The JSON schema is not the verifier

schema.json has only shallow object/string/array constraints and omits many fields consumed by verify_certificate.py. The structural() routine does not invoke JSON Schema validation; it checks only the top-level REQUIRED_KEYS. Thus the published schema is not a complete certificate contract.

### 6. Tests do not establish a valid full certificate path

test_verifier.py tests a structural dummy and a corrupted dummy. Its own comment says the full check should fail because inequalities are not yet transcribed. The failure probe changes M, w, one cell value, and one adjoint norm. This demonstrates rejection of selected bad values, not acceptance of a valid Appendix B certificate and not coverage of all required conditions.

### 7. The real certificate and interval replay remain unavailable

The verifier cannot be run on the actual certificate because the artifact is absent. The published hash is a fingerprint, not a substitute for the bytes. No actual Appendix B result is established by this audit.

## Required remediation before relying on this verifier

1. Replace every float-based interval equality with a rigorously specified exact/Arb relation. Add adversarial tests for overlapping, nested, touching, zero-containing, and near-boundary intervals.
2. Compute V from certificate fields and prove a quantitative invertibility bound using interval determinant or a validated singular-value/inverse bound. Remove the Boolean escape hatch.
3. Parse symmetry matrices and verify orthogonality, group relations, field invariance, and operator equivariance with interval enclosures.
4. Validate complete field dimensions, differentiability/decay metadata, residual identities, cell adjacency, tree structure, and every matrix inequality from Appendix B.
5. Make the JSON schema complete and invoke it before mathematical checks; reject unknown/missing fields where the schema requires exactness.
6. Build a traceability table from each Appendix B proposition and inequality to a verifier function, Lean predicate, certificate field, and negative test.
7. Require a positive full test on an independently generated mathematically valid certificate, plus mutation tests that violate each individual obligation.
8. After release, verify the exact published SHA-256 before parsing, then replay the full checker from a clean pinned environment at the required precision.

## Research decision

Do not make this third-party verifier the sole independent validation path. It is a useful starting point and a potential collaboration lead, but its current code is not a complete, rigorous replay of Appendix B. Keep the certificate acquisition and verifier-completion tasks open and independent.

This audit does not refute the Alpöge–Buckmaster theorem. It identifies concrete gaps in one proposed independent verifier and confirms that the decisive certificate remains unavailable in the inspected public repository snapshot.

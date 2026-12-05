# Appendix B.40: exact-rational tree-row reference checker

## Mathematical target

For a node \(\xi\), Appendix B.40 defines

\[
B_\xi
=H_\xi-\operatorname{diag}_{U_\xi}(p)
-Y'_\xi Y_\xi'^T
+Y_\xi Y_\xi^T-K_\xi.
\]

The certificate must establish, for every global unknown \(i\),

\[
w_i\sum_j\frac{|(B_\xi)_{ij}|+(H'_\xi)_{ij}+(K'_\xi)_{ij}}{w_j}
\leq m_i,
\]

together with

\[
p_{\xi,j}\leq p_j-m_j\qquad (j\in U_\xi).
\]

Here \(H_\xi,K_\xi,H'_\xi,K'_\xi\) are symmetric, the entries of \(H'_\xi,K'_\xi\) are nonnegative, and \(w_j>0\).

## Exact interval reduction

For input intervals \(I=[I^-,I^+]\), the checker computes every matrix product and sum with exact rational endpoint arithmetic. It then forms the conservative upper bound

\[
R_i^+
=w_i^+\sum_j
\frac{|(B_\xi)_{ij}|^+ +(H'_\xi)_{ij}^+ +(K'_\xi)_{ij}^+}{w_j^-},
\]

where \( |I|^+=\max(|I^-|,|I^+|)\). A row passes only if

\[
R_i^+\leq m_i^-,
\qquad
p_{\xi,j}^+\leq p_j^- - m_j^+,
\qquad
w_j^->0.
\]

This is a sufficient interval test: interval dependency may make a valid certificate fail the bound, but it cannot make an invalid inequality pass. Decimal endpoints are parsed as exact rationals; JSON floats and booleans are rejected.

## Implementation

- b40_tree_matrix_reference.py: standard-library-only reference checker.
- test_b40_tree_matrix_reference.py: exact synthetic tests, including interval endpoint and failure cases.
- examples/b40_synthetic_pass.json: a deliberately trivial synthetic pass fixture.

Run from the repository root:

    python3 research/test_b40_tree_matrix_reference.py
    python3 research/b40_tree_matrix_reference.py research/examples/b40_synthetic_pass.json

## Scope boundary

This implementation checks only the real-coordinate B.40 row bounds and pivot-gap inequalities, plus dimensions, symmetry, positive weights, and nonnegative error matrices. It does not check B.39, the root-V condition, pivot coverage, the column-count condition, B.41, or the earlier Appendix B conditions. It is not wired into the existing certificate verifier because the authors' actual certificate bytes, serialization, and complete field schema are not available.

The fixture is synthetic and is not the authors' certificate. A PASS here is evidence only for the supplied B.40 payload; it is not verification of the blow-up theorem.

## Next proof-engineering step

Once the certificate format is released, map its node data into this explicit contract and add the remaining B.39/B.41 checks. In particular, the tree aggregation must preserve the root nonnegativity and ensure every global unknown is a pivot at some node before the strict positivity conclusion in B.41 is invoked.

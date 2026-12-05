# Appendix B.39: weighted diagonal-dominance reference witness

## Target inequalities

For each node \(\xi\) in the finite rooted tree, Appendix B.39 requires, for every \(x\in\mathbb R^n\),

\[
x^T H_\xi x
\leq x^T\left(N_\xi+\sum_{\xi'\text{ child of }\xi}V_{\xi'}\right)x
       + |x|^T H'_\xi |x|,
\]

and

\[
x^T V_\xi x
\leq x^T K_\xi x
       -\sum_{j\notin U_\xi}m_jx_j^2
       + |x|^T K'_\xi |x|.
\]

Equivalently, these require

\[
x^T A_\xi x+|x|^T E_\xi|x|\geq0
\quad\text{for every }x\in\mathbb R^n,
\]

with

- first inequality: \(A_\xi=N_\xi+\sum_{child}V_{\xi'}-H_\xi\), \(E_\xi=H'_\xi\);
- second inequality: \(A_\xi=K_\xi-V_\xi-\operatorname{diag}_{j\notin U_\xi}(m_j)\), \(E_\xi=K'_\xi\).

## Sufficient weighted diagonal-dominance certificate

Let \(A=A^T\) be symmetric and \(E=E^T\) be symmetric with entrywise nonnegative entries. Choose positive weights \(w_i\). Define

\[
d_i=A_{ii}+E_{ii},\qquad
c_{ij}=\max\{0,|A_{ij}|-E_{ij}\}\quad(i\ne j).
\]

If

\[
d_i\geq\sum_{j\ne i}c_{ij}\frac{w_j}{w_i}
\quad\text{for every }i,
\]

then

\[
x^TAx+|x|^TE|x|
\geq
\sum_i\left(d_i-\sum_{j\ne i}c_{ij}\frac{w_j}{w_i}\right)x_i^2
\geq0.
\]

The proof uses

\[
2|x_i||x_j|\leq
\frac{w_j}{w_i}x_i^2+\frac{w_i}{w_j}x_j^2.
\]

For interval input, the checker uses the lower endpoint of each diagonal term, the upper endpoint of \(|A_{ij}|\), the lower endpoint of \(E_{ij}\), and the upper/lower endpoints of the positive weight ratio. All endpoint arithmetic is exact rational arithmetic. The condition is sufficient, not necessary.

## Tree conditions and implementation

The checker also verifies:
- the node graph is a finite rooted tree (one root, one parent per non-root node, all nodes reachable, no cycles);
- all matrix dimensions and symmetries;
- entrywise nonnegativity of \(H'_\xi,K'_\xi\);
- positivity of all diagonal weights;
- a weighted diagonal-dominance witness for \(V_{\rm root}\succeq0\).

Files:
- b39_tree_diagonal_dominance.py: reference checker.
- test_b39_tree_diagonal_dominance.py: standard-library synthetic tests.
- examples/b39_synthetic_pass.json: a deliberately trivial two-node pass fixture.

Run:

    python3 research/test_b39_tree_diagonal_dominance.py
    python3 research/b39_tree_diagonal_dominance.py research/examples/b39_synthetic_pass.json

## Scope boundary

This is a sufficient witness checker, not a complete implementation of the authors' certificate. Failure means only that this particular weighted diagonal-dominance witness was not found; it does not refute B.39. It does not check B.40, the global pivot-coverage and free-variable/column-count conditions, B.41 positivity of the global \(N\) matrix on the orthogonal complement of all \(Y\) columns, or any earlier Appendix B conditions. It is not wired into the existing certificate verifier because the actual certificate bytes, serialization, and complete field schema remain unavailable.

The synthetic fixture is not the authors' certificate. Passing it is not evidence that the blow-up theorem has been verified.

## Next step

Combine this local B.39 witness with the B.40 exact-rational checker, then design an independently auditable B.41 check once the actual global \(N\), \(Y\), pivot, and free-variable data format is available.

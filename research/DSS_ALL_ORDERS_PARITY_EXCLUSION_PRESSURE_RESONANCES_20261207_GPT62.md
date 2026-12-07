# All-orders parity exclusion of decaying pressure resonances

Date: 2026-12-07
Status: exact algebraic theorem for finite homogeneous expansions; no candidate profile or remainder is certified.

## Theorem

Let a velocity tail have a finite homogeneous expansion
\[
W(x)\sim\sum_{j=1}^{N}U_j(x),\qquad
U_j(\lambda x)=\lambda^{-j}U_j(x),\qquad
U_j(-x)=(-1)^jU_j(x).
\]
Assume the expansion may be differentiated twice term-by-term at the orders under consideration. For the canonical pressure
\[
-\Delta q=\partial_a\partial_b(W_aW_b),
\]
no quadratic homogeneous cross-source \(\partial_a\partial_b((U_j)_a(U_k)_b)\) has a projection onto a decaying harmonic pressure mode at its resonant homogeneity.

## Proof

The tensor product \(U_j\otimes U_k\) is homogeneous of degree \(-(j+k)\) and has inversion parity \((-1)^{j+k}\). Two spatial derivatives preserve inversion parity, so its double divergence has degree \(-(j+k+2)\) and parity \((-1)^{j+k}\).

A scalar spherical harmonic of degree \ell has parity \((-1)^\ell\), and
\[
\Delta(r^\alpha Y_\ell)
=\big(\alpha(\alpha+1)-\ell(\ell+1)\big)r^{\alpha-2}Y_\ell.
\]
A decaying harmonic pressure mode has \alpha=-(\ell+1). The pressure source resonant with it therefore has degree \alpha-2=-(\ell+3). Matching the quadratic source degree gives
\[
j+k+2=\ell+3,\qquad \ell=j+k-1.
\]
Consequently its parity is \((-1)^{j+k}=(-1)^{\ell+1}\), opposite to the parity \((-1)^\ell\) of the resonant harmonic. Orthogonality under \omega\mapsto-\omega\) forces that spherical-harmonic coefficient to vanish. This holds for every pair \((j,k)\).

Equivalently, the apparent logarithmic resonance
\[
\Delta(r^{-\ell-1}\log r\,Y_\ell)
=-(2\ell+1)r^{-\ell-3}Y_\ell
\]
has zero forcing coefficient under the stated parity assumptions. Thus the corresponding resonant logarithm is absent at every finite order.

## Consequences for DSS pressure audits

1. The degree-one \(r^{-4}Y_1\) pressure-source resonance from the \(U_1\otimes U_1\) term vanishes if \(U_1\) is odd.
2. This is not a blanket estimate on pressure. Nonresonant angular modes, nonlocal harmonic contributions from the interior, and lower-order terms remain.
3. For an infinite expansion, termwise parity cancellation only passes to the sum when convergence and two differentiated sums are justified in a topology controlling the relevant spherical projections.
4. A rotating DSS profile must first be expressed in a frame in which the stated inversion parity and monodromy are correctly represented. Ordinary period averaging cannot discard a Floquet boundary term.
5. The Alpöge–Buckmaster candidate has not been shown here to satisfy this expansion or parity. The result is a falsifiable diagnostic to apply to its exact hypotheses, not a profile theorem or blow-up proof.

## Exact arithmetic validation

An independent exact-integer check on lanai2 verified all 65,536 pairs \(1\le j,k\le256\), using \ell=j+k-1, and all 257 resonant indicial logarithm coefficients for \(0\le\ell\le256\). This checks the index/parity and indicial algebra; it does not numerically approximate a PDE solution.

## Next falsifiable step

Extract the candidate's actual symmetry and homogeneous tail expansion. If the expansion has the required parity, eliminate these quadratic resonant coefficients from the pressure bookkeeping. Then compute the first non-resonant coefficients and the interior harmonic pressure contribution, while retaining the rotating-Floquet boundary term where applicable.

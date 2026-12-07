# Inversion-parity selection for the DSS degree-one radial resonance ladder

Date: 2026-12-07
Status: exact conditional selection rule and coefficient recurrence.

## Setup

Assume a finite homogeneous tail expansion
\[
W(x)=\sum_{j=1}^{N}U_j(x),\qquad
U_j(\rho x)=\rho^{-j}U_j(x),\qquad
U_j(-x)=(-1)^jU_j(x),
\]
with the differentiated expansion valid at the orders used. Fix \(a\in S^2\), set \(Y_1(\omega)=a\cdot\omega\), and define the degree-one poloidal radial coefficient by
\[
f_j(r)=\frac{3}{4\pi}\int_{S^2}(U_j(r\omega)\cdot\omega)Y_1(\omega)\,d\omega.
\]

## Velocity parity selection

Under \(\omega\mapsto-\omega\), the radial scalar \(U_j(r\omega)\cdot\omega\) has parity \((-1)^{j+1}\), while \(Y_1\) is odd. Their product therefore has parity \((-1)^j\). Hence
\[
\boxed{f_j\equiv0\quad\text{for odd }j.}
\]
Only even homogeneous degrees \(j=2,4,6,\ldots\) can contribute to the \(l=1\) radial coefficient. In the power-tail notation \(f(r)=A r^{-1}+\sum_\delta B_\delta r^{-1-\delta}\), this means:
\[
A=0,\qquad B_\delta=0\ \text{unless }\delta\in\{1,3,5,\ldots\}.
\]
In particular, the exceptional isolated linear cancellation \(A/r+B_2/r^3\) from the unrestricted finite-support lemma is forbidden by this parity class.

## Parity-restricted resonance ladder

For the period-averaged projected radial identity
\[
S=\nu(f''+4r^{-1}f')-\tfrac12(rf)',
\]
the coefficient of \(r^{-1-\lambda}\) is
\[
C_\lambda=\frac{\lambda}{2}B_\lambda
+\nu(\lambda-4)(\lambda-1)B_{\lambda-2}
-2\nu A\mathbf1_{\{\lambda=2\}}.
\]
On the parity-selected odd ladder, \(A=0\) and only odd \(\lambda\) occur. The first equations are
\[
\begin{aligned}
C_1&=\tfrac12 B_1,\\
C_3&=\tfrac32 B_3-2\nu B_1,\\
C_5&=\tfrac52 B_5+4\nu B_3,\\
C_7&=\tfrac72 B_7+18\nu B_5,\\
C_9&=\tfrac92 B_9+40\nu B_7.
\end{aligned}
\]
Thus the degree-one mode has a parity-restricted two-step recurrence, with no \(\lambda=2\) leading resonance.

## Full-equation interpretation

The full projected equation identifies \(S\) with the period-averaged degree-one nonlinear-plus-canonical-pressure source \(P_1(r)=\bar n_1+\partial_r\bar q_1\). If
\[
P_1(r)\sim\sum_{\lambda\ {\rm odd}}p_\lambda r^{-1-\lambda},
\]
then coefficient matching requires
\[
\boxed{
B_\lambda=\frac{2}{\lambda}
\left[p_\lambda-\nu(\lambda-4)(\lambda-1)B_{\lambda-2}\right],
\quad \lambda=1,3,5,\ldots,
}
\]
with \(B_{-1}=0\). The first coefficient is \(B_1=2p_1\).

This is a recursive matching condition, not a free choice of tail coefficients: the \(p_\lambda\) are determined by the full candidate profile and canonical pressure. They must be computed, not prescribed independently.

## Scope and falsifiable use

The result requires the stated inversion parity, finite homogeneous expansion, termwise differentiated asymptotics, and the ordinary period-averaged \(l=1\) equation. For rotating DSS, first transform into a co-rotating frame in which the parity hypothesis is actually valid; retain the finite-window Floquet endpoint term. It does not show that the Alpöge–Buckmaster candidate satisfies these hypotheses, does not bound the infinite expansion, and does not establish blow-up.

For a candidate satisfying the parity assumptions, extract the even-degree velocity coefficients, compute the odd-\(\lambda\) nonlinear-plus-pressure projections, and test the recurrence. A mismatch at the first nonzero coefficient falsifies that tail ansatz.

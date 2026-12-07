# Finite-support rigidity for the isolated DSS degree-one drift-viscosity operator

Date: 2026-12-07
Status: exact conditional no-go lemma for the isolated linear radial operator.

## Statement

Let
\[
f(r)=A r^{-1}+\sum_{\delta\in D}B_\delta r^{-1-\delta},
\qquad D\subset(0,\infty)
\]
have finite support with equal exponents grouped, and let
\[
\mathcal L_\nu f
=\nu(f''+4r^{-1}f')-\tfrac12(rf)'.
\]
If \(\mathcal L_\nu f\equiv0\) on a nonempty open radial interval, then
\[
D\subseteq\{2\},\qquad B_2=2\nu A
\]
(with the convention \(B_2=0\) if \(2\notin D\)). In particular, no nonzero finite collection of other power-law corrections can cancel the isolated drift-viscosity operator exactly.

## Proof

Set \(x=\log r\). Distinct real powers of \(r\) become distinct exponentials in \(x\), hence are linearly independent on an open interval. Thus every coefficient \(C_\lambda\) in the cross-family resonance identity must vanish:
\[
C_\lambda=\frac{\lambda}{2}B_\lambda
+\nu(\lambda-4)(\lambda-1)B_{\lambda-2}
-2\nu A\mathbf 1_{\{\lambda=2\}}=0.
\]

If \(D\) contains an exponent in \((0,2)\), choose its smallest such exponent \(\delta\). There is no supported exponent \(\delta-2\), so \(C_\delta=\delta B_\delta/2=0\), contradicting its nonzero grouped coefficient. Thus no exponent in \((0,2)\) occurs.

At \(\lambda=2\), the coefficient equation is \(B_2-2\nu A=0\). If \(2\notin D\), this says \(A=0\).

Now consider any supported exponent \(\delta>2\), and choose the smallest one. If \(\delta-2\notin D\), then \(C_\delta=\delta B_\delta/2=0\), a contradiction. Therefore \(\delta-2\in D\). Repeating this descent by steps of two must terminate at an exponent in \((0,2]\), because \(D\) is finite. The only possible terminal exponent is \(2\). Hence every exponent above \(2\) must lie on the chain \(2,4,6,\ldots\).

But at \(\lambda=4\), the recurrence coefficient multiplying \(B_2\) vanishes:
\[
C_4=2B_4+\nu(0)(3)B_2=2B_4.
\]
Therefore \(B_4=0\). Inductively, \(C_{2k}=kB_{2k}+\nu(2k-4)(2k-1)B_{2k-2}=0\) forces every higher \(B_{2k}=0\). Thus no exponent above \(2\) is present, and only the stated \(B_2\) resonance remains.

## Interpretation for the full projected Navier–Stokes equation

The full period-averaged projected equation does not set \(\mathcal L_\nu f\) to zero: it equates it to the degree-one nonlinear-plus-pressure source. The lemma therefore does **not** rule out a Navier–Stokes profile. Instead it proves that any finite-tail candidate other than the isolated \(A/r+B_2r^{-3}\) cancellation must have a nonzero nonlinear-plus-pressure coefficient at one or more of the exact radial powers in the resonance ladder.

This supplies a sharper falsifiable target: compute those nonlinear and canonical-pressure coefficients and compare them with the forced ladder coefficients. If the candidate's nonlinear-plus-pressure tail is smaller than the first nonzero ladder coefficient, the proposed finite-tail ansatz is inconsistent.

## Scope

The result assumes a finite exact power expansion and the isolated linear radial operator. It does not apply automatically to infinite asymptotic series, logarithmic corrections, non-power remainders, or rotating-Floquet profiles before the correct co-rotating projection. It establishes no profile existence or blow-up.

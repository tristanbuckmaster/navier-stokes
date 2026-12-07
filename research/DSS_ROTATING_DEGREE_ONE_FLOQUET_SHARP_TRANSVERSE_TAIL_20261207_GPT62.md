# Rotating-DSS degree-one Floquet defect: sharp transverse tail criterion

**Date:** 2026-12-07  
**Status:** exact conditional lemma; not a profile construction and not a blow-up result.  
**Parent:** `DSS_ROTATING_DEGREE_ONE_FLOQUET_MOMENTUM_TRACE_20261207_GPT62.md`.

## 1. Setup

Let (Q\in SO(3)) be a rotation through angle \(\theta\) about a unit axis \(e\), and let the degree-one radial coefficient satisfy the rotating recurrence
\[
f(s+P,r)=Qf(s,r).
\]
Write the orthogonal decomposition
\[
f=f_{\parallel}e+f_{\perp},\qquad f_{\perp}\cdot e=0.
\]
The one-period momentum identity contains the Floquet boundary contribution
\[
\mathcal F_R=\frac{4\pi}{3P}R^3(Q-I)f(0,R).
\]

## 2. Exact transverse reduction

On the plane orthogonal to \(e\), the rotation is a two-dimensional rotation. Hence
\[
(Q-I)f=(\cos\theta-1)f_{\perp}
          +\sin\theta\,(e\times f_{\perp}),
\]
and the two summands are orthogonal with equal cross-plane norm. Therefore
\[
\boxed{\ |(Q-I)f|=2|\sin(\theta/2)|\,|f_{\perp}|.\ }
\]
Consequently
\[
\boxed{\ |\mathcal F_R|
=\frac{8\pi}{3P}|\sin(\theta/2)|R^3|f_{\perp}(0,R)|.\ }
\]

If \(Q\ne I\), the following equivalence is exact:
\[
\mathcal F_R\longrightarrow0
\quad\Longleftrightarrow\quad
R^3|f_{\perp}(0,R)|\longrightarrow0.
\]
Thus an \(O(R^{-3})\) transverse tail only gives boundedness, not vanishing. A sufficient power-law condition is \(f_{\perp}=O(R^{-3-\varepsilon})\) for some \(\varepsilon>0\). A tail \(f_{\perp}\sim cR^{-3}\) with nonzero transverse \(c\) leaves a nonzero defect magnitude.

The rotation-axis component is invisible to this particular Floquet defect because \((Q-I)f_{\parallel}e=0\).

## 3. Co-rotating-frame formulation

Choose the constant skew matrix \(\Omega\) with \(Q=e^{P\Omega}\), and set
\[
f(s,r)=e^{s\Omega}\widetilde f(s,r).
\]
Then \(\widetilde f(s+P,r)=\widetilde f(s,r)\), while
\[
\partial_s f=e^{s\Omega}(\partial_s\widetilde f+\Omega\widetilde f).
\]
The rotating-frame equation is periodic, but acquires the angular-generator term \(\Omega\widetilde f\). Period averaging is legitimate only if this term is retained. This is equivalent to retaining the laboratory-frame Floquet boundary defect; it is not a way to discard it.

For a rotation with finite order \(m\), \(Q^m=I\) and the original profile is periodic over \(mP\). Integrating over that superperiod cancels the boundary increment exactly. For an infinite-order rotation, no finite superperiod exists.

## 4. Proof

The decomposition follows from the orthogonal splitting \(\mathbb R^3=\operatorname{span}\{e\}\oplus e^\perp\). The restriction of \(Q\) to \(e^\perp\) has matrix \(\begin{psmallmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{psmallmatrix}\). Thus
\[
|(Q-I)f_{\perp}|^2
=((\cos\theta-1)^2+\sin^2\theta)|f_{\perp}|^2
=4\sin^2(\theta/2)|f_{\perp}|^2.
\]
Taking square roots proves the norm identity. Since the prefactor \(8\pi|\sin(\theta/2)|/(3P)\) is strictly positive when \(Q\ne I\), the limit equivalence follows. The co-rotating formula is the product rule applied to \(e^{s\Omega}\widetilde f\).

## 5. Consequence for a DSS blow-up audit

The degree-one momentum-trace gate must be checked in the transverse component, not merely in the scalar radial magnitude or in a laboratory-frame Cesàro average. A valid profile-to-blow-up argument using this identity must provide one of:

1. the sharp transverse tail \(R^3|f_{\perp}(0,R)|\to0\);
2. exact finite-order monodromy and an explicitly justified \(mP\) superperiod; or
3. a co-rotating derivation in which the \(\Omega\widetilde f\) term is included and estimated.

A statement that the nonlinear-plus-pressure source tends to zero does not settle this independent boundary term.

## 6. Falsifiable next checks

- Extract the actual symmetry matrix and rotation angle from the candidate profile theorem/certificate interface.
- Determine whether the recurrence is ordinary periodic, finite-order rotating, or infinite-order rotating.
- If rotating, obtain the transverse tail at the phase used in the period identity; do not infer it from an averaged vector.
- Check pressure covariance in the same frame.
- Keep all conclusions conditional until the candidate profile and its certificate are actually available and verified.

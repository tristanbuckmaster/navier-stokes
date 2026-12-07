# Conditional bridge: homogeneous DSS tail rigidity closes the subleading-tail elliptic step

**Date:** 2026-12-07  
**Status:** conditional corollary combining two separately stated tail hypotheses; no claim that a candidate profile satisfies them.

## 1. The gap and the available independent closure

The audit `DSS_SUBLEADING_TAIL_ELLIPTIC_BOOTSTRAP_AUDIT_20261207_GPT62.md` identifies that the subtracted profile equation controls only
\[
\nu\Delta V-\partial_sW_0\in L^2,
\]
not its two terms separately.

There is, however, an independent route to the leading-tail stationarity conclusion under stronger pointwise asymptotic hypotheses. The existing conditional result `HOMOGENEOUS_DSS_TAIL_RIGIDITY.md` derives
\[
\partial_s A+\frac{1-\alpha}{2}A=0
\]
from a differentiable uniform homogeneous tail and uniform subleading estimates for diffusion, convection and pressure. Discrete self-similarity up to a fixed orthogonal map then forces \(\alpha=1\) whenever \(A\ne0\). Consequently \(\partial_s A=0\).

This is a legitimate independent closure of the circular step **if all of those stronger hypotheses hold for the same profile**.

## 2. Combined conditional statement

Let \(W\) be a smooth backward DSS profile on \(\mathbb R^3\), with period \(P>0\) up to a fixed orthogonal map \(Q\), and suppose:

**(H1) Homogeneous leading tail.** Uniformly in \(s\in[0,P]\) and \(\theta\in\mathbb S^2\),
\[
rW(s,r\theta)\to A(s,\theta),\qquad
r\big(r\partial_rW+W\big)(s,r\theta)\to0.
\]

**(H2) Subleading profile terms.** Uniformly in \((s,\theta)\),
\[
r\Delta W\to0,\qquad
r(W\cdot\nabla)W\to0,\qquad
r\nabla q\to0.
\]
The pressure is the canonical Leray pressure with the gauge and decay needed for this pointwise estimate.

**(H3) Remainder regularity.** For \(r\ge R_0\),
\[
W=r^{-1}A(s,\theta)+R,\qquad
|R|+r|\nabla R|+|\partial_sR|\le C r^{-1-\delta},
\quad \delta>\tfrac12.
\]

**(H4) Tangency for the cutoff.** The leading field \(r^{-1}A(s,\theta)\) is divergence-free and tangent to spheres, so the radial cutoff \(W_0=\chi(r)r^{-1}A\) remains divergence-free.

Then:

1. Since (H1) fixes the leading exponent to \(\alpha=1\), (H1)–(H2) and the profile equation give the leading amplitude equation \(\partial_sA=0\). The more general exponent-selection result in `HOMOGENEOUS_DSS_TAIL_RIGIDITY.md` shows that a nonzero homogeneous leading tail with an initially unspecified real exponent must have \(\alpha=1\) under its stated DSS hypotheses. If \(A=0\), the stationarity conclusion is vacuous and the next nonzero tail must be analyzed separately.
2. Since \(A\) is stationary, \(\partial_sW_0=0\).
3. (H3), \(\delta>\frac12\), and the canonical-pressure \(L^2\) estimate place all the other terms in the cutoff-subtracted profile equation in \(L^2\).
4. The equation then gives \(\Delta V\in L^2\), and because \(\Delta W_0\in L^2\), also \(\Delta W\in L^2\).

This proves the desired elliptic conclusion under (H1)–(H4). It does **not** prove those hypotheses for the Alpöge–Buckmaster profile or any other candidate.

## 3. Important compatibility and non-implications

- The differentiable radial-tail condition in (H1) is not a consequence of \(|W|\lesssim r^{-1}\).
- The three pointwise subleading limits in (H2), especially the pressure-gradient limit, are substantive. They are not consequences of (H3) alone.
- The \(C^1\)-type remainder bound in (H3) does not by itself imply (H2), because it does not control \(\Delta R\) or the nonlocal pressure tail.
- Tangency in (H4) is stronger than divergence-freeness of a general homogeneous \(-1\) vector field. A general divergence-free homogeneous tail can have a nonzero radial component coupled to the spherical divergence of its tangential component. The simple radial cutoff used here is divergence-free only under the stated tangency condition.
- The pressure gauge and pointwise decay must be checked against the same global profile class; adding an arbitrary harmonic pressure mode would invalidate the pressure hypothesis.
- If \(A=0\), this bridge does not rule out a slower-decaying or nonconvergent tail.

## 4. Research consequence

For candidate-profile auditing, test the hypotheses in this order:

1. Certify uniform convergence of \(rW\) and the radial derivative asymptotic.
2. Certify the diffusion, convection and canonical-pressure subleading limits independently.
3. Verify DSS covariance and nonzero \(A\), yielding stationarity.
4. Verify the stronger \(C^1\) remainder and \(\delta>\frac12\) bound.
5. Apply the cutoff-subtracted equation to obtain \(\Delta W\in L^2\).

This ordering avoids the circular inference. If step 2 is not available, the elliptic closure remains open; do not replace it by the invalid argument isolated in the audit.

## 5. Scope

The combined result is a conditional regularity/rigidity lemma for a profile. It does not construct the profile, verify the numerical certificate, establish smooth-data matching, or prove finite-time blow-up. It is a precise checklist for determining whether the proposed DSS construction supplies enough far-field information for the gradient-energy argument.

# Homogeneous far-field exponent selection and tail freezing for DSS profiles

**Date:** 2026-12-05  
**Status:** conditional asymptotic theorem under differentiable uniform-tail and subleading-pressure hypotheses; not a profile-existence or blow-up theorem.  
**Target:** smooth unforced backward discretely self-similar Navier–Stokes profiles on \(\mathbb R^d\), \(d\ge2\).

## 1. Profile equation and discrete recurrence

Use the backward similarity profile equation
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Assume recurrence over a period \(P>0\) up to a fixed orthogonal map \(Q\in O(d)\):
\[
W(s+P,y)=QW(s,Q^{-1}y).
\]
This includes proper rotations and reflections.

## 2. Differentiable homogeneous-tail hypotheses

For some \(\alpha>0\), suppose there is a continuous angular field
\(A:[0,P]\times\mathbb S^{d-1}\to\mathbb R^d\) such that, uniformly in
\(s\in[0,P]\) and \(\theta\in\mathbb S^{d-1}\),
\[
R^\alpha W(s,R\theta)\longrightarrow A(s,\theta),
\]
and
\[
R^\alpha\big(R\partial_rW(s,R\theta)+\alpha W(s,R\theta)\big)
\longrightarrow0.
\]
The second condition is a differentiable-tail hypothesis: it says the
leading term is genuinely homogeneous of degree \(-\alpha\), not merely
bounded by \(O(r^{-\alpha})\).

Assume also that the lower-order terms are subleading at this scale:
\[
R^\alpha\Delta W(s,R\theta)\to0,\qquad
R^\alpha(W\cdot\nabla)W(s,R\theta)\to0,\qquad
R^\alpha\nabla q(s,R\theta)\to0,
\]
uniformly in \((s,\theta)\).

A convenient sufficient set for the viscous and convective limits, when
\(\alpha>0\), is
\[
W=O(r^{-\alpha}),\quad
\nabla W=O(r^{-\alpha-1}),\quad
\nabla^2W=O(r^{-\alpha-2}),
\]
together with \(\nabla q=o(r^{-\alpha})\). The differentiable-tail
condition remains separate. For the critical three-dimensional tail
\(\alpha=1\), the stronger pressure-gradient bound
\(\nabla q=O(r^{-3})\), used in the existing pointwise-enstrophy audit,
is more than sufficient.

## 3. Leading amplitude equation

Define \(A_R(s,\theta)=R^\alpha W(s,R\theta)\). Since
\(y\cdot\nabla=r\partial_r\), write
\[
r\partial_rW+W
=(r\partial_rW+\alpha W)+(1-\alpha)W.
\]
Substituting the profile equation at \(y=R\theta\), multiplying by
\(R^\alpha\), and using the hypotheses above gives
\[
\partial_s A_R+\frac{1-\alpha}{2}A_R=o(1)
\]
uniformly over one period and the sphere.

Integrate this relation between any \(s_0,s_1\in[0,P]\) and pass to the
uniform limit. The limiting amplitude is absolutely continuous in \(s\)
and satisfies
\[
\boxed{\partial_s A+\frac{1-\alpha}{2}A=0.}
\]
Hence
\[
A(s,\theta)=
e^{(\alpha-1)(s-s_0)/2}A(s_0,\theta).
\tag{1}
\]

This derivation does not assume a separate bound on
\(\partial_s\nabla W\); the profile equation supplies the limiting
amplitude evolution.

## 4. Periodicity selects the critical exponent

Passing the discrete recurrence to the leading tail gives
\[
A(s+P,\theta)=Q A(s,Q^{-1}\theta).
\]
Because \(Q\) is orthogonal and preserves spherical measure,
\[
\|A(s+P)\|_{L^2(\mathbb S^{d-1})}
=\|A(s)\|_{L^2(\mathbb S^{d-1})}.
\]
On the other hand, (1) gives
\[
\|A(s+P)\|_{L^2}
=e^{(\alpha-1)P/2}\|A(s)\|_{L^2}.
\]
Therefore, if the leading coefficient is nonzero,
\[
e^{(\alpha-1)P/2}=1.
\]
For real \(\alpha\) and \(P>0\), this forces
\[
\boxed{\alpha=1.}
\]

Consequently, under the stated subleading-term hypotheses, every
nonzero homogeneous leading tail of a discretely self-similar profile
must have the Navier–Stokes critical spatial exponent \(r^{-1}\).
At this exponent the amplitude equation reduces to
\[
\boxed{\partial_s A=0.}
\]
Thus the leading angular tail is stationary in similarity time. If a
candidate has a nonzero time-dependent leading coefficient, at least
one of the differentiable-tail, subleading-pressure, or other
subleading-term hypotheses must fail.

If \(A=0\), this result says only that the proposed leading term
vanishes; a faster or nonconvergent next tail must be analyzed separately.

## 5. Divergence-free angular constraint

Write \(A=A_r\theta+A_{\mathrm{tan}}\), where
\(A_{\mathrm{tan}}\cdot\theta=0\). In \(d\) dimensions,
\[
\nabla\cdot(r^{-\alpha}A)
=r^{-\alpha-1}
\left((d-1-\alpha)A_r+
\operatorname{div}_{\mathbb S^{d-1}}A_{\mathrm{tan}}\right).
\]
The divergence-free condition and differentiable asymptotic expansion
therefore imply
\[
\boxed{(d-1-\alpha)A_r+
\operatorname{div}_{\mathbb S^{d-1}}A_{\mathrm{tan}}=0.}
\]
For the three-dimensional critical exponent \(\alpha=1\), this becomes
\[
A_r+\operatorname{div}_{\mathbb S^2}A_{\mathrm{tan}}=0.
\]

## 6. Symmetry of the frozen leading tail

At \(\alpha=1\), the amplitude is independent of \(s\). The recurrence
then reduces to the angular equivariance condition
\[
\boxed{A(\theta)=Q A(Q^{-1}\theta).}
\]
The leading tail must therefore respect the same orthogonal symmetry as
the discretely self-similar profile. This is a useful independent check
for rotating or reflection-symmetric profile ansätze.

## 7. Candidate-profile tests

For a numerically or computer-assisted constructed profile, the lemma
suggests the following falsification checks:

1. Verify convergence of \(r^\alpha W(s,r\theta)\) uniformly over the
   similarity period and angular variables.
2. Verify the radial derivative asymptotic
   \(r\partial_rW+\alpha W=o(r^{-\alpha})\).
3. Certify that diffusion, convection and pressure are subleading at
   order \(r^{-\alpha}\).
4. Compare the measured leading amplitude against the ODE (1).
5. For a nonzero periodic tail, verify \(\alpha=1\), time-independence
   of \(A\), the angular divergence constraint, and \(Q\)-equivariance.

The pressure-gradient estimate must be certified independently; it
cannot be inferred from the velocity bound alone.

## 8. Scope and limitations

- A pointwise bound \(|W|\le Cr^{-1}\) does not imply that
  \(rW(s,r\theta)\) has a uniform angular limit.
- The differentiable-tail and pressure-gradient assumptions are
  substantive hypotheses, not automatic consequences of the paper's
  basic \(O(r^{-1})\) velocity bound.
- The result does not show that the claimed Alpöge–Buckmaster profile
  has such an asymptotic expansion. That must be checked against the
  actual profile construction and certificate.
- The lemma does not construct a profile, prove its stability, establish
  matching to smooth finite-energy initial data, or prove blow-up.
- Its value is a structural necessary condition and a test for candidate
  far-field asymptotics, not a standalone resolution of the problem.

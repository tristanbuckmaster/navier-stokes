# Degree-one pressure Poisson resonance for an inverse-square source tail

**Date:** 2026-12-07  
**Status:** exact conditional elliptic identity; no candidate profile or blow-up solution is constructed.

## 1. Pressure equation and the resonant radial operator

For a smooth divergence-free Navier–Stokes velocity, the canonical pressure satisfies
\[
\Delta p=-\partial_i u_j\,\partial_j u_i.
\]
Suppose a far-field expansion of the quadratic source contains a degree-one spherical-harmonic component
\[
-\partial_i W_j\partial_jW_i
= r^{-4}s_1Y_1(\omega)+\text{other angular modes}+o(r^{-4}),
\]
where \(Y_1(\omega)=a\cdot\omega\). For a separated pressure mode \(q=r^\alpha Y_l\),
\[
\Delta(r^\alpha Y_l)
=\big(\alpha(\alpha+1)-l(l+1)\big)r^{\alpha-2}Y_l.
\]
At \((\alpha,l)=(-2,1)\), the coefficient is zero. Thus a pure \(r^{-2}Y_1\) pressure term is harmonic and cannot absorb a nonzero \(r^{-4}Y_1\) source.

## 2. Logarithmic generalized mode

Differentiate the separated identity with respect to \(\alpha\). Since
\[
\left.\frac{d}{d\alpha}\big(\alpha(\alpha+1)-2\big)\right|_{\alpha=-2}=-3,
\]
we obtain the exact resonant identity
\[
\boxed{\Delta(r^{-2}\log r\,Y_1)=-3r^{-4}Y_1.}
\]
Consequently, if the pressure Poisson source has coefficient \(s_1r^{-4}Y_1\), a particular pressure term is
\[
q_{\rm res}=-\frac{s_1}{3}r^{-2}\log r\,Y_1.
\]
The sign here uses \(\Delta q=-\partial_iW_j\partial_jW_i\); if \(s_1\) is defined for the opposite source convention, the coefficient changes sign accordingly.

Its radial derivative is
\[
\partial_rq_{\rm res}
=-\frac{s_1}{3}r^{-3}(1-2\log r)Y_1.
\]
Therefore a nonzero resonant source creates a logarithmic contribution to the degree-one pressure-gradient tail. It cannot be represented by a constant coefficient \(q_1r^{-2}\) alone.

## 3. Consequence for the period-averaged momentum-trace calculation

The earlier projected identity
\[
(r\bar f)'=2\nu(\bar f''+4r^{-1}\bar f')-2(\bar n_1+\bar q_1')
\]
remains valid when \(q_1\) is the actual projected pressure coefficient. But an asymptotic ansatz that assumes \(\bar q_1=c r^{-2}+o(r^{-2})\) must first rule out the resonant \(r^{-2}\log r\) term. In particular, the borderline source coefficient cannot be computed from the local velocity tail alone while silently imposing a nonresonant pressure ansatz.

The next proof obligation is a compatibility identity showing that the degree-one coefficient of the canonical pressure-Poisson source vanishes, or an explicit computation of the logarithmic coefficient from the complete velocity field and pressure normalization. A harmonic \(r^{-2}Y_1\) addition is a separate global/gauge issue and does not cancel the logarithmic particular solution.

## 4. Scope and falsification

This is an elliptic resonance statement, not a claim that the coefficient \(s_1\) is nonzero for a Navier–Stokes DSS profile. The coefficient may vanish by a structural identity. To resolve that question, project \(-\partial_iW_j\partial_jW_i\) onto \(l=1\) using the full candidate profile, including the remainder and any orthogonal DSS twist. If it vanishes, record the identity and its exact hypotheses; if not, include the log mode in the pressure-tail and momentum-trace analysis.

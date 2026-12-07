# Value-only DSS tail does not imply differentiated tail decay

**Date:** 2026-12-07
**Classification:** explicit kinematic counterexample; not a Navier–Stokes profile or blow-up construction.

## Claim

The combination
\[
W=W_0+R,\quad W_0=O(r^{-1}),\quad |D^jW|=O(r^{-1-j})\ (j=0,1,2),\quad R=O(r^{-3})
\]
does not imply \(\nabla R=O(r^{-4})\). This matters because the canonical pressure-core moment expansion requires differentiated decay of \(g=W\otimes W-f_\infty\), not merely a value bound on R.

## Divergence-free example

Let \(a(\omega)=e_3\times\omega\), a tangential divergence-free vector field on the unit sphere. Choose a smooth radial cutoff \(\chi\) that vanishes for \(r\le1\) and equals one for \(r\ge2\). Set
\[
W_0(x)=r^{-1}a(\omega),\qquad
R(x)=\chi(r)r^{-3}\sin r\,a(\omega),\qquad W=W_0+R.
\]
Both fields are smooth and divergence-free away from the origin; the cutoff makes R smooth globally. Since a is a rotational Killing field, \(\operatorname{div}_{S^2}a=0\), and any radial scalar multiple of a is divergence-free.

For r≥2, put f(r)=r^-3 sin r. Then
\[
f'=-3r^{-4}\sin r+r^{-3}\cos r,
\]
\[
f''=12r^{-5}\sin r-6r^{-4}\cos r-r^{-3}\sin r.
\]
Thus |R|=O(r^-3), |∇R|=O(r^-3), and |D²R|=O(r^-3). Consequently W still obeys the smooth-profile-style envelopes |W|=O(r^-1), |∇W|=O(r^-2), |D²W|=O(r^-3).

But at radii r_n=2πn, f'(r_n)=r_n^-3. For any fixed direction with a(ω)≠0,
\[
r_n^4|\partial_rR(r_n,\omega)|=r_n|a(\omega)|\longrightarrow\infty.
\]
Therefore ∇R is not O(r^-4). The example can be made independent of similarity time, so it is periodic and has identity monodromy as a kinematic field.

## Interpretation

This does not contradict the profile equation: the constructed W is not claimed to solve it. It proves only that the smooth pointwise envelopes through D²W plus the value-level O(r^-3) transport remainder are insufficient, by themselves, to infer the differentiated O(r^-3-k) remainder needed by the pressure-core moment theorem.

A valid upgrade must use additional PDE structure, higher derivative decay, a verified certificate-level estimate, or a separate pressure/elliptic argument. Any proof that differentiates the value-level O(r^-3) estimate directly is invalid.

## Exact-rational regression scope

The companion checker verifies the radial derivative formulas, the O(r^-3) bounds for f, f', f'', and the unbounded normalized derivative r^4|f'| along phase points sin r=0, cos r=1. It does not verify a PDE solution or refute a profile-existence theorem.

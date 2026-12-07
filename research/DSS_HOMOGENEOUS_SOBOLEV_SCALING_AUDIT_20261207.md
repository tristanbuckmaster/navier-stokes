# Homogeneous Sobolev tracking: dimension and norm-scaling audit

**Date:** 2026-12-07  
**Status:** exact conditional scaling lemma; no profile, certificate, or blow-up solution is constructed.

## Setup

In spatial dimension \`d\`, let \`tau=T-t\`, \`s=-log(tau/T)\`, \`y=x/sqrt(tau)\`, and use the Navier--Stokes similarity scaling

\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U=W+E.
\]

For finite \`p\`, direct change of variables gives

\[
\|\nabla_xu(t)\|_{L^p}=\tau^{-1+d/(2p)}\|\nabla_yU(s)\|_{L^p}.
\]

Set \`alpha=1-d/(2p)\`. For \`p>d/2\`, \`alpha>0\`, and the scale-critical time exponent is \`q_c=1/alpha=2p/(2p-d)\`. Since \`dt=tau ds\`,

\[
\int_{t_0}^{T}\|\nabla u(t)\|_p^{q_c}\,dt
=T^{1-q_c\alpha}\int_{s_0}^{\infty}\|\nabla U(s)\|_p^{q_c}\,ds
=\int_{s_0}^{\infty}\|\nabla U(s)\|_p^{q_c}\,ds.
\]

Thus a bounded similarity amplitude gives weak-\`L^{q_c}\` control, while a nonzero periodic amplitude has infinite strong critical integral. This is a scaling classification; it is not by itself a continuation theorem.

## Homogeneous Sobolev velocity consequence

For \`d>2\`, the homogeneous Sobolev embedding is

\[
\|F\|_{L^{2d/(d-2)}}\le C_d\|\nabla F\|_2.
\]

If \`||\nabla E(s)||_2 -> 0\` and a nonzero recurrent profile phase has \`W(s_*)\` in \`dot H^1\`, then the reverse triangle inequality gives a positive lower bound for \`||U(s_n)||_{2d/(d-2)}\` along the recurrent sequence. The physical velocity norm scales as

\[
\|u(t_n)\|_{2d/(d-2)}
=\tau_n^{-1/2+d/(2(2d/(d-2)))}\|U(s_n)\|_{2d/(d-2)}
=\tau_n^{(d-4)/4}\|U(s_n)\|_{2d/(d-2)}.
\]

Consequently this Sobolev norm diverges by this argument in \`d=3\`, is scale-invariant in \`d=4\`, and its prefactor decays in \`d>4\`. The three-dimensional \`L^6\` blow-up conclusion is therefore dimension-specific; it must not be generalized to all dimensions.

In \`d=3\`, \`2d/(d-2)=6\` and the exponent is \`-1/4\`. This agrees with the existing \`SELF_SIMILAR_DOT_H1_TRACKING_CRITERION.md\` calculation. It does not imply an \`L^3\` bound, nor does it trigger the \`L^3\` endpoint regularity theorem.

## Exact assumptions and limitations

1. The tracking error converges globally in homogeneous \`dot H^1\`, not merely locally or weakly.
2. The recurrent profile is nonzero at a phase and belongs to the relevant homogeneous Sobolev class.
3. The DSS action is an orthogonal isometry, so it preserves the gradient and Sobolev norms.
4. The physical solution is the exact unforced classical Navier--Stokes solution on \`[t_0,T)\`.
5. This is a conditional implication. It does not produce the profile or verify the Alpöge--Buckmaster certificate.

## Conclusion

The dimension-general calculation isolates why global \`dot H^1\` tracking yields physical \`L^6\` blow-up in three dimensions, but not a corresponding Sobolev-critical velocity blow-up in dimensions four and above. The result is a consistency and scope audit for the existing conditional DSS lemma.

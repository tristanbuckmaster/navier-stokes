# Parity cancellation for the borderline DSS pressure dipole annulus

Date: 2026-12-07

Status: exact conditional asymptotic lemma. This strengthens the pointwise cutoff estimate under an inversion-odd leading field and a differentiated little-o remainder. It does not establish that a candidate DSS profile has these asymptotics.

## Statement

Let the exterior velocity on R^3 satisfy

\[
W(x)=U(x)+R(x),
\]

where U is homogeneous of degree -1 and inversion-odd,

\[
U(\lambda x)=\lambda^{-1}U(x),\qquad U(-x)=-U(x),
\]

and suppose, for |a|<=2,

\[
|\nabla^a U(x)|\le C_U |x|^{-1-|a|},\qquad
|\nabla^a R(x)|\le \epsilon(|x|)|x|^{-1-|a|},
\]

with epsilon(r)->0. Let chi be a smooth radial cutoff supported in B_2 and equal to one on B_1, and set p_{R,k}(x)=x_k chi(x/R).

Then the full cutoff-annulus dipole functional obeys

\[
I_{R,k}=\int_{R\le |x|\le 2R}
W_iW_j\,\partial_i\partial_j p_{R,k}\,dx=o(1).
\]

## Proof

The leading tensor U_i U_j is even under inversion. Since p_{R,k} is odd, its Hessian is odd. Their contraction is odd, and the annulus is inversion-symmetric. Therefore

\[
\int_{R\le|x|\le2R} U_iU_j\partial_i\partial_jp_{R,k}\,dx=0.
\]

For the remainder tensor,

\[
W\otimes W-U\otimes U
=U\otimes R+R\otimes U+R\otimes R.
\]

On the annulus this is bounded by C epsilon_*(R) |x|^{-2}, where epsilon_*(R)=sup_{R<=r<=2R}epsilon(r)->0. Also |D^2p_{R,k}|<=C_chi/R. Consequently,

\[
|I_{R,k}|
\le {C\epsilon_*(R)\over R}
\int_R^{2R}r^{-2}r^2\,dr
\le C'\epsilon_*(R)\to0.
\]

## Why this matters

The general r^-2 tensor estimate only gives O(1). This lemma identifies a concrete angular cancellation mechanism that improves the borderline estimate to o(1), provided the leading velocity is inversion-odd and the differentiated remainder is uniformly little-o.

It does not follow from |W|=O(r^-1) alone. The inversion parity and derivative control are substantive hypotheses that must be verified for the actual candidate profile, uniformly in similarity time and in any co-rotating frame.

## Limitations

- Does not prove the leading DSS profile is inversion-odd.
- Does not control the full pressure moment's interior contribution or harmonic component.
- Does not replace pressure normalization or the Floquet boundary-term audit.
- Does not construct a profile or establish blow-up.

## Falsifiable application

Extract U and R from the candidate's exterior expansion. Verify the two differentiated remainder bounds and inversion parity on the full sphere, uniformly over one similarity period. Then compare the cutoff functional for at least two admissible radial cutoffs. The lemma predicts convergence to zero for the annular dipole contribution.

# DSS cutoff anisotropy: linear and logarithmic divergence hierarchy

**Date:** 2026-12-07  
**Status:** exact conditional asymptotic identity; no blow-up conclusion.

## Motivation and correction

The compact-core quadrupole calculation uses the truncated kinetic anisotropy
\[
D(R)=\int_{|x|<R}\left(W_3^2-\tfrac12(W_1^2+W_2^2)\right)dx.
\]
For a noncompact DSS tail, it is not sufficient to classify this quantity as convergent, logarithmic, or cancelled. Under the natural leading decay \(W\sim r^{-1}\), the generic leading divergence is **linear in \(R\)**. Logarithmic growth is the next order, after cancellation of the leading angular anisotropy.

## Exact shell identity

Set \(Q(v)=v_3^2-\tfrac12(v_1^2+v_2^2)\). For locally integrable \(W\), polar coordinates give
\[
D(R)=D(R_0)+\int_{R_0}^R r^2\!\int_{S^2}Q(W(r,\omega))\,d\omega\,dr,
\]
and for almost every \(R\),
\[
D'(R)=R^2\int_{S^2}Q(W(R,\omega))\,d\omega.
\]
This is the correct starting point; no compact-support multipole expansion can be applied to the full tail without a cutoff argument.

## Two-term tail expansion

Assume, uniformly in \(\omega\),
\[
W(r,\omega)=r^{-1}a(\tau,\omega)+r^{-2}b(\tau,\omega)+O(r^{-3}),\qquad \tau=\log r,
\]
with bounded smooth coefficients. Since \(Q\) is quadratic,
\[
Q(W)=r^{-2}Q(a)+2r^{-3}B_Q(a,b)+O(r^{-4}),
\]
where
\[
B_Q(a,b)=a_3b_3-\tfrac12(a_1b_1+a_2b_2).
\]
Define the angular coefficients
\[
A(\tau)=\int_{S^2}Q(a(\tau,\omega))d\omega,\qquad
B(\tau)=2\int_{S^2}B_Q(a,b)d\omega.
\]
Then
\[
D'(R)=A(\log R)+R^{-1}B(\log R)+O(R^{-2}).
\]
Consequently
\[
D(R)=D(R_0)+\int_{R_0}^R A(\log r)dr
+\int_{R_0}^R B(\log r)\frac{dr}{r}+O(1).
\]

If \(A\) is periodic in \(\tau\), write \(\bar A\) for its period mean. Its zero-mean part has a bounded periodic primitive after the change of variables \(r=e^\tau\), so
\[
\int_{R_0}^R A(\log r)dr=R\,\mathcal A(\log R)+O(1),
\]
where \(\mathcal A\) is the unique periodic solution of \(\mathcal A'+\mathcal A=A\). In particular, the leading term is linear in \(R\) with periodic modulation; it is not generally \(\bar A R\) alone.

Similarly, if \(B\) is periodic with mean \(\bar B\),
\[
\int_{R_0}^R B(\log r)\frac{dr}{r}=\bar B\log R+O(1),
\]
with bounded periodic remainder.

## Consequences for pressure-tail bookkeeping

1. If \(\bar A\ne0\), then \(D(R)\) has a linearly growing leading term (possibly DSS-periodically modulated). The compact-core quadrupole cannot be passed to the full profile by simply taking \(R\to\infty\).
2. Even if \(\bar A=0\), a nonzero zero-mean periodic \(A\) can produce an order-\(R\) oscillatory term. To remove the entire leading order, one needs \(A(\tau)\equiv0\), not merely zero period mean.
3. If \(A\equiv0\), the next term is logarithmic precisely when \(\bar B\ne0\); if also \(\bar B=0\), the periodic part is bounded and the stated remainder is integrable.
4. These are asymptotic bookkeeping statements under the displayed expansion. They do not establish that an actual DSS profile has such an expansion, nor that its coefficient identities hold.

## Falsifiable candidate-profile test

For each similarity phase \(\tau\), compute the angular leading coefficient \(A(\tau)\) and next coefficient \(B(\tau)\) from the candidate's far-field expansion. Then test, in order:

- whether \(A\) vanishes pointwise in phase;
- if so, whether \(\bar B\) vanishes;
- whether the remainder is uniformly \(O(r^{-4})\) at the quadratic-energy density level.

Only after these checks can the cutoff anisotropy be assigned a finite renormalized limit suitable for the compact-core quadrupole formula. Any renormalization must be stated explicitly and shown compatible with the pressure gauge and cutoff-interface terms.

## Proof audit / limitations

The shell identity follows from polar integration and the fundamental theorem for absolutely continuous radial integrals. The expansion follows by bilinearity of \(Q\). The periodic primitive formula follows by solving \(\mathcal A'+\mathcal A=A\) on the circle; the homogeneous solution is excluded by periodicity. The logarithmic formula is the ordinary mean/zero-mean decomposition in \(\tau=\log r\).

No Navier–Stokes equation has been used in this lemma. The result is a necessary bookkeeping refinement for any later application to a DSS profile, not a profile-existence theorem or blow-up proof.

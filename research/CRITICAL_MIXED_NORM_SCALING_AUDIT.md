# Critical mixed-norm scaling audit for discretely self-similar profiles

**Date:** 2026-12-05  
**Status:** exact scaling and integrability calculation conditional on a profile with the stated Lebesgue bounds; not an existence theorem.

## 1. Similarity representation

Let \(\tau=T-t\), \(y=x/\sqrt{\tau}\), and
\[
u(t,x)=\tau^{-1/2}W(-\log\tau,x/\sqrt{\tau}).
\]
For a fixed similarity time, the spatial change of variables is
\(dx=\tau^{3/2}dy\). Therefore, whenever the indicated norm is finite,
\[
\|u(t)\|_{L^p_x}
=\tau^{-1/2+3/(2p)}\|W(-\log\tau)\|_{L^p_y},
\qquad 1\le p\le\infty,
\]
with the convention \(3/p=0\) at \(p=\infty\).

For a profile periodic in similarity time up to a spatial isometry, its \(L^p\) norm is periodic in \(s\), provided the isometry preserves Lebesgue measure. If the profile is continuous as an \(L^p\)-valued function over a period, that norm is bounded above. A positive lower bound requires a separate non-vanishing argument.

## 2. Mixed space-time norm

Set
\[
a_p=\frac12-\frac{3}{2p}.
\]
Then \(\|u(t)\|_p=\tau^{-a_p}\|W(s)\|_p\). If the profile norm is bounded above and below by positive constants, the terminal-time contribution to the mixed norm satisfies
\[
\int_{T-\epsilon}^{T}\|u(t)\|_p^q\,dt
\asymp \int_0^\epsilon \tau^{-q a_p}\,d\tau
\]
for finite \(q\). The integral converges exactly when \(q a_p<1\), is logarithmically divergent when \(q a_p=1\), and has power divergence when \(q a_p>1\).

For \(p>3\), the borderline is
\[
\frac{2}{q}+\frac{3}{p}=1.
\]
Thus the scale-invariant Serrin line is precisely the logarithmic-divergence threshold for a nonzero discretely self-similar profile with uniformly nondegenerate \(L^p\) norm. For \(p=3\), \(a_p=0\), so the profile produces a bounded \(L^\infty_tL^3_x\) norm rather than a time-power divergence. This is the endpoint relevant to the Escauriaza–Seregin–Šverák criterion. For \(p<3\), the similarity prefactor does not blow up in \(L^p\); no conclusion about other norms follows.

The statement is conditional: if \(W(s)\notin L^p\), the calculation does not apply. A two-sided far-field asymptotic comparable to \(|y|^{-1}\) is not in \(L^p(\mathbb R^3)\) for \(p\le3\), but the one-sided upper bound \(|W(s,y)|\le C(1+|y|)^{-1}\) alone does **not** imply non-integrability there: faster decay may still place \(W(s)\) in \(L^p\). The stated upper bound does imply tail integrability for \(p>3\). Do not infer membership or non-membership at or below the threshold without a matching lower bound or a sharper decay estimate.

## 3. Gradient and energy cross-checks

The same Jacobian gives
\[
\|\nabla u(t)\|_2
=\tau^{-1/4}\|\nabla W(s)\|_2,
\qquad
\|u(t)\|_2
=\tau^{1/4}\|W(s)\|_2,
\]
when the profile norms exist. The second identity must not be used for a profile with a non-square-integrable \(|y|^{-1}\) tail.

The gradient identity explains the exponent \(-1/4\), but a two-sided blow-up rate still requires a positive lower bound for \(\|\nabla W(s)\|_2\), uniformly over a similarity period. This note does not supply that lower bound, construct a profile, or establish a singular solution.

## 4. General dimension

In dimension \(d\), retaining the Navier–Stokes velocity scaling \(u=\tau^{-1/2}W(x/\sqrt\tau)\),
\[
\|u(t)\|_p=\tau^{-1/2+d/(2p)}\|W(s)\|_p,
\qquad
\|\nabla u(t)\|_2=\tau^{-1/2+d/4}\|\nabla W(s)\|_2.
\]
The mixed-norm borderline becomes \(2/q+d/p=1\). The gradient exponent in three dimensions is \(-1/4\).

## 5. Verification checklist

- [x] Spatial Jacobian: \(dx=\tau^{3/2}dy\) in dimension three.
- [x] Velocity prefactor: \(\tau^{-1/2}\).
- [x] Mixed-norm terminal-time integrability threshold.
- [x] Endpoint \(p=3\) distinguished from \(p>3\).
- [x] Explicit caveat for non-integrable profile tails.
- [x] Gradient exponent cross-check.
- [ ] Prove the required profile Lebesgue bounds and periodic non-degeneracy from the actual certificate.
- [ ] Reconcile every bound with the paper's hypotheses and the formal Lean statements.

**Conclusion:** a discretely self-similar singularity sits exactly at the critical mixed-norm threshold \(2/q+3/p=1\) for each admissible \(p>3\) profile norm. This is a scaling diagnostic, not a contradiction of regularity criteria: the critical norms are not finite in the borderline case. The \(L^3\) endpoint behaves differently and must be checked separately.


## 6. Periodic critical-norm divergence without a pointwise lower bound

At the Serrin-critical line, the similarity change of variables gives the exact identity

\[
\int_{T-\epsilon}^{T}\|u(t)\|_p^q\,dt
=\int_{s_0}^{\infty}\|W(s)\|_p^q\,ds,
\qquad \frac{2}{q}+\frac{3}{p}=1,
\]

where `s_0=-log(epsilon)`. Suppose W is periodic in similarity time up to an Lp-isometry with period `P>0`, and

\[
0<M_p:=\int_0^P\|W(s)\|_p^q\,ds<\infty.
\]

Then `||W(s)||_p^q` is P-periodic and the terminal integral diverges as a sum of infinitely many identical positive period masses. No uniform pointwise lower bound on `||W(s)||_p` is needed; the norm may vanish on part of every period. Positive mass over one period suffices.

This applies directly to the weak-profile conditions in `lean/Challenge.lean`: W is uniformly bounded in `L^6_y`, periodic up to a linear isometry, and is not zero almost everywhere in space-time. Since the isometry preserves the L6 norm, the period mass is positive under the natural space-time equivalence-class interpretation of the nonzero condition. For `p=6`, the critical exponent is `q=4`, giving

\[
\int^{T}\|u(t)\|_6^4\,dt=\infty.
\]

This is consistent with the Prodi-Serrin criterion: the nonzero periodic profile lies outside the critical `L_t^4 L_x^6` class required for that regularity theorem. It is not, by itself, a blow-up proof; the full profile-to-solution and admissible-data implications remain separate theorem obligations.

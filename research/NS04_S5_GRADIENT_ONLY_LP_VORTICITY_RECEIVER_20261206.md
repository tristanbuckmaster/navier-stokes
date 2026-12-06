# Gradient-seminorm-only DSS receiver and vorticity Lp hierarchy

**Task:** NS-04-S5 follow-up  
**Date:** 2026-12-06  
**Evidence level:** R1 — conditional functional-analytic improvement  
**Predecessor:** merged PR #1087

## 1. Main refinement

The receiver in PR #1087 assumes a uniform local H1(B_R) bound on the candidate similarity trajectory U(s). This full inhomogeneous bound is unnecessary.

Assume:

1. The canonical profile orbit W_c(s) is relatively compact in H1(B_R).
2. Its vorticity has the uniform lower bound
   \[
   \inf_s\|\operatorname{curl}W_c(s)\|_{L^2(B_R)}^2\ge m_R>0.
   \]
3. Relative weak-L2 tracking holds for the full tail:
   \[
   U(s)-W_c(s)\rightharpoonup0
   \quad\text{in }L^2(B_R),\qquad s\to\infty.
   \]
4. Only the local gradient seminorm is uniformly bounded:
   \[
   \sup_{s\ge s_0}\|\nabla U(s)\|_{L^2(B_R)}<\infty.
   \]

Then the full H1(B_R) norm of U(s) is automatically bounded for all sufficiently large s. Consequently the receiver of PR #1087 applies unchanged:
\[
\boxed{
\liminf_{s\to\infty}
\|\operatorname{curl}U(s)\|_{L^2(B_R)}^2\ge m_R.
}
\]

This replaces the assumed uniform inhomogeneous H1 bound by a uniform gradient seminorm bound plus full-tail weak-L2 tracking.

## 2. Proof that weak tracking supplies the missing L2 bound

Write D(s)=U(s)-W_c(s). Every sequence s_n tending to infinity satisfies
\[
D(s_n)\rightharpoonup0
\quad\text{in }L^2(B_R).
\]
A weakly convergent sequence in a Banach space is norm bounded. Therefore every such sequence has
\[
\sup_n\|D(s_n)\|_{L^2(B_R)}<\infty.
\]

It follows that D(s) is eventually uniformly bounded in L2(B_R). Otherwise one could choose s_n tending to infinity with
\[
\|D(s_n)\|_{L^2(B_R)}\ge n,
\]
contradicting boundedness of the weakly convergent sequence D(s_n).

Relative compactness of W_c in H1(B_R) implies
\[
\sup_s\|W_c(s)\|_{L^2(B_R)}<\infty.
\]
Thus
\[
\sup_{s\ge S}\|U(s)\|_{L^2(B_R)}<\infty
\]
for some sufficiently large S. Combining this with the assumed gradient bound gives
\[
\sup_{s\ge S}\|U(s)\|_{H^1(B_R)}<\infty.
\]

All hypotheses of the PR #1087 receiver are now satisfied. Its weak-H1 subsequence argument, strong H1 compactness of the profile orbit, weak continuity of curl, and lower semicontinuity prove the stated enstrophy liminf.

## 3. Full-tail qualification

Weak convergence only along one selected sequence gives boundedness only along that sequence. It does not imply an eventual uniform L2 bound for the entire trajectory.

The hypothesis here is the full limit as s tends to infinity: every sequence s_n tending to infinity must satisfy D(s_n) weakly converging to zero.

## 4. A complete vorticity Lp lower-bound hierarchy

Let tau=T-t and let B_t=B_{R sqrt(tau)}. The profile-to-trajectory receiver implies that, for every fixed theta in (0,1), all sufficiently late times satisfy
\[
\int_{B_R}|\Omega_U(s,y)|^2\,dy\ge\theta m_R.
\]
Under the physical similarity transformation,
\[
\|\omega(t)\|_{L^2(B_t)}
\ge\sqrt{\theta m_R}\,\tau^{-1/4},
\qquad
|B_t|=\frac{4\pi}{3}R^3\tau^{3/2}.
\]

For every p in [2,infinity], Hölder's inequality gives
\[
\boxed{
\|\omega(t)\|_{L^p(\mathbb R^3)}
\ge
c_p(T-t)^{-1+\frac{3}{2p}},
\qquad
c_p=\sqrt{\theta m_R}
\left(\frac{4\pi}{3}R^3\right)^{\frac1p-\frac12}.
}
\]
For p=infinity, interpret 1/p=0. In particular:
\[
\|\omega(t)\|_{L^2}\ge\sqrt{\theta m_R}(T-t)^{-1/4},
\]
\[
\|\omega(t)\|_{L^3}\ge
\sqrt{\theta m_R}
\left(\frac{4\pi}{3}R^3\right)^{-1/6}
(T-t)^{-1/2},
\]
and
\[
\|\omega(t)\|_{L^\infty}\ge
\frac{\sqrt{\theta m_R}}
{\sqrt{4\pi/3}\,R^{3/2}}(T-t)^{-1}.
\]

The p=infinity endpoint forces logarithmic divergence of the Beale-Kato-Majda integral. For finite p>=2, the displayed lower-bound powers are strictly smaller than one, so these bounds alone do not imply time-integral divergence.

The gradient lower bound is unchanged:
\[
\|\nabla u(t)\|_{L^2(\mathbb R^3)}
\ge
\sqrt{\frac{\theta m_R}{2}}(T-t)^{-1/4}.
\]

## 5. Scope

This is a conditional improvement to the receiver, not a proof that the Alpöge-Buckmaster trajectory satisfies the assumptions.

It does not establish full-tail weak-L2 tracking, the local gradient bound, profile existence, numerical-certificate validity, smooth finite-energy initial-data matching, or unconditional blow-up.

**Disposition:** R1 conditional functional-analytic improvement. This note extends the already merged PR #1087 and records the full vorticity Lp consequences.

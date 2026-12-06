# Weak-L2 tracking is sufficient for the DSS enstrophy-to-BKM receiver

**Task:** NS-04-S5 follow-up  
**Date:** 2026-12-06  
**Evidence level:** R1 — conditional functional-analytic improvement  
**Dependency:** MatthewUtzig/navier-stokes PR #1078 (NS-04-S5 weak-DSS phasewise enstrophy floor)

## 1. Result

The fixed-ball enstrophy floor in PR #1078 does not require strong local H1 convergence of a candidate trajectory to the canonical DSS profile in order to produce the BKM lower bound.

It is enough to assume:

1. The canonical profile orbit is relatively compact in H1(B_R).
2. Its vorticity has a uniform fixed-ball lower bound
   \[
   \inf_{s\in\mathbb R}\|\operatorname{curl}W_c(s)\|_{L^2(B_R)}^2\ge m_R>0.
   \]
3. The candidate similarity trajectory U(s) is uniformly bounded in H1(B_R) for all sufficiently large s.
4. Relative weak-L2 tracking holds:
   \[
   U(s)-W_c(s)\rightharpoonup0
   \quad\text{in }L^2(B_R),\qquad s\to\infty.
   \]

Here weak tracking means that for every test field phi in L2(B_R), the L2 pairing of U(s)-W_c(s) with phi tends to zero. It is not merely convergence along a selected subsequence.

Under these hypotheses,
\[
\boxed{
\liminf_{s\to\infty}
\|\operatorname{curl}U(s)\|_{L^2(B_R)}^2\ge m_R.
}
\]
Thus the strong local-H1 tracking assumption in the original receiver can be weakened to relative weak-L2 tracking plus a uniform local-H1 bound.

## 2. Proof of the weak-compactness receiver

Suppose the conclusion fails. Then there are epsilon>0 and a sequence s_n tending to infinity such that
\[
\|\operatorname{curl}U(s_n)\|_{L^2(B_R)}^2
\le m_R-\epsilon.
\]

Relative compactness of the profile orbit in H1(B_R) gives a subsequence, not relabelled, and W_infinity in H1(B_R) such that
\[
W_c(s_n)\to W_\infty
\quad\text{strongly in }H^1(B_R).
\]
The uniform H1 bound on U(s_n) gives a further subsequence and U_infinity in H1(B_R) such that
\[
U(s_n)\rightharpoonup U_\infty
\quad\text{weakly in }H^1(B_R).
\]

The relative weak-L2 tracking assumption and strong L2 convergence of W_c(s_n) imply
\[
U(s_n)\rightharpoonup W_\infty
\quad\text{weakly in }L^2(B_R).
\]
Uniqueness of the weak L2 limit therefore gives U_infinity=W_infinity. Since curl is a bounded linear map from H1(B_R) to L2(B_R),
\[
\operatorname{curl}U(s_n)
\rightharpoonup
\operatorname{curl}W_\infty
\quad\text{weakly in }L^2(B_R).
\]

Weak lower semicontinuity yields
\[
\liminf_n\|\operatorname{curl}U(s_n)\|_2^2
\ge\|\operatorname{curl}W_\infty\|_2^2
\ge m_R,
\]
contradicting the chosen sequence. This proves the claim.

The compactness hypothesis is essential to this argument: it prevents the reference profile from escaping through changing phases while only weak tracking is known.

## 3. Physical scaling and blow-up diagnostics

Let tau=T-t and y=x/sqrt(tau), and write
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
\omega(t,x)=\tau^{-1}\Omega_U(s,y),
\quad \Omega_U=\operatorname{curl}_y U.
\]
For the shrinking physical ball B_{R sqrt(tau)},
\[
\int_{B_{R\sqrt{\tau}}}|\omega(t,x)|^2\,dx
=\tau^{-1/2}\int_{B_R}|\Omega_U(s,y)|^2\,dy,
\]
while
\[
|B_{R\sqrt{\tau}}|
=\frac{4\pi}{3}R^3\tau^{3/2}.
\]

The liminf result implies that for every fixed theta in (0,1), all sufficiently large s satisfy
\[
\|\Omega_U(s)\|_{L^2(B_R)}^2\ge\theta m_R.
\]
Consequently,
\[
\boxed{
\|\omega(t)\|_{L^\infty(\mathbb R^3)}
\ge
\frac{\sqrt{\theta m_R}}
{\sqrt{4\pi/3}\,R^{3/2}}(T-t)^{-1}.
}
\]
Also, using |curl U|^2 <= 2|nabla U|^2,
\[
\boxed{
\|\nabla u(t)\|_{L^2(\mathbb R^3)}
\ge
\sqrt{\frac{\theta m_R}{2}}(T-t)^{-1/4}.
}
\]
These inequalities hold for all sufficiently late times for a classical trajectory satisfying the stated tracking hypotheses.

## 4. Constants inherited from NS-04-S5

PR #1078 claims the conditional profile bound
\[
m_R=24\sqrt3\,\pi^2\nu^{3/2}.
\]
Choosing theta=1/4, so that the displayed estimates retain a conservative fixed fraction of the profile mass, gives
\[
\boxed{
\|\omega(t)\|_\infty
\ge
\frac{3^{5/4}\sqrt{2\pi}}{2R^{3/2}}
\nu^{3/4}(T-t)^{-1}
}
\]
and
\[
\boxed{
\|\nabla u(t)\|_2
\ge
3^{3/4}\pi\nu^{3/4}(T-t)^{-1/4}.
}
\]
In particular, the Beale-Kato-Majda time integral diverges at least logarithmically:
\[
\int^{T}\|\omega(t)\|_\infty\,dt=\infty.
\]

The gradient lower rate is compatible with finite energy dissipation, because its square is proportional to (T-t)^(-1/2), which is integrable in time near T. It is therefore a necessary concentration diagnostic, not a contradiction to the Leray-Hopf energy inequality.

## 5. Scope and dependency boundary

This is a conditional improvement to the profile-to-trajectory receiver.

It does **not** establish:

- existence of the weak DSS profile;
- validity of the missing Alpöge-Buckmaster numerical certificate;
- the paper-to-Lean hypothesis correspondence;
- relative weak-L2 tracking for the actual Alpöge-Buckmaster trajectory;
- the required uniform local H1 bound for that trajectory;
- smooth finite-energy initial-data matching by this receiver;
- unconditional finite-time blow-up.

The fixed radius R in the profile theorem is existential and depends on the profile orbit. This argument supplies no explicit R from the weak-profile norm bounds.

The result depends on the phasewise enstrophy floor and fixed-ball compactness claimed in PR #1078. It is intended as a follow-up to that branch, not as an independent proof of the profile theorem.

## 6. Reproducibility

Run:

    python3 -B research/check_ns04_s5_weak_l2_tracking_receiver.py

The companion checker verifies the similarity-scaling exponents and the inherited BKM/gradient constants for representative positive viscosity and radius values. It does not prove weak compactness, PDE evolution, profile existence, or trajectory tracking.

**Disposition:** R1 conditional functional-analytic improvement. Do not describe it as a proof of the Navier-Stokes Millennium problem.

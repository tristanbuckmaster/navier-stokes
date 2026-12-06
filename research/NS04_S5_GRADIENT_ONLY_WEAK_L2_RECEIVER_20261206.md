# A gradient-seminorm-only receiver for weak DSS tracking

**Task:** NS-04-S5 refinement  
**Date:** 2026-12-06  
**Evidence level:** R1 — conditional functional-analytic lemma  
**Predecessor:** merged PR #1087

## 1. Improvement

The receiver in PR #1087 assumes a uniform local H1(B_R) bound on the candidate similarity trajectory U(s). This can be weakened further.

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

Then the full H1(B_R) norm of U(s) is automatically bounded for all sufficiently large s. Consequently the weak-compactness receiver of PR #1087 applies unchanged:
\[
\boxed{
\liminf_{s\to\infty}
\|\operatorname{curl}U(s)\|_{L^2(B_R)}^2\ge m_R.
}
\]

Thus the candidate trajectory need not be assumed uniformly bounded in the inhomogeneous H1 norm. A uniform gradient bound plus full-tail weak-L2 tracking suffices.

## 2. Proof that weak tracking supplies the missing L2 bound

Write D(s)=U(s)-W_c(s). Since D(s) converges weakly to zero in L2(B_R), every sequence s_n tending to infinity satisfies
\[
D(s_n)\rightharpoonup0
\quad\text{in }L^2(B_R).
\]
Every weakly convergent sequence in a Banach space is norm bounded. Hence, for every sequence s_n tending to infinity,
\[
\sup_n\|D(s_n)\|_{L^2(B_R)}<\infty.
\]

It follows that D(s) is eventually uniformly bounded in L2(B_R). Indeed, if no such tail bound existed, one could choose s_n tending to infinity with
\[
\|D(s_n)\|_{L^2(B_R)}\ge n,
\]
contradicting boundedness of the weakly convergent sequence D(s_n).

Relative compactness of W_c in H1(B_R) implies
\[
\sup_s\|W_c(s)\|_{L^2(B_R)}<\infty.
\]
Therefore
\[
\sup_{s\ge S}\|U(s)\|_{L^2(B_R)}<\infty
\]
for some sufficiently large S. Combining this with the assumed uniform gradient bound gives
\[
\sup_{s\ge S}\|U(s)\|_{H^1(B_R)}<\infty.
\]

All hypotheses of the PR #1087 receiver are now satisfied. Its weak-H1 subsequence argument, strong H1 compactness of the profile orbit, weak continuity of curl, and lower semicontinuity prove the stated enstrophy liminf.

## 3. Why the full-tail qualification matters

Weak convergence only along one selected sequence gives boundedness only along that sequence. It does not imply an eventual uniform L2 bound for the entire trajectory, and therefore does not justify a lower bound at all sufficiently late times.

The hypothesis here is the full limit as s tends to infinity: every sequence s_n tending to infinity must satisfy D(s_n) weakly converging to zero.

## 4. Consequences and scope

The physical-space consequences are exactly those already derived in PR #1087. For every fixed theta in (0,1), sufficiently late times satisfy
\[
\|\omega(t)\|_\infty
\ge
\frac{\sqrt{\theta m_R}}
{\sqrt{4\pi/3}\,R^{3/2}}(T-t)^{-1},
\]
and
\[
\|\nabla u(t)\|_2
\ge
\sqrt{\frac{\theta m_R}{2}}(T-t)^{-1/4}.
\]

This is a genuine reduction in the assumptions of the conditional receiver. It does not prove that the Alpöge-Buckmaster trajectory has the required weak tracking or uniform local gradient bound. It does not establish profile existence, certificate validity, smooth-data matching, or unconditional blow-up.

**Disposition:** R1 conditional functional-analytic improvement. The result is suitable for merging as a standalone refinement of the already merged PR #1087.

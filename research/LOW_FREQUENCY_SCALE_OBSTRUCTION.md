# Low-frequency scale obstruction for the strain-moment closure

**Date:** 2026-12-05
**Status:** exact functional obstruction; it identifies what the similarity-profile equation must contribute. It is not a blow-up construction.

## 1. Question

The all-order strain-moment estimate produces a peak-Laplacian lower bound proportional to
\[
Y_*\ge c_q\nu\left(\frac AB\right)^{3/4},
\qquad A=\overline{\|\Delta W\|_2^2},\quad
B=\overline{\|\nabla W\|_2^2}.
\]
Can a positive, scale-independent lower bound for $A/B$ follow from divergence-free structure and whole-space Sobolev/Plancherel information alone?

No. The obstruction is exact and persists for smooth, compactly supported, divergence-free fields.

## 2. Explicit low-frequency family

Choose a nonzero $\phi\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ with $\nabla\cdot\phi=0$. Such a field can be generated as $\phi=\nabla\times\Psi$ for a smooth compactly supported vector potential $\Psi$.

For $L\ge1$, define
\[
\phi_L(x)=\phi(x/L).
\]
Then $\phi_L$ remains smooth, compactly supported, and divergence-free. Changing variables $z=x/L$ gives
\[
\|\nabla\phi_L\|_2^2
=L\|\nabla\phi\|_2^2,
\qquad
\|\Delta\phi_L\|_2^2
=L^{-1}\|\Delta\phi\|_2^2.
\]
Consequently
\[
\frac{\|\Delta\phi_L\|_2^2}
{\|\nabla\phi_L\|_2^2}
=L^{-2}
\frac{\|\Delta\phi\|_2^2}
{\|\nabla\phi\|_2^2}
\longrightarrow0.
\]
Thus there is no constant $c>0$ such that
\[
\|\Delta v\|_2^2\ge c\|\nabla v\|_2^2
\]
for all divergence-free $v\in C_c^\infty(\mathbb R^3)$.

The same obstruction applies to time-periodic test profiles by taking $W(x,s)=\phi_L(x)$ independent of similarity time. This does not make $W$ a solution of the similarity-profile equation; it proves only that the desired gap cannot be obtained from the listed function-space constraints alone.

## 3. What would close the gap

A valid scale-independent lower bound for $A/B$ must use additional information that is not invariant under the dilation above. Candidate sources are:

1. The actual similarity-profile PDE, including its dilation/drift term and pressure projection.
2. A nontrivial far-field asymptotic or a quantitative nondegeneracy condition on the profile tail.
3. A modulation/normalization condition tied to the blow-up core, proved to persist over a similarity period.
4. A spectral exclusion of low frequencies for solutions of the profile equation, with all boundary and decay terms controlled.

Each candidate must be proved for the profile class used in the blow-up argument. Imposing a periodic-box Poincaré inequality on the whole-space problem is invalid.

## 4. Profile-equation temporal coercivity

The follow-up note
LOW_FREQUENCY_TEMPORAL_DILATION_COERCIVITY_20261205.md closes an important
loophole in the stationary-family test. For every derivative order m >= 1,
DSS-periodicity up to an orthogonal rotation gives the exact identity

\[
\overline{\| (\partial_s+D_m)\nabla^m W\|_2^2}
=
\overline{\| (\partial_s+\tfrac12(y\cdot\nabla+\tfrac32))
\nabla^m W\|_2^2}
+\frac{(2m-1)^2}{16}\overline{\|\nabla^m W\|_2^2},
\quad D_m=\tfrac12(y\cdot\nabla+m+1).
\]

Thus time-periodic modulation cannot make the drift-plus-time-derivative
small in the period-averaged L2 derivative norm. Applied to the profile PDE,
this excludes uniformly controlled time-dependent low-frequency dilation
families, not just stationary ones. It still does not give a universal
positive lower bound for A/B for arbitrary profiles. Section 7 of the follow-up note further generalizes the identity to power weights w_alpha=|y|^{-alpha}, with c_{m,alpha}=(2m+alpha-1)/4 whenever -3<alpha<3 and 2m+alpha>1. This includes the weighted velocity estimate for m=0 and extends it to higher derivatives, excluding uniformly controlled tail-compatible low-frequency dilation families. Section 8 also gives a pressure-free weighted vorticity estimate with coefficient (alpha+1)/4, equal to 3/4 at alpha=2. These are necessary profile conditions, not a profile construction or blow-up theorem.

## 5. Consequence for the current moment hierarchy

The inequality
\[
Y_*\ge \frac{3^{5/4}\pi}{2}\nu(A/B)^{3/4}
\]
at $q=2$ is correct under the stated averaged identity and smoothness/decay assumptions. The scaling family shows why it is not yet a uniform positive lower bound. The next task is to combine the m=2 and higher-order residual bounds with the strain-moment hierarchy and candidate-profile estimates, then determine whether they yield a profile-specific contradiction or a stronger relation between $A$ and $B$. No universal gap has been established.

## 6. Scope and evidence classification

- **Proved:** the dilation identities and failure of a whole-space Poincaré-type gradient/Laplacian gap.
- **Not proved:** that a solution of the similarity-profile PDE can realize this low-frequency family.
- **Not proved:** existence or nonexistence of a recurrent profile.
- **Not proved:** finite-time blow-up.

This note is an obstruction map for the next profile-equation analysis, not evidence of a singular solution.


## 7. Tail-controlled weighted vorticity enstrophy

The follow-up note WEIGHTED_VORTICITY_ENSTROPHY_TAIL_IDENTITY_20261205.md
derives an exact weighted vorticity balance for \(w_\alpha=|y|^{-\alpha}\),
\(0<\alpha<1\):
\[
\mathcal T_\alpha
=\frac{1+\alpha}{4}\mathcal B_\alpha
+\nu\mathcal A_\alpha
+\frac{\nu\alpha(1-\alpha)}{2}\mathcal E_\alpha
+\frac{\alpha}{2}\mathcal J_\alpha.
\]
Here \(\mathcal B_\alpha\), \(\mathcal A_\alpha\), and \(\mathcal E_\alpha\)
are the weighted vorticity, vorticity-gradient, and \(r^{-2}\)-weighted
vorticity moments; \(\mathcal J_\alpha\) is the radial transport correction.
If \(C_W=\sup_{s,y}|y||W(s,y)|\), then
\[
\mathcal T_\alpha\geq
\frac{1+\alpha}{4}\mathcal B_\alpha+\nu\mathcal A_\alpha
+\frac{\alpha}{2}\big(\nu(1-\alpha)-C_W\big)\mathcal E_\alpha.
\]
Thus \(C_W\leq\nu(1-\alpha)\) yields a positive weighted enstrophy lower
bound with coefficient \((1+\alpha)/4\). This is a complementary
tail-sensitive estimate, not a stronger bound on the unweighted norm.
It does not establish the required tail bound \(C_W<\nu\).

**Next test:** obtain a rigorous \(C_W\) estimate for a candidate DSS profile,
then investigate whether the weighted Betchov flux correction can be
controlled without losing the positive enstrophy contribution.


The weighted identity also gives a tail-gradient tradeoff. With
\(G=\sup_{s,y}|\nabla W(s,y)|_F\), nontrivial profiles in this class satisfy
\[
\boxed{
G+\frac{C_W}{4\nu}>\frac12,
\qquad C_W=\sup_{s,y}|y||W(s,y)|.
}
\]
In particular, if \(G<1/2\), then \(C_W>2\nu(1-2G)\). This follows by
choosing \(\alpha=1-C_W/\nu\) when \(C_W<\nu\), and using the unweighted
enstrophy identity when \(C_W\geq\nu\). It is a necessary condition, not
an estimate of either quantity separately.


## 8. Weighted Betchov tail-flux identity

The note WEIGHTED_BETCHOV_TAIL_FLUX_IDENTITY_20261205.md gives an exact
weighted divergence identity:
\[
\nabla\cdot\left(A^2W-\frac12W\,\operatorname{tr}(A^2)\right)
=\operatorname{tr}(A^3),\qquad A=\nabla W.
\]
For \(w_\alpha=|y|^{-\alpha}\), it yields
\[
\mathcal C_\alpha+\frac34\mathcal T_\alpha
=\alpha\mathcal F_\alpha,
\]
with an explicit tail-flux bound
\[
|\alpha\mathcal F_\alpha|
\leq\frac{3\alpha}{2}C_W\mathcal H_\alpha,\qquad
\mathcal H_\alpha=\overline{\int w_\alpha |y|^{-2}|A|_F^2\,dy}.
\]
Combining with weighted enstrophy gives a cubic-strain lower bound, but
with the unresolved error moment \(\mathcal H_\alpha\). The exact
Betchov decomposition and flux divergence were checked symbolically on
rational polynomial examples. The next step is to control \(\mathcal H_\alpha\)
without losing the positive weighted enstrophy contribution.

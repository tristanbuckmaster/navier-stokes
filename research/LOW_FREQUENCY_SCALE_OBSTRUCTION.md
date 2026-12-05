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

## 4. Consequence for the current moment hierarchy

The inequality
\[
Y_*\ge \frac{3^{5/4}\pi}{2}\nu(A/B)^{3/4}
\]
at $q=2$ is correct under the stated averaged identity and smoothness/decay assumptions. The scaling family shows why it is not yet a uniform positive lower bound. The next mathematical task is not to optimize another scalar moment: it is to derive a profile-equation estimate that controls low-frequency concentration or otherwise links $A$ and $B$.

## 5. Scope and evidence classification

- **Proved:** the dilation identities and failure of a whole-space Poincaré-type gradient/Laplacian gap.
- **Not proved:** that a solution of the similarity-profile PDE can realize this low-frequency family.
- **Not proved:** existence or nonexistence of a recurrent profile.
- **Not proved:** finite-time blow-up.

This note is an obstruction map for the next profile-equation analysis, not evidence of a singular solution.

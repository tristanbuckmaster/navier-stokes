# Homogeneous-\dot H^1 tracking implies finite-time gradient blowup

**Date:** 2026-12-05
**Branch:** `research/dot-h1-tracking-blowup-20261205`
**Status:** exact conditional lemma; no profile or numerical certificate is constructed here.

## 1. Similarity variables and exact scaling

Let \(T>0\), \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt{\tau}\), and write
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U(s,y)=W(s,y)+E(s,y).
\]
Here \(u\) is the physical velocity and the viscosity is a fixed positive constant.

The chain rule gives
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y).
\]
Since \(dx=\tau^{3/2}dy\) in three dimensions,
\[
\boxed{\|\nabla_xu(t)\|_{L^2(\mathbb R^3)}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(\mathbb R^3)}.}
\]
This identity requires only \(\nabla_yU(s)\in L^2\). It does not require \(U(s)\in L^2\), which is important for a profile with a \(1/|y|\) velocity tail.

For a fixed similarity ball \(B_R\), the corresponding local identity is
\[
\|\nabla_xu(t)\|_{L^2(B_{R\sqrt{\tau}})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_R)}.
\]

## 2. The \(\dot H^1\)-tracking lemma

**Lemma (global homogeneous-Sobolev tracking).** Suppose \(u\) is a classical unforced Navier–Stokes solution on \([t_0,T)\), represented in similarity variables by \(U=W+E\). Assume:
1. \(\nabla_yE(s)\in L^2(\mathbb R^3)\) for all sufficiently large \(s\), and
   \[
   \|\nabla_yE(s)\|_2\longrightarrow0\quad(s\to\infty);
   \]
2. there are \(c_0>0\) and \(s_n\to\infty\) such that
   \[
   \|\nabla_yW(s_n)\|_2\ge c_0.
   \]

Then, for all sufficiently large \(n\), with \(t_n=T-Te^{-s_n}\),
\[
\boxed{\|\nabla_xu(t_n)\|_2
\ge \frac{c_0}{2}(T-t_n)^{-1/4}\longrightarrow\infty.}
\]
In particular, the solution cannot have a continuation through \(T\) that is locally bounded in \(\dot H^1\).

**Proof.** The reverse triangle inequality in \(L^2\) gives
\[
\|\nabla_yU(s_n)\|_2
\ge \|\nabla_yW(s_n)\|_2-\|\nabla_yE(s_n)\|_2.
\]
For sufficiently large \(n\), the second term is at most \(c_0/2\), so
\(\|\nabla_yU(s_n)\|_2\ge c_0/2\). Apply the exact scaling identity above. Since \(s_n\to\infty\), \(\tau_n=Te^{-s_n}\to0\), proving the claim. \(\square\)

## 3. Discrete self-similarity supplies the recurrent lower bound

Suppose the profile is periodic up to a fixed orthogonal isometry:
\[
W(s+P,y)=R\,W(s,R^{-1}y),\qquad R^\mathsf TR=I.
\]
Differentiating in \(y\) gives
\[
\nabla W(s+P,y)=R\,(\nabla W)(s,R^{-1}y)\,R^{-1}.
\]
The Frobenius norm is invariant under orthogonal conjugation and \(R\) preserves Lebesgue measure. Hence
\[
\|\nabla W(s+P)\|_2=\|\nabla W(s)\|_2.
\]

If \(W\) is nonzero and has spatial decay \(W(s,y)\to0\) as \(|y|\to\infty\), choose a phase \(s_*\) at which \(W(s_*,\cdot)\) is not identically zero. Its gradient cannot vanish identically: otherwise smoothness would make \(W(s_*,\cdot)\) spatially constant, and decay would force it to be zero. If the profile's derivative decay gives \(\nabla W(s_*)\in L^2\), then
\[
c_0:=\|\nabla W(s_*)\|_2>0.
\]
Taking \(s_n=s_*+nP\) supplies the sequence in the lemma. Thus global \(\dot H^1\)-tracking of any such nonzero recurrent profile is enough to force a finite-time \(\dot H^1\) singularity.

This argument works for orientation-preserving or orientation-reversing orthogonal isometries. It uses only norm invariance, not a pointwise fixed point of the rotation.

## 4. Rate information and finite dissipation

If \(\sup_{s\ge s_0}\|\nabla W(s)\|_2<\infty\) and
\(\|\nabla E(s)\|_2\to0\), the same scaling identity gives
\[
\|\nabla u(t)\|_2=O((T-t)^{-1/4}).
\]
The lemma gives a matching lower bound along a sequence. A two-sided bound for every sufficiently late time follows under the stronger condition
\[
\inf_{s\ge s_0}\|\nabla W(s)\|_2>0.
\]
The latter condition should not be silently inferred from nonzero profile data. Under the additional hypotheses of `DSS_GRADIENT_ENERGY_ZERO_SLICE_RIGIDITY.md`—in particular the subleading-tail Laplacian bound and canonical pressure—the gradient-energy identity proves this uniform positive minimum for a nonzero relatively DSS profile.

The squared gradient rate is compatible with finite total dissipation:
\[
\int_{t_0}^{T}(T-t)^{-1/2}\,dt<\infty.
\]
More precisely, \(dt=\tau\,ds\), so a uniform bound on
\(\|\nabla U(s)\|_2\) makes
\[
\int_{t_0}^{T}\|\nabla u(t)\|_2^2\,dt
=\int_{s_0}^{\infty}T^{1/2}e^{-s/2}\|\nabla U(s)\|_2^2\,ds
\]
finite. Thus \(\dot H^1\) blowup at the \((T-t)^{-1/4}\) rate does not contradict the energy inequality.

## 5. Why this is weaker than pointwise tracking

A separate \(C^1_{\mathrm{loc}}\)-tracking argument can imply
\(\|\nabla u(t_n)\|_\infty\gtrsim(T-t_n)^{-1}\). That conclusion is stronger, but it requires local pointwise control of \(\nabla E\).

The present lemma needs only
\[
\|\nabla E(s)\|_{L^2(\mathbb R^3)}\to0.
\]
It therefore isolates the weakest natural tracking input for the global gradient-norm blowup claimed in the paper. It does not imply an \(L^\infty\) gradient blowup rate or divergence of the Beale–Kato–Majda integral; those require additional information.

## 6. Relation to the Alpöge–Buckmaster paper and formalization

The repository's `lean/README.md` distinguishes the paper's Theorem 1.1 from the formal `BreakdownOnSpace` statement. The paper claims a solution smooth up to a finite time, a \((T-t)^{-1/4}\) gradient rate, and convergence to the profile in similarity variables. The formal statement instead excludes a global smooth bounded-energy continuation; it does not encode the rate or the profile-convergence conclusion.

Before applying this lemma to the paper, check the exact norm in which its stability theorem proves convergence. If the paper supplies global \(\dot H^1\) convergence of \(U-W\), the lemma gives the lower gradient blowup bound directly. If it supplies only a weaker topology, an additional regularity or compactness argument is required. Do not replace that check with the phrase "converges to the profile."

## 7. Proof-audit obligations

1. Verify that the physical solution really has the stated similarity representation for all sufficiently late times.
2. Verify that the tracking error tends to zero in global \(\dot H^1\), not merely in \(L^2_{\mathrm{loc}}\), weak \(L^2\), or a negative-order norm.
3. Verify \(\nabla W(s)\in L^2(\mathbb R^3)\) from the actual profile decay, uniformly over the recurrent phases used.
4. Verify the DSS relation uses an orthogonal isometry and the derivative transforms by orthogonal conjugation.
5. Verify the physical equation is exactly unforced and that the initial data satisfy the required smoothness, divergence-free and finite-energy conditions.
6. Keep certificate existence, exact profile regularity, stability, localization and the physical blowup conclusion as separate proof gates.

**Conclusion.** This is a conditional implication from global \(\dot H^1\)-tracking to finite-time gradient blowup. It removes the unnecessary \(C^1_{\mathrm{loc}}\) hypothesis for that conclusion. It neither constructs the profile nor verifies the missing numerical certificate, and it is not an independent proof of the Navier–Stokes blowup claim.


## 8. Sobolev consequence: global L6 velocity blowup

The same global homogeneous-\dot H^1 tracking hypothesis yields a second norm conclusion, without requiring \(W\in L^2\).

Use the homogeneous Sobolev inequality in three dimensions,
\[
\|F\|_{L^6(\mathbb R^3)}\le C_S\|\nabla F\|_{L^2(\mathbb R^3)},
\]
for the canonical decaying representative of \(\dot H^1\). Thus
\[
\|E(s)\|_6\le C_S\|\nabla E(s)\|_2\longrightarrow0.
\]
If the recurrent profile phase \(s_*\) is nonzero and \(W(s_*)\in\dot H^1\), then its \(L^6\) norm is finite and strictly positive. Orthogonal DSS recurrence preserves this norm, so with \(s_n=s_*+nP\),
\[
\|W(s_n)\|_6=\|W(s_*)\|_6=:m_6>0.
\]
The reverse triangle inequality gives \(\|U(s_n)\|_6\ge m_6/2\) for all sufficiently large \(n\). Since
\[
\|u(t)\|_6=\tau^{-1/2+3/(2\cdot6)}\|U(s)\|_6
=\tau^{-1/4}\|U(s)\|_6,
\]
we obtain
\[
\boxed{\|u(t_n)\|_6\ge (m_6/2)(T-t_n)^{-1/4}\to\infty.}
\]

This is a genuine global-norm consequence of homogeneous-\dot H^1 tracking. It does **not** imply an \(L^3\) bound or contradict the Escauriaza–Seregin–Šverák endpoint theorem: \(L^6\) is not the critical velocity space. In particular, do not infer that the profile is in \(L^3\) from its \(\dot H^1\) membership.

The new conclusion uses the same global tracking assumption as the gradient lemma and the standard Sobolev embedding; it adds no independent profile construction. The canonical representative and the global \(\dot H^1\) convergence must be checked in the actual stability theorem.

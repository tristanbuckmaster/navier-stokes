# Self-similar tracking implies finite-time singularity

**Research branch:** NS-01 / NS-05 — unforced blowup proof reconstruction and discrete self-similarity  
**Date:** 2026-12-05  
**Status:** conditional lemma proved; paper-specific tracking hypotheses still require line-by-line verification.

## 1. Similarity variables and exact scaling

Let \(T>0\), \(\tau=T-t\),

\[
s=-\log(\tau/T),\qquad y=x/\sqrt{\tau},\qquad
u(t,x)=\tau^{-1/2}U(s,y).
\]

(Here \(\nu\) denotes the velocity field in this note only; the physical viscosity remains the fixed positive constant in the Navier–Stokes equation.) Then

\[
\nabla_x u(t,x)=\tau^{-1}\nabla_y U(s,y),\qquad
\omega(t,x)=\nabla_x\times u=\tau^{-1}(\nabla_y\times U)(s,y).
\]

For every fixed \(R>0\) and finite \(p\), the change of variables \(x=\sqrt\tau y\) gives the local similarity-scale identities

\[
\|u(t)\|_{L^p(B_{R\sqrt\tau})}
=\tau^{-1/2+3/(2p)}\|U(s)\|_{L^p(B_R)},
\]

\[
\|\nabla u(t)\|_{L^p(B_{R\sqrt\tau})}
=\tau^{-1+3/(2p)}\|\nabla_y U(s)\|_{L^p(B_R)}.
\]

For the global gradient norm, provided \(\nabla_y U(s)\in L^2(\mathbb R^3)\),

\[
\boxed{\|\nabla u(t)\|_2=\tau^{-1/4}\|\nabla_y U(s)\|_2.}
\]

These are identities, not estimates. The local formulas only involve a fixed similarity ball and do not assume that the unlocalized profile is globally in \(L^2\).

## 2. Tracking-to-blowup lemma

**Lemma.** Let \(K\subset\mathbb R^3\) be compact. Suppose a classical solution on \([t_0,T)\) can be written in similarity variables as

\[
U(s,y)=W(s,y)+E(s,y),\qquad s=-\log((T-t)/T),
\]

and suppose

1. \(\|\nabla_y E(s)\|_{L^\infty(K)}\to0\) as \(s\to\infty\);
2. there are \(c_0>0\), times \(s_n\to\infty\), and points \(y_n\in K\) such that \(|\nabla_y W(s_n,y_n)|\ge c_0\).

Then the physical solution cannot extend as a \(C^1\) velocity field through time \(T\). More precisely, with \(t_n=T-Te^{-s_n}\),

\[
\|\nabla_x u(t_n)\|_{L^\infty(B_{R\sqrt{T-t_n}})}
\ge \frac{c_0}{2(T-t_n)}\longrightarrow\infty
\]

for any fixed \(R\) with \(K\subset B_R\), once \(n\) is sufficiently large.

**Proof.** At \((s_n,y_n)\),

\[
|\nabla_y U(s_n,y_n)|\ge |\nabla_y W(s_n,y_n)|-\|\nabla_y E(s_n)\|_{L^\infty(K)}\ge c_0/2
\]

for large \(n\). The exact scaling identity \(\nabla_xu=\tau^{-1}\nabla_yU\) gives the lower bound. A \(C^1\) extension would make \(\|\nabla u(t)\|_\infty\) bounded near \(T\), a contradiction. \(\square\)

A sufficient recurrent-profile hypothesis is that \(W\) is periodic in \(s\), up to a fixed spatial rotation, and has nonzero gradient at some phase and point. The rotation preserves the matrix norm, so the supremum of \(|\nabla W|\) on a rotation-invariant compact region repeats each period. The actual proof must still establish that the perturbation error is small in \(C^1(K)\), not merely in a weaker norm.

## 3. Vorticity version and the Beale–Kato–Majda integral

Assume in addition that

\[
U=W+E,\qquad \|\nabla_y\times E(s)\|_{L^\infty(K)}\to0,
\]

and set

\[
g(s)=\|\nabla_y\times W(s)\|_{L^\infty(K)}.
\]

Then

\[
\|\omega(t)\|_\infty\ge \tau^{-1}\big(g(s)-o(1)\big).
\]

Since \(dt=\tau\,ds\),

\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt
\ge \int_{s_0}^{\infty}\big(g(s)-o(1)\big)\,ds.
\]

If \(W\) is discretely self-similar with period \(S\) up to rotation and

\[
\int_{s_0}^{s_0+S}g(s)\,ds>0,
\]

then the right-hand side diverges by summing the positive contribution over successive periods, provided the tracking error tends to zero uniformly over those periods. This is the precise condition needed to obtain divergence of the Beale–Kato–Majda time integral from the recurrent profile. A lower bound only along a sparse sequence of times is sufficient for \(\|\nabla u(t_n)\|_\infty\to\infty\), but by itself is **not** sufficient to prove divergence of the time integral.

## 4. Compatibility with finite energy and the claimed \(L^2\)-gradient rate

For \(p=2\), the local similarity-scale gradient identity gives

\[
\|\nabla u(t)\|_{L^2(B_{R\sqrt\tau})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_R)}.
\]

If the rescaled gradient norm has a nonzero finite limit or is bounded above and below by positive constants, the physical gradient has the characteristic \(\tau^{-1/4}\) growth. Its square behaves like \(\tau^{-1/2}\), which is time-integrable:

\[
\int_{t_0}^{T}(T-t)^{-1/2}\,dt<\infty.
\]

Thus this gradient blowup rate is compatible with finite total viscous dissipation and the energy inequality. It is not a contradiction to the Leray energy bound.

The local velocity scaling is

\[
\|u(t)\|_{L^p(B_{R\sqrt\tau})}
=\tau^{-1/2+3/(2p)}\|U(s)\|_{L^p(B_R)}.
\]

In particular, the local \(L^3\) scaling is invariant, while local \(L^p\) norms for \(p>3\) have a negative power of \(\tau\). These are local statements on a shrinking physical ball. They do not assert a global \(L^3\) or \(L^p\) bound for a profile with a \(1/|y|\) tail.

## 5. Exact obligations for the Alpöge–Buckmaster localization step

To turn a recurrent singular profile into a smooth-data blowup theorem, the localization/perturbation argument must provide enough control to invoke an implication above. Record the exact norm and rate for each item:

1. **Profile nondegeneracy:** establish a fixed positive lower bound for \(\|\nabla W(s)\|_{L^\infty(K)}\) (or for the vorticity norm if using BKM) on every relevant similarity period.
2. **Perturbation control:** establish \(\|\nabla E(s)\|_{L^\infty(K)}\to0\), or a stronger Sobolev estimate that implies it by a valid embedding. In three dimensions, an \(H^2\) bound alone does not embed into \(W^{1,\infty}\); do not infer pointwise gradient control from it.
3. **Period uniformity:** if using the BKM integral, the error must be controlled over whole similarity periods, not just along a sequence.
4. **Physical solution identity:** verify that the reconstructed physical solution really has the stated similarity decomposition on the fixed compact set as \(t\uparrow T\).
5. **Smooth initial data:** verify the localization and finite-dimensional correction preserve the required smoothness, divergence-free condition, and finite-energy initial datum.
6. **No forcing:** for the primary A/B target, verify that the final physical equation has exactly zero forcing; do not substitute the forced C/D construction.

## 6. Status

The scaling identities and conditional tracking lemma are proved here. They clarify what estimates would turn the recurrent profile into an actual singularity and explain why the \(\tau^{-1/4}\) gradient rate is compatible with finite dissipation. They do not establish that the published localization theorem supplies the required \(C^1\) tracking, nor do they independently validate the missing numerical certificate. Those remain explicit proof-audit tasks.

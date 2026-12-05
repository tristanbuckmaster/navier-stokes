# A tracking criterion that turns a recurrent similarity profile into blow-up

**Date:** 2026-12-05  
**Research target:** unforced 3D incompressible Navier–Stokes, smooth-data blow-up  
**Status:** conditional lemma proved; application-specific tracking estimates remain to be verified.

## 1. Similarity variables and exact scaling

Let \(T>0\), \(\tau=T-t\), and
\[
s=-\log(\tau/T),\qquad y=x/\sqrt{\tau},\qquad
u(t,x)=\tau^{-1/2}U(s,y).
\]
The physical viscosity is a fixed constant \(\nu>0\). Direct differentiation gives
\[
\nabla_xu(t,x)=\tau^{-1}\nabla_yU(s,y),\qquad
\omega(t,x)=\tau^{-1}(\nabla_y\times U)(s,y).
\]
For a fixed \(R>0\), compactly supported or locally integrable profiles, and finite \(p\),
\[
\|u(t)\|_{L^p(B_{R\sqrt\tau})}
=\tau^{-1/2+3/(2p)}\|U(s)\|_{L^p(B_R)},
\]
\[
\|\nabla u(t)\|_{L^p(B_{R\sqrt\tau})}
=\tau^{-1+3/(2p)}\|\nabla_yU(s)\|_{L^p(B_R)}.
\]
If additionally \(\nabla_yU(s)\in L^2(\mathbb R^3)\), then
\[
\boxed{\|\nabla u(t)\|_2=\tau^{-1/4}\|\nabla_yU(s)\|_2.}
\]
These are change-of-variable identities, not estimates. The local identities do not assume global \(L^2\) integrability of \(U\).

## 2. Tracking-to-singularity lemma

**Lemma.** Let \(K\subset\mathbb R^3\) be compact, let \(R>0\) satisfy \(K\subset B_R\), and suppose a classical solution on \([t_0,T)\) has similarity representation
\[
U(s,y)=W(s,y)+E(s,y),\qquad s=-\log((T-t)/T).
\]
Assume:

1. \(\|\nabla_yE(s)\|_{L^\infty(K)}\to0\) as \(s\to\infty\);
2. there are \(c_0>0\), times \(s_n\to\infty\), and points \(y_n\in K\) with
   \[
   |\nabla_yW(s_n,y_n)|_F\ge c_0.
   \]

Then, for all sufficiently large \(n\), with \(t_n=T-Te^{-s_n}\),
\[
\|\nabla_xu(t_n)\|_{L^\infty(B_{R\sqrt{T-t_n}})}
\ge \frac{c_0}{2(T-t_n)}\longrightarrow\infty.
\]
Consequently the velocity cannot have a \(C^1\) extension to a spacetime neighborhood of \((T,0)\).

**Proof.** At \((s_n,y_n)\),
\[
|\nabla_yU(s_n,y_n)|_F
\ge |\nabla_yW(s_n,y_n)|_F
-\|\nabla_yE(s_n)\|_{L^\infty(K)}
\ge c_0/2
\]
for large \(n\). Since \(x_n=\sqrt{T-t_n}\,y_n\) belongs to \(B_{R\sqrt{T-t_n}}\), the exact scaling identity gives the displayed lower bound. Classical regularity makes the pointwise lower bound a lower bound for the essential supremum. Since \(x_n\to0\), a \(C^1\) extension near \((T,0)\) would bound the gradient there, a contradiction. \(\square\)

A sufficient source of condition 2 is a discretely self-similar profile that is periodic in \(s\), up to a fixed spatial rotation, and has nonzero gradient at some phase and point. The rotation preserves the Frobenius norm; on a rotation-invariant compact set, the supremum of \(|\nabla W|_F\) repeats each period.

## 3. Vorticity and the Beale–Kato–Majda continuation criterion

Suppose instead that
\[
\|\nabla_y\times E(s)\|_{L^\infty(K)}\to0,\qquad
g(s)=\|\nabla_y\times W(s)\|_{L^\infty(K)}.
\]
Then
\[
\|\omega(t)\|_\infty
\ge (T-t)^{-1}\big(g(s)-\epsilon(s)\big),\qquad
\epsilon(s)=\|\nabla_y\times E(s)\|_{L^\infty(K)}.
\]
Because \(dt=(T-t)\,ds\),
\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt
\ge \int_{s_0}^{\infty}\big(g(s)-\epsilon(s)\big)\,ds.
\]
Assume \(g\) is periodic with period \(S>0\) (as follows from discrete self-similarity up to rotation on rotation-invariant \(K\)) and
\[
G_0=\int_{s_0}^{s_0+S}g(s)\,ds>0.
\]
Since \(\epsilon(s)\to0\), for all sufficiently large integers \(n\),
\[
\sup_{s\in[s_0+nS,s_0+(n+1)S]}\epsilon(s)\le G_0/(2S).
\]
Each such period therefore contributes at least \(G_0/2\) to the last integral. Summing over periods proves
\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt=\infty.
\]
The Beale–Kato–Majda continuation criterion then rules out a smooth extension through \(T\).

A lower bound only along a sparse sequence of times proves gradient blow-up via Section 2, but does **not** by itself prove divergence of the BKM time integral. The period-integrated nondegeneracy above is the additional requirement.

## 4. Compatibility with finite energy and the claimed gradient rate

For \(p=2\), the local identity gives
\[
\|\nabla u(t)\|_{L^2(B_{R\sqrt\tau})}
=\tau^{-1/4}\|\nabla_yU(s)\|_{L^2(B_R)}.
\]
If the rescaled local gradient norm stays bounded above and below by positive constants, its physical counterpart grows like \(\tau^{-1/4}\). Its square grows like \(\tau^{-1/2}\), and
\[
\int_{t_0}^{T}(T-t)^{-1/2}\,dt<\infty.
\]
Thus this rate is compatible with finite integrated viscous dissipation; it is not contradicted by the Leray energy inequality. The statement is local and does not assert global \(L^2\) integrability of the profile.

The local velocity scaling is invariant at \(p=3\). For \(p>3\), the local \(L^p\) norm has a negative power of \(T-t\). These are shrinking-ball statements, not global bounds for a profile with a \(1/|y|\) tail.

## 5. Exact obligations in an application to a proposed DSS profile

To apply this lemma to a constructed profile, the localization/perturbation argument must establish:

1. **Profile nondegeneracy:** a fixed positive lower bound for \(\|\nabla W(s)\|_{L^\infty(K)}\) along a sequence, or positive vorticity mass over every similarity period.
2. **Strong perturbation tracking:** \(\|\nabla E(s)\|_{L^\infty(K)}\to0\), or a stronger norm with a valid embedding into \(W^{1,\infty}(K)\). In three dimensions, \(H^2\) alone does not embed into \(W^{1,\infty}\).
3. **Period control for BKM:** the vorticity tracking error tends to zero uniformly on the tail of similarity time, and the recurrent profile has positive vorticity supremum integral per period.
4. **Physical reconstruction:** the reconstructed field is an exact solution of the original PDE on the claimed interval, with the similarity decomposition on the fixed compact set.
5. **Admissible initial data:** localization/correction preserves smoothness, divergence-freeness, and finite energy.
6. **Unforced target:** the final equation has exactly zero forcing. A forced construction is a different theorem class.

## 6. Scope

The scaling identities and the conditional tracking lemma are proved here. They isolate a sufficient, transparent bridge from a recurrent similarity profile to physical gradient blow-up, and separately identify the stronger period-integrated condition needed for the BKM route. They do **not** show that any published localization theorem supplies the required \(C^1(K)\) tracking, do not validate a numerical profile certificate, and do not construct an unforced blow-up solution. Those remain open proof obligations.

# NS-07-S42 — Distributional velocity convergence transfers local curl weakly in L2

- **Date:** 2026-12-07
- **Parent:** NS-07 — smooth finite-energy initial-data reconstruction
- **Task:** NS-07-S42
- **Base:** d4e4cc281f44940605fd8f547c0077a91be75665
- **Evidence:** R1 conditional functional-analytic theorem; R2 exact-rational model/scaling regression
**Scope:** A strictly weaker compactness hypothesis for the conditional profile-to-BKM transfer. This is not a Navier–Stokes trajectory construction.

## 1. Main theorem: distributional-to-weak-curl compactness

Let \(I\subset\mathbb R\) be a bounded interval, \(K\subset\mathbb R^3\) a bounded open set, and \(Q=I\times K\). Let \(V_n,W\in\mathcal D'(Q;\mathbb R^3)\). Suppose
\[
V_n\longrightarrow W\quad\text{in }\mathcal D'(Q;\mathbb R^3)
\]
and
\[
\sup_n\|\nabla_y\times V_n\|_{L^2(Q)}<\infty,
\tag{1}
\]
where each distributional curl is represented by an \(L^2(Q)\) function. Then
\[
\nabla_y\times W\in L^2(Q),\qquad
\nabla_y\times V_n\rightharpoonup\nabla_y\times W
\quad\text{weakly in }L^2(Q).
\tag{2}
\]

No \(L^2\) bound on \(V_n\), no weak \(L^2\) convergence of \(V_n\), and no divergence-free hypothesis are needed for this implication.

**Proof.** By (1), the curls are bounded in the reflexive Hilbert space \(L^2(Q)\). Every subsequence therefore has a further subsequence converging weakly in \(L^2(Q)\), say
\[
\nabla_y\times V_{n_j}\rightharpoonup C.
\]
For every \(\Phi\in C_c^\infty(Q;\mathbb R^3)\), distributional differentiation and the definition of curl give
\[
\langle C,\Phi\rangle
=\lim_j\langle\nabla_y\times V_{n_j},\Phi\rangle
=\lim_j\langle V_{n_j},\nabla_y\times\Phi\rangle
=\langle W,\nabla_y\times\Phi\rangle
=\langle\nabla_y\times W,\Phi\rangle.
\]
Thus \(C=\nabla_y\times W\) as distributions. In particular, the distributional curl of \(W\) is represented by an \(L^2\) function. Every weak cluster point is this same function. A bounded sequence in a reflexive space with a unique weak cluster point converges weakly to that point, proving (2). \(\square\)

The argument is local in space-time: it applies on any fixed bounded cylinder on which the distributional convergence and the uniform curl bound hold.

## 2. Positive block lower bound

Assume additionally
\[
A:=\int_I\|\nabla_y\times W(\tau)\|_{L^2(K)}^2\,d\tau>0,
\qquad
M:=\operatorname*{ess\,sup}_{\tau\in I}
\|\nabla_y\times W(\tau)\|_{L^2(K)}<\infty.
\tag{3}
\]
Weak convergence (2), tested against \(\nabla_y\times W\in L^2(Q)\), gives
\[
\int_Q(\nabla_y\times V_n)\cdot(\nabla_y\times W)
\longrightarrow A.
\]
For each \(n\), Cauchy–Schwarz in space and the definition of \(M\) yield
\[
\left|\int_Q(\nabla_y\times V_n)\cdot(\nabla_y\times W)\right|
\le M\int_I\|\nabla_y\times V_n(\tau)\|_{L^2(K)}\,d\tau.
\]
Consequently,
\[
\boxed{\displaystyle
\liminf_{n\to\infty}\int_I
\|\nabla_y\times V_n(\tau)\|_{L^2(K)}\,d\tau
\ge \frac{A}{M}>0.}
\tag{4}
\]
This uses a bound on the *limiting profile curl* \(M\), not an \(L^\infty_\tau L^2_y\) bound on the approximating curls. The only bound on the approximants is the spacetime \(L^2\) bound (1), which supplies weak compactness.

## 3. Similarity scaling and BKM

Normalize viscosity to one. Let
\[
s=-\log(T-t),\qquad y=x/\sqrt{T-t},\qquad
u(x,t)=(T-t)^{-1/2}U(s,y),
\]
and \(\Omega=\nabla_y\times U\). Then
\[
\omega(x,t)=(T-t)^{-1}\Omega(s,y),\qquad dt=(T-t)\,ds.
\]
For any bounded finite-measure \(K\subset\mathbb R^3\),
\[
\|\omega(t(s))\|_\infty
\ge (T-t)^{-1}|K|^{-1/2}\|\Omega(s)\|_{L^2(K)}.
\]
Thus
\[
\int_{t(s_0)}^{t(s_1)}\|\omega(t)\|_\infty\,dt
\ge |K|^{-1/2}\int_{s_0}^{s_1}\|\Omega(s)\|_{L^2(K)}\,ds.
\tag{5}
\]

Let \(s_n\to\infty\), with \(I_n=[s_n,s_n+L]\) pairwise disjoint, and let \(R_n\in SO(3)\) be alignment rotations. Define
\[
V_n(\tau,y)=R_n^{-1}U(s_n+\tau,R_ny),\qquad 0<\tau<L.
\]
Choose \(K=B_R\), so \(R_nK=K\). Proper rotations preserve the local curl norm. If
\[
V_n\to W\text{ in }\mathcal D'((0,L)\times B_R),
\quad
\sup_n\|\nabla_y\times V_n\|_{L^2((0,L)\times B_R)}<\infty,
\]
and (3) holds for this same \(W\), then (4) and (5) imply
\[
\boxed{\displaystyle
\liminf_{n\to\infty}
\int_{t(s_n)}^{t(s_n+L)}\|\omega(t)\|_\infty\,dt
\ge \frac{A}{M\sqrt{|B_R|}}>0.}
\tag{6}
\]
The physical intervals are disjoint. Summing (6) gives
\[
\int^{T}\|\omega(t)\|_\infty\,dt=\infty.
\]
For a classical unforced Navier–Stokes solution on \([0,T)\), the Beale–Kato–Majda continuation criterion then rules out a smooth continuation through \(T\).

The profile need not be exactly periodic for the compactness lemma. Repeated alignment and convergence to the same nonzero local profile on infinitely many disjoint blocks suffice. If a smooth nonzero divergence-free profile decays at infinity, its curl cannot vanish identically: curl-free and divergence-free imply componentwise harmonicity, and decay plus Liouville gives the zero field. Hence some bounded ball and time interval have \(A>0\).

## 4. Strictness of the weaker convergence hypothesis

Distributional convergence does not imply weak \(L^2\) convergence on an entire open set, even for divergence-free fields with uniformly bounded curl.

On \(B_1\subset\mathbb R^3\), put
\[
h_n(x)=\operatorname{Re}(x_1+i x_2)^n,\qquad G_n=\nabla h_n.
\]
Since \(h_n\) is harmonic, \(\nabla\cdot G_n=0\) and \(\nabla\times G_n=0\). On every compact \(K'\Subset B_1\), with \(r_0=\sup_{K'}\sqrt{x_1^2+x_2^2}<1\),
\[
\|G_n\|_{L^\infty(K')}\le n r_0^{n-1}\longrightarrow0.
\]
Therefore \(G_n\to0\) in \(\mathcal D'(B_1)\). However, direct cylindrical integration gives
\[
\|G_n\|_{L^2(B_1)}^2
=4\pi n^2\int_0^1r^{2n-1}\sqrt{1-r^2}\,dr
=2\pi n^2 B(n,3/2)
\sim \pi^{3/2}\sqrt n\longrightarrow\infty.
\]
For any fixed nonzero \(W\in C_c^\infty(B_1;\mathbb R^3)\) with \(\nabla\cdot W=0\), the fields \(V_n=W+G_n\) are divergence-free, converge to \(W\) distributionally, and satisfy \(\nabla\times V_n=\nabla\times W\), while \(\|V_n\|_{L^2(B_1)}\to\infty\). This is a local function-space example, not a Navier–Stokes trajectory or finite-energy whole-space datum. It proves that the new hypothesis is genuinely weaker than weak \(L^2\) velocity convergence in the local open-set setting.

The curl bound in (1) is essential. On the normalized torus, \(E_n=(0,\sin(nx_1),0)\) is divergence-free and tends distributionally to zero, but \(\|\nabla\times E_n\|_2^2=n^2/2\) is unbounded. The scaled sequence \(n^{-1}E_n\) has uniformly bounded curl and weakly vanishing curl, as predicted by the theorem.

## 5. Relationship to NS-07-S41

NS-07-S41 (PR #1570 at the time of this branch) uses weak \(L^2\) convergence of aligned velocities plus a uniform local spacetime \(L^2\) curl bound. NS-07-S42 replaces the weak \(L^2\) velocity convergence by convergence in \(\mathcal D'\). The proof of the curl compactness step is otherwise the same. This is a strictly weaker functional-analytic input, including for divergence-free sequences, as the harmonic boundary-concentration example shows.

This theorem is self-contained and does not require PR #1570 to merge. It does not assert that the Alpöge–Buckmaster construction supplies distributional aligned-block convergence or the uniform local curl bound.

## 6. Remaining PDE obligations and limitations

The decisive unresolved step is to derive, for one actual unforced finite-energy Navier–Stokes trajectory and infinitely many aligned blocks:

1. Distributional convergence of the rescaled velocities to one nonzero profile on a fixed bounded space-time cylinder.
2. A uniform local spacetime \(L^2\) bound on the rescaled curls on that cylinder.
3. A fixed finite-measure ball on which the limiting profile curl has \(A>0\) and \(M<\infty\).

These must be obtained from the actual perturbation equation with pressure, transport, viscosity, and cutoff/interface terms retained. The lemma does not construct a profile, prove the trajectory convergence, provide the local curl bound, reconstruct smooth finite-energy initial data, or establish blow-up unconditionally.

**Evidence classification:** R1 conditional functional-analytic transfer theorem; R2 exact-rational scaling and model regressions. No numerical certificate, Lean proof, or R5 end-to-end blow-up proof is claimed.

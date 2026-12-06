# NS-07-S21: asymptotically sharp BKM coefficient from strong H1 tracking

**Date:** 2026-12-06
**Task:** NS-07-S21
**Parent:** NS-07-S20, merged in PR #1100
**Base:** c15cb89cc20d7618ccb4b98a3847ac020bae3b77
**Evidence:** R1 — conditional analytic refinement
**Scope:** sharpen the compact-core vorticity lower bound under the same profile and same-trajectory tracking hypotheses as NS-07-S20.

## 1. Result

The NS-07-S20 estimate used strong homogeneous-H1 tracking to obtain a fixed factor \(1/2\) in the local vorticity mass. That factor is convenient but unnecessary in the asymptotic statement.

For every fixed admissible radius \(R\), strong tracking gives the full profile lower bound in the limit:
\[
\liminf_{s\to\infty}
\|\nabla\times U(s)\|_{L^2(B_R)}
\ge m\sqrt{1-\beta(1-r^3)}.
\]

After physical similarity rescaling and optimization over \(R\ge1\), this yields
\[
\boxed{
\liminf_{t\uparrow T}(T-t)\|\omega(t)\|_\infty
\ge
\sqrt{\frac{3m^2}{4\pi}F_{\rm opt}(\beta)}
=2c_{\rm S20}.
}
\]
Here \(c_{\rm S20}\) is the conservative coefficient in NS-07-S20. Thus the asymptotic BKM coefficient doubles, with no new profile assumptions or quantitative tracking rate.

This is conditional on the existence of the exact profile and the same-trajectory strong-H1 tracking theorem. It does not establish either one.

## 2. Hypotheses and notation

Use the notation and hypotheses of NS-07-S20. In particular, \(W(s,y)\) is a smooth divergence-free DSS profile, with
\[
\inf_s\|\nabla W(s)\|_2=m>0,
\]
and uniform decay
\[
|W(s,y)|\le \frac{C_W}{1+|y|},\qquad
|\nabla W(s,y)|\le \frac{C_W}{(1+|y|)^2}.
\]
The Hodge identity gives
\[
\|\nabla\times W(s)\|_2^2=\|\nabla W(s)\|_2^2\ge m^2.
\]
Assume the exact rescaled solution \(U\) satisfies
\[
\|\nabla(U(s)-W(s))\|_2\longrightarrow0
\quad(s\to\infty).
\]
## 3. Exact tracking removes the fixed half-loss

Fix \(R\ge1\), put \(r=R/(1+R)\), and define
\[
q_R:=1-\beta(1-r^3),\qquad
\beta=\frac{8\pi C_W^2}{3m^2}.
\]
Assume \(q_R>0\). The exact radial tail calculation in NS-07-S20 gives, uniformly in \(s\),
\[
\|\nabla\times W(s)\|_{L^2(B_R)}^2\ge m^2q_R.
\]
For \(V=U-W\), the pointwise curl/Frobenius inequality gives
\[
\|\nabla\times V(s)\|_{L^2(B_R)}
\le \|\nabla\times V(s)\|_2
\le \sqrt2\,\|\nabla V(s)\|_2.
\]
The triangle inequality therefore yields
\[
\|\nabla\times U(s)\|_{L^2(B_R)}
\ge m\sqrt{q_R}-\sqrt2\,\|\nabla(U(s)-W(s))\|_2.
\]
Taking the lower limit proves
\[
\boxed{
\liminf_{s\to\infty}\|\nabla\times U(s)\|_{L^2(B_R)}
\ge m\sqrt{q_R}.
}
\]

More quantitatively, for every \(\varepsilon\in(0,1)\), convergence supplies an \(s_\varepsilon(R)\) such that for all \(s\ge s_\varepsilon(R)\),
\[
\|\nabla\times U(s)\|_{L^2(B_R)}
\ge (1-\varepsilon)m\sqrt{q_R}.
\]
No rate of convergence is asserted or needed. The threshold \(s_\varepsilon(R)\) may depend on \(R\) and \(\varepsilon\).

The factor \(1/2\) in NS-07-S20 is recovered by taking \(\varepsilon=1/2\); it is not the limiting coefficient.

## 4. Physical similarity scaling

Let \(\tau=T-t\), \(s=-\log\tau\), and \(y=x/\sqrt{\tau}\), with the standard Type-I rescaling
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
\omega(t,x)=\tau^{-1}(\nabla_y\times U)(s,y).
\]
The similarity ball \(B_R\) corresponds to the physical ball of radius \(R\sqrt{\tau}\), whose volume is
\[
|B_R|\,\tau^{3/2}=\frac{4\pi}{3}R^3\tau^{3/2}.
\]
Consequently,
\[
\tau\|\omega(t)\|_\infty
\ge
\frac{\|\nabla_y\times U(s)\|_{L^2(B_R)}}
{(4\pi/3)^{1/2}R^{3/2}}.
\]
Taking \(t\uparrow T\), equivalently \(s\to\infty\), gives
\[
\liminf_{t\uparrow T}\tau\|\omega(t)\|_\infty
\ge
\sqrt{\frac{3m^2}{4\pi}}\,
\sqrt{q_R}\,R^{-3/2}.
\]
## 5. Optimize and compare constants

Since \(R=r/(1-r)\), the squared radius factor is
\[
q_RR^{-3}
=
[1-\beta(1-r^3)]\frac{(1-r)^3}{r^3}
=:F_\beta(r).
\]
NS-07-S20 proves that the maximum over \(r\in[1/2,1)\) with \(F_\beta(r)>0\) is
\[
F_{\rm opt}(\beta)=
\begin{cases}
1-\dfrac{7\beta}{8},&0<\beta\le16/15,\\[6pt]
\dfrac{(1-r_*)^3}{1+r_*+r_*^2+r_*^3}
=\beta(1-r_*)^4,&\beta\ge16/15,
\end{cases}
\]
where \(r_*=(1-1/\beta)^{1/4}\) in the second case. The second equality follows from
\(1-r_*^4=(1-r_*)(1+r_*+r_*^2+r_*^3)=1/\beta\).

Thus
\[
\boxed{
\liminf_{t\uparrow T}(T-t)\|\omega(t)\|_\infty
\ge
c_{\rm sharp}:=
\sqrt{\frac{3m^2}{4\pi}F_{\rm opt}(\beta)}.
}
\]
NS-07-S20 defined
\[
c_{\rm S20}:=\sqrt{\frac{3m^2}{16\pi}F_{\rm opt}(\beta)},
\]
so \(c_{\rm sharp}=2c_{\rm S20}\).

For every \(\varepsilon\in(0,1)\), the liminf also implies the eventual bound
\[
\|\omega(t)\|_\infty
\ge (1-\varepsilon)c_{\rm sharp}(T-t)^{-1}
\]
for all sufficiently late \(t<T\). This is enough for the BKM contradiction; no explicit convergence modulus is required.

## 6. BKM consequence and exact scope

If the tracked field is an actual smooth unforced Navier-Stokes solution on \([t_0,T)\), the positive lower bound implies
\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt
\ge (1-\varepsilon)c_{\rm sharp}
\int_{t_0}^{T}\frac{dt}{T-t}
=\infty.
\]
By the Beale–Kato–Majda continuation criterion, such a solution cannot remain smooth through \(T\).

This implication is conditional: the exact profile \(W\), its decay and nonzero enstrophy, and the same-trajectory strong-H1 tracking \(U-W\to0\) must first be established. The present result strengthens the consequence of those hypotheses; it does not prove them.

The new coefficient is exactly twice the conservative NS-07-S20 coefficient. Compared with the older fixed-radius coefficient \(c_{\rm old}\), its squared ratio is \(4F_{\rm opt}/F_{\rm old}\). In the high-\(\beta\) regime this ratio is greater than \(36\) and tends to \(36\) as \(\beta\to\infty\); this comparison is not asserted uniformly as a factor \(36\) in the low-\(\beta\) regime.

## 7. Dependencies, evidence, and next obligation

- Depends on NS-07-S20 / PR #1100 for the exact radial tail integral and global radius optimizer.
- Depends on the divergence-free Hodge identity and the stated uniform profile decay.
- Depends critically on same-trajectory strong-H1 tracking; this is still unproved in the parent DSS construction.
- Evidence level: R1 conditional analytic estimate. The companion exact-rational checker validates algebraic constants and tracking-loss ratios only.
- Does not construct a DSS profile, prove stable-manifold persistence, produce an exact finite-energy solution, or establish unconditional blow-up.

**Next mathematical obligation:** prove the same-trajectory strong-H1 tracking estimate from the unforced PDE, or replace it with a weaker solution-to-profile transfer theorem that still supplies the local vorticity lower bound.

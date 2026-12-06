# DSS profile-to-critical-vorticity norm lower bounds

**Status:** conditional corollary of the smooth-profile and tracking hypotheses in Alpöge–Buckmaster Theorem 1.1. This note does not construct the profile, verify the Appendix B certificate, or independently establish the claimed blow-up theorem.

## 1. Inputs and scope

Let \((W,q)\) be a smooth whole-space profile on \(\mathbb R\times\mathbb R^3\), divergence-free and recurrent up to an orthogonal map \(R\in O(3)\):
\[
W(s+S,y)=R W(s,R^{-1}y).
\]
Assume the uniform profile bounds
\[
|W(s,y)|\le C_W(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C_W(1+|y|)^{-2}.
\]
The derivative bound follows from the velocity bound by the interior estimate stated in Remark 1.2 of the paper.

Set
\[
m:=\inf_{s\in\mathbb R}\|\nabla W(s)\|_{L^2(\mathbb R^3)}.
\]
The paper records that \(s\mapsto\|\nabla W(s)\|_2\) is continuous, positive and \(S\)-periodic (Lemma 4.2), hence \(m>0\).

For the whole-space solution in Theorem 1.1, write
\[
u(t,x)=\tau^{-1/2}U(s,y),\quad
\tau=T-t,\quad s=\log(T/\tau),\quad y=x/\sqrt\tau.
\]
The theorem's tracking estimate is
\[
\|\nabla_y(U(s)-W(s))\|_2\le C e^{-\kappa s}
\]
for some \(\kappa>0\). The periodic construction has the corresponding estimate on the expanding similarity ball \(B_{1/(16\sqrt\tau)}\); therefore the fixed-ball argument below applies there once \(\tau\) is sufficiently small.

All conclusions below are conditional on these profile and tracking hypotheses.

## 2. Hodge identity and a uniform compact-core curl floor

For a smooth divergence-free field with the stated decay,
\[
\|\operatorname{curl}W(s)\|_2^2
=\|\nabla W(s)\|_2^2.
\]
Although \(W(s)\) itself need not be in \(L^2\), the identity is justified by applying integration by parts on \(B_L\) and sending \(L\to\infty\): the boundary term is \(O(L^2\cdot L^{-1}\cdot L^{-2})=O(L^{-1})\), hence vanishes.

Pointwise,
\[
|\operatorname{curl}W|^2\le 2|\nabla W|^2.
\]
Consequently, for \(R_0\ge1\),
\[
\begin{aligned}
\int_{|y|>R_0}|\operatorname{curl}W(s,y)|^2\,dy
&\le 8\pi C_W^2\int_{R_0}^{\infty}\frac{r^2}{(1+r)^4}\,dr,\\
\int_{R_0}^{\infty}\frac{r^2}{(1+r)^4}\,dr
&=\frac1{1+R_0}-\frac1{(1+R_0)^2}
  +\frac1{3(1+R_0)^3}
\le\frac1{R_0}.
\end{aligned}
\]
Choose
\[
R_0:=\max\left\{1,\frac{32\pi C_W^2}{m^2}\right\}.
\]
Then the exterior curl energy is at most \(m^2/4\), while the total curl energy is at least \(m^2\). Thus, uniformly in similarity time,
\[
\boxed{
\|\operatorname{curl}W(s)\|_{L^2(B_{R_0})}
\ge \frac{\sqrt3}{2}m.
}
\tag{2.1}
\]

For an entirely rationally checkable radius one may instead take
\[
R_*:=\max\left\{1,\frac{704}{7}\frac{C_W^2}{m^2}\right\},
\]
using \(\pi<22/7\). This is a slightly larger admissible radius and still gives (2.1).

The orthogonal recurrence causes no loss: for \(R\in O(3)\),
\[
\operatorname{curl}\big(RW(R^{-1}y)\big)
=(\det R)R(\operatorname{curl}W)(R^{-1}y),
\]
so the curl magnitude, its ball integrals, and the gradient norm are invariant.

## 3. Transfer to the actual finite-energy solution

Let \(E=U-W\). Since
\[
|\operatorname{curl}E|\le\sqrt2|\nabla E|,
\]
the tracking estimate implies
\[
\|\operatorname{curl}E(s)\|_2
\le\sqrt2 C e^{-\kappa s}.
\]
For all sufficiently large \(s\), this is at most \(\sqrt3m/4\). Combining with (2.1),
\[
\boxed{
\|\operatorname{curl}U(s)\|_{L^2(B_{R_0})}
\ge\frac{\sqrt3}{4}m.
}
\tag{3.1}
\]

For the torus construction, the same conclusion follows because each fixed \(B_{R_0}\) is contained in \(B_{1/(16\sqrt\tau)}\) for sufficiently small \(\tau\), and the theorem supplies the tracking estimate on that expanding ball.

## 4. Physical-scale vorticity concentration

Write \(\Omega=\operatorname{curl}_y U\) and \(\omega=\operatorname{curl}_x u\). The similarity transformation gives
\[
\omega(t,x)=\tau^{-1}\Omega(s,y),\qquad dx=\tau^{3/2}dy.
\]
Therefore (3.1) becomes
\[
\boxed{
\|\omega(t)\|_{L^2(B_{R_0\sqrt\tau})}
\ge\frac{\sqrt3}{4}m\,\tau^{-1/4}.
}
\tag{4.1}
\]
This is a local enstrophy concentration estimate on the natural parabolic length scale.

Since \(|B_{R_0\sqrt\tau}|=|B_{R_0}|\tau^{3/2}\), Hölder's inequality gives, for every \(2\le q<\infty\),
\[
\begin{aligned}
\|\omega(t)\|_{L^q}
&\ge |B_{R_0\sqrt\tau}|^{1/q-1/2}
       \|\omega(t)\|_{L^2(B_{R_0\sqrt\tau})}\\
&\ge c_q\,\tau^{-1+\frac{3}{2q}},
\end{aligned}
\]
where
\[
c_q:=\frac{\sqrt3}{4}m\,|B_{R_0}|^{1/q-1/2}>0.
\]
The same formula at \(q=\infty\), interpreted by the usual \(L^2\)-to-\(L^\infty\) estimate on a finite-measure ball, yields
\[
\boxed{
\|\omega(t)\|_\infty
\ge\frac{3m}{8\sqrt\pi R_0^{3/2}}\frac1{T-t}.
}
\tag{4.2}
\]
The bounds hold for every sufficiently late time, not merely along a subsequence.

## 5. Divergence on the critical vorticity scaling line

For \(2\le q<\infty\), set
\[
p(q):=\frac{2q}{2q-3}.
\]
Then \(2/p+3/q=2\) and
\[
p(q)\left(1-\frac{3}{2q}\right)=1.
\]
The preceding lower bound therefore implies
\[
\boxed{
\int_{t_0}^{T}\|\omega(t)\|_{L^q}^{p(q)}\,dt=\infty
\qquad(2\le q<\infty).
}
\tag{5.1}
\]
At \(q=\infty\), take \(p=1\); (4.2) gives
\[
\int_{t_0}^{T}\|\omega(t)\|_\infty\,dt=\infty,
\]
the Beale–Kato–Majda vorticity continuation integral. In particular, the profile-tracking construction forces divergence throughout the critical vorticity norm line, including \(L^4_tL^2_x\), \(L^2_tL^3_x\), and \(L^1_tL^\infty_x\).

This is a quantitative strengthening of the profile-to-blow-up implication. It is not an independent construction of \(W\), a verification of the numerical certificate, or a substitute for the certificate-to-profile step.

## 6. Evidence boundary and next obligation

The result uses only the smooth profile, its uniform derivative decay, positivity of its periodic \(\dot H^1\) norm, and the tracking estimate in Theorem 1.1. It does not use the missing Appendix B numerical data. The public Lean README also distinguishes the formalized weak-profile statement from the paper's smoothness and approximation steps; those proof-to-formalization obligations remain separate.

Once the certificate and interval verifier are released, the next useful quantitative task is to extract certified values of \(m\) and \(C_W\), turning (4.1)–(5.1) into explicit numerical constants. Until then, \(m\) and \(C_W\) are profile-dependent positive constants, not certified numerical outputs.

## References

- L. Alpöge and T. Buckmaster, *Finite-time blow-up for the Navier–Stokes equations* (20 November 2026), Theorem 1.1, Lemma 4.2, Remark 1.2, and equations (1.3), (1.6), (1.7). Author repository: https://github.com/tristanbuckmaster/navier-stokes.
- J. T. Beale, T. Kato and A. Majda, “Remarks on the breakdown of smooth solutions for the 3-D Euler equations,” *Communications in Mathematical Physics* 94 (1984), 61–66. The endpoint here is the standard Navier–Stokes vorticity continuation integral.
- The upstream repository's `lean/README.md` records the formal theorem correspondence and the distinction between the formalized conditional statements and the unreleased numerical certificate.

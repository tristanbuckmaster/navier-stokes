# NS-07-S38 — Time-dependent observation-window BKM barrier

**Date:** 2026-12-07
**Task:** NS-07-S38 (registered in `research/TASK_LEDGER.json`; PR #1493 open, merge pending)
**Related work:** fixed-observation-set BKM barriers in PR #1428 and PR #1466. This task uses unique ID NS-07-S38; NS-07-S37 is assigned to PR #1485, and NS-07-S29 is assigned to PR #1437.
**Base:** 93cf5469951d71c8195b9d7a3307865b46d77c7c
**Evidence:** R1 analytic inequality; R2 exact-rational algebraic regression
**Scope:** Extends the fixed observation set to arbitrary jointly measurable time-dependent sets with variable positive finite volume. It does not establish the required profile mean for an actual Navier–Stokes trajectory or prove blow-up.

## 1. Theorem: moving observation windows

Let \(\mathcal A\subset[0,\infty)\times\mathbb R^3\) be jointly measurable and write
\[
A_s=\{y\in\mathbb R^3:(s,y)\in\mathcal A\},\qquad
m(s)=|A_s|,\qquad \rho(s)=m(s)^{-1/2}.
\]
Assume \(0<m(s)<\infty\) for almost every \(s\). Let \(U(s),W(s)\) be vector fields, \(E=U-W\in\dot H^1(\mathbb R^3)\) for almost every \(s\), and define
\[
f(s)=\|\nabla\times W(s)\|_{L^2(A_s)},\quad
e(s)=\|\nabla E(s)\|_{L^2(\mathbb R^3)},\quad
b(s)=\|\nabla\times U(s)\|_{L^\infty(\mathbb R^3)}.
\]
Assume the displayed quantities \(\rho f,\rho^2,e^2,b\) are measurable and locally integrable. Then for every \(T>0\),
\[
\boxed{
\int_0^T b(s)\,ds
\ge
\left(
\int_0^T\rho(s)f(s)\,ds
-
\sqrt{
\left(\int_0^T\rho(s)^2\,ds\right)
\left(\int_0^T e(s)^2\,ds\right)}
\right)_+.
}
\tag{1}
\]

The observation set may move, deform, or change volume arbitrarily, subject only to joint measurability and the stated integrability. No boundary regularity or time differentiability of \(A_s\) is required for (1).

## 2. Proof

For almost every \(s\), the finite-measure embedding gives
\[
b(s)\ge m(s)^{-1/2}\|\nabla\times U(s)\|_{L^2(A_s)}.
\]
By \(U=W+E\), the reverse triangle inequality and Plancherel's inequality
\(\|\nabla\times E\|_2\le\|\nabla E\|_2\) imply
\[
\|\nabla\times U(s)\|_{L^2(A_s)}
\ge
\bigl(f(s)-\|\nabla\times E(s)\|_{L^2(A_s)}\bigr)_+
\ge (f(s)-e(s))_+.
\]
Consequently,
\[
b(s)\ge \rho(s)(f(s)-e(s))_+.
\]
Integrating and using \((x)_+\ge x\), followed by Cauchy–Schwarz,
\[
\begin{aligned}
\int_0^T b
&\ge \left(\int_0^T\rho f-\int_0^T\rho e\right)_+\\
&\ge
\left(\int_0^T\rho f
-\sqrt{\int_0^T\rho^2}\sqrt{\int_0^T e^2}\right)_+,
\end{aligned}
\]
which is (1). The proof is pointwise in similarity time; no derivative of the moving-set indicator appears.

## 3. Long-time tracking consequence

For any sequence \(T_n\to\infty\), set
\[
F_n=\frac1{T_n}\int_0^{T_n}\rho f,\qquad
V_n=\frac1{T_n}\int_0^{T_n}\rho^2,\qquad
H_n=\frac1{T_n}\int_0^{T_n}e^2.
\]
Suppose
\[
\alpha:=\liminf_{n\to\infty}F_n>0,
\qquad
\beta:=\limsup_{n\to\infty}V_n\in(0,\infty).
\]
If \(\int_0^\infty b(s)\,ds<\infty\), then
\[
\boxed{\liminf_{n\to\infty}H_n\ge\frac{\alpha^2}{\beta}.}
\tag{2}
\]
Equivalently, if \(\liminf H_n<\alpha^2/\beta\), then the similarity-time BKM integral diverges.

Indeed, divide (1) by \(T_n\):
\[
\frac1{T_n}\int_0^{T_n}b
\ge (F_n-\sqrt{V_nH_n})_+.
\]
Finite total BKM integral makes the left side tend to zero. If \(\liminf H_n<\alpha^2/\beta\), choose \(c<\alpha^2/\beta\) and a subsequence with \(H_n\le c\). Along that subsequence, for every sufficiently small \(\varepsilon>0\), eventually \(F_n\ge\alpha-\varepsilon\) and \(V_n\le\beta+\varepsilon\). Choose \(\varepsilon\) so that \(\alpha-\varepsilon>\sqrt{(\beta+\varepsilon)c}\). The right side is then bounded below by a positive constant, a contradiction.

## 4. Corollaries and relation to the fixed-set barrier

1. **Fixed set.** If \(A_s=A\) and \(a=\liminf_n T_n^{-1}\int_0^{T_n}f>0\), then \(\alpha=a/\sqrt{|A|}\), \(\beta=1/|A|\), and (2) is exactly the fixed-set floor \(\liminf H_n\ge a^2\).

2. **Volume-preserving moving set.** If \(A_s=\Phi_s(A_0)\) with \(|A_s|=m\) almost everywhere, the same \(a^2\) floor holds whenever the long-time mean of \(f(s)\) on the moving window is positive. The map \(\Phi_s\) need not be differentiable for the inequality itself.

3. **Uniformly varying volume.** If \(0<m_-\le m(s)\le m_+<\infty\) and \(a=\liminf_n T_n^{-1}\int_0^{T_n}f>0\), then \(\alpha\ge a/\sqrt{m_+}\) and \(\beta\le1/m_-\). Thus finite BKM integral forces
\[
\liminf_n H_n\ge\frac{m_-}{m_+}a^2.
\]

The moving window is useful when a reference profile is modulated, phase-shifted, or compared on a transported observation region. Importantly, (1) does **not** prove that the weighted mean \(\alpha\) is positive for such a profile. Establishing that profile/trajectory input may still require a transport, phase, or Jacobian estimate; it is separate from the BKM inequality.

## 5. Sharpness and limitations

The Cauchy–Schwarz threshold is sharp at the scalar level: taking \(f(s)=e(s)=c\rho(s)\) gives
\[
\int\rho f=c\int\rho^2
=\sqrt{\left(\int\rho^2\right)\left(\int e^2\right)},
\]
so (1) yields no positive lower bound at equality. The theorem is conditional on the weighted profile mean and finite inverse-volume average. It does not construct \(W\), control \(E\) from the Navier–Stokes perturbation equation, or prove finite-time breakdown.

**Next PDE obligation:** prove a positive weighted long-time local-curl mean and a strict same-trajectory tracking-error bound for an actual unforced solution, retaining the full profile residual, pressure, nonlinear interaction, viscosity, and cutoff/interface terms.

**Classification:** R1 conditional analytic lemma; R2 exact-rational algebraic regression. No blow-up theorem.

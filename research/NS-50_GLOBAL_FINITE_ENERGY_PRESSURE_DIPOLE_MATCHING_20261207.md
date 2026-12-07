# Global pressure dipole matching: core, solenoidal tail, and finite-energy cancellation

Date: 2026-12-07  
Task: NS-50  
Evidence: R1 conditional analytic theorem with exact-rational regression. This is a necessary matching condition, not a Navier–Stokes blow-up result.

## 1. Setting and normalization

Let \(W\in C^2(\mathbb R^3;\mathbb R^3)\) be divergence-free and define
\[
N=(W\cdot\nabla)W=\nabla\cdot(W\otimes W),\qquad F=\nabla\cdot N.
\]
For the canonical decaying solution of \(-\Delta p=F\), define the degree-one coefficients
\[
h_a(r)=\frac{3}{4\pi}\int_{S^2}(a\cdot\omega)F(r\omega)\,d\omega,
\qquad
q_a(r)=\frac{3}{4\pi}\int_{S^2}(a\cdot\omega)p(r\omega)\,d\omega,
\]
for each \(a\in S^2\). Assume local regularity at the origin and
\[
|h_a(r)|\le C r^{-4-\delta},\qquad r\ge R_0,
\]
uniformly in \(a\), for some \(\delta>0\). NS-39 derives this tail condition from a C2 differentiated solenoidal homogeneous expansion; NS-40 propagates it uniformly through a fixed orthogonal relative-DSS twist. These profile hypotheses are conditional and are not proved here for the Alpöge–Buckmaster candidate.

## 2. Exact global Green representation

The degree-one projection commutes with the Laplacian and obeys
\[
-q_a''-\frac2r q_a'+\frac2{r^2}q_a=h_a.
\]
The solution regular at zero and decaying at infinity is
\[
\boxed{q_a(r)=\frac13\left[r^{-2}\int_0^r s^3h_a(s)\,ds
+r\int_r^\infty h_a(s)\,ds\right].}
\]
Thus the global dipole moment
\[
M_a=\int_0^\infty s^3h_a(s)\,ds
\]
converges and
\[
q_a(r)=\frac{M_a}{3r^2}+O(r^{-2-\delta}).
\]
The coefficient depends on the entire source, not just its asymptotic tail:
\[
M_a=\int_0^{R_0}s^3h_a(s)ds+\int_{R_0}^\infty s^3h_a(s)ds.
\]
A local angular inversion cannot set this global harmonic dipole to zero, and a nonzero tail does not by itself imply a nonzero total dipole.

## 3. Stress-flux representation of the global moment

On a finite ball, integration by parts gives
\[
\int_{B_R}x_kF\,dx=\int_{S_R}x_kN\cdot n\,dS-\int_{B_R}N_k\,dx.
\]
If \(W=W_0+R\) outside \(R_0\), with \(W_0=r^{-1}V(\omega)\), \(\nabla\cdot W_0=0\), and \(|\nabla^jR|\le C_jr^{-1-\delta-j}\) for \(j=0,1\), write \(N_0=(W_0\cdot\nabla)W_0=r^{-3}G(\omega)\). The annular tensor-flux identity gives \(\int_{S^2}G\,d\omega=0\). Hence the logarithmic annular integral of \(N_0\) cancels exactly, while \(N-N_0=O(r^{-3-\delta})\) is integrable. The spherical-cutoff moment exists and equals
\[
\boxed{D=\int_{S^2}\omega\,(G\cdot\omega)\,d\omega
-\int_{B_{R_0}}N\,dx
-\int_{|x|>R_0}(N-N_0)\,dx,}
\]
with \(a\cdot D=(4\pi/3)M_a\). The canonical pressure dipole vector is \(D/(4\pi)\). The leading boundary flux, core stress, and integrable tail correction are all visible in this identity. Absolute convergence of \(\int xF\) is not asserted from the leading homogeneous decay alone; the degree-one angular cancellation is essential.

## 4. Finite-energy zero-dipole theorem

Now suppose the velocity is finite-energy, \(u\in L^2(\mathbb R^3)\), divergence-free, and
\[
T_{ij}=u_i u_j\in L^1(\mathbb R^3),\qquad F=\partial_i\partial_jT_{ij}
\]
in distributions. Assume the degree-one coefficient is represented by a locally integrable function with
\[
\int_0^\infty r^3|h_a(r)|dr<\infty.
\]
Then
\[
\boxed{M_a=\int_0^\infty r^3h_a(r)dr=0.}
\]

**Proof.** Choose a smooth radial cutoff \(\chi\), equal to one on \([0,1]\), zero on \([2,\infty)\), and set \(\varphi_R(x)=(a\cdot x)\chi(|x|/R)\). Since the Hessian of the linear function vanishes, the product rule gives \(\|D^2\varphi_R\|_\infty\le C_\chi/R\). Therefore
\[
|\langle F,\varphi_R\rangle|
=\left|\int T_{ij}\partial_i\partial_j\varphi_Rdx\right|
\le C_\chi R^{-1}\|T\|_1\to0.
\]
Radiality of the cutoff also gives
\[
\langle F,\varphi_R\rangle=\frac{4\pi}{3}\int_0^\infty r^3\chi(r/R)h_a(r)dr.
\]
Dominated convergence using the weighted absolute-integrability hypothesis yields \((4\pi/3)M_a=0\). This proves the claim.

Combining this with the Green formula gives
\[
\boxed{q_a(r)=O(r^{-2-\delta})}
\]
for finite-energy realizations satisfying the stated C2 source-tail bound. The global \(r^{-2}\) degree-one pressure dipole is absent.

## 5. Quantitative matching debt for a DSS profile

Let \(h_a^{prof}\) be the source coefficient of a candidate infinite-energy DSS profile, and suppose a finite-energy realization agrees with it on \(0<r<R\). The finite-energy theorem forces
\[
\int_R^\infty r^3h_a^{phys}(r)dr=-\int_0^Rr^3h_a^{prof}(r)dr.
\]
Therefore
\[
\boxed{\int_R^\infty r^3|h_a^{phys}(r)|dr
\ge\left|\int_0^Rr^3h_a^{prof}(r)dr\right|.}
\]
If the physical source only approximates the profile on the core with weighted-moment mismatch at most \(\varepsilon_R\), subtract \(\varepsilon_R\) from the right-hand side. This is a quantitative necessary condition for the finite-energy gluing route: the outer transition must pay the opposite moment. It does not prove the PDE can realize that payment.

## 6. Exact-rational regressions

1. For \(h=r\) on \([0,1]\) and \(h=r^{-5}\) on \([1,\infty)\), the core contributes \(1/5\), the tail contributes \(1\), and \(M=6/5\). The pressure coefficient is \(M/3=2/5\), not the tail-only value \(1/3\).
2. For \(h=r\) on \([0,1]\), \(h=r^{-5}\) on \([1,2]\), \(h=-14/325\) on \([2,3]\), and zero beyond 3, the inner moment is \(7/10\) and the outer shell is \(-7/10\). The total moment is zero.
3. For \(h=-5r\) on \([0,1]\) and \(h=r^{-5}\) on \([1,\infty)\), the core cancels the same nonzero exterior tail exactly.

These are scalar source models, not asserted to arise from smooth Navier–Stokes velocity fields. They verify the moment algebra and the matching lower bound only.

## 7. Dependencies and limitations

- NS-39: conditional C2 solenoidal-tail estimate for the degree-one pressure-source remainder.
- NS-40: phase-uniform propagation of that estimate under an orthogonal relative-DSS twist.
- The global Green representation requires the canonical whole-space pressure normalization and regularity at the origin.
- The finite-energy zero-moment theorem additionally requires the radial weighted absolute integrability of the degree-one source coefficient.
- The actual candidate's C2 tail, partial core moment, outer matching mechanism, certificate correspondence, profile existence, stability, and finite-time blow-up remain unproved.

## Validation

Run `python3 research/test_ns50_global_finite_energy_pressure_dipole.py -v`. The checker uses exact fractions for all displayed core, tail, shell, cancellation, and matching-budget values.

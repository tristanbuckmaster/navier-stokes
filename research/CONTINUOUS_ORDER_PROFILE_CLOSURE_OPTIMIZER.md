# Continuous-order optimization of the strain-excess Sobolev closure

**Date:** 2026-12-05  
**Status:** conditional necessary profile constraint; no profile construction and no blow-up theorem.  
**Depends on:** CONTINUOUS_STRAIN_EXCESS_MOMENT_HIERARCHY.md.

## 1. Profile hypotheses and the continuous family

Let \(W(y,\tau)\) be a smooth, divergence-free, sufficiently decaying three-dimensional similarity-periodic profile for which the averaged vorticity-enstrophy identity and the integrations in the continuous strain-excess hierarchy are justified. Set
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
K=\tfrac12(\nabla W-\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S).
\]
Write
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,
\]
and assume
\[
\overline{\int\Omega\cdot S\Omega}
=\nu A+\tfrac14B.
\]
For every real \(p\in[2,4]\), the existing continuous hierarchy gives
\[
M_p:=\overline{\int(\lambda-\tfrac14)_+^p|\Omega|^2}
\geq\frac{(\nu A)^p}{B^{p-1}}.
\tag{1}
\]

The sharp strain/vorticity split and Sobolev interpolation give
\[
M_p\leq C_p C_S^{3p/2}
X_*^{(4-p)/2}Y_*^{3p/2},
\tag{2}
\]
where
\[
C_p=\frac4{p+2}
\left(\frac{2p}{3(p+2)}\right)^{p/2},\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
and
\[
X_* = \sup_\tau\|\nabla W(\tau)\|_2,\qquad
Y_* = \sup_\tau\|\Delta W(\tau)\|_2.
\]
The coefficient (C_p) and inequality (2) are already established in the continuous-hierarchy branch; this note adds the optimization over the real moment order (p).

## 2. Dimensionless profile parameters

For divergence-free decaying fields, Plancherel gives
\[
\|\nabla W(\tau)\|_2^2
=\|\nabla\times W(\tau)\|_2^2.
\]
Therefore (B=\overline{X(\tau)^2}\leq X_*^2). Define
\[
\beta=\frac{B}{X_*^2}\in(0,1],\qquad
\rho=\frac{\nu A\sqrt{X_*}}
{B C_S^{3/2}Y_*^{3/2}}>0.
\]
Combining (1) and (2), and writing
\[
Z=C_S^{3/2}Y_*^{3/2}X_*^{-1/2},
\]
shows that every admissible profile must satisfy
\[
\boxed{\quad Q_p:=\beta\frac{\rho^p}{C_p}\leq1
\quad\text{for every }p\in[2,4].\quad}
\tag{3}
\]
Thus the strongest member of the continuous family is obtained by maximizing (Q_p) over (p\), not by selecting an endpoint in advance.
## 3. Exact optimization over the moment order

The coefficient has logarithmic derivative
\[
\frac{d}{dp}\log C_p
=\frac12\log\left(\frac{2p}{3(p+2)}\right),
\qquad
\frac{d^2}{dp^2}\log C_p
=\frac1{p(p+2)}.
\]
Consequently
\[
\frac{d}{dp}\log Q_p
=\log\rho-
\frac12\log\left(\frac{2p}{3(p+2)}\right),
\qquad
\frac{d^2}{dp^2}\log Q_p
=-\frac1{p(p+2)}<0.
\]
The objective is strictly log-concave, so its maximizer is unique. Solving the stationary equation gives
\[
\rho^2=\frac{2p}{3(p+2)}
\quad\Longleftrightarrow\quad
p=\frac{6\rho^2}{2-3\rho^2}.
\]
After clamping to the allowed interval,
\[
\boxed{
p_*(\rho)=
\begin{cases}
2,&0<\rho\leq1/\sqrt3,\\[2pt]
\dfrac{6\rho^2}{2-3\rho^2},
&1/\sqrt3<\rho<2/3,\\[6pt]
4,&\rho\geq2/3.
\end{cases}}
\tag{4}
\]
At an interior maximizer, the stationary equation implies
\[
\frac{\rho^{p_*}}{C_{p_*}}
=\frac{p_*+2}{4}
=\frac1{2-3\rho^2}.
\]
At the endpoints, (C_2=1/3) and (C_4=32/243). Hence the optimized necessary ratio is
\[
\boxed{
Q_{\max}(\beta,\rho)=
\begin{cases}
3\beta\rho^2,&0<\rho\leq1/\sqrt3,\\[2pt]
\dfrac{\beta}{2-3\rho^2},
&1/\sqrt3\leq\rho\leq2/3,\\[8pt]
\dfrac{243}{32}\beta\rho^4,&\rho\geq2/3.
\end{cases}}
\tag{5}
\]
The formulas agree at both joining points. Since a profile requires (Q_{\max}\leq1), and (0<\beta\leq1), the low-\rho branch is automatic. The remaining branches combine into the explicit constraint below.
## 4. Closed-form profile constraint

Every profile satisfying the stated hypotheses must obey
\[
\boxed{
\rho\leq\Phi(\beta):=
\begin{cases}
\left(\dfrac{32}{243\beta}\right)^{1/4},
&0<\beta\leq2/3,\\[9pt]
\sqrt{\dfrac{2-\beta}{3}},
&2/3\leq\beta\leq1.
\end{cases}}
\tag{6}
\]
The two expressions agree at \(\beta=2/3\), where \(\Phi=2/3\).

For (2/3<\beta<1), the interior moment order is strictly more restrictive than choosing only (p=2) or (p=4). At \(\beta=1\), the quadratic endpoint is optimal; at \(\beta\leq2/3\), the quartic endpoint is optimal. The improvement is therefore a parameter-dependent continuous-order refinement, not a claim that every profile is excluded.

## 5. Interpretation and limitations

- Equation (6) is a necessary constraint on the same smooth, decaying, similarity-periodic profile class as (1) and (2).
- The identity (B=\overline{\|\nabla W\|_2^2}) uses divergence-free decay and Plancherel; it must not be transferred to a domain or tail class where the boundary terms do not vanish.
- A contradiction requires independently validated values or bounds for (A,B,X_*,Y_*) on one common normalization. A finite-grid peak or a numerically estimated maximum is not a certified (X_*) or (Y_*).
- The argument does not construct a profile, prove its dynamical stability, match it to smooth initial data, or establish finite-time blow-up.
- The exact-rational companion checks the algebraic endpoint constants, lower-moment optimization and interpolation exponents. Its floating-point grid checks the analytic optimizer numerically; neither replaces the proof above or validates a PDE profile.

## 6. Reproducibility

Run:

python3 -B research/check_continuous_order_profile_closure_optimizer.py


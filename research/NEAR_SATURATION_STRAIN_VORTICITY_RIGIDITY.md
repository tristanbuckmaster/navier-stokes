# Near-saturation rigidity for the strain-excess Sobolev closure

**Date:** 2026-12-05  
**Status:** conditional rigidity theorem for a specified smooth profile class; not a profile construction or blow-up theorem.  
**Depends on:** CONTINUOUS_STRAIN_EXCESS_MOMENT_HIERARCHY.md and CONTINUOUS_ORDER_PROFILE_CLOSURE_OPTIMIZER.md.

## 1. Setup and the vorticity-weighted alignment defect

Let (W(y,\tau)) be a smooth, divergence-free, sufficiently decaying similarity-periodic profile satisfying the averaged vorticity identity used in the continuous strain-excess hierarchy. Write
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\quad
K=\tfrac12(\nabla W-\nabla W^{\mathsf T}),\quad
\Omega=\nabla\times W,\quad
\lambda=\lambda_{\max}(S),\quad
\alpha=\tfrac14.
\]
Let
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0,\qquad
a=\frac{\nu A}{B}.
\]
In the standard backward self-similar normalization, assume
\[
\partial_\tau W+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W=-\nabla P+\nu\Delta W,
\qquad \nabla\cdot W=0.
\]
If the profile is periodic in \(\tau\), sufficiently decaying, and smooth enough for integration by parts, its vorticity equation gives
\[
\mathcal S(\tau)=\nu A(\tau)+\frac14B(\tau)+\frac12B'(\tau).
\]
Averaging over one period yields the identity
\[
\overline{\int\Omega\cdot S\Omega}
=\nu A+\alpha B,\qquad \alpha=\frac14.
\]
If the profile uses a different similarity normalization or has nonzero boundary flux, this identity must be rederived with the corresponding drift/boundary terms.
Normalize the vorticity-weighted space-time measure by
\[
d\mu=\frac{|\Omega(y,\tau)|^2\,dy\,d\tau}{P B},
\]
where (P) is the similarity period and the overbar denotes (P^{-1}\int_0^P\int_{\mathbb R^3}\cdot\,dy\,d\tau). On the set where (|\Omega|>0), define the Rayleigh-alignment defect
\[
R_{\rm align}
=\lambda-\frac{\Omega\cdot S\Omega}{|\Omega|^2}\geq0,
\qquad
D_{\rm align}=\mathbb E_\mu R_{\rm align}.
\]
Because (S) is trace-free, (lambda\geq0). With
\[
X=(\lambda-\alpha)_+,
\]
the averaged identity gives
\[
\mathbb E_\mu\frac{\Omega\cdot S\Omega}{|\Omega|^2}
=a+\alpha,
\qquad
\mathbb E_\mu X\geq a+D_{\rm align}.
\tag{1}
\]
The second inequality uses (X\geq\lambda-\alpha).

## 2. Near-saturation forces average vorticity alignment

For (p\in[2,4]), let
\[
M_p=\overline{\int X^p|\Omega|^2},\qquad
L_p=B a^p,
\]
and let (U_p) be the Sobolev upper bound from the continuous-order closure:
\[
U_p=C_p C_S^{3p/2}X_*^{(4-p)/2}Y_*^{3p/2},
\qquad
Q_p=\frac{L_p}{U_p}\in(0,1].
\]
The profile inequalities give (L_p\leq M_p\leq U_p), hence
\[
\mathbb E_\mu X^p=\frac{M_p}{B}
\leq\frac{a^p}{Q_p}.
\]
Jensen's inequality and (1) therefore imply the exact alignment-defect bound
\[
\boxed{
D_{\rm align}
\leq a\left(Q_p^{-1/p}-1\right).
}
\tag{2}
\]
In particular, if (Q_p\geq1-\varepsilon), with (0<\varepsilon<1), then
\[
\boxed{
\frac{D_{\rm align}}a
\leq(1-\varepsilon)^{-1/p}-1.
}
\tag{3}
\]
Thus a profile close to saturating the moment/Sobolev closure must have vorticity nearly aligned, on average in the enstrophy-weighted measure, with the top eigendirection of strain. This is a quantitative consequence, not an assumption.

For (p=2), the same argument also gives
\[
\operatorname{Var}_\mu(X)
\leq a^2\left(Q_2^{-1}-1\right),
\tag{4}
\]
so near-saturation forces concentration of the strain excess itself around its minimum admissible mean.
## 3. Local algebraic rigidity of the sharp pointwise bound

At a point where (G=|\nabla W|_F>0), put
\[
s=|S|_F^2,\quad k=|K|_F^2,\quad
r=\frac{s}{s+k},\quad r_p=\frac{p}{p+2}.
\]
Define
\[
\eta=\frac{\lambda_+}{\sqrt{2/3}\,|S|_F}\in[0,1],
\qquad
\chi=\frac{(\lambda-\alpha)_+}{\lambda_+}\in[0,1],
\]
with zero values when the corresponding denominator vanishes. The normalized pointwise integrand
\[
g_p=\frac{(\lambda-\alpha)_+^p|\Omega|^2}
{C_p|\nabla W|_F^{p+2}}
\]
factors exactly as
\[
g_p=\chi^p\eta^p
\frac{r^{p/2}(1-r)}{r_p^{p/2}(1-r_p)}.
\tag{5}
\]
Here (C_p=2(2/3)^{p/2}r_p^{p/2}(1-r_p)), the sharp algebraic coefficient from the continuous hierarchy.

The function
\[
h_p(r)=\frac p2\log r+\log(1-r)
\]
has its unique maximum at (r_p), and
\[
h_p''(r)=-\frac{p}{2r^2}-\frac1{(1-r)^2}
\leq-\frac{p+2}{2}.
\]
Strong concavity consequently gives
\[
\frac{r^{p/2}(1-r)}{r_p^{p/2}(1-r_p)}
\leq
\exp\left[-\frac{p+2}{4}(r-r_p)^2\right],
\]
and therefore
\[
\boxed{
g_p\leq\chi^p\eta^p
\exp\left[-\frac{p+2}{4}(r-r_p)^2\right]\leq1.
}
\tag{6}
\]

## 4. Global near-saturation forces local geometric structure

Let
\[
I_p=\overline{\int|\nabla W|_F^{p+2}},\qquad
\langle g_p\rangle_G
=\frac{\overline{\int|\nabla W|_F^{p+2}g_p}}{I_p}.
\]
Since (M_p=C_p I_p\langle g_p\rangle_G) and (C_p I_p\leq U_p),
\[
\langle g_p\rangle_G\geq Q_p.
\]
For every local tolerance (0<\delta<1), Markov's inequality yields
\[
\boxed{
\frac{\overline{\int_{\{g_p<1-\delta\}}
|\nabla W|_F^{p+2}}}{I_p}
\leq\frac{1-Q_p}{\delta}.
}
\tag{7}
\]
Thus if (Q_p\geq1-\varepsilon), at least (1-\varepsilon/\delta) of the gradient-((p+2))-weighted space-time mass lies in the set where (g_p\geq1-\delta).

On that good set, each factor in (6) must be at least (1-\delta). Consequently,
\[
\lambda\geq
\frac{\alpha}{1-(1-\delta)^{1/p}},
\qquad
\eta\geq(1-\delta)^{1/p},
\tag{8}
\]
and
\[
\boxed{
|r-r_p|
\leq
\sqrt{\frac{4}{p+2}\,[-\log(1-\delta)]}.
}
\tag{9}
\]
In particular, the local symmetric/skew balance must satisfy
\[
\frac{|K|_F^2}{|S|_F^2}
=\frac{1-r}{r}\approx\frac{2}{p}.
\]
The spectral condition in (8) also quantifies the strain eigenvalue shape. If the eigenvalues of (S) are
\[
\lambda,\quad-\frac\lambda2+q,\quad-\frac\lambda2-q,
\]
then
\[
|S|_F^2=\frac32\lambda^2+2q^2,
\qquad
\eta^2=\frac{\lambda^2}{\lambda^2+4q^2/3}.
\]
Therefore the good-set condition implies
\[
\boxed{
\frac{|q|}{\lambda}
\leq
\sqrt{\frac34\left((1-\delta)^{-2/p}-1\right)}.
}
\tag{10}
\]
The strain spectrum must be close to the axisymmetric extension/compression pattern
((\lambda,-\lambda/2,-\lambda/2)), the skew/symmetric gradient-energy ratio must be close to (2/p), and the principal strain must be large compared with the threshold (\alpha=1/4).

## 5. How to use the rigidity statement

For a candidate profile, choose (p=p_*(\rho)) from the continuous-order optimizer and compute certified bounds for (A,B,X_*,Y_*) on one common normalization. These determine (Q_p).

- If (Q_p>1), the candidate is excluded by the necessary moment/Sobolev inequality.
- If (Q_p\ll1), this closure gives no near-saturation geometry.
- If (Q_p\geq1-\varepsilon), equations (3), (7), (8), (9), and (10) give quantitative tests for vorticity alignment, strain eigenvalue shape, and the local symmetric/skew balance.

The weight in (7) is (|\nabla W|_F^{p+2}), not ordinary volume. The alignment defect in (2) is averaged with the vorticity-enstrophy measure. These measures must not be interchanged.

## 6. Limitations

- The profile decay, smoothness, similarity periodicity, and averaged identity must be justified before applying the result.
- The threshold factor (chi<1) for finite (lambda); exact equality in the pointwise bound is not attained at finite principal strain.
- A near-saturation hypothesis is conditional. The argument does not show that any profile approaches saturation.
- The result does not construct a profile, prove its stability, match it to smooth initial data, or establish finite-time blow-up.
- Finite-grid estimates cannot certify (Q_p), (X_*), (Y_*), or the weighted concentration set without rigorous interpolation and tail bounds.

## 7. Reproducibility

Run:

python3 -B research/check_near_saturation_strain_vorticity_rigidity.py

The companion uses exact rational tests for the moment/alignment and weighted Markov implications, plus deterministic numerical grids for the local strong-concavity and eigenvalue-shape formulas. It verifies algebra only, not a Navier–Stokes profile.

# A necessary amplitude threshold for periodic self-similar profiles

**Date:** 2026-12-05  
**Status:** conditional analytic consequence of the periodic profile enstrophy identity and the 3D Gagliardo–Nirenberg inequality  
**Scope:** smooth, unforced 3D Navier–Stokes profile on R^3; not a blow-up construction.

## 1. Hypotheses and notation

Let W(s,y) solve the backward self-similar profile equation

\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W+
\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0,
\qquad \nabla\cdot W=0.
\]

Assume W is smooth, periodic in s, and decays sufficiently rapidly in y for all integrations by parts below. Define

\[
X(s)=\|\nabla W(s)\|_{L^2(\mathbb R^3)},\qquad
Y(s)=\|\Delta W(s)\|_{L^2(\mathbb R^3)}.
\]

The already-derived exact enstrophy identity is

\[
\tfrac12\frac{d}{ds}X(s)^2+\nu Y(s)^2+
N(W(s))+\tfrac14X(s)^2=0,
\]

where

\[
N(W)=\int_{\mathbb R^3}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i\,dy.
\]

## 2. Sharp pointwise bound for a divergence-free gradient

At a fixed point set \(A=\nabla W\), with \(A_{ij}=\partial_j W_i\).
Incompressibility gives \(\operatorname{tr}A=0\), and the cubic integrand is

\[
\partial_jW_k\,\partial_kW_i\,\partial_jW_i
=\sum_{i,j}A_{ij}(A^2)_{ij}
=\operatorname{tr}(A^T A^2).
\]

Write \(A=S+K\), where \(S=(A+A^T)/2\) is symmetric and trace-free,
and \(K=(A-A^T)/2\) is skew-symmetric. In three dimensions there is a
vector \(k\in\mathbb R^3\) with \(Kx=k\times x\), so
\(K^2=kk^T-|k|^2I\) and \(\|K\|_F^2=2|k|^2\). Expanding the trace,
using cyclicity and the fact that the trace of a symmetric matrix times a
skew-symmetric matrix is zero, gives

\[
\operatorname{tr}(A^TA^2)
=\operatorname{tr}(S^3)-\operatorname{tr}(SK^2)
=\operatorname{tr}(S^3)-k^TSk.
\]

For a trace-free symmetric \(3\times3\) matrix, its eigenvalues sum to
zero. At a constrained extremum of \(\sum_i\lambda_i^3\) with fixed
\(\sum_i\lambda_i^2\), the Lagrange multiplier equations make every
\(\lambda_i\) a root of the same quadratic, so at most two distinct
eigenvalues occur. Hence two eigenvalues coincide, and the trace-free
triple is proportional to \((2,-1,-1)\). This yields

\[
|\operatorname{tr}(S^3)|\leq \frac{1}{\sqrt6}\|S\|_F^3.
\]

Also, if \(\lambda\) is any eigenvalue of \(S\), the other two sum to
\(-\lambda\), hence their squared sum is at least \(\lambda^2/2\).
Therefore
\(\|S\|_{op}\leq\sqrt{2/3}\|S\|_F\). Combining these inequalities,

\[
\begin{aligned}
|\operatorname{tr}(A^TA^2)|
&\leq \frac{1}{\sqrt6}\|S\|_F^3
  +\sqrt{\frac23}\|S\|_F|k|^2\\
&=\frac{\|S\|_F}{\sqrt6}
  \bigl(\|S\|_F^2+2|k|^2\bigr)
=\frac{\|S\|_F}{\sqrt6}\|A\|_F^2\\
&\leq \frac{1}{\sqrt6}\|A\|_F^3.
\end{aligned}
\]

The algebraic constant is sharp: equality is attained for
\(A=\operatorname{diag}(2a,-a,-a)\), \(a\ne0\). Consequently,

\[
|N(W)|\leq \frac{1}{\sqrt6}\|\nabla W\|_3^3.
\]

## 3. Gagliardo–Nirenberg estimate

The 3D Gagliardo–Nirenberg inequality gives a constant \(C_{GN}\),
independent of W and s, such that

\[
\|\nabla W\|_3
\leq C_{GN}\|\nabla W\|_2^{1/2}
\|\nabla^2 W\|_2^{1/2}.
\]

For rapidly decaying fields, the Fourier identity
\(\|\nabla^2 W\|_2=\|\Delta W\|_2\) holds (with the full Hessian
norm). Thus

\[
|N(W(s))|\leq C_{\mathrm{eff}}X(s)^{3/2}Y(s)^{3/2},
\qquad C_{\mathrm{eff}}=\frac{C_{GN}^3}{\sqrt6}.
\]

The factor \(1/\sqrt6\) is an exact sharp pointwise matrix factor. The
global profile threshold below is not claimed optimal, since equality in
the pointwise matrix inequality and in the Gagliardo–Nirenberg inequality
need not be simultaneously attainable by a decaying profile.

## 4. An explicit Gagliardo–Nirenberg constant

Let \(F=\nabla W\), viewed as a matrix-valued function with its Frobenius
norm. Talenti's sharp scalar Sobolev inequality in three dimensions is

\[
\|f\|_{L^6(\mathbb R^3)}
\leq C_S\|\nabla f\|_{L^2(\mathbb R^3)},\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}}.
\]

The same constant applies to the matrix field \(F\). Indeed, the Kato
inequality gives \(|\nabla |F||\leq|\nabla F|\) almost everywhere; applying
the scalar Sobolev inequality to a regularization of \(|F|\) and passing to
the limit yields

\[
\|F\|_6\leq C_S\|\nabla F\|_2.
\]

Interpolation between \(L^2\) and \(L^6\) then gives

\[
\|F\|_3
\leq \|F\|_2^{1/2}\|F\|_6^{1/2}
\leq C_S^{1/2}\|F\|_2^{1/2}\|\nabla F\|_2^{1/2}.
\]

Since \(F=\nabla W\), this proves that an admissible choice in the
Gagliardo–Nirenberg estimate is

\[
C_{GN}=C_S^{1/2},\qquad
C_{GN}^3=C_S^{3/2}=\frac{2}{3^{3/4}\pi}.
\]

This is a rigorous explicit upper bound for the vector-valued inequality;
it is not asserted to be the optimal constant for matrix fields. The
Sobolev constant and its normalization are taken from Talenti's
Aubin–Talenti sharp Sobolev inequality:
https://www.impan.pl/shop/publication/transaction/download/product/35573

## 5. Evaluate at the maximum of enstrophy over one period

Since X(s)^2 is smooth and periodic, it attains a maximum at some s_*. At this point its derivative vanishes. If W is nontrivial, X_*=X(s_*)>0; the identity also forces Y_*=Y(s_*)>0. Consequently,

\[
\nu Y_*^2+\tfrac14X_*^2
=-N(W(s_*))
\leq C_{\mathrm{eff}} X_*^{3/2}Y_*^{3/2}.
\]

Put r=Y_*/X_*>0 and divide by X_*^2:

\[
\nu r^2+\tfrac14\leq C_{\mathrm{eff}} X_* r^{3/2}.
\]

Therefore

\[
X_*\geq \frac1{C_{\mathrm{eff}}}
\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]

The expression in parentheses has its unique minimum at
\(r^2=3/(4\nu)\), as follows by differentiating with respect to r. Substitution yields

\[
\boxed{
\max_s\|\nabla W(s)\|_2
\geq
\frac{\sqrt6\,\nu^{3/4}}{C_{GN}^3}
\left[
\left(\frac34\right)^{1/4}
+\frac{1}{\sqrt2\,3^{3/4}}
\right].
}
\]

Using the explicit admissible constant from Section 4 and simplifying the
positive powers gives the fully explicit necessary condition

\[
\boxed{
\max_s\|\nabla W(s)\|_2
\geq 2\sqrt3\,\pi\,\nu^{3/4}.
}
\]

For unit viscosity this threshold is approximately \(10.8828\). This is a
necessary lower bound on the peak profile enstrophy amplitude, conditional
on the stated profile hypotheses. Relative to the coarse pointwise estimate
with matrix factor 1, the sharp trace-free matrix inequality improves the
bound by a factor of \(\sqrt6\).

## 6. Interpretation and limitations

- The identity rules out a nonzero periodic profile whose maximum \(\|\nabla W\|_2\) lies below this threshold.
- It does **not** rule out large profiles, prove that any profile exists, or establish that a profile generates a solution from smooth finite-energy initial data.
- The explicit constant uses the sharp scalar Sobolev inequality and the Kato inequality for the matrix-valued gradient. It is a valid upper bound for the vector Gagliardo–Nirenberg constant, but is not claimed optimal.
- This is a pointwise-at-maximum argument. It does not infer a pointwise estimate from the period-averaged identity.
- The result is complementary to the period-averaged negative-stretching condition: a candidate profile must both have sufficiently strong negative stretching and reach a minimum peak gradient amplitude.

## 7. Falsification/reproduction checklist

Run the standard-library regression checks:

```sh
python3 -B research/check_trace_free_gradient_stretching_bound.py
python3 -B research/check_periodic_profile_amplitude_threshold.py
python3 -B research/check_betchov_strain_peak_threshold.py
python3 -B research/check_explicit_profile_sobolev_constant.py
```

For a candidate profile, rigorously bound X(s), Y(s), and the cubic N(W(s)) over a full period. Verify periodic closure and the exact enstrophy identity. A certified upper bound for max_s X(s) below 2 sqrt(3) pi nu^(3/4) would contradict the assumed nontrivial profile hypotheses. A profile above the threshold is not thereby validated.


## 7. Stronger global bound from the Betchov strain identity

The pointwise trace-free-gradient estimate above is not the strongest way to
control the integrated cubic term. The vorticity and gradient enstrophy
identities give an additional cancellation, the integrated Betchov identity.

Let
\[
A=\nabla W=S+K,\qquad S=\tfrac12(A+A^T),\qquad K=\tfrac12(A-A^T).
\]
Since \(K\) is skew-symmetric in three dimensions, write \(Kx=k\times x\).
With the convention \(\omega=\nabla\times W\), one has \(k=\omega/2\) and
\[
K^2=kk^T-|k|^2I.
\]
The pointwise cubic integrand therefore satisfies
\[
\begin{aligned}
\partial_jW_k\,\partial_kW_i\,\partial_jW_i
&=\operatorname{tr}(A^TA^2)\\
&=\operatorname{tr}(S^3)-\operatorname{tr}(SK^2)\\
&=\operatorname{tr}(S^3)-k^TSk\\
&=\operatorname{tr}(S^3)-\tfrac14\,\omega\cdot S\omega.
\end{aligned}
\]

For divergence-free fields with the stated decay, the vorticity-form
enstrophy identity has nonlinear term
\(-\int\omega\cdot S\omega\), while the gradient-form identity has
nonlinear term \(N(W)\). The identities
\[
\|\nabla W\|_2^2=\|\omega\|_2^2,\qquad
\|\Delta W\|_2^2=\|\nabla\omega\|_2^2
\]
make their linear and drift terms identical. Hence, at each profile time,
\[
N(W)=-\int_{\mathbb R^3}\omega\cdot S\omega\,dy.
\]
Integrating the pointwise algebraic formula then gives
\[
\boxed{
N(W)=\frac43\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy.
}
\]
This is the Betchov strain-form identity used below. Its boundary terms
vanish under the polynomial-tail hypotheses in
\`PERIODIC_PROFILE_ENSTROPHY_POLYNOMIAL_TAIL_AUDIT.md\`; in particular,
\(W=O(|y|^{-1})\), \(\nabla W=O(|y|^{-2})\), and
\(\nabla^2W=O(|y|^{-3})\) are compatible with the required integrability.
No assumption \(W\in L^2\) is needed.


For a symmetric trace-free \(3\times3\) matrix, the sharp eigenvalue
inequality is
\[
|\operatorname{tr}(S^3)|\leq \frac1{\sqrt6}|S|_F^3.
\]
Thus
\[
|N(W)|\leq \frac4{3\sqrt6}\|S\|_3^3.
\]

Use the sharp scalar Sobolev inequality on \(\mathbb R^3\),
\[
\|f\|_6\leq C_S\|\nabla f\|_2,\qquad
C_S=\frac{2^{2/3}}{\sqrt3\,\pi^{2/3}},
\]
together with Kato's inequality
\(\|\nabla |S|\|_2\leq\|\nabla S\|_2\) and interpolation:
\[
\|S\|_3^3
\leq \|S\|_2^{3/2}\|S\|_6^{3/2}
\leq C_S^{3/2}\|S\|_2^{3/2}\|\nabla S\|_2^{3/2}.
\]
For divergence-free \(W\), integration by parts (or Fourier
Plancherel) gives the exact tensor norm identities
\[
\|S\|_2^2=\tfrac12 X^2,\qquad
\|\nabla S\|_2^2=\tfrac12 Y^2.
\]
Since \(C_S^{3/2}=2/(3^{3/4}\pi)\), we obtain
\[
\begin{aligned}
|N(W)|
&\leq \frac4{3\sqrt6}\,
C_S^{3/2}\left(\frac{XY}{2}\right)^{3/2}\\
&=\frac{2}{3^{9/4}\pi}X^{3/2}Y^{3/2}.
\end{aligned}
\]
The matrix inequality and scalar Sobolev constant are individually sharp.
Their combination is a rigorous bound, but simultaneous equality need not
be attainable by an admissible decaying divergence-free profile.


## 8. Explicit sharp-Sobolev peak-amplitude threshold

At a maximum \(s_*\) of the periodic function \(X(s)^2\), the derivative
vanishes and the enstrophy identity gives
\[
\nu Y_*^2+\tfrac14X_*^2=-N(W(s_*))
\leq \frac{2}{3^{9/4}\pi}X_*^{3/2}Y_*^{3/2}.
\]
Writing \(r=Y_*/X_*>0\) and dividing by \(X_*^2\),
\[
X_*\geq \frac{3^{9/4}\pi}{2}
\left(\nu r^{1/2}+\tfrac14r^{-3/2}\right).
\]
The unique minimizer is \(r^2=3/(4\nu)\). At this value,
\[
\left(\frac34\right)^{1/4}
+\frac{1}{\sqrt2\,3^{3/4}}
=\left(\frac43\right)^{3/4}.
\]
Consequently every nonzero periodic profile satisfying the hypotheses
obeys the explicit necessary condition
\[
\boxed{
\max_s\|\nabla W(s)\|_{L^2(\mathbb R^3)}
\geq 3\sqrt6\,\pi\,\nu^{3/4}.
}
\]

For comparison, applying the sharp Sobolev inequality to the pointwise
gradient-matrix estimate in Sections 2–4 gives
\(2\sqrt3\,\pi\,\nu^{3/4}\). The Betchov strain-form cancellation improves
that threshold by the factor \(3/\sqrt2\). Relative to the earlier
non-sharp \(C_{GN}\)-based baseline \(\sqrt2\,\pi\,\nu^{3/4}\), the
combined improvement factor is \(3\sqrt3\).

This is a necessary peak-amplitude condition, not a construction. The
reported candidate profile has a gradient norm of order \(10^4\), so this
bound alone does not rule out that candidate.

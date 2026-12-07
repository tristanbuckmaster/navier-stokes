# Exact pressure multipoles for a smooth axisymmetric homogeneous tail

Date: 2026-12-07
Status: exact particular solution for a kinematic divergence-free tail; not a stationary profile or blow-up construction.

## Velocity family

Use the smooth divergence-free degree -1 field
\[
U=r^{-1}(h(\mu)e_r+f(\mu)e_\theta),\quad
F=(1-\mu^2)(1+a\mu),\quad
f=F/\sqrt{1-\mu^2},\quad h=F',\quad g=0.
\]
Its quadratic stress source is
\[
S=\partial_i\partial_j(U_iU_j)=r^{-4}B_a(\mu),
\]
where direct spherical differentiation gives
\[
B_a(\mu)=2\left[
12a^2\mu^4+15a\mu^3+(4-10a^2)\mu^2-9a\mu+(a^2-1)
\right].
\]

## Legendre decomposition

Writing \(B_a=\sum_{\ell=0}^4 b_\ell P_\ell(\mu)\), the exact coefficients are
\[
\begin{aligned}
b_0&=\frac23+\frac{2a^2}{15},&
b_1&=0,\\
b_2&=\frac{16}{3}+\frac{8a^2}{21},&
b_3&=12a,\\
b_4&=\frac{192a^2}{35}.
\end{aligned}
\]
The vanishing of \(b_1\) is the axisymmetric instance of the general
divergence-free homogeneous-tail theorem in
DSS_DIVERGENCE_FREE_HOMOGENEOUS_TAIL_NO_L1_PRESSURE_RESONANCE_20261207_GPT62.md.

## Particular pressure

For Legendre modes,
\[
\Delta(r^{-2}P_\ell(\mu))
=\bigl(2-\ell(\ell+1)\bigr)r^{-4}P_\ell(\mu).
\]
Thus \(-\Delta p=S\) has the particular solution
\[
p_a(r,\mu)=r^{-2}\left[
-\left(\frac13+\frac{a^2}{15}\right)P_0
+\left(\frac43+\frac{2a^2}{21}\right)P_2
+\frac{6a}{5}P_3
+\frac{32a^2}{105}P_4
\right].
\]
There is no forced \(r^{-2}\log r\,P_1\) term. The pressure nevertheless
has nonzero monopole, quadrupole, octupole (when \(a\ne0\)), and
degree-four components. A homogeneous harmonic \(r^{-2}P_1\) component
is not fixed by this local homogeneous-source calculation; it is an
interior-matching/boundary-condition question.

## Interpretation

This explicit calculation separates three objects that must not be
conflated:

1. The l=1 projection of the homogeneous pressure source is zero by
   divergence-free structure.
2. The annular stress-cutoff boundary functional can be nonzero.
3. The pressure particular solution has nontrivial nonresonant multipoles.

Therefore neither a nonzero stress-cutoff functional nor cancellation of
the resonant source coefficient determines the complete pressure field.
A candidate DSS profile still requires its full pressure normalization,
interior harmonic matching, time/Floquet dependence, and remainder
estimates.

## Exact regression

The companion checker reconstructs the polynomial from its Legendre
coefficients using rational arithmetic and verifies the Poisson
coefficients mode by mode for several rational values of a.

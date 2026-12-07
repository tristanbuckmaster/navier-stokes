# Full axisymmetric pressure monopole and quadrupole from a divergence-free degree -1 tail

Date: 2026-12-07
Status: exact conditional mode identities for a smooth homogeneous axisymmetric field; not a profile construction or blow-up result.

## 1. Setup and divergence constraint

Write
\[
U(r,\theta,\phi)=r^{-1}(h(\mu)e_r+f(\mu)e_\theta+g(\mu)e_\phi),
\qquad \mu=\cos\theta,\quad s_\theta=\sqrt{1-\mu^2}.
\]
Assume smooth pole behavior and divergence-free. Define
\[
F(\mu)=s_\theta f(\mu).
\]
Then
\[
h=F',\qquad F(1)=F(-1)=0.
\]
The toroidal component \(g\) is unrestricted by incompressibility.

Let \(A=(U\cdot\nabla)U=r^{-3}G(\omega)\). The spherical-coordinate acceleration formulas give
\[
G_r=-h^2-s_\theta f h'-f^2-g^2,
\]
\[
G_\theta=-s_\theta f f'-\frac{\mu}{s_\theta}g^2,
\qquad
G_\phi=f\left(-s_\theta g'+\frac{\mu}{s_\theta}g\right),
\]
where primes denote \(d/d\mu\). Consequently the pressure source
\[
\partial_i\partial_j(U_iU_j)=\nabla\cdot((U\cdot\nabla)U)
=r^{-4}B(\mu)
\]
has
\[
B=-G_r+\frac1{s_\theta}\partial_\theta(s_\theta G_\theta).
\]

## 2. Exact monopole and quadrupole source coefficients

Expand
\[
B(\mu)=\sum_{\ell\ge0}b_\ell P_\ell(\mu),
\qquad
b_\ell=\frac{2\ell+1}{2}\int_{-1}^1B(\mu)P_\ell(\mu)d\mu.
\]
Integration by parts on the sphere gives
\[
\boxed{b_0=\frac12\int_{-1}^1
(h^2+s_\theta f h'+f^2+g^2)\,d\mu.}
\]
For the quadrupole, using \(P_2=(3\mu^2-1)/2\) and \(P_2'=3\mu\),
\[
\boxed{
b_2=\frac52\int_{-1}^1
\left[
(h^2+s_\theta f h'+f^2+g^2)P_2(\mu)
-3\mu\{(1-\mu^2)ff'+\mu g^2\}
\right]d\mu.
}
\]
These are exact angular formulas; all meridional/toroidal cross effects in the convective acceleration are accounted for before taking the divergence. The \(G_\phi\) component drops out of the axisymmetric divergence, but the toroidal energy \(g^2\) remains in both coefficients.

## 3. Pressure coefficients and the l=1 obstruction

For a pressure ansatz \(q=r^{-2}Q(\mu)\), the spherical Laplacian gives
\[
-\Delta q=r^{-4}[-(2+\Delta_{S^2})Q].
\]
Since \(\Delta_{S^2}P_\ell=-\ell(\ell+1)P_\ell\), the nonresonant pressure coefficients satisfy
\[
\boxed{Q_0=-\frac{b_0}{2},\qquad Q_2=\frac{b_2}{4}.}
\]
The degree-one mode is resonant, but the general divergence-free homogeneous-tail theorem gives \(b_1=0\) exactly. It must not be inferred from equatorial parity; it follows from incompressibility and sphere integration by parts.

Thus the leading axisymmetric pressure monopole and quadrupole can be computed directly from \((h,f,g)\), while the leading pressure dipole forcing is identically absent. Interior harmonic pressure and nonhomogeneous remainder contributions remain separate.

## 4. Exact checks

For the pure swirl \(h=f=0,\ g=s_\theta\), the formulas give
\[
b_0=\frac23,\qquad b_2=-\frac83,
\]
and hence
\[
Q_0=-\frac13,\qquad Q_2=-\frac23,
\]
recovering \(q=-r^{-2}\cos^2\theta\).

For the smooth meridional family
\[
F=(1-\mu^2)(1+a\mu),\quad f=s_\theta(1+a\mu),\quad
h=a-2\mu-3a\mu^2,\quad g=0,
\]
the checker evaluates \(b_0,b_2\) exactly at rational \(a\), and verifies the divergence constraint and endpoint values.

Run `python3 research/check_dss_axisymmetric_pressure_monopole_quadrupole_20261207.py`.

## 5. Limitations and next application

- These are coefficients of the leading homogeneous pressure source, not the complete pressure of a global profile.
- They do not determine the full angular pressure function or higher harmonics.
- They do not establish finite energy, profile existence, stability, or blow-up.
- For rotating DSS, evaluate the coefficients phasewise and apply the actual Floquet action before averaging.
- For a full candidate, extract \(h,f,g\) from its leading tail and compare these coefficients with its canonical pressure normalization and the certificate's symmetry constraints.

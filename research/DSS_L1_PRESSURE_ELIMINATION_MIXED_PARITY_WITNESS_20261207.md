# Exact mixed-parity witness for the pressure-eliminated DSS l=1 coefficient

Date: 2026-12-07
Status: exact homogeneous model calculation; it verifies the angular identity on a nonzero example but is not a Navier–Stokes profile solution.

## 1. Two divergence-free parity sectors

Set \(\mu=z/r\), \(\omega=x/r\), and define
\[
W_+=r^{-1}(e_3+\mu\omega),\qquad
W_-=r^{-1}((6\mu^2-3)\omega+3\mu e_3).
\]
These are divergence-free homogeneous degree -1 poloidal fields. The first is even under \(x\mapsto-x\); the second is odd. The same-parity self-interactions have no degree-one radial source by the parity theorem. Only the cross acceleration
\[
N_\times=(W_+\cdot\nabla)W_-+(W_-\cdot\nabla)W_+
\]
needs to be considered.

## 2. Cross acceleration and canonical pressure

Direct differentiation gives, on the unit sphere,
\[
B_x=9x\mu(3-5\mu^2),\quad
B_y=9y\mu(3-5\mu^2),\quad
B_z=3(1+6\mu^2-15\mu^4),
\]
where \(N_\times=r^{-3}B(\omega)\). Thus
\[
B_r=B\cdot\omega=30\mu-54\mu^3,
\]
\[
r^4\operatorname{div}N_\times=36P_3(\mu),\qquad
P_3(\mu)=\tfrac12(5\mu^3-3\mu).
\]
The canonical pressure coefficient solves
\[
(\Delta_{S^2}-2)Q_\times=-36P_3,
\qquad Q_\times=\frac{18}{7}P_3.
\]
There is no degree-one pressure contribution. The direct radial projection is therefore
\[
\mathcal P_1[B_r-2Q_\times]
=\frac32\int_{-1}^1(30\mu-54\mu^3)\mu\,d\mu\ e_3
=-\frac{12}{5}e_3.
\]

## 3. Independent check of the pressure-eliminated vector formula

Subtracting \(B_r\omega\) from \(B\) gives the tangential component. Its axial component is
\[
(B_T)_z=B_z-\mu B_r=3-12\mu^2+9\mu^4.
\]
The exact sphere integrals are
\[
\int_{S^2}B_r\omega\,d\omega=-\frac{16\pi}{5}e_3,
\qquad
\int_{S^2}B_T\,d\omega=+\frac{16\pi}{5}e_3.
\]
Therefore the pressure-eliminated identity yields
\[
\begin{aligned}
c_1&=\frac{3}{8\pi}\int_{S^2}(3B_r\omega+B_T)\,d\omega\\
&=\frac{3}{8\pi}\left(-\frac{48\pi}{5}+\frac{16\pi}{5}\right)e_3
=-\frac{12}{5}e_3,
\end{aligned}
\]
which agrees with the direct pressure projection. This is an independent sign and normalization check of the pressure-eliminated formula on a genuinely nonzero degree-one example.

Under the radial defect normalization established in the preceding note, and only if the homogeneous tail is the complete order-r^-3 source with the viscous/remainder terms lower order, the corresponding limiting full-ball defect is
\[
M_\infty=\frac{4\pi}{3}c_1=-\frac{16\pi}{5}e_3.
\]

## 4. Scope and next candidate test

The example proves that mixed-parity interactions can leave a nonzero l=1 momentum defect even though each pure-parity sector contributes zero. It does not establish that the Alpöge–Buckmaster profile has these angular modes, or that its remainder is small enough for this leading-tail calculation to control the full defect.

For a released certificate, compute the even/odd decomposition of the leading angular tail, reconstruct the cross acceleration and canonical pressure coefficient, and enclose both expressions for \(c_1\) independently. Agreement between the direct pressure projection and the pressure-eliminated vector formula is a useful certificate-verifier consistency check.

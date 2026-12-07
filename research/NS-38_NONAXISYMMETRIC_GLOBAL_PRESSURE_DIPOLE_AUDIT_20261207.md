# Non-axisymmetric exact audit of the global DSS pressure dipole identity

Date: 2026-12-07
Task: NS-38
Evidence: R2 exact-rational polynomial regression for the conditional identity in PR #1241. This is not a profile construction or blow-up result.

## Purpose

The global degree-one pressure-dipole formula in PR #1241 is derived for general smooth angular data, but its initial exact-rational regression uses axisymmetric profiles. This task supplies an independent non-axisymmetric polynomial witness, including a nonzero dipole, to exercise the full vector identity without imposing axial symmetry.

## Solenoidal homogeneous field

On S2 let phi(x,y,z)=xy and psi(x,y,z)=xz. Both are degree-two spherical harmonics, so Delta_S phi=-6 phi. Set
[
A=6\phi,\qquad
B=\nabla_{S^2}\phi+\omega\times\nabla_{S^2}\psi,
\qquad V=A\omega+B.
]
The field B is tangential. Its surface divergence is Delta_S phi=-6 phi=-A because the toroidal term has zero surface divergence. Hence
[
W(r,\omega)=r^{-1}V(\omega)
]
is divergence-free on the punctured space and homogeneous of degree -1.

## Exact angular identity

For each Cartesian unit vector e_i, let Y_i=omega_i and define
[
C_r=-A^2+B\cdot\nabla_{S^2}A-|B|^2.
]
The normalized surface coefficients are
[
b_i=3\langle Y_i C_r\rangle_{S^2},\qquad
c_i=3\langle Y_i A^2+A B_i\rangle_{S^2}.
]
The flux-derived dipole is d_i=(b_i-c_i)/3. The independent quadratic expression is
[
d_i^{quad}=-\left\langle Y_i|V|^2+2AB_i\right\rangle_{S^2}.
]
The checker computes all polynomial expressions and sphere averages using exact Fraction arithmetic. For the stated profile it obtains
[
b=(-4/5,0,0),\quad c=(6/5,0,0),\quad
d=d^{quad}=(-2/3,0,0).
]
This is a nonzero, non-axisymmetric witness of the sign and 1/(4pi) normalization in the vector formula.

## Scope

This validates the algebraic identity on a non-axisymmetric homogeneous solenoidal polynomial profile. It does not verify the pointwise differentiated tail assumptions, the global Green representation for a physical field with a core, the pressure-source remainder, or the Alpöge–Buckmaster candidate. The actual DSS profile still needs outward-rounded evaluation and a co-rotating phase-uniform tail bound. No blow-up conclusion follows.

## Validation

Run `python3 research/test_dss_global_pressure_dipole_nonaxisymmetric.py`. The test uses exact rational polynomial operations and exact S2 monomial moments; it uses no numerical quadrature.

[Reading 88 lines from start (total: 88 lines, 0 remaining)]

# Discrete-homogeneity rigidity: a nonzero DSS moving-tail limit has nonzero curl

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_GLOBAL_L2_PROPAGATION_FROM_CHARACTERISTICS_20261207.md`.  
**Status:** analytic rigidity lemma conditional on the moving-tail (L^2_{loc}) limit and the exact DSS twist law.

## 1. The limit inherits a discrete similarity law

Let (P) be the similarity period, (lambda=e^{P/2}>1), (O\in O(3)), (s_n=s_0+nP), and (R_n=R_0\lambda^n). Define
[
V_n(z)=R_nW(s_n,R_nz).
]
The twisted DSS law
[
W(s_n,y)=O^nW(s_0,O^{-n}y)
]
gives the exact recurrence
[
V_{n+1}(z)=\lambda O V_n(\lambda O^{-1}z).
	ag{1}
]
The characteristic forcing estimate gives (V_n\to V_\infty) in (L^2_{loc}(\mathbb R^3\setminus\{0\})). Passing to the limit in (1),
[
\boxed{V_\infty(z)=\lambda O V_\infty(\lambda O^{-1}z).}
	ag{2}
]
Equivalently, (V_\infty(\lambda O^{-1}z)=\lambda^{-1}O^{-1}V_\infty(z)).

The limit is divergence-free because every (V_n) is divergence-free and convergence is local (L^2).

## 2. A curl-free limit must vanish

Suppose additionally that (\operatorname{curl}V_\infty=0) on the punctured space. Since (\mathbb R^3\setminus\{0\}) is simply connected, there is a potential (\phi\in W^{1,2}_{loc}) with
[
V_\infty=\nabla\phi.
]
Divergence-free implies (\Delta\phi=0), so Weyl's lemma makes (\phi) smooth harmonic on the punctured space.

Set (Q=O^{-1}). By (2) and the chain rule,
[
\nabla_z\big(\phi(\lambda Qz)-\phi(z)\big)
=\lambda Q^T V_\infty(\lambda Qz)-V_\infty(z)=0.
]
Hence
[
\phi(\lambda Qz)=\phi(z)+c
	ag{3}
]
for a constant (c).

Expand a harmonic function on the punctured three-space in spherical harmonics:
[
\phi(r,\omega)=
\sum_{\ell=0}^{\infty}\sum_m
\left(a_{\ell m}r^\ell+b_{\ell m}r^{-\ell-1}\right)Y_{\ell m}(\omega).
]
For each (ell), rotation by (Q) acts unitarily on the finite-dimensional degree-(ell) spherical-harmonic space. Equation (3) therefore requires an eigenvalue of modulus (\lambda^{-\ell}) for the growing coefficient and (\lambda^{\ell+1}) for the decaying coefficient (equivalently their reciprocals, depending on which side of (3) is used). For (ell\ge1), neither can equal a unit-modulus eigenvalue of the rotation representation. For (ell=0), the constant mode survives, but the (r^{-1}) mode does not; the additive constant (c) must be zero because no nonconstant radial harmonic mode has a constant increment under dilation. Thus (\phi) is constant and
[
\boxed{\operatorname{div}V_\infty=0,\quad
\operatorname{curl}V_\infty=0
\quad\Longrightarrow\quad V_\infty=0.}
	ag{4}
]

A more direct equivalent proof compares the spherical-harmonic coefficients in (3): the dilation factors are positive powers of (\lambda\), while all eigenvalues of the rotation matrices have modulus one.

## 3. Solenoidal detector follows automatically

If the zero-limit branch is excluded by the global (L^2)-propagation/ESS argument, then (V_\infty\ne0). By (4), its curl is nonzero as a distribution on some compact subset of the punctured space. Choose (B\in C_c^\infty(\mathbb R^3\setminus\{0\};\mathbb R^3)) with
[
\langle\operatorname{curl}V_\infty,B\rangle\ne0,
]
and set (\Phi=\operatorname{curl}B). Then (\Phi\in C_c^\infty), (\operatorname{div}\Phi=0), and
[
\langle V_\infty,\Phi\rangle\ne0
]
(up to the conventional sign in the distributional curl pairing).

Therefore the moving-tail limit is not merely nonzero: it has a nontrivial compactly supported solenoidal detector. The remaining quantitative issue is to obtain a certified lower bound for this pairing from the actual approximate-profile/certificate data.

## 4. Proof obligations and caveats

1. Confirm the exact orientation of (O) in the profile periodicity; (1) changes by (O\leftrightarrow O^{-1}) if the convention is reversed, but the unitary spectral argument is unchanged.
2. The limit is initially defined on (\mathbb R^3\setminus\{0\}); the potential argument is on this punctured domain.
3. The spherical-harmonic expansion is valid for harmonic functions on annuli and the coefficient comparison follows by varying (r) and using uniqueness of the expansion. State the convergence mode or apply it on nested annuli.
4. This proves existence of some detector (\Phi), not a numerical lower bound for a preselected detector. The latter still requires certificate data and interval verification.

This closes the qualitative “curl-free limit” loophole in the moving-tail detector argument, conditional on the nonzero-limit result.
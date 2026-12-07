# Stokeslet equality-mode projection and symmetry fixed-space test

Date: 2026-12-07
Task: NS-46
Evidence: R1 exact representation-theoretic criterion with R2 rational matrix/profile regression.

## The equality mode

The sharp 4/3 curl-to-gradient quotient has a degree-one, zero-log-frequency equality mode given by the Stokeslet angular profile
[
V_a(\omega)=\frac12\big(a+(a\cdot\omega)\omega\big),\qquad a\in\mathbb R^3.
]
Its radial/tangential decomposition is
[
A_a=a\cdot\omega,\qquad B_a=\frac12\nabla_{S^2}(a\cdot\omega),
]
and \(div_{S^2}B_a=-A_a\), so \(r^{-1}V_a\) is divergence-free.

For normalized sphere average \(\langle f\rangle=(4\pi)^{-1}\int_{S^2}f\,d\omega\), the three basis fields \(V_{e_i}\) are orthogonal and satisfy
\(\langle V_{e_i},V_{e_j}\rangle=\frac12\delta_{ij}\).
Thus the coefficient of the orthogonal projection of a general angular field V onto the Stokeslet subspace is
[
a_i=2\langle V,V_{e_i}\rangle
=\langle V_i+(V\cdot\omega)\omega_i\rangle.
]
This is a linear moment that can be extracted from the certified angular field.

## Group-theoretic elimination criterion

For an orthogonal matrix R, define the polar-vector action
\((T_RV)(\omega)=R V(R^T\omega)\).
A direct calculation gives
[
T_RV_a=V_{Ra}.
]
The Stokeslet subspace is invariant under T_R, so its orthogonal projection commutes with T_R. If V is equivariant under each certified generator R_j, then its Stokeslet coefficient obeys
[
R_j a=a\quad\text{for every generator }j.
]
Therefore the Stokeslet is eliminated exactly when
[
\bigcap_j\ker(R_j-I)=\{0\},
]
equivalently when the vertically stacked matrix with blocks R_j-I has full column rank three.

For a nontrivial k-fold rotation (k>=3) about an axis n, the first generator's fixed space is span{n}. A second generator eliminates the equality mode precisely when it does not fix n. A second rotation about the same axis or a reflection in a plane containing n does **not** eliminate it. This is the precise certificate-level condition; the mere presence of two symmetry generators is insufficient.

## Why the nonlinear pressure dipole cannot detect this mode

The Stokeslet profile is antipodally even:
\(V_a(-\omega)=V_a(\omega)\). Hence \(|V_a|^2\) is even, while \(\omega |V_a|^2\) is odd. Also \(A_a(-\omega)=-A_a(\omega)\) and \(B_a(-\omega)=B_a(\omega)\), so \(A_aB_a\) is odd. Therefore the global nonlinear pressure-dipole functional
[
d(V)=-\left\langle\omega|V|^2+2AB\right\rangle
]
satisfies \(d(V_a)=0\) for every a. The pressure-dipole calculation in NS-38/NS-39 cannot by itself rule out the 4/3 Stokeslet equality mode. A separate linear Stokeslet projection or a symmetry fixed-space check is necessary.

## Certificate/verifier implication

The verifier must:
1. Parse the actual orthogonal matrices for the symmetry generators, not just check that two keys are present.
2. Verify the stated polar-vector equivariance on every relevant field.
3. Compute the common fixed space of the generators using exact arithmetic when possible, or outward-rounded interval rank/singular-value bounds.
4. If the common fixed space is nontrivial, extract and rigorously bound the Stokeslet coefficient a; do not infer a=0 from k-fold rotational symmetry alone.

No claim is made here about the actual Appendix B generators: their exact matrices and action convention must be read from the paper/certificate before applying the criterion. Eliminating this equality mode removes one spectral obstruction but does not by itself establish a larger coercive constant; the next admissible spectral infimum must be recomputed.

## Validation

Run `python3 research/test_dss_stokeslet_symmetry_fixed_space.py`. The checker uses exact Fraction arithmetic for the profile moments and rational orthogonal generators, and exact Gaussian elimination for the common fixed-space dimensions. It validates the algebraic criterion, not the candidate certificate.

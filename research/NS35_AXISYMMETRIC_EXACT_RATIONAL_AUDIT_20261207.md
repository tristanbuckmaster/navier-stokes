# NS-35 independent exact-rational axisymmetric audit

Date: 2026-12-07
Evidence: R2 for the stated axisymmetric polynomial identities; R1 remains the general analytic theorem. No profile-existence, certificate, or blow-up claim.

## Scope

This is an independent algebraic regression of the degree-one pressure-dipole boundary identity in the axisymmetric subclass. It does not use the certificate or assume that a candidate DSS profile exists.

Let mu=cos(theta), let B=b(mu) grad_S(mu), and impose the leading divergence-free condition
\[
A+\operatorname{div}_{S^2}B=0,
\qquad
A=-(1-\mu^2)b' +2\mu b.
\]
The leading degree-minus-one angular field is V=A omega+B. Its radial convective coefficient is
\[
C_r=-A^2+b(1-\mu^2)A'-b^2(1-\mu^2).
\]
The tangential covariant convective term is
\[
C_T=\left[b(1-\mu^2)b'-\mu b^2\right]\nabla_S\mu.
\]

For any polynomial b with rational coefficients, all expressions above are polynomials in mu. The sphere integral of an axisymmetric z-component is 2 pi times the exact integral from -1 to 1, so it can be evaluated using Fraction arithmetic with no quadrature.

## Identities tested

1. The integrated leading convective vector vanishes:
\[
\int_{S^2}(C_r\omega+C_T)\,d\omega=0.
\]
The checker tests the z-component; axisymmetry forces the other two components to vanish.

2. The exact boundary-flux expression for the first pressure-source moment agrees with the reduced angular-tail expression:
\[
\int_{S^2}(C_r\omega-A V)\cdot e_z\,d\omega
=
-\int_{S^2}\left[\mu(A^2+|B|^2)+2A B\cdot e_z\right]d\omega.
\]

3. The test family includes nonzero dipoles, so the equality is not validated only in a parity-degenerate zero case.

## Reproduction

From the NS-35 task checkout:

```sh
python3 -B -W error research/check_ns35_axisymmetric_flux_identity_exact.py
```

Observed exact-rational output:

- Seven rational polynomial choices for b passed.
- The integrated leading convective vector was zero in every case.
- Four of the seven choices produced nonzero dipoles.
- For each choice, the boundary-flux and reduced-tail moments agreed exactly.
- Nonzero sample moments included -8/3, 2228/1575, 148/63 and 3826159/6548850.

The separate NS-35 positive-delta exponent checker and the existing exact angular pressure-dipole checker also passed during this session.

## Limitations and next step

This regression covers only the axisymmetric polynomial subclass and the angular algebra. It does not verify the general sphere integration-by-parts proof, the differentiated positive-delta remainder estimates, canonical pressure Green representation for an actual candidate profile, or any numerical certificate.

The next decisive task is to derive the same identity in a complete vector spherical-harmonic basis, including non-axisymmetric poloidal/toroidal cross terms, and compare the resulting mode couplings with the claimed profile's certificate data when those data are available.

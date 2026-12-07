# Finite-Fourier Hodge audit with the periodic harmonic correction

## Statement

For a nonzero Fourier wave vector $k\in\mathbb Z^3$, define the Leray projection
$$
P_k f=f-k\frac{k\cdot f}{|k|^2}.
$$
Orthogonal decomposition into longitudinal and solenoidal parts gives
$$
f=P_kf+k\frac{k\cdot f}{|k|^2},\qquad k\cdot P_kf=0,
$$
and therefore
$$
|P_kf|^2=\frac{|k\times f|^2}{|k|^2}.
$$
This is the modewise identity behind
$\|\mathbb PF\|_{L^2}=\|\nabla\times F\|_{\dot H^{-1}}$
for suitable whole-space fields, subject to the homogeneous low-frequency
realization and decay assumptions.

## The zero-mode qualification

On the three-torus, the zero Fourier mode is harmonic. It has zero curl,
but the Leray projection leaves it unchanged. Thus
$$
\boxed{
\|\mathbb PF\|_{L^2(\mathbb T^3)}^2
=
\|\nabla\times F\|_{\dot H^{-1}(\mathbb T^3)}^2
+
|\widehat F(0)|^2.
}
$$
The curl-only identity is valid on the zero-mean subspace. Omitting this
term silently loses constant divergence-free vector fields.

On $\mathbb R^3$, an $L^2$ Fourier transform has no nonzero point-mass at
frequency zero, so the torus harmonic correction is not an additional
$L^2$ mode. Nevertheless, constants and other non-decaying harmonic
distributions must be excluded by the function-space hypotheses; one
cannot transfer the torus statement to the whole space without stating
the domain and low-frequency convention.

## Exact regression

The companion checker checks several rational nonzero Fourier modes,
including purely longitudinal and purely solenoidal cases. It verifies
the projected divergence constraint, orthogonality, Pythagorean energy
decomposition, curl / homogeneous-negative-one multiplier identity, and
the nonzero periodic harmonic mean correction.

All calculations use exact rational arithmetic.

## Scope and limitations

This is an exact finite-dimensional Fourier algebra regression. It does
not prove the continuum Fourier theorem, decay needed for integration by
parts, existence of a DSS profile, pressure reconstruction for a
particular candidate, certificate validity, profile-to-solution
stability, or finite-time blow-up. A finite-mode check cannot certify
the tail or zero-frequency behavior of an actual profile.

The practical certificate rule is to record the spatial domain, mean-mode
normalization, homogeneous negative-one convention, and tail hypotheses
alongside any claimed Leray/curl residual bound.

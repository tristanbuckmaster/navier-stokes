# Fractional angular gain for unitary-Floquet DSS pressure resolvents

Date: 2026-12-07  Evidence: R1 theorem under stated scalar mode hypotheses; R2 exact-rational regression.

## Theorem

Let `P>0`, `omega_1=2 pi/P`, `ell>=0`, `x_ell=ell(ell+1)`, and `a_ell=2 ell+1`. Let the angular monodromy `U` be unitary, commute with the spherical Laplacian, and act as the identity on the degree-zero subspace (constants): `U|_{H_0}=I`. This last hypothesis holds for monodromy induced by a spatial orthogonal transformation, but not for an arbitrary unitary commuting with the Laplacian. On each monodromy eigenspace write its eigenvalue as `exp(2 pi i alpha)`, `alpha in [0,1)`, so Floquet frequencies are `lambda=omega_1(n+alpha)`. Consider

`Q'' - a_ell Q' = -H`,

with the invariant degree-zero temporal mean removed. For every real `0 <= theta <= 1`, the derivative multiplier satisfies

`||Q'||_{L2_F H^(s+theta)(S2)} <= C_theta ||H||_{L2_F H^s(S2)}`,

where

`C_theta = max{ (1+omega_1^2)^(-1/2), 3^(theta/2-1) }`.

The constant is the sharp uniform supremum over all unitary monodromies commuting with the spherical Laplacian. In particular, no positive Floquet gap is needed in nonconstant angular sectors, but the invariant degree-zero mean must be removed.

## Proof

For `lambda != 0`, Fourier transformation gives `Q'_n=H_n/(a_ell-i lambda)`. The squared ratio of the angular Sobolev weights and the multiplier is

`R_(ell,lambda,theta)^2 = (1+x_ell)^theta / ((2 ell+1)^2+lambda^2)`.

For `ell=0`, the explicit hypothesis `U|_{H_0}=I` forces `alpha=0`. Mean removal then removes `n=0` and leaves `|lambda|>=omega_1`, hence `R^2<=1/(1+omega_1^2)`, with equality at the first temporal harmonic.

For `ell>=1`, `x_ell>=2` and `(2ell+1)^2=4x_ell+1`. Discarding `lambda^2>=0` gives

`R^2 <= f_theta(x_ell) := (1+x_ell)^theta/(4x_ell+1)`.

For real `theta in [0,1]`,

`d/dx log f_theta = theta/(1+x)-4/(4x+1) <= 1/(1+x)-4/(4x+1) < 0`.

Thus `f_theta(x_ell)<=f_theta(2)=3^theta/9`, proving the stated bound. The nonconstant-sector supremum is approached with `ell=1` and nonzero `lambda -> 0`, realizable by a sequence of rotation twists whose degree-one eigenphase tends to an integer. The constant-sector identity hypothesis is essential for a uniform constant over the monodromy class: if an arbitrary commuting unitary is allowed to carry a degree-zero phase `alpha_0 != 0`, the `n=0` mode has `lambda=omega_1 alpha_0` and its multiplier tends to one as `alpha_0 -> 0`, violating the displayed constant whenever that constant is strictly below one. The degree-zero supremum is attained at `|lambda|=omega_1`. Taking the larger of these two independent suprema proves sharpness.

At `lambda=0`, the mode equation imposes `H_n=0`; the constant part of `Q` is a gauge. It is not included in the derivative estimate.

## Sharpness and limitations

The theorem is not valid for all unitaries in the commutant of the spherical Laplacian unless the degree-zero action is fixed to the identity. The exact-rational checker includes a counterexample showing failure for a small nonzero constant-mode phase.

- `theta=1` recovers the one-derivative estimate with nonconstant-sector constant `1/sqrt(3)`.
- `theta=0` gives the corresponding unweighted estimate.
- No uniform gain with `theta>1` is possible: as `ell -> infinity` and `lambda -> 0`, `R^2` grows like `x_ell^(theta-1)/4`.
- This is a scalar radial-mode resolvent statement. It does not prove that the Navier–Stokes pressure equation reduces to this scalar equation for every vector/tensor component, nor that the nonlinear source has the required Sobolev regularity.
- It does not provide a bound for `Q` itself. Such a bound still requires a quantitative lower bound on every nonzero Floquet frequency carrying source.
- Pressure reconstruction, the global Riesz component, core matching, finite-energy localization, and nonzero profile existence remain independent obligations.

## Dependencies and relation to prior work

This is a fractional-regularity strengthening of the unitary-Floquet one-derivative estimate recorded in the 2026-12-07 branch work. It is compatible with the all-degree periodic resolvent work in NS-37 and the relative-periodic tail-isometry work in NS-40, but does not replace their source, pressure, or tail hypotheses. The theorem is stated directly here so that it depends only on the scalar mode equation and the unitary monodromy assumptions above.

## Validation

Run `python3 -B research/test_ns57_fractional_floquet_angular_gain.py`. The checker uses exact rational arithmetic for rational `theta=p/q`, period/frequency samples, and angular degrees. The continuous monotonicity argument above, not the finite sample, proves the all-degree statement.

Evidence level: R1 for the displayed abstract theorem; R2 for exact-rational regression. No Navier–Stokes blow-up claim follows.

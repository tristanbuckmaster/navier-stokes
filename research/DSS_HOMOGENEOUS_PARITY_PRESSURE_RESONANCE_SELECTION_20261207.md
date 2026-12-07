# Homogeneous parity excludes every decaying pressure resonance

Date: 2026-12-07
Status: exact algebraic selection rule for finite homogeneous expansions; candidate hypotheses remain to be checked.

## Statement

Suppose a velocity expansion has homogeneous terms (U_j) satisfying
[
U_j(-x)=(-1)^jU_j(x),qquad deg U_j=-j.
]
The quadratic pressure source contributed by a pair ((j,k)) is
[
F_{jk}=partial_ipartial_jigl((U_j)_i(U_k)_jigr).
]
The product has inversion parity ((-1)^{j+k}). Two derivatives preserve parity, so (F_{jk}) also has parity ((-1)^{j+k}). Its homogeneity degree is (-(j+k+2)).

Solving (-Delta q_{jk}=F_{jk}) gives a pressure term of degree (-(j+k)). A decaying spherical-harmonic resonance of degree (ell) occurs only at the indicial root
[
alpha=-(ell+1),
]
hence only when (j+k=ell+1).

But then the source parity is
[
(-1)^{j+k}=(-1)^{ell+1},
]
whereas (Y_ell(-omega)=(-1)^ell Y_ell(omega)). They have opposite parity. Therefore the resonant spherical projection vanishes:
[
oxed{Pi_ell F_{jk}=0quad	ext{whenever }j+k=ell+1.}
]

This is a termwise selection rule for every pair in a finite homogeneous expansion. For an infinite expansion, convergence and termwise differentiation/projection must be justified separately.

## Consequence for the inverse-radius leading tail

For (U_1) of degree (-1), the (U_1otimes U_1) pressure source has degree (-4), so its possible decaying pressure resonance is (ell=1). Since (U_1) is odd, its quadratic tensor is even, and its double divergence is even. The degree-one harmonic is odd. Thus the (r^{-4}Y_1) coefficient vanishes identically under the stated parity hypothesis.

This removes the conditional (r^{-2}log r,Y_1) pressure term from the leading (U_1otimes U_1) interaction. It does not remove nonresonant pressure tails, resonances from terms that violate the parity hierarchy, or effects of a remainder whose asymptotics are not controlled.

## Proof boundary and falsification checklist

1. Verify the actual candidate satisfies (U_j(-x)=(-1)^jU_j(x)) for every retained homogeneous coefficient.
2. Verify the expansion is differentiable termwise to the order used in the pressure equation.
3. Control the remainder and the nonlocal contribution from the interior to the canonical pressure.
4. For rotating DSS, establish the parity in a fixed or co-rotating frame and ensure the rotation preserves inversion.
5. Do not infer profile existence, smoothness, finite energy, or blow-up from this selection rule.

## Validation

Run:
`python3 research/check_dss_pressure_parity_selection_20261207.py`

The exact-rational checker verifies the indicial roots, parity mismatch, and the separate (l=1) pressure-to-radial-log coefficient match. It does not evaluate any candidate profile's angular coefficients.

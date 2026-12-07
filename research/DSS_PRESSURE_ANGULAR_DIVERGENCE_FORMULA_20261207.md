# Angular formula for the degree-one DSS pressure resonance

Date: 2026-12-07  
Status: exact differential identity for a smooth homogeneous leading tensor; candidate-specific angular data not supplied.

## 1. Setup

Let
[
W_i(x)=r^{-1}A_i(\omega),\qquad r=|x|,\quad \omega=x/r,
]
where (A:S^2\to\mathbb R^3) is smooth. The quadratic pressure tensor is
[
T_{ij}(x)=W_iW_j=r^{-2}F_{ij}(\omega),\qquad F_{ij}=A_iA_j.
]
The canonical pressure solves
[
-\Delta q=\partial_i\partial_jT_{ij}.
]

For a smooth angular scalar/tensor component define the tangential derivative
[
D_j=(\delta_{jk}-\omega_j\omega_k)\partial_{\omega_k},
]
where any smooth extension off the sphere may be used; the projected derivative is independent of the extension.

## 2. Exact two-divergence formula

Differentiating a homogeneous angular field gives
[
\partial_j(r^\lambda F_{ij}(\omega))
=r^{\lambda-1}\big(\lambda\omega_jF_{ij}+D_jF_{ij}\big).
]
For (\lambda=-2), set
[
G_i(\omega)=-2\omega_jF_{ij}(\omega)+D_jF_{ij}(\omega).
]
A second differentiation yields
[
\boxed{
\partial_i\partial_j(r^{-2}F_{ij}(\omega))
=r^{-4}\mathcal S_F(\omega),\qquad
\mathcal S_F=-3\omega_iG_i+D_iG_i.
}
\tag{1}
]
This gives the complete leading angular pressure source, not merely its scaling.

The degree-one coefficient in direction (a\in S^2) is therefore
[
\boxed{
s_1(a)=\frac{3}{4\pi}\int_{S^2}(a\cdot\omega)
\big[-3\omega_iG_i+D_iG_i\big]d\omega.
}
\tag{2}
]
Equation (2) is an explicit angular functional of the leading velocity coefficient (A). It can be evaluated from a concrete profile's asymptotic angular data.

## 3. Parity consequence

If (A(-\omega)=-A(\omega)), then (F_{ij}(-\omega)=F_{ij}(\omega)). Tangential differentiation reverses parity, so (D_jF_{ij}) is odd and (\omega_jF_{ij}) is odd. Thus (G_i) is odd. It follows that both (\omega_iG_i) and (D_iG_i) are even, hence
[
\mathcal S_F(-\omega)=\mathcal S_F(\omega).
]
Since (a\cdot\omega) is odd, (2) gives
[
\boxed{s_1(a)=0.}
]
This recovers the degree-one pressure-resonance cancellation directly from the full angular source formula. It does not require an angular harmonic truncation.

The implication is conditional on the leading coefficient actually having inversion-odd parity. The current checked-in certificate interface does not instantiate the profile order (m), so the even-order symmetry gate remains unselected for the external candidate.

## 4. Algebraic sanity check

For constant symmetric (F), (D_jF_{ij}=0), so (1) reduces to
[
\mathcal S_F(\omega)=8\omega_iF_{ij}\omega_j-2\operatorname{tr}F.
]
This agrees with direct Cartesian differentiation:
[
\partial_i\partial_j(r^{-2}F_{ij})
=-2r^{-4}\operatorname{tr}F+8r^{-6}x_iF_{ij}x_j.
]
The source is even, and its degree-one projection vanishes.

## 5. Limitations and next test

- Formula (1) concerns the leading homogeneous term only.
- Passing from (W=r^{-1}A+o(r^{-1})) to the corresponding pressure asymptotic requires differentiated remainder estimates and control of the nonlocal interior contribution.
- The actual (A) from the certificate is not present in the checked-in repository; no numerical value of (s_1) is asserted.
- For a rotating discretely self-similar profile, first express the leading angular coefficient in the co-rotating frame before taking the time-period average.

Next falsifiable step: obtain the candidate's exact or interval-enclosed (A), evaluate (2) with outward-rounded angular quadrature or exact harmonic coefficients, and independently compare the result with the parity prediction when the concrete order is known.

This is an exact leading-source identity and a conditional cancellation criterion, not a profile construction or blow-up proof.

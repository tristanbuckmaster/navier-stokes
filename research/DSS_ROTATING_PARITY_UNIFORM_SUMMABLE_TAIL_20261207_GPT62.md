# Rotating-DSS parity and summable-tail pressure resonance exclusion

Date: 2026-12-07
Status: conditional theorem extending the summable-tail parity result to a fixed orthogonal DSS monodromy; not a profile construction or blow-up result.
Parent: `DSS_INFINITE_PARITY_SUMMABLE_TAIL_PRESSURE_RESONANCE_20261207_GPT62.md`.

## 1. Setup

Let (Q\in O(3)) be fixed (in the Navier–Stokes setting, take (Q\in SO(3))). On (r\ge R_0), suppose
[
W(s,r,\omega)=\sum_{j\ge1}r^{-j}A_j(s,\omega),
\qquad A_j(s,-\omega)=(-1)^jA_j(s,\omega),
]
and the coefficients obey the rotating recurrence
[
A_j(s+P,\omega)=Q A_j(s,Q^T\omega).
\tag{1}
]
Assume the uniform-in-phase summability bound
[
\boxed{\quad
\sup_{s\in[0,P]}
\sum_{j\ge1}(1+j)^2R_0^{-j}
\|A_j(s,\cdot)\|_{C^2(S^2)}<\infty.
\quad} \tag{H_Q}
]
Assume the coefficient maps are measurable in (s), and that their representatives are chosen so (1) holds at every phase where the profile equation is asserted. This hypothesis gives uniform absolute convergence in (s) of the spatially twice-differentiated tail series and of its quadratic pressure source.

## 2. Main statement

For every phase (s), every pair ((j,k)) contributes to the pressure source
[
S_{jk}(s,x)=\partial_a\partial_b
\big((U_j)_a(U_k)_b\big),\qquad U_j=r^{-j}A_j(s,\omega).
]
It is homogeneous of degree (-(j+k+2)) and has inversion parity ((-1)^{j+k}). A decaying harmonic pressure mode of degree (ell) resonates only when
[
\ell=j+k-1.
]
The resonant spherical harmonic has parity ((-1)^\ell=(-1)^{j+k-1}), opposite to the source. Therefore the resonant projection of every (S_{jk}) vanishes.

The uniform convergence in ((H_Q)) permits termwise differentiation and spherical projection. Thus the sum over all pairs has zero resonant projection at every phase, not merely after a period average.

**Theorem.** Under ((H_Q)), the tail-generated resonant coefficients in the canonical pressure Poisson source vanish at every similarity phase and every finite homogeneous order. The conclusion is invariant under the fixed orthogonal monodromy (Q). No logarithmic pressure term is forced by these resonant tail coefficients.

## 3. Why rotation does not break the parity selection

Inversion commutes with every linear orthogonal map:
[
Q^T(-\omega)=-(Q^T\omega).
]
Consequently (1) preserves the parity class:
[
A_j(s+P,-\omega)
=Q A_j(s,-Q^T\omega)
=(-1)^j Q A_j(s,Q^T\omega)
=(-1)^j A_j(s+P,\omega).
]
Also, the (C^2(S^2)) norm is equivalent under a fixed orthogonal change of coordinates. Thus the recurrence does not alter the summability class or the parity cancellation.

The canonical pressure source transforms covariantly:
[
S(s+P,x)=S(s,Q^Tx)
]
under the matching velocity recurrence. This is consistent with the separate pressure-covariance lemma. The parity cancellation itself is phasewise and does not require averaging in the laboratory frame.

## 4. Important non-conclusions

1. The result does not show that any candidate DSS profile has the homogeneous expansion or satisfies ((H_Q)).
2. It does not control the differentiated remainder omitted from the series.
3. It does not determine nonresonant pressure coefficients or the interior-generated harmonic pressure field.
4. It does not remove the rotating degree-one momentum Floquet defect (R^3(Q-I)f(0,R)). Pressure resonance cancellation and the velocity boundary trace are independent.
5. It does not justify dropping the angular generator in a co-rotating frame.
6. It does not imply finite energy, classical regularity, or blow-up.

## 5. Proof sketch and convergence gate

The derivative bound for a homogeneous term is
[
\|\nabla^m U_j(s,r,\cdot)\|
\le C_m(1+j)^m r^{-j-m}
\|A_j(s,\cdot)\|_{C^m},\quad m\le2.
]
The uniform bound ((H_Q)) therefore gives a summable majorant for the velocity derivatives through order two. The quadratic source series and its spherical projections converge absolutely and uniformly in phase. Since each pairwise resonant projection is zero by parity, the total resonant projection is zero.

The rotation covariance is only used to ensure the recurrence and phasewise coefficient class are compatible. The algebraic parity argument is local in phase and would also apply to a nonperiodic family satisfying the same uniform bound and parity.

## 6. Candidate-profile application checklist

- Extract the exact (Q), (P), and the coefficient recurrence from the theorem/certificate interface.
- Verify inversion parity of each homogeneous coefficient in the same frame.
- Prove a uniform weighted (C^2) summability estimate, or a rigorously equivalent condition.
- Bound the differentiated remainder separately.
- Fix the canonical pressure normalization and isolate interior harmonic terms.
- Continue to test the degree-one transverse Floquet boundary term independently.

**Conclusion:** fixed rotating DSS monodromy is compatible with the all-orders parity exclusion when the homogeneous tail is uniformly summable in a twice-differentiable angular norm. This removes the need to assume ordinary periodicity for the pressure-resonance cancellation, but leaves the substantive candidate-tail and momentum-trace estimates open.

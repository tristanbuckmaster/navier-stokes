# Phase-uniform C2 pressure-source tails for relative-periodic DSS profiles

Date: 2026-12-07
Task: NS-40
Evidence: R1 conditional covariance/compact-period lemma with R2 exact orthogonal-isometry regression.

## Setting

Let Q be a fixed orthogonal 3x3 matrix and suppose the velocity profile is relative-periodic:
[
W(s+P,y)=QW(s,Q^Ty).
]
Assume the leading homogeneous field W0(s,r omega)=r^-1 V(s,omega) obeys the same recurrence, and write R=W-W0. For some delta>0 and R0>1, suppose the one-period differentiated tail seminorms are finite:
[
M_k:=\sup_{0\le s\le P,\ r\ge R_0,\ \omega\in S^2}
r^{1+\delta+k}|\nabla_y^kR(s,r\omega)|<\infty,
\qquad k=0,1,2.
]
Assume also W0(s) is divergence-free for every s and its angular C2 norms are bounded on [0,P].

## Theorem

The differentiated remainder bounds propagate to every similarity time with exactly the same constants:
[
\sup_{s\in\mathbb R,\ r\ge R_0,\ \omega\in S^2}
r^{1+\delta+k}|\nabla_y^kR(s,r\omega)|=M_k,
\qquad k=0,1,2.
]
Consequently, the degree-one pressure-source coefficient from NS-39 satisfies a phase-uniform bound
[
\sup_{s\in\mathbb R}|h_a(s,r)|\le C r^{-4-\delta}
\]
for every unit vector a, with C depending only on the one-period bounds and the angular C2 bound for V. Moreover, its vector coefficient obeys the twisted covariance (h(s+P)=Qh(s)), as in PR #1246.

## Proof

The recurrence for W and W0 implies
[
R(s+P,y)=QR(s,Q^Ty).
]
Differentiating k times gives
[
\nabla_y^kR(s+P,y)
=Q\,[\nabla_y^kR(s,Q^Ty)]\,(Q^T)^{\otimes k}.
]
Since Q is orthogonal, it preserves Euclidean tensor norms, and |Q^Ty|=|y|. Thus each weighted tail seminorm is invariant under s -> s+P. Iteration in both directions reduces every s to a representative in [0,P], proving the global bounds.

Apply the NS-39 annular-flux cancellation and C2 remainder estimate at each s. The constants are uniform because the remainder seminorms and the angular C2 norms are bounded on one compact period. Orthogonal covariance of the nonlinear pressure source yields h(s+P)=Qh(s), consistent with the independently established relative-DSS coefficient law in PR #1246.

## Explicit uniform constant

For clarity, define phase-uniform constants (Euclidean/Frobenius norms) by

    K_j = sup_{0<=s<=P, r>=R0, omega} r^(1+j) |nabla^j W0(s,r omega)|,
    M_j = sup_{0<=s<=P, r>=R0, omega} r^(1+delta+j) |nabla^j R(s,r omega)|,

for j=0,1,2, and take R0>=1. Put

    C1 = 2 K1 M1 + K2 M0 + K0 M2 + M1^2 + M0 M2.

Differentiating the three cross terms

    N(W)-N(W0) = R dot grad W0 + W0 dot grad R + R dot grad R

shows |nabla(N-N0)|_F <= C1 r^(-4-delta): the first two terms contribute K1 M1 + K2 M0 and K1 M1 + K0 M2; the last contributes M1^2 + M0 M2, using r^(-delta)<=1. Since |div D|<=sqrt(3)|nabla D|_F and |a dot omega|<=1, the normalized degree-one projection obeys the explicit estimate

    |h_a(s,r)| <= 3 sqrt(3) C1 r^(-4-delta).

Every K_j and M_j is invariant under the orthogonal twist, so this same constant holds for all s in R, not merely a period-dependent unspecified O-constant.


## Exact-rational regression

The checker uses a rational quarter-turn matrix and exact rank-k tensor transforms for k=0,1,2. It verifies orthogonality and preservation of Frobenius norms for representative rational tensors. This supports the isometry step; the proof above establishes the general tensor identity.

## Limitations and next obligation

This does not derive the one-period C2 tail bounds from the Alpöge–Buckmaster certificate or from the profile equation. It shows that once those bounds are established uniformly on one relative-DSS period, no additional loss occurs from iterating an orthogonal twist. The candidate still needs a rigorous C2 tail estimate and pressure/certificate correspondence. No profile existence or blow-up theorem follows.

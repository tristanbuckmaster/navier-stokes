# Quantitative finite-codimensional stable-slice correction for compactly supported DSS data

**Date:** 2026-12-05  
**Status:** conditional functional-analytic lemma; paper-specific transversality and compact-support hypotheses remain to be checked.  
**Target:** combine the divergence-free cutoff approximation with finite-dimensional stability constraints without losing smoothness, compact support, finite energy, or the cutoff convergence rate.

## 1. Input from divergence-free localization

Let (W\in C^\infty(\mathbb R^3;\mathbb R^3)) be divergence-free with
[
|W(y)|\le C_0(1+|y|)^{-1},\qquad
|\nabla W(y)|\le C_1(1+|y|)^{-2}.
]
The Bogovskii cutoff construction gives, after choosing the mollification precision separately for each (R\), a field
[
U_R\in C_c^\infty(\mathbb R^3;\mathbb R^3),\qquad
\nabla\cdot U_R=0,
]
such that
[
\|U_R-W\|_{\dot H^1}\le C_0'R^{-1/2},
\qquad
\|U_R\|_2^2\le C_1'R.
\tag{1}
]
Here (W\) need not belong to (L^2); each finite-(R) datum (U_R) does. The (R^{-1/2}) rate includes the mollification error: choose that error to be at most a fixed multiple of (R^{-1/2}).

## 2. Exact correction for a linear stable slice

Let
[
X=\dot H^1_\sigma(\mathbb R^3),\qquad
K=\ker L,
\qquad L:X\to\mathbb R^N
]
where (L) is bounded and surjective. Suppose there is an (N)-dimensional space
[
E=\operatorname{span}\{\phi_1,\ldots,\phi_N\}
\subset C_{c,\sigma}^\infty(\mathbb R^3)
]
such that (L|_E:E\to\mathbb R^N) is an isomorphism. Let (A_{ij}=L_i(\phi_j)), so (A) is invertible.

Write (e_R=U_R-W), and set
[
c_R=-A^{-1}L(e_R),\qquad
h_R=\sum_{j=1}^N(c_R)_j\phi_j.
]
Then
[
L(e_R+h_R)=L(e_R)+Ac_R=0.
]
Boundedness of (L), finite dimensionality of (E), and (1) imply
[
\|h_R\|_{\dot H^1}+\|h_R\|_2
\le C_E\|e_R\|_{\dot H^1}
\le C R^{-1/2}.
\tag{2}
]
Thus the corrected datum (U_R+h_R) lies on the linear stable slice and
[
\|(U_R+h_R)-W\|_{\dot H^1}\le C R^{-1/2}.
\tag{3}
]

## 3. Nonlinear stable-manifold correction

A nonlinear version holds if the stability theorem supplies a local (C^1) manifold (\mathcal M\subset X) through zero, with tangent space (K=T_0\mathcal M), and a bounded splitting
[
X=K\oplus E
]
where (E\subset C_{c,\sigma}^\infty) is finite dimensional. Assume the local graph representation
[
\mathcal M=\{k+\Phi(k):k\in K,\ \|k\|_X<r\},
]
with (\Phi:K\to E) of class (C^1), (\Phi(0)=0), and (D\Phi(0)=0).

Decompose (e_R=k_R+e_R^E) using the bounded projections and define
[
\widetilde e_R=k_R+\Phi(k_R)\in\mathcal M,
\qquad
h_R=\widetilde e_R-e_R=\Phi(k_R)-e_R^E\in E.
]
Local boundedness of (D\Phi) and the bounded projections give
[
\|h_R\|_{\dot H^1}+\|\widetilde e_R\|_{\dot H^1}
\le C\|e_R\|_{\dot H^1}
\le C R^{-1/2}.
\tag{4}
]
If (\Phi\) is (C^{1,1}), (D\Phi(0)=0) gives the sharper graph estimate (\|\Phi(k_R)\|_X=O(\|k_R\|_X^2)), but this is not needed for (4).

## 4. Quantified support and energy cost

Because every basis vector of (E) is smooth, compactly supported, and divergence-free, every (h_R\in E) has the same properties. Therefore
[
U_R^{\mathrm{stab}}=U_R+h_R
]
is smooth, compactly supported, exactly divergence-free, and finite-energy. If the supports of the basis vectors lie in a fixed ball (B_{R_E}), then for (R\ge R_E/3) the corrected datum is supported in (B_{3R}).

On a fixed finite-dimensional space, the (L^2) and (\dot H^1) norms are equivalent. Hence (2) or (4) gives (\|h_R\|_2=O(R^{-1/2})), and
[
\boxed{
\|U_R^{\mathrm{stab}}\|_2^2\le C R.
}
\tag{5}
]
Thus the finite-codimensional correction does not change the linear-in-(R) kinetic-energy cost of the cutoff.

Equations (3)–(5) give a useful trade-off. To achieve a prescribed (\dot H^1) distance at most (\varepsilon), choose (R\gtrsim\varepsilon^{-2}); the resulting finite initial energy is at most (C\varepsilon^{-2}). This is finite for every fixed (\varepsilon>0), but is not uniform as (\varepsilon\to0).

## 5. Exact paper-specific obligations

The lemma does **not** establish that the Alpöge–Buckmaster stability theorem has the required structure. An independent audit must determine:

1. Whether the admissible set is a linear slice or a (C^1) stable manifold in the exact perturbation space used by the theorem.
2. Whether the constraint map is bounded and surjective, and whether (L|_E) is invertible; or, in the nonlinear case, whether a bounded splitting and local graph theorem actually apply.
3. Whether the finite-dimensional complement can be spanned by compactly supported, smooth, divergence-free fields. Smooth eigenfunctions alone do not suffice.
4. Whether the theorem has phase, symmetry, modulation, or additional conservation constraints that enlarge the finite-codimensional system.
5. Whether the corrected datum lies in the precise neighborhood required by the nonlinear stability theorem.
6. Whether the theorem's topology permits finite-energy data whose energy grows like (O(\varepsilon^{-2})) as the profile approximation is refined.

If the unstable complement is not compactly supported, compact support of the corrected data does not follow without a further localization-and-reprojection argument.

## 6. Bogovskii input and limitations

The divergence-free cutoff in (1) uses a right inverse of divergence
[
\mathcal B:L_0^2(B_{3R})\to H_0^1(B_{3R};\mathbb R^3),
\qquad
\nabla\cdot\mathcal B g=g,
\qquad
\|\nabla\mathcal B g\|_2\le C\|g\|_2.
]
For balls, dilation shows that the operator constant is independent of (R). A standard reference for the (L_0^2\to H_0^1) boundedness on domains star-shaped with respect to a ball is Durán, arXiv:1103.3718.

This note is a conditional localization-and-stable-slice lemma. It does not construct the DSS profile, verify the numerical certificate, prove the required paper-specific transversality, establish stability, or prove finite-time blow-up.

**Classification:** conditional functional-analytic lemma with explicit support and energy accounting.
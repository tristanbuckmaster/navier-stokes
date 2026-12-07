[Reading 56 lines from start (total: 56 lines, 0 remaining)]

# Full-space version of the DSS tail-limit and curl-rigidity lemma

**Date:** 2026-12-07 UTC  
**Supersedes the punctured-domain wording in:** `DSS_DISCRETE_HOMOGENEITY_NONZERO_CURL_DETECTOR_20261207.md`.

## 1. The moving-tail limit extends through the origin

The weak profile satisfies (W\in L^\infty_sL^6_y), (G=\nabla W\in L^\infty_sL^2_y), and (F\in L^2_{s,\mathrm{per}}L^2_y). On every compact spatial ball (K\subset\mathbb R^3),
[
W,\nabla W\in L^\infty_sL^2(K),\qquad
y\cdot\nabla W\in L^\infty_sL^2(K).
]
The weak profile equation therefore gives (partial_sW\in L^2_{s,\mathrm{loc}}L^2_y) on bounded spatial sets. Space-time mollification on a slightly larger ball proves the characteristic chain rule on (K), including neighborhoods of (z=0):
[
\partial_sV(s,z)=R(s)F(s,R(s)z).
]
The right side has global (L^1_sL^2_z) norm on the forward half-line because
[
\|\partial_sV(s)\|_2=R(s)^{-1/2}\|F(s)\|_2
]
and the period factors form a geometric series. Thus (V(s)) converges in (L^2(K)) for every compact ball (K), not merely compact annuli. The limit (V_\infty\in L^2_{\mathrm{loc}}(\mathbb R^3)) is defined across the origin.

The same integrated weak-equation argument as in the harmonic-gradient audit eliminates a residual gradient: endpoint differences lie in (L^6), the integrated forcing lies in (L^2), and an entire harmonic distribution in (L^6+L^2) vanishes by the mean-value estimate.

## 2. Curl-free and divergence-free now imply zero on all of (mathbb R^3)

The DSS recurrence still gives
[
V_\infty(z)=\lambda O V_\infty(\lambda O^{-1}z).
]
If (operatorname{curl}V_\infty=0) and (operatorname{div}V_\infty=0), then on the simply connected full space
[
V_\infty=\nabla\phi,\qquad \Delta\phi=0.
]
Weyl's lemma makes (phi) an entire harmonic function. The discrete recurrence gives
[
\phi(\lambda O^{-1}z)=\phi(z)+c.
]
An entire harmonic function has a convergent expansion in solid spherical harmonics (r^\ell Y_{\ell m}), with no negative powers. For every (ell\ge1), the dilation factor (lambda^\ell>1) cannot be canceled by a unit-modulus eigenvalue of the orthogonal rotation representation. Only the degree-zero constant mode remains, and it has zero additive increment. Hence (phi) is constant and (V_\infty=0).

Therefore
[
\boxed{
\operatorname{div}V_\infty=0,\quad
\operatorname{curl}V_\infty=0
\quad\Longrightarrow\quad V_\infty=0
\quad\text{on }\mathbb R^3.
}
]
Every nonzero moving-tail limit consequently has nonzero curl and admits a compactly supported solenoidal detector.

## 3. What changed

The earlier punctured-space argument allowed hypothetical harmonic multipoles singular at the origin. The local weak time regularity and the global (L^2) forcing estimate rule out that singularity: the moving-tail limit is actually (L^2_{loc}) across the origin. The entire-harmonic classification is therefore the correct, stronger version.

Remaining conditions are the good time trace, the integrated solenoidal weak-equation identity, and the nonzero-limit contradiction via the suitable mild solution/ESS bridge.
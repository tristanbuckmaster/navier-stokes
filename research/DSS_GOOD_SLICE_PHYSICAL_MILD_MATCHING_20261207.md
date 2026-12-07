[Reading 51 lines from start (total: 51 lines, 0 remaining)]

# Good-slice selection and physical mild matching for the DSS (L^2) route

**Date:** 2026-12-07 UTC  
**Parent:** `DSS_GLOBAL_L2_PROPAGATION_FROM_CHARACTERISTICS_20261207.md`.  
**Source inspected:** `lean/Breakdown/Weak/OrbitOfParts.lean`, especially `representative` and `weakOrbitOfParts_holds`.

## 1. The representative is continuous, but only agrees with the raw slice curve almost everywhere

The Lean construction obtains a continuous orbit representative (w:\mathbb R\to X) and an a.e. equality (w=x) from `hGR` and `representative`. It then proves the exact twisted orbit law for (w) by:
1. deriving (x(s+P)=\operatorname{rotX}(R,x(s))) for every (s) from the profile periodicity and slice velocity embedding;
2. transporting the a.e. equality (w=x) through time translation;
3. upgrading the resulting a.e. periodicity to pointwise periodicity using continuity of (w) and the rotation operator.

This means one must not choose an arbitrary similarity-time slice when matching the profile to the physical mild solution. Choose (s_0) in the full-measure set on which (w(s_0)=x(s_0)) and the slice/weak-derivative representatives agree. The zero-tail argument can be based at such a good (s_0).

## 2. The good slice is (H^1) once the moving-tail branch gives (L^2)

The slice construction `hSE` and `hx.vel` identifies the velocity embedding of (x(s_0)) with (W(s_0)). The weak profile hypotheses provide (G(s_0)\in L^2) as its weak spatial gradient. If the zero-limit branch yields (W(s_0)\in L^2), then
[
W(s_0)\in H^1(\mathbb R^3),\qquad w(s_0)=x(s_0)=W(s_0)
]
under the selected good representatives.

This is the initial datum used by `OrbitPhysical` for the physical mild solution. The equality is in the (L^6) realization, with the additional (H^1) information supplied by the profile slice.

## 3. Consequence for suitability

For (H^1) initial data, the mild solution is locally strong. The Lean orbit construction supplies the same mild solution on every compact subinterval before the candidate DSS terminal time (T). Uniqueness in the (L^6) mild class identifies it with the local strong solution. If the characteristic (L^2)-propagation estimate supplies the uniform profile (L^2) bound, then interpolation with the profile (L^6) bound gives
[
\sup_{t<T}\|u(t)\|_3<\infty.
]
The physical scaling also gives
[
u\in L^\infty(0,T;L^2)\cap L^2(0,T;\dot H^1).
]
Thus the remaining analytic bridge is to cite/prove that this finite-energy mild realization is a suitable weak solution on ((0,T)), with the exact pressure and local-energy-inequality hypotheses required by ESS. Once suitability is established, ESS gives regularity through (T), and the pointwise twisted DSS recurrence of (w) contradicts the resulting decay of the similarity orbit.

## 4. Refined logical chain

For a good slice (s_0), the intended contradiction is now:
[
V_\infty=0
\Rightarrow W(s_0)\in L^2
\Rightarrow w(s_0)\in H^1
\Rightarrow \sup_{t<T}\|u(t)\|_3<\infty
\Rightarrow u\text{ regular through }T
\Rightarrow w\equiv0,
]
contradicting the nonzero orbit proved in `OrbitOfParts.lean`.

The chain is still conditional at the suitable-solution/ESS step and at the global characteristic identity's representative/trace hypotheses. It is substantially more specific than the earlier generic smoothness-bridge statement.
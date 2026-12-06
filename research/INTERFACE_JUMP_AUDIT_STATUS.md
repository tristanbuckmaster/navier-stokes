# Interface-jump audit: formal join-condition cross-check

**Date:** 2026-12-05  
**Status:** conditional concern narrowed; no counterexample to the repository's stated C2 joins.

## Result

The distributional identity in `INTERFACE_JUMP_AUDIT.md` is correct: for a continuous piecewise-`C^2` scalar multiplier across a smooth interface \(\Sigma\), its distributional Hessian contains
\[
[D_n a]\,n\otimes n\,\delta_\Sigma.
\]
The explicit witness \(a(x)=|x_3|\) and divergence-free compactly supported test field therefore correctly show why an argument that uses only the a.e. piecewise Hessian can fail.

**Regularity qualification for the exact-rational witness.** The zero-extended polynomial bump \(g_m\) is \(C^{m-1}\), its vector potential is \(C^{m-1}\), and its curl velocity is \(C^{m-2}\). Thus the minimal \(m=4\) case gives a \(C_c^2\) divergence-free witness. If one insists on \(C_c^\infty\) test fields, convolve that velocity with a compactly supported smooth mollifier. Divergence-free and compact support are preserved, the velocities converge in \(C^1\), and both the weighted volume integral and interface trace converge. The strictly positive limiting interface term therefore persists for sufficiently small mollification scales.

However, this witness does **not** by itself identify a defect in the checked-in Appendix-B formal statement. The formal definitions impose explicit derivative matching at internal cell interfaces:

- `SplineJoins a` matches normal-coordinate derivatives of orders \(0,\ldots,a\) across every internal time and space mesh face (`lean/CellLayerChallenge.lean:2363-2370`).
- `IsJoinedSpline a b` similarly matches the corresponding derivatives through the declared orders (`lean/CellLayerChallenge.lean:2649-2655`).
- `IsStepProfile` matches polynomial derivatives through order two at every internal break (`lean/CellLayerChallenge.lean:3799-3805`).
- `IsJoinedScalar` separately imposes matching across the reflection plane, through its parameter `a` (`lean/CellLayerChallenge.lean:2372-2378`).
- The multiplier fields `convD` and `convZ` in `PieceWeights` are required to be globally `ContDiff ℝ 2` (`lean/ExtendedCoerciveChallenge.lean:320-328`).

The repository's concrete `IsWeightValues` predicate (summarized in `FORMAL_JOIN_REQUIREMENTS.md`) assigns `IsJoinedScalar 2` to the strain and vorticity weights, but only `IsJoinedScalar 0` to epsilon and mu weights. Thus the normal first-derivative jump vanishes for the two principal weights at their encoded joins. Continuity alone for epsilon/mu does not eliminate a Hessian surface measure if an estimate differentiates those auxiliary weights twice; the exact estimates must be traced to see whether that stronger matching is needed. The formal `PieceWeights.convD` and `convZ` fields separately require global `ContDiff ℝ 2` regularity.

## Corrected audit conclusion

1. The jump formula and counterexample are valid.
2. A.e. cellwise Hessian bounds alone are insufficient for a piecewise multiplier with a nonzero normal-derivative jump.
3. The repository already encodes several global smoothness/join constraints that may eliminate precisely this jump.
4. Therefore this is a **verification obligation**, not a discovered flaw or refutation.
5. No claim is made here that every Appendix-B multiplier has been checked: each multiplier's concrete join parameter, interface geometry, and certificate/verifier encoding still need to be traced end-to-end.

## Next checks

- Trace the concrete Appendix-B data types into each `IsJoinedSpline`, `IsJoinedScalar`, and `IsStepProfile` hypothesis.
- Record the instantiated join orders for every multiplier used in the coercive and cell-calculus estimates.
- Verify that the interval-certificate schema and verifier enforce the same join equalities as the Lean hypotheses.
- Inspect each integration-by-parts step to determine whether it needs first- or second-derivative matching.
- Preserve the original jump witness as a regression test for any future piecewise integration-by-parts helper.

## Scope

This audit does not establish or refute the claimed Navier–Stokes blow-up theorem. It narrows one potential interface-term objection and specifies the remaining certificate-to-formalization checks.


## 8. Derivative-order trace for auxiliary epsilon/mu weights (2026-12-05)

A source-level trace narrows the remaining auxiliary-weight interface question. `PieceWeights.wtGrad` is defined in `lean/CoerciveChallenge.lean:771` as

```lean
def wtGrad (f : Space → ℝ) (y : Space) : ℝ := ‖fderiv ℝ f y‖
```

The `IsWeightValues` hypotheses require `IsJoinedScalar 0` for epsilon and mu weights, i.e. continuity-level joins in the chart representation. A repository-wide Lean-source search for second-derivative operators applied to `m.epsP` or `m.muP` found no such use. Their explicit derivative-sensitive appearances in the cell-layer bounds are through `wtGrad` (for example `CellLayerChallenge.lean:3012`, `3363`, `3371`, `3388`, `3399`), which is first-order only. The remaining epsilon/mu occurrences in the set-piece coefficients use weight values, shares, speeds, or certificate bounds.

Distributionally, a continuous piecewise-C1 scalar has a first weak derivative given by its piecewise classical first derivatives, with no surface delta: the delta appears upon taking a second derivative and is proportional to the jump in the first normal derivative. Thus the order-zero joins are consistent with the derivative order visible in these auxiliary-weight expressions; they do not by themselves support a second-derivative estimate for epsilon/mu weights.

This is a scoped source audit, not a complete paper/certificate equivalence proof. Before upgrading the conclusion, reconcile the corresponding Appendix-B estimates and the external verifier's certificate fields, and ensure no omitted generated or external proof artifact differentiates these weights twice.

**Updated conclusion:** the earlier auxiliary-weight concern is narrowed: within the checked-in Lean source, epsilon/mu weights are used with at most their first derivative, while the second-order multiplier fields `convD`/`convZ` separately carry global `ContDiff ℝ 2` hypotheses. No interface-jump counterexample to the encoded hypotheses has been found.


## 2026-12-06 16:59 UTC — NS-28 coefficient-level refinement

The new HALFSPACE_COEFFICIENT_JET_JOIN_THEOREM_NS28_20261206.md strengthens
the earlier trace-array audit. For upper/lower coefficients in a common
physical sigma coordinate and global monomial basis, it derives the exact
C0/C1/C2 identities c0+=c0-, c1+=-c1-, c2+=c2+. The checker forms the
common refinement of distinct upper/lower partitions and uses exact rational
polynomials. Its 17 tests include CLI parsing, the B.20 D-term jump J1=1/2, a C2-only
mismatch, and a sub-binary64 rational difference.

This remains an R1 conditional precheck. It does not verify the actual
certificate, physical sigma-map transcription, internal spline joins,
interval enclosures, or the full Appendix B predicate set.

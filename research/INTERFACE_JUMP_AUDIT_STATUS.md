# Interface-jump audit: formal join-condition cross-check

**Date:** 2026-12-05  
**Status:** conditional concern narrowed; no counterexample to the repository's stated C2 joins.

## Result

The distributional identity in `INTERFACE_JUMP_AUDIT.md` is correct: for a continuous piecewise-`C^2` scalar multiplier across a smooth interface \(\Sigma\), its distributional Hessian contains
\[
[D_n a]\,n\otimes n\,\delta_\Sigma.
\]
The explicit witness \(a(x)=|x_3|\) and divergence-free compactly supported test field therefore correctly show why an argument that uses only the a.e. piecewise Hessian can fail.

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

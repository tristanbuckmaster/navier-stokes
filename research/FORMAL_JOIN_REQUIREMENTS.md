# Formal join requirements in the cell-layer model

**Source revision:** ad53419de079eb8f95f60313473374624a348546 (shallow clone of upstream main, 2026-12-05).  
**Purpose:** Record the exact interface-matching obligations visible in the Lean data model.  
**Status:** Source inspection complete; PDF/certificate reconciliation remains open.

## 1. Geometry encoded by the chart

In lean/CellLayerChallenge.lean, ChartScalar is represented by separate upper and lower splines, evaluated according to the sign of the third coordinate. The lower chart uses the reflected height coordinate. Therefore the join at the plane is not an ordinary equality of all normal derivatives: the sign changes with derivative order.

## 2. Exact predicates

SplineJoins a requires:
- an admissible tensor mesh;
- equality of time derivatives of each piece on either side of every internal time break, for all derivative orders o <= a;
- equality of the corresponding spatial-coordinate derivatives across internal x breaks, for all o <= a.

IsJoinedScalar a requires both upper and lower splines to satisfy SplineJoins a, identical time-break meshes, and a plane_joins condition at x=0 for every derivative order o <= a. The upper trace equals (-1)^o times the lower trace. This is the parity expected from the reflected normal coordinate.

IsWeightValues then requires:
- strain weights: IsJoinedScalar 2;
- vorticity weights: IsJoinedScalar 2;
- epsilon weights: IsJoinedScalar 0;
- mu weights: IsJoinedScalar 0.

Consequently, the main strain/vorticity weights are joined through second order in the model, while the auxiliary epsilon/mu weights are joined at order zero. These are explicit structural assumptions, not conclusions derived from cellwise bounds.

## 3. What this does and does not establish

It establishes that the current formal cell-layer input schema has explicit matching predicates. It does not establish that:
- the paper states exactly the same hypotheses;
- the unpublished numerical certificate contains values satisfying them;
- the external Arb/FLINT verifier checks every relevant coefficient and interface;
- the patched Lean package builds at the claimed upstream revision;
- the formal declarations are semantically identical to every natural-language statement in the paper.

## 4. Required three-way reconciliation

Create a row for every multiplier field and every interface class:

| Object | Paper hypothesis | Lean predicate | Certificate field/check |
|---|---|---|---|
| strain weight | to transcribe | IsJoinedScalar 2 | not yet available |
| vorticity weight | to transcribe | IsJoinedScalar 2 | not yet available |
| epsilon weights | to transcribe | IsJoinedScalar 0 | not yet available |
| mu weights | to transcribe | IsJoinedScalar 0 | not yet available |
| internal time/x cell joins | to transcribe | SplineJoins a | not yet available |

Do not mark a row verified until the actual certificate schema and verifier are available and independently checked.

## 5. Reproduction checklist

- [ ] Pin and record the paper PDF hash and exact source commit.
- [ ] Transcribe the definitions of the upper/lower chart and every multiplier from Appendix B.
- [ ] Verify the reflected-coordinate parity convention against the geometry.
- [ ] Compare every derivative-order requirement with IsJoinedScalar and SplineJoins.
- [ ] Obtain the certificate bytes, documented hash algorithm, and complete file manifest.
- [ ] Verify the certificate's one-sided traces and joins using exact or outward-rounded arithmetic.
- [ ] Add negative tests that perturb one interface trace and ensure the verifier rejects the artifact.
- [ ] Build the patched Lean package and run all comparator checks at the pinned toolchain.

## 6. Mathematical interpretation

The distributional interface term derived in INTERFACE_JUMP_AUDIT.md is nonzero whenever the normal derivative jump is nonzero. The second-order join requirement for strain and vorticity weights is therefore relevant to suppressing the corresponding Hessian surface measure. The order-zero join requirement for epsilon/mu weights alone does not imply derivative matching; audit any integration-by-parts use of their derivatives separately.

This distinction is important: a piecewise weight can be continuous while its first derivative jumps. Whether that jump creates a singular term depends on the differential order used in the proof. The verifier must check the exact regularity order needed by each estimate, not a generic label such as "joined".

## 7. Additional regularity predicates in the coercivity layer

The generic IsAdmissibleWeak structure in lean/ExtendedCoerciveChallenge.lean also requires convD_smooth and convZ_smooth: every classwise convD and convZ field is globally ContDiff R 2 (source around lines 320-328). These coefficient fields therefore have global C2 regularity in the coercivity lemma, independently of the chart spline join conditions.

The cell-layer source also defines IsJoinedSpline a b (around lines 2649-2655), with separate time-join order a and spatial-join order b, and IsStepProfile (around lines 3799-3805), which matches polynomial derivatives through order two at internal breaks. These are distinct predicates and must be traced to their concrete data fields. Do not collapse them into the IsJoinedScalar condition.

This makes the formal join assumptions materially stronger than a bare cellwise Hessian bound. The remaining concern is artifact-level: show that the PDF assumptions and the external certificate/verifier instantiate and check precisely these same global and interface conditions.

## 8. Derivative usage cross-check

The source definitions narrow the interface question beyond the join predicates alone.

- WeightValues.pieces maps strainWeight to PieceWeights.convD and vorticityWeight to PieceWeights.convZ.
- IsAdmissibleWeak requires convD_smooth and convZ_smooth, each ContDiff R 2.
- ModeWeights.secondDerivNorm is the norm of the second iterated Frechet derivative, and baseDensity uses this quantity for both convD and convZ.
- pieceEpsBlock and pieceMuBlock use the auxiliary weights through PieceWeights.wtGrad, which is the norm of the first Frechet derivative.
- IsAdmissibleWeak separately requires LipschitzWith K for every epsilon and mu weight.

Thus the main strain/vorticity weights have both order-two chart joins and a global C2 hypothesis in the coercivity instance. The auxiliary epsilon/mu weights have order-zero joins plus a Lipschitz hypothesis, and the displayed block formulas use only their first derivative. Continuity removes the delta term in the first distributional derivative; Lipschitz control supplies the required weak first derivative. No Hessian interface claim for epsilon/mu is needed unless another proof step differentiates those weights a second time.

The source-level consequence is positive but conditional: the formal hypotheses appear to close the distributional interface gap for the multiplier uses visible in the definitions. This does not verify the paper-to-Lean translation or the unavailable certificate bytes.

A trace-only regression tool is provided in research/interface_join_audit.py. It checks exact rational trace arrays, including the mirrored-plane (-1)^o parity, and deliberately reports full_certificate_verified=false. Run its tests with:

    python3 -B -m unittest discover -s research -p 'test_interface_join_audit.py' -v

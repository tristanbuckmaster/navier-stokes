# Independent audit note: distributional interface terms in Appendix B

**Date:** 2026-12-05  
**Scope:** Piecewise-smooth multipliers across Sigma = {x3 = 0}.  
**Status:** Exact distributional calculation; conditional diagnostic only. This note does not establish or refute the main blow-up theorem.

## 1. Jump formula

Let a be continuous and piecewise C2 on the two closed half-spaces, with one-sided traces of its first derivatives. Write [a] = a+|Sigma - a-|Sigma and [d3 a] = d3 a+|Sigma - d3 a-|Sigma. For continuous a, distributional differentiation gives

    d_ij a = (d_ij a)_pw + [d3 a] delta_i3 delta_j3 delta_Sigma.

Continuity removes the [a] d3(delta_Sigma) term. In invariant notation the singular Hessian is [d_n a] n tensor n delta_Sigma. Replacing the distributional Hessian by its almost-everywhere piecewise value loses this surface measure.

## 2. Weighted curl identity and sign

For v smooth, compactly supported and divergence-free, and smooth scalar a,

    integral a (|grad v|^2 - |curl v|^2) dx
      = integral d_i d_j a v_i v_j dx.

Indeed, the pointwise difference is d_i v_j d_j v_i. Integrate first in i, then in j; terms containing div(v) vanish and the remaining term is the Hessian pairing. For continuous piecewise-C2 a, the correct right side is

    integral_{R3 minus Sigma} (D2 a)_pw[v,v] dx
      + integral_Sigma [d3 a] v3^2 dS.

A positive normal-derivative jump contributes a nonnegative surface term. It cannot be bounded by an L-infinity bound on the piecewise Hessian alone.

## 3. Explicit divergence-free witness

Take a(x) = |x3|, so [d3 a] = 2 and the piecewise classical Hessian is zero. Choose nonzero phi in C_c^infinity(R2) with d1(phi) not identically zero, and chi in C_c^infinity(R) with chi(0)=1. Set

    A = (0, phi(x1,x2) chi(x3), 0)
    v = curl(A) = (-phi chi', 0, d1(phi) chi).

Then v is smooth, compactly supported and divergence-free, while v3|Sigma = d1(phi) is not identically zero. Consequently,

    integral a (|grad v|^2 - |curl v|^2) dx
      = 2 integral_R2 |d1(phi)|^2 dx1 dx2 > 0,

although the piecewise Hessian vanishes identically. This directly disproves any identity/inequality that drops the interface term while retaining only the piecewise Hessian.

## 4. Relevance to the Appendix B multiplier audit

Apply the jump formula separately to every multiplier used in the paper and formalization, including the Z- and D-weights. For each one, record: (1) continuity across every interface; (2) one-sided normal derivative traces; (3) sign and exact coefficient of each surface term; (4) whether the hypothesis imposes matching normal derivatives or stronger global C2 regularity; and (5) whether the certificate/verifier checks matching rather than merely cellwise bounds.

A piecewise formula is safe only if the interface measure is included explicitly or the joins make its coefficient vanish. This witness diagnoses the missing-term mechanism; it does not show that a theorem with stronger global matching assumptions is false.

## 5. Exact-rational regression witness

`research/verify_interface_jump_witness.py` independently evaluates the compactly supported witness using only Python's `fractions.Fraction` and exact polynomial integration. It takes `g(s)=(1-s^2)^m` on `[-1,1]`, zero outside, and `phi(x,y)=g(x)g(y)`, `chi(z)=g(z)`. For `m=4,6,8`, it verifies exactly that

    J1 = integral |z| (chi')^2 dz,
    J2 = integral |z| chi chi'' dz,
    J1 + J2 = chi(0)^2 = 1,

and hence the weighted volume integral equals the interface contribution `2 integral |partial_x phi|^2 dx dy`. The three runs produce `J1=(8/7,12/11,16/15)` and `J2=(-1/7,-1/11,-1/15)`, respectively. All arithmetic is rational; no floating-point tolerance is used. The scalar bump `g_8` and potential `A` are `C^7`, but the velocity `v=curl A` is `C^6` (in general, `v` is `C^{m-2}`). The least-regular `m=4` case already gives `v` in `C_c^2`, which is sufficient for the integration-by-parts identity. If the test class is required to be `C_c^\infty`, convolve `v` with a standard compactly supported smooth mollifier. This preserves divergence-free and compact support (with support enlarged by the mollifier radius), and `v_ε` converges to `v` in `C^1`; hence both the weighted volume integral and the interface trace converge. Since the limiting interface contribution is strictly positive, the mollified smooth test fields also have a nonzero interface contribution for all sufficiently small `ε`.

Run with:

    python3 research/verify_interface_jump_witness.py

This verifies the explicit local counterexample to dropping a nonzero interface measure. It does not test the paper's certificate or establish any defect in the paper's stronger joined-multiplier hypotheses.

## 6. Next verification steps

- Transcribe exact multiplier definitions and interface partitions from the pinned paper revision.
- Compare Appendix B hypotheses with PieceMultiplierDensityWeakHolds and the cell-layer declarations.
- Check whether the certificate schema records one-sided derivative traces and enforces equality.
- Add an exact symbolic or interval test for the witness to any independent verifier.
- Do not mark the main theorem refuted or verified on the basis of this local diagnostic.

## References and provenance

- Alpoge-Buckmaster, Finite-time blow-up for the Navier-Stokes equations, 20 November 2026, Appendix B.
- Lean declarations: lean/ExtendedCoerciveChallenge.lean, lean/CellLayerChallenge.lean, and corresponding lean/Breakdown/Cert/ proofs.
- This note records an elementary distributional calculation and explicit test field; it is not a replacement for the complete theorem audit.

## 7. Source-level join conditions found in the Lean model

Inspection of the pinned shallow clone at commit ad53419de079eb8f95f60313473374624a348546 found explicit join predicates in lean/CellLayerChallenge.lean:

- ChartScalar is assembled from upper and lower splines on the two sides of the plane y3 = 0.
- SplineJoins a requires matching t- and x-derivatives of orders o <= a at every interior mesh break.
- IsJoinedScalar a additionally requires matching time breaks and plane_joins for every derivative order o <= a. The lower-side trace is multiplied by (-1)^o, reflecting the chart's mirrored normal coordinate.
- IsWeightValues requires strainWeight and vorticityWeight to be IsJoinedScalar 2, while eps and mu weights are IsJoinedScalar 0. Thus the two main weights explicitly require second-order matching, and the auxiliary weights require continuity-level matching, in this formal data model.

Relevant source locations in this checkout: CellLayerChallenge.lean around lines 2360-2380 (SplineJoins/IsJoinedScalar) and 2500-2525 (IsWeightValues). This is positive evidence that the formal cell-layer data model encodes interface matching; it should be checked against the exact PDF definitions and actual certificate serialization before concluding that the numerical certificate satisfies those joins.

The statement file ExtendedCoerciveChallenge.lean declares PieceMultiplierDensityWeakHolds and leaves pieceMultiplierDensityWeak with sorry (around lines 342-368). The repository README says Solution.lean supplies the proof. This is a statement/proof packaging distinction, not evidence that the final package omits the theorem. The audit still needs to verify the comparator and build for the exact pinned toolchain.

### Updated conditional conclusion

The distributional jump concern is mathematically real for merely continuous piecewise-C2 weights. The current Lean cell-layer schema, however, appears to impose explicit joins of the required orders on the weight data. Therefore the correct next question is not simply whether joins are absent from Lean: it is whether the paper's Appendix B assumptions, the formal join predicates, and the certificate's serialized fields agree exactly, and whether the external verifier checks those fields. No conclusion about the actual claimed certificate follows until those three layers are reconciled.

## 8. Additional global regularity predicates (source cross-check)

A second source pass narrows the issue further. In ExtendedCoerciveChallenge.lean, the IsAdmissibleWeak structure requires convD_smooth and convZ_smooth: each classwise convD and convZ multiplier is globally ContDiff R 2. Therefore the primary D/Z coefficient fields in this generic coercivity lemma are not merely piecewise C2 in the formal assumptions.

The cell-layer representation also has an additional IsJoinedSpline a b predicate (CellLayerChallenge.lean around lines 2649-2655), which separately specifies time-join order a and spatial-join order b. IsStepProfile (around lines 3799-3805) matches polynomial derivatives through order two at each internal break. These predicates should be traced to the concrete certificate fields rather than conflated with IsJoinedScalar.

Correction to the interpretation of Section 6: the IsJoinedScalar requirements apply to chart-based strain/vorticity/epsilon/mu weight values; convD/convZ in PieceWeights have their own global C2 requirements. This is stronger evidence against a missing distributional Hessian term in the formal coercivity hypotheses, but it still does not certify the external numerical artifact or prove paper-to-Lean equivalence. The unresolved task is now a three-way audit of paper assumptions, instantiated Lean structures, and verifier-checked certificate bytes.

## 9. Exact-rational compact-support regression witness

For a reproducible finite-regularity witness, set
\[
g_m(s)=\begin{cases}(1-s^2)^m,&|s|\leq 1,\\0,&|s|>1,\end{cases}
\qquad m\geq 4.
\]
Then \(g_m\in C_c^{m-1}(\mathbb R)\). Define
\[
\phi(x_1,x_2)=g_m(x_1)g_m(x_2),\quad
\chi(x_3)=g_m(x_3),\quad
A=(0,\phi\chi,0),\quad v=\nabla\times A.
\]
The field \(v\in C_c^{m-2}(\mathbb R^3)\) is divergence-free and
\(v_3|_\Sigma=\partial_1\phi\). Writing
\[
I_\phi=\int_{\mathbb R^2}|\partial_1\phi|^2,\quad
J_1=\int_{-1}^1|z|\,|\chi'(z)|^2\,dz,\quad
J_2=\int_{-1}^1|z|\,\chi(z)\chi''(z)\,dz,
\]
direct expansion of the two curls and integration by parts in \(x_1\) gives
\[
\int_{\mathbb R^3}|x_3|\bigl(|\nabla v|^2-|\nabla\times v|^2\bigr)\,dx
=2I_\phi(J_1+J_2).
\]
A one-dimensional integration by parts gives \(J_1+J_2=\chi(0)^2=1\). This is exactly the distributional interface contribution
\[
\int_\Sigma [\partial_3|x_3|]v_3^2\,dS=2I_\phi,
\]
while the piecewise classical Hessian of \(|x_3|\) is zero away from \(\Sigma\).

The dependency-free script `research/verify_interface_jump_witness.py` checks this reduction using exact rational polynomial arithmetic for \(m=4,6,8\). For \(m=4\), it obtains
\[
I_\phi=\frac{8589934592}{4927697775},\quad
J_1=\frac87,\quad J_2=-\frac17,
\]
and both sides equal
\[
\frac{17179869184}{4927697775}>0.
\]
This is an exact regression check for the explicit witness, not a proof about the paper's particular multipliers or the main blow-up theorem.

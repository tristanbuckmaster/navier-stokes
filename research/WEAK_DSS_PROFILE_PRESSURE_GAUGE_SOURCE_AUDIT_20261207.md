# Source audit: weak DSS profile has no explicit pressure gauge

**Date:** 2026-12-07  
**Status:** Exact source-level dependency finding. Does not establish a counterexample profile.

## 1. Pinned predicate

In `lean/Breakdown/Defs.lean`, `WeakPeriodicSimilarityProfileExists` existentially quantifies W,G,H,P,R,C, where the scalar P is the similarity period, not a pressure field. Its assumptions include phase-uniform global L6 control of W, phase-uniform global L2 control of the weak gradient G, second-gradient compatibility and period-integrated L2 control of H, divergence-free W, the weak similarity identity tested only against compactly supported divergence-free space-time test fields, and nontriviality of W modulo almost-everywhere equality.

There is no pressure function, pressure integrability condition, pressure gauge, or harmonic-remainder bound in this predicate.

The weak integrand is -<W,∂sφ>-<W,φ>-(1/2)<W,(y·∇)φ>+<G,∇φ>-<W⊗W,∇φ>. This is a projected formulation: pressure gradients vanish against the permitted tests.

## 2. Consequence for the global-L6 pressure argument

The L∞sL6y assumption gives W⊗W in L∞sL3y and the canonical Riesz pressure PR=RiRj(WiWj) in L∞sL3y. It therefore controls the canonical Riesz pressure.

But the weak-profile predicate only asserts the projected equation. To pass to the full vector distributional equation, one must apply a de Rham/Helmholtz reconstruction to the residual. Taking its divergence gives the Poisson equation that identifies the Riesz part. The difference between the reconstructed pressure and PR is harmonic in space. The predicate as currently written contains no explicit pressure variable or condition that immediately forces this harmonic remainder to vanish or bounds its gradient.

Thus the pressure term in a full H−2-local derivative estimate cannot yet be replaced unconditionally by the L3 Riesz-pressure bound.

## 3. Exact missing obligation

Prove one of the following from the existing profile hypotheses and projected weak equation:

1. The residual is exactly ∇PR in distributions, so the harmonic-gradient remainder vanishes.
2. The residual is ∇(PR+h), with a separate quantitative bound for ∇h in the local dual norm needed for time compactness.
3. Strengthen the profile/certificate statement with a pressure-gauge condition and prove that the certificate-to-profile construction supplies it.

The proof must account for the unbounded similarity drift y·∇W; a local pressure estimate alone does not determine the global harmonic component.

## 4. Impact on the current research chain

- The solenoidal-dual time-derivative estimate remains valid.
- The global L6 bound controls the Riesz pressure component.
- The full-velocity L2sH−2loc estimate remains conditional on harmonic-pressure control.
- Aubin–Lions strong local L2 compactness must not be claimed until that control and a fixed-cylinder nontriviality witness are verified.
- The Lean implication from WeakPeriodicSimilarityProfileExists to breakdown remains conditional on existence of such a profile; this audit does not supply it.

**Disposition:** source-level audit completed against `lean/Breakdown/Defs.lean` at the inspected local revision. No Lean theorem, pressure certificate, nonzero profile, or blow-up result is established.

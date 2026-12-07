# Lean weak-profile breakdown route: dependency-chain audit

**Date:** 2026-12-07 UTC  
**Scope:** source-level inspection of `Challenge.lean`, `Breakdown/Weak/Main.lean`, `OrbitBreakdown.lean`, `OrbitOfParts.lean`, and `Transfer/Exports.lean`.  
**Status:** source map and dependency clarification; no theorem rebuild performed.

## 1. Important distinction from the paper's smoothness upgrade

The Lean README says that the paper's Theorem 7.1 upgrades a weak profile to a smooth profile in Proposition 7.11, while the formal weak-profile route on \(\mathbb R^3\) proves `breakdown_on_space_of_weak` directly, without passing through that smoothness upgrade.

The source confirms this:
- `Breakdown/Weak/Main.lean` defines `breakdownOnSpace_of_weak` by applying `breakdownOnSpace_of_orbit`.
- `Breakdown/Weak/OrbitBreakdown.lean` obtains a mild solution from `transferHolds_of_dichotomy`, embeds the test datum, and contradicts the existence of a global smooth bounded-energy solution using `false_of_orbit_rate`.
- `Breakdown/Weak/OrbitOfParts.lean` constructs the orbit from the weak profile's velocity/gradient representatives, derives the twisted orbit law, and proves the orbit is nonzero from the weak profile's nonzero-a.e. hypothesis.
- `Breakdown/Transfer/Exports.lean` assembles the transfer theorem from the periodic inverse, discrete dichotomy, monodromy, profile-piece, gluing, and contraction components.

Therefore, it would be inaccurate to say that the Lean weak-profile theorem itself simply assumes Proposition 7.11. Its whole-space route is a separate mild-solution/transfer argument.

## 2. What this does and does not settle for the moving-tail argument

The moving-tail proof in the companion audit is an additional analytic statement about a characteristic rescaling of \(W\). Its zero-limit branch yields \(W(s_0)\in L^2\) through the forcing estimate and annular \(\ell^2\) convolution.

The Lean source map does not by itself establish that the zero-limit branch is impossible. To use the direct weak-profile breakdown theorem for that purpose, one must prove a further implication:
\[
V_\infty=0 \Longrightarrow W(s_0)\in L^2
\Longrightarrow \text{the transferred mild solution extends smoothly past its candidate terminal time}.
\]
The last arrow is not a declaration visible in `OrbitBreakdown.lean`; the source there instead proves nonexistence of a global smooth bounded-energy solution from the orbit-rate contradiction. A separate continuation argument must connect the new \(L^2\) information to global smoothness (or otherwise contradict the orbit-rate alternative).

In particular, do not claim that the weak-profile breakdown theorem alone rules out \(V_\infty=0\). The missing bridge is now sharply identified.

## 3. Concrete next proof obligation

Inspect the mild-solution realization and its physical scaling in:
- `Breakdown/Weak/PhysicalIdentity.lean`;
- `Breakdown/Weak/OrbitOfParts.lean`;
- `Breakdown/Transfer/OrbitPhysical.lean`;
- `Breakdown/Transfer/OrbitNorm.lean`;
- `Breakdown/Transfer/StepData.lean`;
- `Breakdown/Transfer/Main.lean`.

Determine whether \(W(s_0)\in L^2\), together with the already available uniform \(L^6\) and gradient bounds, yields a suitable Leray solution with bounded \(L^\infty_tL^3_x\) on the transferred physical interval. If yes, write the continuation theorem and uniqueness/matching hypotheses explicitly. If not, retain the nonzero moving-tail conclusion as conditional on the paper's smoothness/suitability bridge.

## 4. Classification

This source audit narrows the formal dependency chain and prevents an incorrect conflation of the paper's smoothness-upgrade route with the Lean whole-space weak-profile route. It does not prove the missing continuation implication, verify the external interval certificate, or establish a new blow-up theorem.

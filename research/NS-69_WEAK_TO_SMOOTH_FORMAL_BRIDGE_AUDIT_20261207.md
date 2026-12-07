# NS-69: weak-to-smooth profile bridge — formal dependency audit
Date: 2026-12-07 UTC
Scope: source-level audit of the Alpöge–Buckmaster November 20, 2026 Lean package; not an independent rebuild or proof verification.

## Executive result
The public Lean source contains an explicit weak-profile-to-smooth-profile bridge for the periodic/toroidal route. It is not a single black-box conversion: it is factored into (i) a weak orbit reconstruction, (ii) a smooth orbit field construction, (iii) a Duhamel/Leray integral equation, and (iv) far-field weighted decay. The resulting smooth predicate includes exactly the kind of uniform spatial decay envelopes used by the logarithmic-radius transport tail lemma.

This confirms that the bridge is represented in source. It does not independently establish that the patched Lean package builds, that the paper's Proposition 7.11 matches every formal hypothesis, or that the missing Appendix B numerical certificate exists and satisfies the conditions.

## Source map

### 1. Formal target predicate
lean/Challenge.lean, PeriodicSimilarityProfileExists requires:
- smooth W and q;
- the similarity profile residual and div W = 0;
- isometric DSS periodicity and nontriviality;
- uniform j <= 2 bounds |D^j W| <= C (1+|y|)^(-j-1);
- pointwise |grad q| <= C (1+|y|)^(-3).

The weak predicate WeakPeriodicSimilarityProfileExists instead carries W in L6, weak first derivatives in L2, second weak derivatives square-integrable over a period, distributional divergence-free/profile identities, and nontriviality. It does not directly contain the pointwise smooth envelopes.

### 2. Weak profile to orbit
lean/Breakdown/CertTorus/TopStatements.lean, theorem periodicLerayProfileExists_of_weak_of_parts, invokes WeakProfile.weakOrbitOfParts_holds with the listed weak-profile lemmas. This constructs an orbit in the abstract realization space.

### 3. Orbit to smooth field
lean/Breakdown/CertTorus/SmoothFieldClosed.lean assembles smoothFieldOfOrbit_holds from the Wiener/Picard, mild-smoothing, Duhamel-symbol, orbit-window, physical-field derivative, pressure-gradient L2, orbit-smoothness, homogeneous-Sobolev, derivative-bound, and tail lemmas.

The resulting IsSmoothOrbitField in Breakdown/CertTorus/Defs.lean contains:
- smooth W and q;
- the classical profile residual, divergence-free condition, DSS relation and nonzero condition;
- a uniform unweighted derivative bound through order 3;
- a tail-vanishing condition for W;
- grad q in L2 for each phase.

This is a stronger and more structured intermediate than the raw weak predicate, but it does not yet contain the final pointwise weighted bounds.

### 4. Orbit to Duhamel/Leray integral equation
lean/Breakdown/CertTorus/IntegralEquationClosed.lean builds integralEquationOfOrbit_holds from heat-kernel and Leray-kernel bounds, continuity, divergence-free kernel identities, Duhamel representation/change of variables, and limiting/truncation arguments.

Defs.lean defines IntegralEquationOfOrbit as the pointwise identity W(s,y) = profileBilin(W,W,s,y). TopStatements.lean combines this with the smooth orbit field to create IsRegularOrbitField.

### 5. Integral equation to weighted far-field decay
lean/Breakdown/CertTorus/FarFieldDecayClosed.lean assembles the far-field theorem from:
- weighted convolution estimates and a Neumann decay bootstrap;
- derivative representation and first/second derivative bootstraps;
- pressure Poisson/source identities;
- tensor derivative decay;
- harmonic mean-value/gradient estimates and truncated Newton potential identification;
- near/far Newton estimates and weight conversion.

DecayCompose.lean then uses the integral equation plus the weighted bootstrap to obtain the DecayBounds package. DecayBounds is precisely:
- j <= 2: |D^j W| <= C (1+|y|)^(-j-1);
- |grad q| <= C (1+|y|)^(-3).

Finally periodicLerayProfileExists_of_regular packages those bounds into the smooth predicate in Challenge.lean.

## Important route distinction
- On the torus, Main.lean proves periodicLerayProfileExists_of_weak and breakdownOnTorus_of_weak by passing through the smooth-profile bridge above.
- On R3, Breakdown/Weak/Main.lean proves breakdownOnSpace_of_weak directly from the weak orbit via breakdownOnSpace_of_orbit; it does not require the smooth far-field bridge for that formal nonexistence statement.
- Therefore, do not conflate the torus proof path with the R3 weak-profile breakdown path.

## Correspondence with the paper
The Lean README says the paper proves smoothness of the near-profile solution in Proposition 7.11 using regularity theory (Koch–Nadirashvili–Seregin–Šverák) and decay by Chae–Wolf. The formal package instead proves the corresponding result through its Wiener/Picard/mild-solution and kernel-decay machinery. The package README says the proofs differ, while asserting the statements agree after standard passages.

The paper's Proposition 7.11 is therefore not literally mirrored as a one-to-one formal theorem. A full correspondence audit must compare:
1. the exact paper definition of the approximate profile and residual;
2. the exact regularity/decay conclusion of Proposition 7.11;
3. the formal SmoothFieldOfOrbit, IntegralEquationOfOrbit, FarFieldDecay, and DecayBounds interfaces;
4. the bridge from the formal certificate's weak orbit to the formal smooth orbit;
5. all constants, uniformity in similarity phase, and isometric monodromy behavior.

## Verification blockers
1. The upstream README explicitly says the repository contains no numerical certificate data; the interval-arithmetic verification is external to Lean.
2. The README explicitly says the November 20 patch to cell-layer statements/library proofs had not been rebuilt when the repository was assembled.
3. The current source inspection is not a clean lake build; no compilation is claimed here.
4. The paper PDF could not be extracted by the available remote file reader/tools in this session. The comparison above is limited to the upstream README's account of Proposition 7.11 and the checked Lean source.
5. No claim is made that the natural-language proof and formal statement are fully equivalent until a line-by-line theorem correspondence and clean rebuild are completed.

## Decisive next checks
- Obtain an accessible text extraction of the paper's Section 7, especially Proposition 7.11 and its hypotheses/conclusion.
- Pin the exact upstream commit, Lean 4.33.1 toolchain, Mathlib revision, and all dependencies; rebuild the patched package from a clean checkout.
- Extract and compare all formal declarations in SmoothFieldOfOrbit, IntegralEquationOfOrbit, FarFieldDecay, DecayBounds against Proposition 7.11 and Theorem 7.1.
- Verify the uniform-in-s phase bounds and the R-isometric DSS monodromy through every smoothing and far-field step.
- Obtain the external certificate and independently reproduce the interval arithmetic. Without this, the formal bridge only shows what follows if the weak profile premise is supplied.

## Claim classification
- Weak-profile orbit reconstruction: formal source theorem present; build status unverified in this audit.
- Smooth-field upgrade: formal source theorem chain present; correspondence to Proposition 7.11 requires a line-by-line review.
- Weighted tail and pressure-gradient bounds: formal source theorem chain present; clean build and paper correspondence unverified.
- Numerical certificate: absent from the repository.
- Unforced blow-up theorem: not independently verified by this audit.

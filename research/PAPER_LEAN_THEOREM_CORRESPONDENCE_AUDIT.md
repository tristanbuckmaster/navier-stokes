# Paper–Lean theorem correspondence: profile-to-breakdown audit

**Date:** 2026-12-05
**Scope:** independent static audit of the checked-in README and Lean statement files in this repository.
**Status:** exact statement-level observations; not a proof that the authors' argument is invalid, and not an independent verification of the paper.

## 1. What the top-level formal theorem actually assumes

In `lean/Challenge.lean`, `PeriodicSimilarityProfileExists` existentially supplies smooth (W,q), a period (P>0), and a linear isometry (R), with:

1. the pointwise self-similar profile equation `SimilarityResidual W q s y = 0`;
2. pointwise divergence-free condition;
3. discrete similarity periodicity up to (R);
4. nontriviality at at least one spacetime point;
5. uniform bounds (|\nabla^j W(s,y)|\le C(1+|y|)^{-1-j}), (j=0,1,2);
6. (|\nabla q(s,y)|\le C(1+|y|)^{-3}).

The profile equation encoded by `SimilarityResidual` is
[
\partial_s W+\tfrac12 W+\tfrac12(y\cdot\nabla)W
-\Delta W+(W\cdot\nabla)W+\nabla q=0.
]
The viscosity in this formal profile equation is normalized to one; the theorem rescales the resulting data to arbitrary positive viscosity.

The decay hypotheses are stronger than the displayed paper hypothesis (1.3), according to `lean/README.md`. The README says the derivative bounds follow from the velocity bound by the paper's interior estimate (Remark 1.2), and the pressure-gradient bound follows from the equation. This implication is an analytical dependency that should be checked against the precise hypotheses of Remark 1.2, including its uniformity in similarity time.

## 2. What the top-level conclusion actually says

`BreakdownOnSpace` in `Challenge.lean` says that for every \\(\nu>0\\) there exists smooth, compactly supported, divergence-free initial data for which there is no global smooth solution whose kinetic energy remains uniformly bounded for all (t\ge0).

It does **not**, as a bare predicate, state:
- existence of a solution smooth up to a finite terminal time;
- the precise ((T-t)^{-1/4}) blow-up rate;
- convergence of the rescaled solution to the profile;
- uniqueness or a complete classification of possible post-singularity weak continuations.

The README explicitly records that Theorem 1.1 in the paper gives a constructed solution smooth up to a finite time, blowing up at rate ((T-t)^{-1/4}), and converging to the profile in similarity variables, whereas those rate and convergence statements are not included in the formal conclusion. The formal conclusion is a weaker global nonexistence statement, obtained by a uniqueness/continuation argument cited in the README.

This distinction matters when describing what has been formally checked: do not say the Lean theorem directly formalizes the full rate-and-convergence statement of Theorem 1.1.

## 3. The certificate-to-profile gap

The statement files and README distinguish the paper's Theorem 7.1 from the formal theorem `extended_certificate_orbit`:

- Paper Theorem 7.1: the fixed-point construction yields a **smooth** profile, closeness to the approximate profile, explicit distance bounds, and prescribed symmetries.
- Formal `extended_certificate_orbit`: the stated conclusion is only `WeakPeriodicSimilarityProfileExists`.

The weak formal profile has (W\in L^6) and (\nabla W\in L^2) uniformly in similarity time, second derivatives square-integrable over a period, a weak divergence condition, discrete periodicity, a weak profile equation tested against compactly supported divergence-free spacetime fields, and nontriviality almost everywhere.

The README says the paper obtains smoothness in Proposition 7.11 using the integral formulation and regularity theory of Koch–Nadirashvili–Seregin–Šverák, then obtains profile decay from Chae–Wolf. It also says this regularity/decay step is not a statement in the formal package. Instead, the formal proof derives `BreakdownOnSpace` directly from the weak profile.

Therefore the formal route does not establish the same intermediate object as paper Theorem 7.1. The weak-to-breakdown implication may be sufficient for the formal conclusion, but it is not a formal verification of the paper's smooth-profile/closeness assertion. A full correspondence audit must either:
1. formalize the regularity-and-decay upgrade and the closeness/symmetry conclusions; or
2. prove, from the weak profile hypotheses actually encoded, that the direct weak-to-breakdown route independently implies every claimed conclusion needed from Theorem 1.1.

## 4. The numerical certificate is a separate theorem obligation

The repository README confirms:
- no numerical certificate data are included;
- the paper gives a hash for the certificate and says it will be released;
- the certificate conditions are checked by a separate rigorous interval-arithmetic computation at 128-bit precision using Arb through FLINT;
- that computation is not part of the Lean formalization;
- the patched Lean package was not rebuilt when this repository snapshot was assembled.

Thus a successful Lean build would only validate the formal implications for the formal inputs. It would not validate the missing numerical data, the interval computation, or the correspondence between the paper's Appendix B data and the formal predicates. A patched build is also not reproducible until performed from a clean checkout with pinned toolchain and dependency revisions.

## 5. Decisive next checks

1. Obtain the promised certificate bytes and verify their published hash before parsing or trusting them.
2. Obtain the exact Appendix B interval-arithmetic verifier, Arb/FLINT versions, precision, rounding configuration, and all input data; reproduce the certificate from a clean environment.
3. Compare every Appendix B condition with `CellSystemCondition`, including the two paper statements the README says are only proved in Lean (the multiplier inequality and cell inequalities).
4. Compare the full formal statement of `extended_certificate_orbit` with Theorem 7.1 and Proposition 7.11; produce a hypothesis/conclusion table rather than relying on theorem names.
5. Rebuild the patched Lean package from a clean checkout, enumerate all axioms, and run the comparator files.
6. Separately check the weak-profile regularity upgrade and the direct weak-to-breakdown proof, including the precise solution class, pressure normalization, and finite-energy conclusion.

## 6. Reproducibility pointers

- `lean/Challenge.lean`: definitions of `PeriodicSimilarityProfileExists`, `WeakPeriodicSimilarityProfileExists`, and `BreakdownOnSpace`.
- `lean/Solution.lean`: theorem assembly, including `breakdown_on_space_of_weak` and `extended_certificate_orbit`.
- `lean/README.md`: author-provided paper/formalization correspondence and stated differences.
- `lean/NOTICE`: high-level description of formalized certificate and coercivity statements.
- `lean/lakefile.toml`: pinned Mathlib revision.
- `README.md`: certificate absence and unrebuilt-patch status.

## Conclusion

The formal package is a substantial proof artifact, but its own documentation makes clear that the numerical certificate and its interval verification are external, and that the certificate-to-profile formal conclusion is weaker than the smooth, close profile described in paper Theorem 7.1. This is a concrete, actionable verification boundary. It neither disproves the unforced blow-up claim nor independently verifies it. The next decisive evidence is the actual hashed certificate plus a clean, independent interval-arithmetic reproduction and a theorem-by-theorem paper/Lean correspondence.

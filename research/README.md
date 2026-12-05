# Navier–Stokes research notes

- [Master research prompt](MASTER_PROMPT.md) — governing scope, proof standards, workstreams, and execution rules.
- [State of research (2026-12-05)](STATE_OF_RESEARCH_2026-12-05.md) — dated literature and claim-status survey.
- [Formal join requirements](FORMAL_JOIN_REQUIREMENTS.md) — Lean interface predicates and remaining reconciliation.
- [Interface jump audit](INTERFACE_JUMP_AUDIT.md) — distributional interface calculation and exact witness.
- [Interface audit status](INTERFACE_JUMP_AUDIT_STATUS.md) — corrected conditional conclusion.
- [Independent verifier audit](INDEPENDENT_VERIFIER_AUDIT.md) — static audit of the proposed external certificate verifier.

- [Trace-free strain half-identity audit](TRACEFREE_STRAIN_HALF_IDENTITIES_AUDIT.md) — derives the sharp trace-free spectral factor and the exact half-norm Plancherel identities used in the weighted strain estimate, with exact-rational regression checks.
- [Periodic trace-free half-identity extension](PERIODIC_TRACEFREE_HALF_IDENTITIES.md) — extends the strain/vorticity half-norm identities to the three-torus, explicitly handles the zero Fourier mode and records the torus-dependent Poincare/Sobolev constants; includes an exact-rational mode regression.
- [Fixed-torus self-similar domain audit](FIXED_TORUS_SELF_SIMILAR_DOMAIN_AUDIT.md) — records that backward similarity rescales a fixed physical torus to an expanding lattice, so fixed-T3 Fourier identities cannot automatically be substituted into the Euclidean profile equation.

Research notes are evidence-led. They do not replace the source paper, formal code, numerical certificate, or an independent mathematical review.
- [Strain superlevel moment sharpness](STRAIN_SUPERLEVEL_MOMENT_SHARPNESS.md) — exact first-moment enstrophy-tail bound and proof that the lower q-moment hierarchy does not improve it; includes an exact-rational regression checker.
- [Weak-Lorentz pressure flux](PRESSURE_FLUX_WEAK_LORENTZ.md) — replaces a pointwise pressure-tail assumption in the DSS cutoff identity with a conditional canonical Riesz-pressure estimate and exact-rational scaling checks.
- [Betchov strain-weighted peak/superlevel bound](BETCHOV_STRAIN_WEIGHTED_PEAK_SUPERLEVEL.md) — sharp trace-free spectral inequality yields a stronger necessary peak-strain floor and a strain-energy-weighted superlevel constraint; includes exact-rational checks.
- [DSS zero-slice rigidity](DSS_ZERO_SLICE_RIGIDITY.md) — derives a conditional energy/Gronwall uniqueness lemma showing that a zero-gradient phase forces an entire periodic (or fixed-rotation recurrent) decaying profile to vanish; includes an exact-rational coefficient regression. It closes a nonvanishing sub-obligation only under explicit regularity, decay, pressure, and recurrence hypotheses.
- [Periodic DSS homogeneous-tail selection](PERIODIC_HOMOGENEOUS_TAIL_SELECTION.md) — weak annular rescaling classifies uniform homogeneous tails, global zero flux removes the r^-2 monopole, the r^-3/2 tail is excluded, and an exact rescaled-residual condition covers approximate profiles.
- [Moana Kernel design](MOANA_KERNEL_DESIGN.md) — modular scientific-runtime architecture and fail-closed X48/X24 fleet restoration plan.
- [Finite-window residual-robust enstrophy barrier](FINITE_WINDOW_RESIDUAL_ROBUST_ENSTROPHY_BARRIER.md) — combines the curl-residual norm and endpoint enstrophy mismatch into a single sub-quarter defect budget, yielding a quantitative lower bound on the window-RMS gradient norm; includes the [exact-rational checker](check_finite_window_residual_robust_enstrophy_barrier.py).


# DSS profile-order instantiation audit

Date: 2026-12-07 UTC  
Status: repository-level negative audit; no candidate order recovered.

## Question

Can the rotation-plus-mirror symmetry result be applied to the actual
fractional-certificate profile by determining the concrete value of
`FracCertData.order = ProfileData.chart.m`?

## Findings

1. In `lean/FractionalCellSystemChallenge.lean`, `ChartParams` contains
   `m : Nat`. Its predicate `IsChartParams` supplies only `0 < m`; it does
   not supply parity or a concrete numeral.
2. `ProfileData` contains a `chart : ChartParams`, and
   `IsProfileInstance` connects a certificate datum to it through
   `order_eq : d.order = D.chart.m`. This is a generic dependent interface,
   not a concrete instance.
3. `IsGivenData` is likewise a generic structure parameterized by
   `FracCellData`, `ProfileData`, auxiliary data, mesh and model/row data.
   The checked repository sources contain no concrete definition of these
   values that evaluates `D.chart.m` to a numeral.
4. The comparator JSON files name theorem targets and permitted axioms; they
   do not carry a certificate/profile instance or a value for `m`.
5. The repository search found no concrete profile/certificate data file
   (JSON, TOML, YAML or CSV) that instantiates the candidate chart order.
   The paper's external certificate data are therefore not represented by
   the checked-in comparator configuration.

## Mathematical consequence

The finite-group implication remains conditional:

- If the actual order (m) is even, the half-turn
  `turnStep m ^ (m/2)`, composed with the third-coordinate mirror, gives
  inversion. With the required continuity upgrade from a.e. class-field
  identities, this yields (v(-x)=-v(x)).
- If (m) is odd, the generated rotation-plus-mirror group does not contain
  inversion; odd parity cannot be inferred from those symmetries alone.

Since the checked-in formal interface provides only positivity of (m), neither
branch can currently be selected for the external candidate. In particular,
the degree-one poloidal Floquet cancellation and the all-orders pressure
resonance exclusion must not be promoted from conditional lemmas to properties
of that candidate.

## What would close the gap

Obtain an authenticated, versioned candidate instance containing:

- the exact `FracCertData.order` or `ProfileData.chart.m`;
- the corresponding `ProfileData`, `FracCertData` and `IsProfileInstance`
  witness (or a mechanically checked reconstruction of them);
- the certificate artifact and its digest;
- the mapping from the external certificate to the repository's Lean objects.

Then evaluate the parity gate against that exact instance and retain the
certificate-to-Lean correspondence in the proof ledger.

## Scope and limitations

This audit does not disprove the paper's candidate, does not establish that
its order is odd, and does not challenge the generic Lean theorem statements.
It establishes only that the checked-in repository/comparator snapshot does
not instantiate the parameter needed to apply the parity result to that
candidate. No blow-up or regularity theorem follows from this audit.

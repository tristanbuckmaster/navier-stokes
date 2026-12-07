# NS-PNP-S1: check finite D19 pair coverage independently of candidate search

**Date:** 2026-12-07  
**Task:** NS-PNP-S1  
**Audited base:** `eac072c6536f7c567d8b5c12815bd68cc04f792a` in MatthewUtzig/navier-stokes  
**Publication base:** `3bc86ab3e82646508193232ded31953a04d51703`  
**Evidence:** R1 finite combinatorial lemma and R2 adversarial software regressions. No PDE certificate or blow-up result.

## Concrete transfer from proof checking

The useful computational-complexity pattern is to separate a potentially
complicated search from a small checker with an explicit acceptance statement.
The LRAT work makes this distinction concrete: search emits a proof with
hints, and separate checkers validate those hints [1]. DRAT-trim likewise takes
the original formula together with the proposed proof [2].

Here the analogous independent input is an explicit finite mode inventory.
A search-produced list of nonzero contributions cannot certify its own
completeness simply by setting a Boolean flag. The checker recomputes the
eligible pair set from the separate inventory and checks a bijection with the
supplied contribution rows.

The existing repository scope audit [3] already explains why P=NP does not
supply a continuum Navier-Stokes proof. This contribution adds a working,
limited verifier instead of repeating that argument. No independent parallel
P=NP theorem, solver result, or proof artifact was located in the bounded
repository/device survey for this task. No such result is assumed.

## Current dependency and unresolved trust boundary

At the base commit, the D19 pack [4] computes an exact Gaussian-rational sum
for the channel

```text
(k,ℓ,m,n)=(19,39,38,0).
```

It explicitly records that mode-set completeness, angular coupling integrals,
profile coefficients, and the tail bound remain independently unverified.
This is an honest conditional calculator. A unique textual `pair_id` alone,
however, does not prove that every eligible mode pair has been included.

The present sidecar adds the missing **finite pair-coverage check relative to
a supplied inventory**. It does not change the pack, its runtime permission,
its manifest, its production acceptance rule, or the externally owned S39
pair-integrity work. It does not turn the inventory into independently
validated profile data.

## Finite coverage theorem

Let I be a finite list of distinct typed modes. A mode has a unique identifier
and the tuple

```text
(family,r,ℓ,m,n),
```

with (r≥0), (ℓ≥ |m|), (19 |  m), and
(n≡ m/19 (mod 2)). The family label distinguishes, for example, toroidal
and poloidal coefficients having the same numeric labels. A separately fixed
basis convention is part of the inventory input.

Define the finite candidate pair set

```text
E(I)={{i,j}:i,j ∈ I,  r_i+r_j=19, 
m_i+m_j=38,  n_i+n_j=0}.
```

Pairs are unordered and may include a repeated index in the abstract
definition. For this odd radial order, a repeated index cannot satisfy
(2r_i=19). No angular cancellation is used to discard a pair. A pair with
zero coupling must still have an explicit row; the zero value itself remains
an external mathematical obligation.

Suppose the checker accepts the finite coverage statement. Then:

1. Every supplied contribution row is bound to exactly one pair of inventory
   identifiers.
2. Distinct rows are bound to distinct unordered typed pairs.
3. The radial orders, (ℓ,m,n) labels, and exact Gaussian-rational
   amplitudes in each row equal the corresponding inventory entries.
4. The set of bound pairs equals E(I).

**Proof.** Inventory validation rejects duplicate identifiers and duplicate
typed tuples. Row validation rejects duplicate textual row identifiers.
Binding validation requires every row identifier exactly once and rejects
repeated unordered typed pairs. It compares the numeric labels and amplitudes
against the referenced inventory entries. The complement index lists every
partner with the required three sums; ordering the two identifiers removes
only the second orientation. Thus the computed set is exactly E(I).
Acceptance requires both set differences between supplied and expected pairs
to be empty, which proves the four assertions. □

This is a theorem about finite labelled data. It uses no PDE regularity,
boundary, or decay assumptions because it establishes no PDE statement.
Python implementation correctness is supported by tests, not a formal proof.

## Why the check matters for cancellation

Take two eligible pairs with unit amplitudes and supplied couplings (+1)
and (-1). The full finite sum is zero. Omitting the second pair yields the
nonzero partial sum (+1). An asserted `complete_mode_set: true` cannot repair
that omission.

The regression `test_missing_cancelling_pair_detected_despite_complete_claim`
supplies exactly this situation. The sidecar reports the omitted pair and
rejects finite coverage. After both pairs are included, finite coverage passes
and the two supplied contributions cancel.

These couplings are synthetic. This example demonstrates a bookkeeping
failure mode; it does not assert that a particular Navier-Stokes profile has
either coefficient.

## Implemented contract

`research/check_d19_finite_inventory.py` takes three JSON inputs:

- **Inventory:** schema `ns.d19.finite-mode-inventory.v1`, the fixed target,
  a basis-convention identifier, and typed mode entries including exact
  amplitudes.
- **Aggregate certificate:** the existing D19 identity and contribution-row
  format. Only fields relevant to inventory binding are checked here.
- **Binding:** schema `ns.d19.pair-inventory-binding.v1`, canonical JSON
  SHA-256 digests for the first two inputs, and a mapping from each row
  identifier to two mode identifiers.

The binding digests use ASCII JSON with sorted object keys, compact separators,
and no nonfinite numeric values. They bind content values; they do not prove
authorship, authenticity, freshness, or the truth of a mathematical claim.
Duplicate JSON object keys are rejected before computing the digests.

The checker rejects Boolean or floating-point integer aliases, noncanonical
rational strings, duplicate typed modes, duplicate unordered pairs, stale
digests, unknown mode identifiers, amplitude drift, and missing row bindings.
It explicitly reports missing and unexpected selected pairs.

There are limits of 4,096 modes, 100,000 pairs, 16 MiB per JSON input, and 256
characters per rational component. Exceeding a limit rejects the input rather
than truncating a purported certificate. Expected partners are obtained from
a complement index, so an absent pair cannot be concealed by a search heuristic.
The finite verification problem is polynomial in the explicit finite input;
this is not a statement about the complexity of finding a PDE profile or a
continuum blow-up certificate.

The output always keeps these claims false:

- profile inventory completeness;
- basis-family semantic validation;
- angular coupling verification;
- analytic tail-bound verification;
- aggregate-arithmetic replay;
- finite-time blow-up.

The existing D19 sum checker must still be run separately. A successful
sidecar result does not upgrade the pack's explicit global-completeness flag.
The sidecar's typed families also make visible a limitation of the original
row schema: numeric (ℓ,m,n) labels alone cannot encode different vector
basis families. Future production integration needs a versioned typed-mode
schema and a verified convention for its coupling table.

## Reproduction and validation

From the repository root, with a writable temporary directory:

```sh
TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 \
  python3 research/test_d19_finite_inventory.py -v
python3 research/check_d19_finite_inventory.py \
  inventory.json certificate.json binding.json
```

CLI exit codes are 0 for finite coverage, 1 for missing/unexpected selected
pairs, and 2 for invalid inputs. Exit 0 is only the finite coverage statement.

On X48, 17 targeted tests passed in 0.546 seconds. The first attempt exposed
the host's read-only default temporary directories; rerunning with the owned
worktree as TMPDIR passed. Tests cover an omitted cancelling pair, family
identity, orientation, duplicate aliases, exact amplitude/label binding,
content digests, strict types, parser ambiguity, and an independent exhaustive
enumeration compared with the complement-index implementation. The existing
D19 pack's own synthetic example is also accepted by the sidecar; vacuous finite
coverage with no selected pairs retains every analytic and blow-up claim false.

The same 17 tests were reproduced in the local review environment against
publication-base D19 pack code in 0.018 seconds. Publication used the GitHub
connector after X48 terminal/file-read capture became unreliable; no failed
Git mutation was retried or assumed successful.

The checker is standard-library Python and the targeted work is subsecond.
There is no measured CPU bottleneck warranting a Zig or assembly port. No
worker dispatch, cross-host artifact transfer, scheduler mutation, or runtime
hot swap is required.

## Next obligations

1. Export a basis-normalized finite inventory from an actual candidate profile,
   with independent provenance and coefficient verification.
2. Derive or independently check the angular coupling table for those typed
   modes.
3. Verify truncation and omitted-mode bounds; coverage of E(I) says nothing
   about modes outside I.
4. Version the production mode schema to carry basis-family identity and bind
   the coverage output to the arithmetic verifier.
5. Complete the analytic exact-profile, stability, finite-energy realization,
   and breakdown arguments.

No P=NP assumption closes any of these obligations.

## Sources

1. L. Cruz-Filipe, M. Heule, W. Hunt, M. Kaufmann, and P. Schneider-Kamp,
   *Efficient Certified RAT Verification*, arXiv:1612.02353v2 (2016).
   https://arxiv.org/abs/1612.02353v2
2. N. Wetzler, M. J. H. Heule, and W. A. Hunt, *DRAT-trim: Efficient Checking
   and Trimming Using Expressive Clausal Proofs*, SAT 2014, LNCS 8561,
   pp. 422-429. Author tool/documentation page:
   https://www.cs.utexas.edu/~marijn/drat-trim/
3. Existing cross-track scope audit at the pinned base:
   https://github.com/MatthewUtzig/navier-stokes/blob/eac072c6536f7c567d8b5c12815bd68cc04f792a/research/P_NP_TO_NAVIER_STOKES_BLOWUP_BRIDGE_AUDIT_20261205.md
4. Existing conditional D19 sum checker at the pinned base:
   https://github.com/MatthewUtzig/navier-stokes/blob/eac072c6536f7c567d8b5c12815bd68cc04f792a/moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py

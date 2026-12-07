# NS-CERT-RECHECK: fresh certificate and verifier availability audit

Observed **2026-12-07 05:52:03–05:58:43 UTC**. Canonical task base:
`00b0859fca250acd1a8a1e1bd3afb525ccbe482e`. This is a source/status audit,
not certificate verification, a Lean rebuild, or a blow-up proof.

## Result

The required Appendix B certificate was **not located in the freshly inspected
upstream or independent-verifier trees, releases, or tags**. Its expected SHA-256
remains:

```text
3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5
```

The upstream paper names this hash and describes future publication on pages
1 and 4. The local paper used for that check has Git blob
`50c0ec9d4150fd031357b66d7dbf32e238d88438`, matching the freshly fetched upstream
tree exactly. The pinned upstream README also says both the certificate and
the rigorous interval computation are absent. This refreshes the historical
observation; it does not establish that no copy exists anywhere. [1–3]

| Repository | Fresh main commit | Complete tree entries | Published releases | Tag refs |
| --- | --- | ---: | ---: | ---: |
| `tristanbuckmaster/navier-stokes` | `ad53419de079eb8f95f60313473374624a348546` | 2,305 | 0 | 0 |
| `JCMax1A1/ns-cert-verifier` | `6a7d031790627cfe888615526d04f6445b752c85` | 27 | 0 | 0 |

Both recursive tree responses reported `truncated=false`. Both release API
collections returned `[]`. `git ls-remote` independently returned the same
main commits and no `refs/tags/*` rows. GitHub connector `/tags` reads were
unsupported and its `/git/refs/tags` reads returned 404; the tag conclusion
uses the successful Git reference advertisement, not those errors. [3–6]

The upstream tree contains 2,271 Lean files, paper/documentation, and build or
statement-comparison metadata; its seven JSON files are comparator/build
files. The verifier tree contains code, documentation, a schema, a dummy-data
generator, and tests, without a real certificate file. No candidate certificate
was downloaded and no comparison against the expected certificate hash could
be run. [3–6]

## Current verifier remains an incomplete independent checker

The current verifier commit is dated 2026-12-02. Its `verify_certificate.py`
has Git blob `6e8d4bdc30d4e4485891e22d14fe4612a0450997` and SHA-256
`571ad3009918affe2b48c4e3da769676cebffaa1639d29a4793b13e19093073f`.
The 10,937-byte source copy inspected locally matched that Git blob. [7]

The following obligations remain observable in those exact bytes:

- `Iv.__eq__` converts interval endpoints to binary64 `float` before comparing
  them. This is not exact endpoint equality; arbitrary-precision endpoints
  can collide after conversion. No new FLINT execution is claimed here.
- `b3_tree_condition` checks that every node has an `N_matrix` key, without
  checking its matrix entries or a tree inequality.
- `b4_signs_weights` accepts a supplied truth value for `V_invertible`; it
  does not establish invertibility from the matrix.
- `b1_field_form` checks names, not the stated fields' mathematical structure.
  `--full` runs the eight registered checks without invoking `structural` or
  validating `schema.json`.
- All 15 rows of `TRANSCRIPTION_WORKSHEET.md` remain `TODO`. The coverage test
  explicitly allows known uncovered fields including residual/threshold,
  decay, layer decomposition, contraction, fixed-point, closure, symmetry,
  matrix, and list contents. Passing that test is not full Appendix B coverage.
  [7–9]

Three bounded direct-function probes on the exact source reproduced the limited
coverage: `N_matrix=None` passes the tree function; all seven required field
values set to `None` pass the field-form function; and all required structural
keys set to `None` pass the structural function. These probes do not invoke
`run`, the hash gate, or the full checker, and do not assert that any real
certificate passes. They need no FLINT arithmetic. Their purpose is to verify
the actual scope of those functions. [7]

The publisher's own formalization README describes a conditional chain from
data satisfying `CellSystemCondition` to weak-profile and breakdown results;
it says the numerical condition verification is outside the formalization.
A theorem about valid input data does not provide the missing data. The
README also documents differences between the paper and formal interfaces.
No build or paper-to-Lean correspondence audit was repeated here. [2]

## Reproduction and next actionable gap

Refresh the two release API URLs and pinned trees below, then run:

```sh
git ls-remote https://github.com/tristanbuckmaster/navier-stokes.git \
  refs/heads/main 'refs/tags/*'
git ls-remote https://github.com/JCMax1A1/ns-cert-verifier.git \
  refs/heads/main 'refs/tags/*'
```

The machine-readable observation accompanies this note. The next acquisition
step is an upstream artifact with the exact expected SHA-256, together with
its format and computation provenance. Once available, inspect its declared
size and format before a bounded download, hash the unmodified bytes, and
inventory every Appendix B predicate before admitting a full verification
run. The present eight-group checker cannot close the missing predicates by
reporting an overall PASS. Complete interval semantics and predicate coverage
remain independently actionable work while artifact publication is pending.

No X24 job, cross-host payload transfer, large clone, native build, or full
Lean build was started for this audit.

## Primary sources

1. [Pinned upstream README](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/README.md).
2. [Pinned formalization README](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/lean/README.md) and
   [paper, pages 1 and 4](https://github.com/tristanbuckmaster/navier-stokes/blob/ad53419de079eb8f95f60313473374624a348546/paper/finite-time-blow-up-navier-stokes.pdf).
3. [Upstream complete Git tree](https://api.github.com/repos/tristanbuckmaster/navier-stokes/git/trees/96db4860a29e55ea2dc3fb8929e76f128fcc1712?recursive=1).
4. [Upstream releases](https://api.github.com/repos/tristanbuckmaster/navier-stokes/releases?per_page=20).
5. [Verifier complete Git tree](https://api.github.com/repos/JCMax1A1/ns-cert-verifier/git/trees/0d20cefddc68070a0c28c02d534426fe695f4f6f?recursive=1).
6. [Verifier releases](https://api.github.com/repos/JCMax1A1/ns-cert-verifier/releases?per_page=20).
7. [Pinned verifier implementation](https://github.com/JCMax1A1/ns-cert-verifier/blob/6a7d031790627cfe888615526d04f6445b752c85/verify_certificate.py).
8. [Pinned transcription worksheet](https://github.com/JCMax1A1/ns-cert-verifier/blob/6a7d031790627cfe888615526d04f6445b752c85/TRANSCRIPTION_WORKSHEET.md).
9. [Pinned verifier coverage tests](https://github.com/JCMax1A1/ns-cert-verifier/blob/6a7d031790627cfe888615526d04f6445b752c85/test_verify_certificate.py).

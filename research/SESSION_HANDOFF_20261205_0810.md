# Research session handoff — 2026-12-05 08:10 UTC

## Scope and outcome

Continued the unforced 3D Navier–Stokes similarity-profile audit in the MatthewUtzig/navier-stokes fork. Three small, independently testable mathematical notes were merged into main. These are conditional identities/obstructions, not a blow-up construction or a solution of the Millennium problem.

## Merged mathematical improvements

1. **PR #17 — homogeneous-tail dilation coefficient**
   - Merge commit: d18404a64d284268e3642b344724a7a5943854f0
   - General dimension d, velocity tail W ~ r^(-alpha), d-2 alpha > 0:
     D_R/E_R -> -(d-2 alpha), and the combined localized similarity-drift coefficient is (1-alpha)/2.
   - Shows that the leading drift cancellation occurs at alpha=1, under the stated uniform asymptotic and domination hypotheses.
   - Exact-rational regression passed.

2. **PR #24 — logarithmic homogeneous-tail endpoint**
   - Merge commit: c7ca5937fcc74487d888a854fb16346895de2622
   - At alpha=d/2, E_R ~ (log R) integral |A|^2, while the annular dilation flux is O(1) with leading coefficient -integral |A|^2.
   - In d=3, the combined drift retains a -1/4 log(R) angular-mass term.
   - Exact-rational endpoint checks passed. The endpoint was kept separate from the power-tail formula.

3. **PR #29 — conditional remainder obstruction at the 3D logarithmic endpoint**
   - Merge commit: cc218def99f5b3495ddad7b34d3ef0009e47b4fe
   - Under the additional assumptions grad W=O(r^(-5/2)) and gauge-fixed q=O(r^(-3)), the viscous bulk term is integrable and the viscous, convection, and pressure cutoff boundary terms are bounded or decay.
   - The remaining -1/4 log(R) angular-mass term then forces A=0 for a smooth periodic profile in this tail class.
   - Exact-rational scaling checks passed.
   - Important: the derivative and pressure bounds are explicit hypotheses; they were not derived from the velocity asymptotic. This is not a general nonexistence theorem for all profiles.

## Verification completed

- check_homogeneous_tail_dilation_coefficients.py: PASS.
- check_logarithmic_tail_endpoint.py: PASS.
- check_log_endpoint_remainder_scales.py: PASS.
- Python bytecode compilation of the new scripts: PASS.
- git diff --check: PASS after normalizing Markdown whitespace.
- The GitHub PRs were mergeable and reported no CI checks; merges were explicitly confirmed through GitHub.
- No Lean build, interval-certificate verification, full PDE simulation, or independent reproduction of the Alpöge–Buckmaster certificate was performed.

## Fleet / Moana / Kūkülü status

- x48 endpoint gary-i8g48 is reachable; its reported OS hostname is ip-10-75-48-74.
- Online candidate endpoints inspected: ip-10-75-48-125, ip-10-74-16-152, ip-10-74-16-123, and ip-10-74-16-24; lanai2 was also reachable but is x86_64 with 16 CPUs. Do not infer the pinned logical worker identity from these IP aliases.
- The documented Moana runtime path /mnt/voltmp/moana-tracker-20261117/moana and the /mnt/voltmp mount were absent on all inspected x24 candidates and on x48.
- No authenticated moana-fleet or kukulu-fleet worker config was found. x24-152 and x24-125 had only a coordinator CA certificate under ~/.config/kukulu-fleet; that is not worker enrollment. x48 had only a local policy file, not an authenticated worker config.
- The x48 systemd query was blocked by D-Bus permission; no service state was inferred from that failed query.
- No fresh authenticated fleet health, eligible CPU offer, fenced scheduler lease, or Moana job receipt was obtained. Therefore no distributed compute job was dispatched.
- No VPC artifact transfer, compiler job, or high-CPU simulation was launched. Existing peer jobs/processes were left untouched.
- The inspected ~/kukulu checkout on x24-125 is a separate Zig-assisted decompiler/tracking project; its presence does not establish a Moana/Kūkülü fleet runtime.
- The x48 master-prompt worktree points at a separate AvenueCo/nat-navier-stokes-no-29 repository. The three mathematical PRs above were merged only into MatthewUtzig/navier-stokes; no cross-repository merge was attempted.
- No subagent dispatch was available through the connected remote-computer tool surface, so no new subagents are claimed.

## Resource observations

At the inspection point, x48 load average was about 52 on 192 CPUs; the x24 candidates also had active peer work and nontrivial load. No additional compute was added. The exact-rational checks were lightweight, so Python-to-Zig conversion was not warranted.

## Moana Kernel

No Moana Kernel implementation or deployment was attempted. It remains a future modular compute/runtime concept, subordinate to the Navier–Stokes objective. It should not be coupled to scheduler internals or deployed until the authenticated Moana runtime, worker identities, and resource-admission contracts are restored.

## Time accounting

This execution block began at approximately 07:57 UTC and this handoff was prepared at 08:10 UTC. The requested one-hour work duration was not completed. This note is the durable handoff for the next session.

## Next steps

1. Restore the approved Moana runtime and signed worker configuration through the authoritative control plane; do not synthesize worker credentials or schemas.
2. Resolve the four x24 logical identities against the pinned fleet roster and verify fresh authenticated health, capacity, queue, scratch, pressure, and lease state.
3. Resume certificate reconstruction and independent proof audit as the highest-priority blow-up research, keeping forced and unforced problems separate.
4. Extend the profile-tail obstruction only after proving the required derivative and pressure asymptotics from the profile equation or a validated certificate.
5. Keep the x48 coordinator as the hub and use VPC-only pinned artifact transport after admission is genuinely authorized.

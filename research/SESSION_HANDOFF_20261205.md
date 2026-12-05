# Navier–Stokes research session handoff — 2026-12-05

## Prior mathematical progress

- Added a derivative-order trace to the Appendix B interface-jump audit.
- Confirmed PieceWeights.wtGrad is exactly the norm of the first Frechet derivative.
- Epsilon/mu weights use order-zero joins plus Lipschitz controls and enter the inspected estimates through first derivatives. The convD/convZ second-derivative fields have separate global C2 assumptions.
- Derived the backward discretely self-similar profile equation and checked its signs and scaling.
- Derived the periodic profile energy and enstrophy balances, including the vorticity-form identity.
- Corrected the exact quintic-cutoff dilation-flux coefficient to -643/462.
- Derived a conditional amplitude threshold using the 3D Gagliardo–Nirenberg inequality.

## Follow-on mathematical improvement — sharp stretching bound

- Derived the pointwise trace-free matrix inequality
  abs(tr(A^T A^2)) <= ||A||_F^3 / sqrt(6) for every real trace-free 3x3 matrix A.
  The proof uses A=S+K, the symmetric/skew decomposition, Kx=k cross x,
  and sharp eigenvalue bounds for trace-free S.
- Equality in the algebraic matrix bound occurs at A=diag(2a,-a,-a), a nonzero.
- Applying the bound to the cubic stretching integrand improves the
  Gagliardo–Nirenberg coefficient from C_GN^3 to C_GN^3/sqrt(6).
- Used Talenti's sharp scalar Sobolev constant and the Kato inequality for
  matrix-valued fields to give an explicit admissible vector
  Gagliardo–Nirenberg constant.
- The resulting fully explicit necessary condition is
  max_s ||grad W(s)||_2 >= 2 sqrt(3) pi nu^(3/4).
- Added exact-rational regression checks for the matrix decomposition and
  sharp equality case, plus a high-precision sanity check for the Sobolev
  constant reduction.
- The matrix checker, amplitude-minimizer check, explicit Sobolev constant
  check, vorticity balance check, energy balance check, enstrophy drift
  check, and cutoff-flux check pass.
- These are conditional necessary estimates, not profile existence,
  certificate verification, or an unforced blow-up proof.

## Git state

- The research repository is /home/ubuntu/navier-stokes, forked from
  tristanbuckmaster/navier-stokes at MatthewUtzig/navier-stokes.
- The periodic-profile PR branch was updated with the sharp matrix bound
  in merge commit 6fdcfae.
- The explicit Sobolev-threshold follow-on is isolated in
  research/explicit-sobolev-profile-threshold-20261205 under
  /home/ubuntu/worktrees/ns-explicit-sobolev-threshold-20261205.
- Earlier history includes the derivative-order audit commit ed25aa9,
  independent-verifier merge commit af2c95b, and sharp-matrix commit 81b025f.
- No certificate bytes are present in the Navier–Stokes repository. The
  external certificate has not been verified.

## Fleet / Moana status

- The x48 research hub is ip-10-75-48-125 and contains the research checkout,
  upstream checkout, and independent certificate-verifier checkout.
- Three x24 candidates are reachable: ip-10-74-16-123, ip-10-74-16-152,
  and ip-10-74-16-24. The fourth x24 remains offline.
- The pinned four-host/five-machine policy identities did not match the
  machine-id values observed on the three reachable candidates.
- ip-10-74-16-123 and ip-10-74-16-24 have no configured Moana/Kukulu worker
  wrapper or worker service and no expected scratch mount.
- ip-10-74-16-152 has the Kūkülü wrapper and /voltmp, but no worker JSON
  enrollment file; Moana/Kūkülü services are inactive. Several unrelated Git
  fetch/index-pack processes were each consuming a full core. No processes
  were killed.
- The 19+9 Moana tests are regression tests with synthetic fixtures; they do
  not establish live worker readiness. No distributed research job was
  dispatched and no worker admission guard was bypassed.
- No large dataset was copied between the x24 hosts and the x48 hub.

## Verification limitations

- The external ns-cert-verifier tests could not run in the earlier environment
  because pytest and python-flint were absent. No certificate bytes were
  available for independent reproduction.
- Do not report the external certificate as verified.
- No Lean build was run in this session; the host did not expose a lake
  executable on PATH during initial inspection.

## Next work

1. Combine the explicit 2 sqrt(3) pi nu^(3/4) amplitude threshold with
   the existing peak-strain and strain-superlevel bounds into an
   interval-certified candidate-profile rejection test.
2. Investigate whether the resulting necessary conditions can be strengthened
   through a spectral or stability estimate for the periodic profile equation.
3. Obtain the actual certificate, exact hash/serialization manifest, and
   verifier release artifacts.
4. Restore/confirm authorized Moana worker configuration and host identities
   before any distributed jobs; retain CPU admission and VPC-only transfer.
5. Keep forced and unforced blow-up claims separate. No result here establishes
   an unforced singularity from smooth initial data.

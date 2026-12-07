# Compact-core pressure multipole cancellation for the DSS degree-one audit

Date: 2026-12-07
Status: exact conditional lemma for compactly supported core data; no conclusion for the noncompact full profile.

## Lemma

Let (W\in C_c^\infty(\mathbb R^3;\mathbb R^3)), and set
\[
F=\partial_i\partial_j(W_iW_j),\qquad -\Delta q=F,
\]
where (q\to0) at spatial infinity is the canonical Newtonian solution. Then the monopole and dipole moments of (F) vanish:
\[
\int_{\mathbb R^3}F(x)\,dx=0,\qquad
\int_{\mathbb R^3}x_kF(x)\,dx=0.
\]
Consequently the exterior harmonic expansion of (q) has no (r^{-1}Y_0) or (r^{-2}Y_1) term. Its first possible multipole is quadrupolar, of order (r^{-3}).

More precisely, writing (T_{ij}=W_iW_j), the second moment is
\[
\int x_kx_\ell F(x)\,dx
=\int T_{ij}\,\partial_i\partial_j(x_kx_\ell)\,dx
=2\int T_{k\ell}(x)\,dx,
\]
using symmetry of (T). Thus, for sufficiently large \\( |x| \\),
\[
q(x)=\frac{1}{4\pi}
\left(\int T_{ij}(z)\,dz\right)
\partial_i\partial_j\frac1{|x|}
+O(|x|^{-4}).
\]
The displayed leading term is (O(|x|^{-3})); its gradient is (O(|x|^{-4})).

## Proof

Since (T\) is smooth and compactly supported, integrate by parts twice with no boundary terms:
\[
\int p(x)F(x)\,dx
=\int T_{ij}(x)\partial_i\partial_jp(x)\,dx.
\]
For (p=1) and (p=x_k), the Hessian vanishes, giving the first two moment identities. For (p=x_kx_\ell), its Hessian is
\(\partial_i\partial_jp=\delta_{ik}\delta_{j\ell}+\delta_{i\ell}\delta_{jk}\), giving the second-moment formula.

The Newtonian representation is
\[
q(x)=\frac1{4\pi}\int \frac{F(z)}{|x-z|}\,dz.
\]
Taylor expansion of \\( |x-z|^{-1} \\) for \\( |x| \\) larger than the support radius gives the monopole, dipole and quadrupole terms. The first two vanish by the moment identities. The quadratic term is
\[
\frac1{8\pi}\left(\int z_kz_\ell F(z)\,dz\right)
\partial_k\partial_\ell |x|^{-1},
\]
which yields the stated formula. The next Taylor remainder is (O(|x|^{-4})) because the source has compact support and finite third moment.

## Relevance to the unforced DSS programme

1. A compactly supported interior velocity core, regardless of its detailed geometry, cannot generate an exterior degree-one pressure harmonic through the canonical double-Riesz pressure source.
2. Therefore a candidate (r^{-2}Y_1) pressure contribution cannot be blamed on the compact core alone. It must arise from the noncompact tail, a nontrivial interface/cutoff contribution, a different pressure gauge, or failure of the assumed localization.
3. This complements the homogeneous-tail parity selection rule: parity removes specified *local homogeneous resonances*, while this moment identity removes the *interior compact-core dipole*.
4. If W_core is smooth and compactly supported and W_tail is smooth on a neighborhood of that support, then each cross product W_core,i W_tail,j is also compactly supported: its support is contained in supp(W_core). The symmetric cross tensor therefore satisfies the same zero-monopole and zero-dipole moment identities. Thus core-square and core-tail cross terms cannot generate an exterior r^-2 Y_1 pressure multipole in the canonical Newtonian gauge. The noncompact tail-tail tensor is the remaining possible source of such a dipole; its moments require separate decay and integrability estimates.
5. For a truncated noncompact profile, the cutoff annulus produces boundary/moment errors. These must be computed before passing the cutoff radius to infinity. No uniform limit is asserted here.

## Falsification / next step

For the actual candidate profile, choose a smooth radial cutoff and split the pressure source into core, core-tail cross, and tail-tail pieces. Verify the compact-core dipole cancellation exactly. Then calculate the cutoff-annulus and tail contributions to the period-averaged (r^{-3}) coefficient in the degree-one radial source identity. Retain any rotating-Floquet boundary term; ordinary period averaging is valid only in a genuinely periodic or correctly co-rotating frame.

This lemma is not a profile construction, a certificate verification, or a finite-time blow-up proof.

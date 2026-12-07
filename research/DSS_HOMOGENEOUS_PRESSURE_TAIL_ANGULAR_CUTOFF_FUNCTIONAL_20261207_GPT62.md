# Exact radial-cutoff functional for a homogeneous borderline pressure tail

Date: 2026-12-07
Status: exact conditional asymptotic identity; not a profile construction or blow-up result.

## Statement

Let \(T_{ij}(x)=|x|^{-2}A_{ij}(x/|x|)\) for \(|x|\ge R_0\), where
\(A\in L^1(S^2;\mathrm{Sym}^2)\). Let \(\chi\in C^2([0,\infty))\)
be radial, equal to one on \([0,1]\), zero on \([2,\infty)\), and
satisfy the natural endpoint conditions making \(\rho\chi'(\rho)\)
vanish at 1 and 2. Set
\[
p_{R,k}(x)=x_k\chi(|x|/R).
\]
For \(R>R_0\), the homogeneous-tail annular pairing is exactly
\[
I_{R,k}=\int T_{ij}(x)\partial_i\partial_jp_{R,k}(x)\,dx
=-\int_{S^2}\left[
2A_{kj}(\omega)\omega_j+
\omega_k\{\operatorname{tr}A(\omega)-2A_{ij}(\omega)\omega_i\omega_j\}
\right]d\omega.
\]
In particular it is independent of both the annulus scale \(R\) and the
choice of admissible radial cutoff \(\chi\). It is generally an order-one
boundary functional, not an error tending to zero.

## Derivation

Write \(\rho=r/R\), \(f(r)=\chi(r/R)\), and
\(p_k=x_k f(r)\). The Hessian is
\[
\partial_i\partial_jp_k=\frac1R[
\delta_{ik}\chi'\omega_j+\delta_{jk}\chi'\omega_i
+\rho\omega_k\chi''\omega_i\omega_j
+\omega_k\chi'(\delta_{ij}-\omega_i\omega_j)].
\]
Since \(T_{ij}=r^{-2}A_{ij}(\omega)\) and
\(r^2dr=R^3\rho^2d\rho\), the radial factors cancel exactly.
Symmetry of \(A\) combines the first two terms into
\(2A_{kj}\omega_j\chi'\). The remaining radial integrals are
\[
\int_1^2\chi'(\rho)d\rho=-1,\qquad
\int_1^2\rho\chi''(\rho)d\rho
=[\rho\chi']_1^2-\int_1^2\chi'=1.
\]
Substitution gives the stated negative angular functional.

## A nonzero exact angular example

Take \(A_{ij}(\omega)=\omega_i\omega_j\omega_1\). Then
\(A_{kj}\omega_j=\omega_k\omega_1\),
\(\operatorname{tr}A=\omega_1\), and
\(A_{ij}\omega_i\omega_j=\omega_1\). The angular integrand reduces
to \(\omega_k\omega_1\), hence
\[
I_{R,k}=-\int_{S^2}\omega_k\omega_1d\omega
=-\frac{4\pi}{3}\delta_{k1}.
\]
Thus an exactly homogeneous \(r^{-2}\) tensor can leave a nonzero,
cutoff-independent order-one dipole contribution. Pointwise borderline
decay alone does not imply vanishing. This example is a tensor-level
counterexample to automatic tail cancellation; it is not asserted to be
of the special form \(W\otimes W\) for a divergence-free profile.

## Navier–Stokes consequence

For a DSS velocity tail \(W=O(r^{-1})\), the quadratic stress has the
borderline size \(W\otimes W=O(r^{-2})\). The previous
\(R^{-\delta}\) estimate handles strictly improved tails
\(O(r^{-2-\delta})\), but not this homogeneous leading term.

The correct next step is therefore not merely to compare radial cutoffs.
For the actual candidate profile, extract its leading angular stress
\(A(\omega)\), evaluate the displayed functional, and determine whether
the PDE constraints (including divergence-free structure, pressure
normalization, and rotating-Floquet time averaging) force it to vanish.
If it does not vanish, it must be retained as an explicit boundary
contribution in the pressure coefficient identity.

## Scope and limitations

- Exact identity for a homogeneous symmetric tensor tail.
- No assertion that the functional is nonzero for every \(W\otimes W\).
- No existence or nonexistence result for a DSS profile.
- No certificate verification and no blow-up conclusion.
- For a tail \(r^{-2}A+o(r^{-2})\), passing to the same limit requires
  sufficient uniform control of the remainder on the expanding annuli.


## Interpretation clarification

The annular quantity above is a stress-cutoff boundary functional, not by itself the degree-one projection of the pressure source \(\partial_i\partial_jT_{ij}\). For a smooth divergence-free degree -1 velocity \(U\), the l=1 projection of its homogeneous quadratic pressure source vanishes identically; see `DSS_DIVERGENCE_FREE_HOMOGENEOUS_TAIL_NO_L1_PRESSURE_RESONANCE_20261207_GPT62.md`. A nonzero annular stress pairing is compatible with that cancellation because annular integration by parts has inner and outer boundary fluxes. Do not identify the two quantities or discard those fluxes.

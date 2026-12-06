# Erratum: distinguish the Lp monotonicity threshold from the half-dissipation threshold

Date: 2026-12-06 UTC

Status: exact coefficient audit of the conditional five-dimensional Sobolev absorption estimate. This corrects a factor-of-two ambiguity in the stated conclusion; it is not a blow-up or regularity theorem.

## 1. Starting identity

For the lifted swirl quotient \(\xi=u^\theta/r\), let \(w=|\xi|^{p/2}\), \(p\ge2\), and suppose the smooth-solution identity and boundary assumptions are justified:
\[
\frac{d}{dt}\|\xi\|_p^p+
\frac{4\nu(p-1)}p\|\nabla_5 w\|_2^2
=-2(p-1)\int a|\xi|^p.
\]
Only \(a_- = \max(-a,0)\) can produce growth.

Fix the Sobolev constant convention
\[
\|w\|_{10/3}^2\le C_5\|\nabla_5w\|_2^2.
\]
Hölder and Sobolev give
\[
-2(p-1)\int a|\xi|^p
\le2(p-1)\|a_-\|_{5/2}\|w\|_{10/3}^2
\le2(p-1)C_5\|a_-\|_{5/2}\|\nabla_5w\|_2^2.
\]
Therefore the exact residual coefficient is
\[
\boxed{
2(p-1)\left(\frac{2\nu}{p}
-C_5\|a_-(t)\|_{5/2}\right).
}
\tag{1}
\]

## 2. Two different thresholds

Equation (1) gives two distinct conclusions.

**Nonincrease of the finite-p norm.** If
\[
\boxed{\|a_-(t)\|_{5/2}\le\frac{2\nu}{pC_5},}
\tag{2}
\]
then the residual coefficient is nonnegative, so
\[
\frac{d}{dt}\|\xi\|_p^p\le0.
\]
At equality in (2), however, the estimate supplies zero gradient-dissipation margin.

**Retention of half the original diffusion.** To retain the explicit coefficient \(2\nu(p-1)/p\), it is sufficient to impose the stronger condition
\[
\boxed{\|a_-(t)\|_{5/2}\le\frac{\nu}{pC_5}.}
\tag{3}
\]
Then (1) is at least \(2\nu(p-1)/p\).

Thus the threshold \(2\nu/(pC_5)\) is valid for norm monotonicity, but it cannot simultaneously imply the half-dissipation conclusion. The stronger threshold (3) is required for that margin.

If instead the Sobolev inequality is written \(\|w\|_{10/3}\le \widetilde C_5\|\nabla w\|_2\), substitute \(C_5=\widetilde C_5^2\) throughout.

## 3. Exact-rational regression

The accompanying checker verifies for \(2\le p\le64\) and several positive rational choices of \(\nu,C_5\):
- the residual coefficient in (1);
- equality at the monotonicity threshold (2);
- the half-diffusion margin at (3);
- the strict ordering of the two thresholds.

The test is an exact algebraic audit. It does not prove the Sobolev inequality, propagate the critical strain bound, or establish a Navier–Stokes trajectory satisfying either hypothesis.

## 4. Research consequence

The scale-critical strain norm \(\|a_-(t)\|_{L^{5/2}(\mathbb R^5)}\) remains a conditional gate. The exact coefficient audit clarifies what follows from a given smallness assumption, but does not derive that assumption from the three-dimensional energy inequality. The uniform-in-p limit remains unavailable from a fixed nonzero threshold because both sufficient thresholds decay like \(1/p\).

**Classification:** exact coefficient correction; no new PDE estimate and no blow-up theorem.

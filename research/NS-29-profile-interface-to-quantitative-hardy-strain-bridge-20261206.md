# NS-29: quantitative Hardy/strain bridge from the formal DSS profile interface

**Task:** NS-29
**Base:** 6a0c928db3adcebe51423c48983d98ffc2dfa12e
**Classification:** R1 conditional analytic theorem; exact-constant mapping and regression only.
**Objective:** make the tail-localized enstrophy/strain obstruction directly evaluable from the derivative constant in the formal `IsSimilarityProfile` interface.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth, divergence-free, relative-periodic solution of the backward similarity profile equation on \(\mathbb R^3\), with period \(P\) up to a fixed orthogonal transformation. Let \(\Omega=\nabla\times W\), \(S=(\nabla W+\nabla W^T)/2\), and \(\lambda=\lambda_{\max}(S)\).

Assume the formal profile decay constant \(C>0\) controls the first two spatial derivatives in operator norm:
\[
\|D W(s,y)\|_{op}\le C(1+|y|)^{-2},\qquad
\|D^2 W(s,y)\|_{op}\le C(1+|y|)^{-3}.
\tag{1}
\]
These are the \(j=1,2\) clauses of `Breakdown.IsSimilarityProfile.decay` in `lean/Breakdown/Profile/StatementsSlice.lean`. Assume also the smooth-profile enstrophy identity is justified:
\[
\int_0^P\!\int \Omega\cdot S\Omega
=\nu\int_0^P\|\nabla\Omega(s)\|_2^2\,ds
+\frac14\int_0^P\|\Omega(s)\|_2^2\,ds.
\tag{2}
\]
Finally assume the profile is nontrivial and its relative-periodicity/continuity argument supplies
\[
\|\Omega(s)\|_2=\|\nabla W(s)\|_2\ge c_*>0
\quad\text{for every }s.
\tag{3}
\]
The equality in (3) is the divergence-free whole-space identity, with the decay needed to remove boundary terms.

## 2. Explicit constants inherited from the interface

For a matrix \(A\in\mathbb R^{3\times3}\),
\[
|\operatorname{curl} A|^2\le2|A|_F^2\le6\|A\|_{op}^2.
\]
Consequently (1) gives
\[
|\Omega(s,y)|\le \sqrt6 C(1+|y|)^{-2}.
\tag{4}
\]

For the full Hessian tensor, its Frobenius norm is the sum over the nine ordered input pairs \((e_j,e_k)\) of the squared output-vector norms. Each output vector is bounded by the bilinear operator norm, so
\[
|D^2W|_F^2=\sum_{j,k=1}^3|D^2W[e_j,e_k]|^2
\le9 C^2(1+|y|)^{-6}.
\]
Use the divergence-free identity
\[
\|\nabla\times v\|_2^2=\|\nabla v\|_2^2-\|\nabla\cdot v\|_2^2
\]
on each \(v=\partial_k W\). Since \(\nabla\cdot W=0\), summing over \(k\) gives the exact whole-space identity
\[
\|\nabla\Omega(s)\|_2^2=\|D^2W(s)\|_{L^2_F}^2.
\]
The decay in (1) justifies the integration-by-parts boundary limit. Therefore
\[
A(s):=\|\nabla\Omega(s)\|_2^2
\le9C^2\,4\pi\int_0^\infty\frac{r^2}{(1+r)^6}\,dr
=\frac{6\pi}{5}C^2.
\tag{5}
\]
This supplies finite enstrophy dissipation uniformly in similarity time.

Set \(b_*=c_*^2\). From (4),
\[
\int_{|y|>R}|\Omega|^2
\le\frac{24\pi C^2}{R}.
\]
Using \(\pi<22/7\), the rational radius
\[
R_*:=\max\left\{1,\frac{1056}{7}\frac{C^2}{c_*^2}\right\}
\tag{6}
\]
makes the tail at most \(c_*^2/2\). Hence at least half the enstrophy lies in \(B_{R_*}\). The three-dimensional Hardy inequality then yields
\[
\boxed{A(s)\ge\gamma_* B(s),\qquad
B(s):=\|\Omega(s)\|_2^2,\quad
\gamma_*:=\frac1{8R_*^2}.}
\tag{7}
\]

The profile interface also gives the global strain cap
\[
\lambda(s,y)\le\|S(s,y)\|_{op}
\le\|DW(s,y)\|_{op}\le C.
\tag{8}
\]

## 3. Quantitative strain consequences

Combining (2) and (7), with \(m_*:=\nu\gamma_*+1/4\),
\[
\int_0^P\!\int\lambda|\Omega|^2
\ge m_*\int_0^P B(s)\,ds.
\tag{9}
\]
Since \(\lambda\le C\), necessarily
\[
\boxed{C\ge\frac14+\frac{\nu}{8R_*^2}.}
\tag{10}
\]
Thus any proposed profile certificate whose derivative-decay constant violates (10), after its nontriviality lower bound \(c_*\) is certified, is incompatible with the assumed enstrophy identity.

More generally, for every \(a<m_*\) with \(a<C\),
\[
\boxed{
\frac{\displaystyle\int_0^P\!\int_{\{\lambda>a\}}|\Omega|^2}
{\displaystyle\int_0^P B(s)\,ds}
\ge\frac{m_*-a}{C-a}.}
\tag{11}
\]
At \(a=1/4\), this gives the explicit necessary fraction
\[
\boxed{F_{1/4}\ge\frac{\nu}{8R_*^2(C-1/4)}.}
\tag{12}
\]
These are period-integrated, enstrophy-weighted statements; they do not assert a phasewise lower bound on the measure of the superlevel set.

## 4. Proof checks and constant audit

- The factor \(\sqrt6\) in (4) comes from three-dimensional operator-to-Frobenius conversion and the two-term curl difference.
- The factor 9 in (5) counts the nine ordered input pairs; each Hessian output is a vector whose Euclidean norm is bounded by the bilinear operator norm. The divergence-free curl identity avoids the extra factor 2 from the generic pointwise curl bound.
- \(\int_0^\infty r^2(1+r)^{-6}dr=B(3,3)=1/30\), giving \(6\pi C^2/5\).
- The rational radius in (6) is conservative: \(8\pi(\sqrt6 C)^2/c_*^2=48\pi C^2/c_*^2 < 1056 C^2/(7c_*^2)\).
- Hardy's constant in dimension three is \(1/4\); localization to a ball of radius \(R_*\) and half-mass retention gives \(\gamma_*=1/(8R_*^2)\).
- \(S\) is the symmetric part of \(DW\), so its operator norm does not exceed \(\|DW\|_{op}\).

## 5. Dependency and limitations

This packages the formal interface's first/second derivative envelopes with the existing time-regularity, enstrophy, tail-localization, and Hardy arguments. It makes all constants explicit in \((C,c_*,\nu)\).

It does **not** establish the existence of a nonzero DSS profile, provide numerical values of \(C\) or \(c_*\), verify the missing Appendix B certificate, or prove unforced Navier–Stokes blow-up. The enstrophy identity (2), relative-periodic nontriviality bound (3), and the exact correspondence between the formal interface and the paper's intended profile remain hypotheses to be audited at the theorem level.

**Next obligation:** obtain certified enclosures for \(C\) and \(c_*\) from the profile construction/certificate, then evaluate (10)–(12) using outward-rounded arithmetic and map the result to the exact formal theorem statements.

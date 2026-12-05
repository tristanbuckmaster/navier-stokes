# Betchov strain-weighted peak and superlevel bounds

**Date:** 2026-12-05
**Status:** exact necessary profile constraints derived from the Betchov identity and a sharp trace-free matrix inequality.
**Scope:** smooth, spatially decaying, similarity-periodic unforced 3D profiles. This is not a profile construction or a blow-up theorem.

## 1. Profile identities

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,\qquad
\lambda=\lambda_{\max}(S),
\]
and let the overbar denote the average over one similarity-time period. Assume the averaged vorticity-enstrophy identity
\[
\overline{\int\Omega\cdot S\Omega}
=\nu A+\tfrac14B,
\qquad
A=\overline{\|\nabla\Omega\|_2^2}>0,
\quad
B=\overline{\|\Omega\|_2^2}>0.
\tag{1}
\]

For each similarity time, the Betchov identity is
\[
\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy
=-\frac34\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy.
\tag{2}
\]
One derivation writes \(G=\nabla W=S+K\), with \(K=(G-G^{\mathsf T})/2\). In three dimensions,
\[
K^2=\tfrac14(\Omega\otimes\Omega-|\Omega|^2I),
\]
so the algebraic decomposition gives
\[
\operatorname{tr}(G^{\mathsf T}G^2)
=\operatorname{tr}(S^3)-\tfrac14\Omega\cdot S\Omega.
\]
On the other hand, with
\[
N(W)=\int (W\cdot\nabla)W\cdot(-\Delta W)\,dy,
\]
curl integration by parts and incompressible transport cancellation give
\[
N(W)=-\int\Omega\cdot S\Omega\,dy,
\qquad
N(W)=\int\operatorname{tr}(G^{\mathsf T}G^2)\,dy.
\]
Equating the two representations proves (2). The polynomial tails used in the profile theorem, for example \(W=O(r^{-1})\), \(\nabla W=O(r^{-2})\), and \(\nabla^2W=O(r^{-3})\), make the cutoff boundary terms vanish.

The divergence-free norm identity is
\[
\overline{\int|S|_F^2\,dy}=\frac12B.
\tag{3}
\]
Indeed, \(|K|_F^2=|\Omega|^2/2\), \(|\nabla W|_F^2=|S|_F^2+|K|_F^2\), and integration by parts gives \(\|\nabla W\|_2^2=\|\nabla\times W\|_2^2\) for decaying divergence-free fields.

## 2. Sharp pointwise spectral inequality

For every symmetric trace-free \(3\times3\) matrix,
\[
\boxed{
-\operatorname{tr}(S^3)
\le \lambda_{\max}(S)|S|_F^2.
}
\tag{4}
\]
To prove it, order the eigenvalues as \(a\ge b\ge c\), with \(a+b+c=0\). Then \(a\ge0\), \(b\in[-a/2,a]\), and \(c=-a-b\). Direct calculation gives
\[
-\operatorname{tr}(S^3)=3ab(a+b),\qquad
|S|_F^2=2(a^2+ab+b^2).
\]
The difference between the right and left sides of (4) is exactly
\[
a|S|_F^2+\operatorname{tr}(S^3)
=a(a-b)(2a+b)\ge0.
\]
The constant is sharp: equality holds for eigenvalues proportional to \((1,1,-2)\), as well as at the zero matrix.

## 3. Stronger lower bound for peak principal strain

Combining (1), (2), (3), and (4),
\[
\begin{aligned}
\overline{\int\lambda|S|_F^2\,dy}
&\ge -\overline{\int\operatorname{tr}(S^3)\,dy}\\
&=\frac34\left(\nu A+\frac14B\right).
\end{aligned}
\]
Since \(\overline{\int|S|_F^2}=B/2\), the strain-energy-weighted mean of the largest strain eigenvalue satisfies
\[
\boxed{
\frac{\overline{\int\lambda|S|_F^2\,dy}}
{\overline{\int|S|_F^2\,dy}}
\ge m_S:=\frac38+\frac{3\nu A}{2B}.
}
\tag{5}
\]
In particular,
\[
\boxed{
\operatorname*{ess,sup}_{s,y}\lambda_{\max}(S(s,y))
\ge \frac38+\frac{3\nu A}{2B}.
}
\tag{6}
\]
This is strictly stronger than the direct Rayleigh consequence
\[
\operatorname*{ess,sup}\lambda_{\max}(S)
\ge \frac14+\frac{\nu A}{B},
\]
because the improvement in the lower bound is
\[
\frac18+\frac{\nu A}{2B}>0.
\]
For example, when \(\nu A/B=1/2\), the direct floor is \(3/4\), whereas (6) gives \(9/8\).

## 4. Strain-energy-weighted superlevel concentration

Define the probability measure over one similarity period by
\[
d\mu_S(s,y)=\frac{2|S(s,y)|_F^2}{PB}\,dy\,ds,
\]
where \(P\) is the period. Equation (5) says
\[
\mathbb E_{\mu_S}[\lambda]\ge m_S.
\]
If a validated global cap \(\lambda\le M\) is available, then necessarily \(M\ge m_S\). For every \(0\le c<m_S\),
\[
\boxed{
\mu_S\{\lambda>c\}
\ge \frac{m_S-c}{M-c}.
}
\tag{7}
\]
Indeed, \(\lambda\le c\) off the superlevel event and \(\lambda\le M\) on it, so
\[
\mathbb E_{\mu_S}\lambda
\le c+(M-c)\mu_S\{\lambda>c\}.
\]
The bound (7) is sharp among abstract probability measures supported in \([0,M]\) with mean at least \(m_S\): put mass \((m_S-c)/(M-c)\) at \(M\) and the rest at \(c\). This extremal measure is not asserted to be realized by a Navier–Stokes profile.

The measure \(\mu_S\) is weighted by strain energy \(|S|^2\), not by enstrophy \(|\Omega|^2\) and not by ordinary volume. The distinction matters when comparing it with the existing vorticity-weighted superlevel estimates.

## 5. Candidate-certificate use

A validated candidate-profile certificate can test (6) using:
- a rigorous lower enclosure for \(\nu A/B\);
- a global upper enclosure for \(\lambda_{\max}(S)\), covering all space and the full similarity period.

If the upper enclosure is below (6), the candidate is incompatible with the stated profile identities and decay class. If a global cap \(M\) is available, (7) additionally gives a minimum fraction of strain-energy measure that must lie above each threshold \(c<m_S\).

A finite-grid maximum is not a global cap. Spatial interpolation, period interpolation, and exterior-tail errors must all be enclosed. The Betchov identity and the norm identity require their own cutoff justification for the actual profile.

## 6. Scope and limitations

- This is a necessary condition on a smooth, decaying, similarity-periodic profile, not an existence result.
- It does not prove that the Alpöge–Buckmaster candidate satisfies or violates the bound.
- It does not verify the missing numerical certificate or the profile-to-smooth-initial-data theorem.
- The pointwise matrix inequality is sharp, but the probability-measure extremizer in (7) need not be compatible with the PDE, incompressibility, or the Betchov identity pointwise.
- The result is a new spectral/strain-energy diagnostic; it does not establish finite-time blow-up.

## 7. Reproducibility

Run:
python3 research/check_betchov_strain_weighted_peak.py

The companion uses exact rational arithmetic to check the trace-free matrix inequality, its equality case, the improved peak floor, and the sharp abstract superlevel extremizer. It does not numerically certify a Navier–Stokes profile.

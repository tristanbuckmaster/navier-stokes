# Betchov compressive-strain peak and superlevel bounds

**Date:** 2026-12-05
**Status:** exact necessary profile constraint from a sharp pointwise matrix inequality.
**Scope:** smooth, decaying, similarity-periodic unforced 3D profiles; not a profile construction or blow-up theorem.

## 1. Setup

Let
\[
S=\tfrac12(\nabla W+\nabla W^{\mathsf T}),\qquad
\Omega=\nabla\times W,
\]
and let the overbar denote averaging over one similarity-time period. Assume the decay and cutoff hypotheses needed for the Betchov identity and the divergence-free norm identity. Set
\[
A=\overline{\|\nabla\Omega\|_2^2}>0,\qquad
B=\overline{\|\Omega\|_2^2}>0.
\]
The averaged profile enstrophy identity is
\[
\overline{\int_{\mathbb R^3}\Omega\cdot S\Omega\,dy}
=\nu A+\frac14B.
\tag{1}
\]
The Betchov identity and the strain-energy identity are
\[
\overline{\int_{\mathbb R^3}\operatorname{tr}(S^3)\,dy}
=-\frac34\left(\nu A+\frac14B\right),
\qquad
\overline{\int_{\mathbb R^3}|S|_F^2\,dy}=\frac12B.
\tag{2}
\]

Write
\[
\lambda_{\min}(S)=\text{smallest eigenvalue of }S,\qquad
\chi(S)=(-\lambda_{\min}(S))_+.
\]
Because \(S\) is trace-free, \(\lambda_{\min}(S)\leq0\), so \(\chi\) is the maximum compressive strain magnitude.

## 2. Sharp pointwise compressive-strain inequality

For every symmetric trace-free \(3\times3\) matrix,
\[
\boxed{
-\operatorname{tr}(S^3)
\leq \frac12\,\chi(S)\,|S|_F^2.
}
\tag{3}
\]
The constant \(1/2\) is sharp.

To prove (3), order the eigenvalues as \(a\geq b\geq c\), with \(a+b+c=0\). Then
\[
-\operatorname{tr}(S^3)=3ab(a+b),\qquad
|S|_F^2=2(a^2+ab+b^2),\qquad
\chi(S)=(-c)_+=a+b.
\]
If \(b\leq0\), then \(-\operatorname{tr}(S^3)\leq0\), so (3) is immediate. If \(b>0\), then \(a+b=-c>0\), and
\[
\begin{aligned}
\frac12\chi(S)|S|_F^2+\operatorname{tr}(S^3)
&=(a+b)(a^2+ab+b^2)-3ab(a+b)\\
&=(a+b)(a-b)^2\geq0.
\end{aligned}
\]
Equality occurs for eigenvalues proportional to \((1,1,-2)\). Thus the constant cannot be decreased.

## 3. Compressive-strain energy mean

Integrate (3), average over one similarity period, and use (2):
\[
\begin{aligned}
\overline{\int \chi(S)|S|_F^2\,dy}
&\geq -2\overline{\int\operatorname{tr}(S^3)\,dy}\\
&=\frac32\left(\nu A+\frac14B\right).
\end{aligned}
\]
Normalize the strain-energy measure by
\[
d\mu_S(s,y)=\frac{2|S(s,y)|_F^2}{PB}\,dy\,ds,
\]
where \(P\) is the similarity-time period. Since \(\mu_S\) is a probability measure by (2),
\[
\boxed{
\mathbb E_{\mu_S}\chi(S)
\geq m_-:=\frac34+\frac{3\nu A}{B}.
}
\tag{4}
\]
In particular,
\[
\boxed{
\operatorname*{ess\,sup}_{s,y}
(-\lambda_{\min}(S(s,y)))_+
\geq \frac34+\frac{3\nu A}{B}.
}
\tag{5}
\]
Consequently the operator-norm strain cap
\[
G_S=\operatorname*{ess\,sup}_{s,y}\|S(s,y)\|_{\mathrm{op}}
\]
also satisfies
\[
\boxed{G_S\geq\frac34+\frac{3\nu A}{B}.}
\tag{6}
\]
This is a compression-side constraint. It does not assert that the positive eigenvalue \(\lambda_{\max}\) has the same lower bound.

## 4. Superlevel concentration under a validated cap

Suppose a rigorous global bound
\[
\chi(S(s,y))\leq M_-
\]
is available. Necessarily \(M_-\geq m_-\). For every \(0\leq c<m_-\),
\[
\boxed{
\mu_S\{\chi>c\}
\geq \frac{m_--c}{M_--c}.
}
\tag{7}
\]
Indeed,
\[
\mathbb E_{\mu_S}\chi
\leq c+(M_--c)\mu_S\{\chi>c\},
\]
and (4) gives (7). This is the sharp measure-theoretic bound given only the mean lower bound and the cap: the extremal abstract distribution places mass \((m_--c)/(M_--c)\) at \(M_-\) and the remaining mass at \(c\). No claim is made that this distribution is realized by a Navier–Stokes profile.

The measure is weighted by strain energy, not by vorticity enstrophy or ordinary volume. A finite-grid count is not a validated estimate of (7) without spatial, temporal, and exterior-tail error bounds.

## 5. Relation to existing strain constraints

The existing positive-principal-strain estimate gives
\[
\mathbb E_{\mu_S}\lambda_{\max}(S)
\geq \frac38+\frac{3\nu A}{2B}.
\]
The new compression estimate is complementary: its lower bound is twice that numerical floor, and it identifies the negative eigenvalue as a necessary concentration channel for the negative Betchov cubic moment.

For the same smooth decaying profile class, (6) also dominates the previously recorded tail-only operator-norm bound
\[
G_S\geq\frac14+\frac{\nu^2}{4(\nu^2+C_W^2)}
\]
whenever \(0<C_W<\infty\), since the latter is less than \(1/2\), whereas (6) is at least \(3/4\). Retain the tail derivation as an independent check, but use (6) as the stronger operator-norm floor when auditing a candidate profile.

## 6. Scope and proof obligations

- The pointwise inequality is purely algebraic and sharp.
- The profile conclusion uses the unforced averaged enstrophy identity, the Betchov identity, and the strain-energy norm identity.
- The spatial integrations require the stated decay and vanishing cutoff boundary terms.
- A validated candidate audit needs a global cap for \(\chi\), not a sampled maximum.
- This is a necessary condition on a proposed profile. It neither constructs a DSS profile nor proves finite-time blow-up.

## 7. Reproducibility

Run:
python3 -B research/check_betchov_compressive_strain_peak_floor.py

The companion checks the exact eigenvalue algebra on rational spectra and the coefficient conversion in (4)–(6). It does not verify the PDE identities or any numerical profile.

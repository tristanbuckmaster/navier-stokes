# NS-60 — Exact cancellation of a DSS pressure resonance by a derivative-Legendre solenoidal tail

**Date:** 2026-12-07
**Task:** NS-60 (allocated by the master research chat after checking the current task ledger, open PRs, local branches, and worktree claims)
**Base:** canonical main at e3b5e30883338d04e02322cb99f5413f08781e77
**Evidence:** R2 for the exact exterior cross-stress identity and rational regression; no profile or blow-up construction.

## 1. Why this audit is needed

NS-47 and NS-48 each exhibit a divergence-free homogeneous tail correction whose cross stress with the same leading swirl excites the degree-\ell pressure resonance. Those results show that solenoidality alone does not force the resonant coefficient of either isolated family to vanish.

They do not determine the resonant coefficient of a general linear combination of the two angular families. Since the pressure source is linear in the correction when the leading field is fixed, the two contributions can interfere. This note computes that interference and identifies a simple derivative-Legendre family for which the complete cross-stress source is a single nonresonant upper harmonic.

This qualifies any inference that the isolated nonzero examples force a nonzero logarithmic pressure coefficient in every candidate profile. The actual coefficient vector must be obtained from the nonlinear profile equation.

## 2. Definitions and general cross-stress identity

Let x=(x,y,z) in R^3 minus the origin, r=|x|, c=z/r, and
\[
A(x)=(-y,x,0),\qquad B(x)=(x,y,0).
\]
Then
\[
\nabla\cdot A=0,\qquad A\cdot x=0,\qquad A\cdot\nabla c=0,
\]
so every field f(r,c)A is divergence-free away from the origin.

Fix an integer \\(\\ell\\ge2\\). Set
\[
V=r^{-2}A,\qquad U_f=r^{-\ell-1}f(c)A.
\]
Both are homogeneous, of degrees -1 and -\ell respectively, and divergence-free on the punctured space.

Define only the bilinear cross-stress pressure source
\[
S_\ell[f]
=\partial_i\partial_j(V_i(U_f)_j+(U_f)_iV_j).
\]
It is not the full pressure source of V+U_f, which also contains the self-interaction \partial_i\partial_j((U_f)_i(U_f)_j).

Since
\[
V_i(U_f)_j+(U_f)_iV_j
=2r^{-\ell-3}f(c)A_iA_j,
\]
and A·\nabla f(c)=A·\nabla r=0, the first divergence is
\[
\partial_j(2r^{-\ell-3}f A_iA_j)
=2r^{-\ell-3}f(A\cdot\nabla)A_i
=-2r^{-\ell-3}f B_i.
\]
Also
\[
\nabla\cdot B=2,\quad B\cdot\nabla r=r(1-c^2),\quad
B\cdot\nabla c=-c(1-c^2).
\]
Taking the second divergence gives the general exact identity
\[
\boxed{
S_\ell[f]
=2r^{-\ell-3}
\left[(1-c^2)\bigl(cf'(c)+(\ell+3)f(c)\bigr)-2f(c)\right].
}
\]

## 3. Theorem: a pure upper-mode pressure source

For every integer \\(\\ell\\ge2\\), choose
\[
\boxed{f(c)=P'_{\ell+1}(c),\qquad
U_\ell=r^{-\ell-1}P'_{\ell+1}(c)A.}
\]
Then U_\ell is divergence-free and homogeneous of degree -\ell, and
\[
\boxed{
S_\ell[P'_{\ell+1}]
=-2(\ell+1)(\ell+2)r^{-\ell-3}P_{\ell+2}(c).
}
\]
In particular, the cross-stress source has no degree-\ell resonant mode and no degree-(\ell-2) mode. It is exactly one upper Legendre mode.

### Proof

Put n=\ell+1. The Legendre equation is
\[
(1-c^2)P_n''-2cP_n'+n(n+1)P_n=0,
\]
so
\[
(1-c^2)P_n''=2cP_n'-n(n+1)P_n.
\]
For f=P_n' and \ell+3=n+2, the angular bracket in the general source identity becomes
\[
\begin{aligned}
&(1-c^2)\bigl(cP_n''+(n+2)P_n'\bigr)-2P_n'\\
&=c\bigl(2cP_n'-n(n+1)P_n\bigr)
 +(n+2)(1-c^2)P_n'-2P_n'\\
&=n(1-c^2)P_n'-n(n+1)cP_n.
\end{aligned}
\]
Use
\[
(1-c^2)P_n'=n(P_{n-1}-cP_n)
\]
to rewrite this as
\[
n^2P_{n-1}-n(2n+1)cP_n.
\]
Finally, the three-term recurrence
\[
(n+1)P_{n+1}=(2n+1)cP_n-nP_{n-1}
\]
shows that the bracket equals \(-n(n+1)P_{n+1}\). Multiplying by the factor 2 in the source identity proves
\[
S_\ell[P'_{\ell+1}]
=-2n(n+1)r^{-\ell-3}P_{n+1},
\]
which is the stated result.

## 4. Relation to the NS-47 and NS-48 families

The two earlier angular corrections are
\[
U_\ell^{(47)}=r^{-\ell-1}P'_{\ell-1}(c)A,\qquad
U_\ell^{(48)}=r^{-\ell-1}P_\ell(c)A.
\]
The standard derivative identity
\[
P'_{\ell+1}-P'_{\ell-1}=(2\ell+1)P_\ell
\]
gives
\[
\boxed{
U_\ell
=U_\ell^{(47)}+(2\ell+1)U_\ell^{(48)}.
}
\]
Thus the pure upper-mode field is exactly the unique cancellation combination of those two families.

For completeness, their source decompositions are
\[
G_\ell^{(47)}
=-\frac{2\ell(\ell-1)(2\ell+1)}{2\ell-1}P_\ell
+\frac{4\ell(\ell-1)}{2\ell-1}P_{\ell-2},
\]
and
\[
G_\ell^{(48)}
=-\frac{2(\ell+1)(\ell+2)}{2\ell+1}P_{\ell+2}
+\frac{2\ell(\ell-1)}{2\ell-1}P_\ell
-\frac{4\ell(\ell-1)}{(2\ell-1)(2\ell+1)}P_{\ell-2}.
\]
For a general correction \alpha U_\ell^{(47)}+\beta U_\ell^{(48)}, the three coefficients are
\[
\begin{aligned}
[P_{\ell+2}]G&=-\frac{2(\ell+1)(\ell+2)}{2\ell+1}\beta,\\
[P_\ell]G&=\frac{2\ell(\ell-1)}{2\ell-1}
\bigl(\beta-(2\ell+1)\alpha\bigr),\\
[P_{\ell-2}]G&=\frac{4\ell(\ell-1)}{2\ell-1}
\bigl(\alpha-\frac{\beta}{2\ell+1}\bigr).
\end{aligned}
\]
The resonant and lower coefficients vanish simultaneously if and only if
\[
\beta=(2\ell+1)\alpha.
\]
On this one-dimensional nonzero subspace the complete source is
\[
-2\alpha(\ell+1)(\ell+2)r^{-\ell-3}P_{\ell+2}.
\]

## 5. Pressure consequence

Use the convention
\[
-\Delta p=\partial_i\partial_j(u_i u_j).
\]
For a spherical harmonic P_k(c),
\[
-\Delta(r^{-s}P_k(c))
=\bigl(k(k+1)-s(s-1)\bigr)r^{-s-2}P_k(c).
\]
Taking s=\ell+1 and k=\ell+2 gives
\[
-\Delta(r^{-\ell-1}P_{\ell+2}(c))
=2(2\ell+3)r^{-\ell-3}P_{\ell+2}(c).
\]
Therefore the cross-stress has the nonlogarithmic particular pressure
\[
\boxed{
p_{\ell,\mathrm{cross}}
=-\frac{(\ell+1)(\ell+2)}{2\ell+3}
r^{-\ell-1}P_{\ell+2}(c).
}
\]
A harmonic homogeneous pressure term may still be added according to the global pressure normalization and matching conditions.

For general amplitudes, the logarithmic resonant pressure coefficient is
\[
\boxed{
p_{\ell,\log}
=\frac{2\ell(\ell-1)}{(2\ell-1)(2\ell+1)}
\bigl(\beta-(2\ell+1)\alpha\bigr)
r^{-\ell-1}\log r\,P_\ell(c).
}
\]
The derivative-Legendre combination removes this logarithm exactly.

## 6. Interpretation and limitations for the DSS profile program

1. The isolated NS-47 and NS-48 witnesses each have a nonzero resonant coefficient, but their linear combination cancels it exactly.
2. The cancellation is not merely a zero scalar projection: the same unique ratio removes the P_{\ell-2} source mode, leaving only P_{\ell+2}.
3. A candidate-profile audit must compute the combined angular coefficient vector at each radial order. It cannot infer a mandatory logarithmic pressure tail from either isolated family alone.
4. The cancellation ratio is a constraint, not a construction. The nonlinear DSS profile equations must actually produce this amplitude relation. No symmetry or PDE argument enforcing it is supplied here.
5. This calculation concerns only the V-U cross stress. The U-U self-interaction, cross terms with other radial orders, other angular families, pressure-core matching, and the global Riesz pressure remain to be analyzed.
6. Both V and U_\ell are singular at the origin; V also fails to be finite-energy at infinity. These are exterior homogeneous model fields, not admissible initial data or a global profile.

The next obligation is to extract the actual degree-\ell subleading angular coefficients from the candidate DSS profile equations (or its certificate) and test the derivative-Legendre cancellation relation mode by mode. If it fails, the logarithmic pressure coefficient is explicit. If it holds, the remaining upper-mode pressure and all higher-order interactions still require control.

## 7. Reproducible validation

The companion checker uses only fractions.Fraction. It constructs Legendre polynomials by their exact three-term recurrence, recomputes both earlier source polynomials and the combined source from the general differential expression, and verifies:
- the NS-47 and NS-48 decompositions;
- the general alpha,beta coefficient formula;
- the derivative identity P'_(ell+1)=P'_(ell-1)+(2ell+1)P_ell;
- exact cancellation of P_ell and P_(ell-2);
- the pure P_(ell+2) source identity;
- the exact nonresonant radial pressure coefficient.

Command: python3 -B research/test_ns60_solenoidal_resonance_cancellation.py

The checker is an algebraic regression, not an interval certificate or a PDE profile verifier.

## 8. Evidence and status

- R2: exact rational verification of the exterior cross-stress identity over the tested degrees.
- Not established: existence of a DSS profile with the cancellation ratio, convergence of its angular expansion, global pressure matching, smooth finite-energy reconstruction, or finite-time blow-up.
- No worker dispatch: the currently visible X24 candidate is not identity/role/route/lease admitted. This task is a small, isolated master-side derivation and does not authorize distributed compute.

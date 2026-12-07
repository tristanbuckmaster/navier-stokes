# Global \(L^6\) blow-up from homogeneous-\(\dot H^1\) DSS tracking

**Date:** 2026-12-07  
**Status:** exact conditional corollary; no profile or numerical certificate is constructed.

## Statement

Let \(u\) be a classical solution on \([t_0,T)\), with similarity variables
\[
\tau=T-t,\quad s=-\log(\tau/T),\quad y=x/\sqrt{\tau},\quad
u(t,x)=\tau^{-1/2}U(s,y),\quad U=W+E.
\]
Assume:

1. \(E(s)\in\dot H^1(\mathbb R^3)\) and
   \(\|\nabla E(s)\|_2\to0\) as \(s\to\infty\);
2. \(W\) is a nonzero profile in \(\dot H^1(\mathbb R^3)\) at some phase \(s_*\);
3. \(W\) is recurrent up to a fixed orthogonal spatial isometry with period \(P>0\), so its \(L^6\) norm is preserved at \(s_n=s_*+nP\).

Then, with \(m_6=\|W(s_*)\|_6>0\), for all sufficiently large \(n\),
\[
\boxed{\|u(t_n)\|_{L^6(\mathbb R^3)}
\ge \frac{m_6}{2}(T-t_n)^{-1/4}\longrightarrow\infty,}
\qquad t_n=T-Te^{-s_n}.
\]

## Proof

The homogeneous Sobolev inequality in dimension three gives
\[
\|E(s)\|_6\le C_S\|\nabla E(s)\|_2\to0.
\]
Since \(W(s_*)\) is a nonzero element of \(\dot H^1\), its canonical decaying representative belongs to \(L^6\) and \(m_6>0\). Orthogonal recurrence preserves the \(L^6\) norm, hence \(\|W(s_n)\|_6=m_6\). The reverse triangle inequality therefore yields
\[
\|U(s_n)\|_6\ge\|W(s_n)\|_6-\|E(s_n)\|_6\ge m_6/2
\]
for sufficiently large \(n\).

For any \(1\le p<\infty\), the similarity change of variables gives
\[
\|u(t)\|_p=\tau^{-1/2+3/(2p)}\|U(s)\|_p.
\]
At \(p=6\), the exponent is \(-1/2+1/4=-1/4\). Combining this identity with the lower bound proves the claim.

## Interpretation and limitations

- This is an additional global-norm consequence of global \(\dot H^1\) tracking; it does not require \(U\in L^2\).
- \(L^6\) is not the scale-critical velocity space in 3D. This result neither establishes nor contradicts an \(L^\infty_tL^3_x\) bound, and it does not bypass the Escauriaza–Seregin–Šverák endpoint criterion.
- Do not infer the hypotheses from local convergence, weak convergence, or a generic statement that the solution “converges to the profile.” The actual stability theorem must supply global \(\dot H^1\) convergence.
- The result does not construct the DSS profile, verify any certificate, or prove the unforced blow-up claim by itself. The equation, initial-data class, profile regularity, and all paper-to-formal correspondences remain separate proof gates.

## Exact scaling regression

`research/check_dss_dot_h1_l6_scaling.py` verifies the rational similarity exponent and the time-integrability exponents used in the surrounding $\\dot H^1$ argument. It is an algebraic regression, not a numerical certificate for a profile.

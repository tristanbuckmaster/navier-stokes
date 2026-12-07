# Correction: the zero-exponent log-polynomial resonance

**Date:** 2026-12-07
**Scope:** algebraic correction to the finite log-polynomial DSS tail recurrence; not a profile construction or blow-up result.

## 1. Correct operator statement

At exponent \(\sigma=0\), recurrence (3) in `DSS_LOG_POLYNOMIAL_TAIL_RESONANCE_OPERATOR_20261207_GPT62.md` becomes
\[
-DP_0=Q,
\]
where \(Q\) is the polynomial supplied by the preceding coefficient and source terms.

On the full polynomial ring \(\mathbb R[y]\), differentiation is **surjective** and has kernel consisting of constants. Therefore every polynomial \(Q\) has a polynomial antiderivative, and the solution exists but is nonunique up to an additive constant:
\[
P_0(y)=-\int_0^y Q(z)\,dz+c.
\]
The earlier statement that a compatibility condition is required at \(\sigma=0\) is too strong unless an additional restriction is imposed.

## 2. Where compatibility can genuinely arise

A compatibility condition appears if the ansatz restricts \(P_0\) to degree at most \(N\) while \(Q\) is allowed degree \(N\): then \(-DP_0\) has degree at most \(N-1\), so the coefficient of \(y^N\) in \(Q\) must vanish.

Likewise, a normalization such as \(P_0(0)=0\) removes the constant kernel and selects a unique primitive; it does not itself impose a condition on \(Q\). A different boundary, matching, or growth condition may impose additional constraints, but those must be stated explicitly and derived from the profile problem.

## 3. Consequence for the DSS tail hierarchy

- For \(\sigma\ne0\), \(\sigma-D\) is invertible on each finite-dimensional polynomial space.
- For \(\sigma=0\), \(-D\) is surjective on \(\mathbb R[y]\), with one-dimensional kernel.
- Under a fixed degree cap, the zero-exponent equation may require the top-degree coefficient of \(Q\) to vanish.
- The constant ambiguity must be fixed by matching/normalization or retained as a free coefficient.

Thus the recurrence remains triangular, but its zero-exponent row is an integration equation with a gauge freedom, not generically a Fredholm solvability obstruction.

## 4. Exact finite-dimensional check

For \(Q(y)=\sum_{k=0}^{m}q_k y^k\), the normalized solution is
\[
P_0(y)=-\sum_{k=0}^{m}\frac{q_k}{k+1}y^{k+1},
\]
and direct differentiation gives \(-P_0'=Q\). This identity is coefficientwise exact over the rationals whenever the \(q_k\) are rational.

**Research consequence:** revise the zero-exponent discussion in the parent note and do not use a purported \(\sigma=0\) compatibility obstruction unless a degree cap, matching condition, or function-space restriction has been explicitly established.

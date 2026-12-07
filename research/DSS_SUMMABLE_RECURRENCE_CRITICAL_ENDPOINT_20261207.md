# Summable DSS recurrence defects preserve critical endpoint divergence

**Date:** 2026-12-07
**Status:** exact conditional theorem in Banach-space form; no Navier–Stokes profile or blow-up solution is constructed.
**Parent:** \`DSS_CRITICAL_GRADIENT_WEAK_LQ_STRONG_LQ_ENDPOINT_20261207_GPT62.md\`.

## 1. Motivation

Exact discrete self-similarity makes the similarity-time gradient amplitude periodic. The previous endpoint lemma therefore gives divergence of the critical time integral whenever one period has positive mass. A useful strengthening is to replace exact periodicity by a *summable recurrence defect*. Mere approximate recurrence, without a summability rate or a nonzero limiting profile, is insufficient.

Fix \(P>0\), \(s_0\in\mathbb R\), \(p>3/2\), and
\[
q_c=\left(1-\frac{3}{2p}\right)^{-1}>1.
\]
For a measurable amplitude \(A:[s_0,\infty)\to[0,\infty)\), define its period-cell translates
\[
f_n(\theta)=A(s_0+nP+\theta),\qquad 0<\theta<P.
\]

## 2. Theorem: summable recurrence defect

Assume \(f_n\in L^{q_c}(0,P)\) for every \(n\), and
\[
\sum_{n=0}^{\infty}
\|f_{n+1}-f_n\|_{L^{q_c}(0,P)}<\infty.
\tag{2.1}
\]
Then \(f_n\) converges strongly in \(L^{q_c}(0,P)\) to some \(f_\infty\). If
\[
\|f_\infty\|_{L^{q_c}(0,P)}>0,
\tag{2.2}
\]
then
\[
\int_{s_0}^{\infty}A(s)^{q_c}\,ds=\infty.
\tag{2.3}
\]

**Proof.** For \(m>n\), the triangle inequality gives
\[
\|f_m-f_n\|_{q_c}
\leq\sum_{j=n}^{m-1}\|f_{j+1}-f_j\|_{q_c}.
\]
The tail of the convergent series in (2.1) tends to zero, so \((f_n)\) is Cauchy in the complete space \(L^{q_c}(0,P)\). Let its strong limit be \(f_\infty\). By norm continuity, (2.2) implies that for some \(N\) and all \(n\geq N\),
\[
\|f_n\|_{q_c}\geq\tfrac12\|f_\infty\|_{q_c}>0.
\]
But
\[
\int_{s_0}^{\infty}A(s)^{q_c}\,ds
=\sum_{n=0}^{\infty}\|f_n\|_{q_c}^{q_c},
\]
and every term in the tail is bounded below by the same positive constant. The series diverges. \(\square\)

A convenient sufficient nonvanishing condition is
\[
\sum_{n=0}^{\infty}\|f_{n+1}-f_n\|_{q_c}
<\|f_0\|_{q_c},
\]
because then \(\|f_\infty\|_{q_c}\geq\|f_0\|_{q_c}-\sum_n\|f_{n+1}-f_n\|_{q_c}>0\).

## 3. Navier–Stokes scaling connection

With \(\tau=T-t\), \(s=-\log(\tau/T)\), and
\[
u(t,x)=\tau^{-1/2}U(s,x/\sqrt\tau),
\]
the exact scaling identity is
\[
\|\nabla_xu(t)\|_{L^p(\mathbb R^3)}
=\tau^{-1+3/(2p)}A_p(s),
\quad A_p(s)=\|\nabla_yU(s)\|_{L^p}.
\]
For \(q_c=(1-3/(2p))^{-1}\), \(dt=T e^{-s}ds\) gives
\[
\int^{T}\|\nabla u(t)\|_p^{q_c}\,dt
=\int^{\infty}A_p(s)^{q_c}\,ds.
\]
Thus (2.1)–(2.2), applied to \(A=A_p\), force divergence of the critical mixed-norm integral. The exponent lies on the scale-critical line \(2/q_c+3/p=2\).

This conclusion is **not by itself a blow-up theorem**. It only rules out the corresponding strong critical mixed-norm bound for a solution whose *global* gradient amplitude satisfies these recurrence assumptions. A continuation conclusion requires a separately stated theorem for the exact domain, pressure class, solution class and endpoint.

## 4. What approximate recurrence does not suffice

- \(\|f_{n+1}-f_n\|_{q_c}\to0\) alone is insufficient: the defects need not be summable.
- Summability alone does not imply divergence if \(f_\infty=0\). For example, scalar cell amplitudes \(f_n=2^{-n}\) have summable successive differences and finite total \(q_c\)-mass for \(q_c>1\).
- A lower bound along isolated phases or points does not give a positive \(L^{q_c}\) cell norm.
- Local annular tracking cannot be promoted to the global \(L^p(\mathbb R^3)\) amplitude without a separate spatial-tail estimate.
- If DSS includes a spatial orthogonal action, it preserves the full-space gradient \(L^p\) norm; any non-isometric or phase-dependent correction must be included in the defect estimate.

## 5. Application checklist

For a candidate profile \(W\) and error \(E\), a valid application must establish:

1. \(A_p(s)=\|\nabla(W+E)(s)\|_{L^p(\mathbb R^3)}\) is finite and measurable on every cell.
2. The *scalar norm* cell translates have summable \(L^{q_c}\) recurrence defects. A sufficient, stronger route is a summable profile-gradient defect in \(L^{q_c}((0,P);L^p_y)\), followed by the reverse triangle inequality.
3. The limiting cell profile has positive \(L^{q_c}\) norm, or the explicit total-defect nonvanishing condition above holds.
4. The similarity variables correspond to an actual classical solution on a terminal interval, not merely a formal profile.
5. The endpoint regularity theorem invoked, if any, matches this exact strong mixed norm.

This gives a precise quantitative replacement for exact periodicity while making the missing nonvanishing and global-integrability hypotheses explicit.

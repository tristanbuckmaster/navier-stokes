# Audit: periodicity does not imply a positive minimum of the profile gradient norm

**Date:** 2026-12-05  
**Status:** exact logical correction to a sufficient profile-tracking argument. This is not a Navier–Stokes blow-up construction.

## 1. The implication that needs correction

A paper-matched similarity-tracking argument may use
\[
c_W:=\inf_{s\in\mathbb R}\|\nabla W(s)\|_{L^2_y}>0
\]
to obtain a pointwise-in-time lower bound for the physical gradient. If the profile is continuous and periodic in similarity time, then its norm is continuous and periodic, so its minimum is attained.

However, the statement
> continuous, periodic, and not identically zero implies a strictly positive minimum

is false. A continuous periodic function may vanish at isolated phases while being nonzero elsewhere. For example, \(g(s)=|\sin s|\) is continuous, periodic, and not identically zero, but \(\inf_s g(s)=0\).

Thus periodicity plus nontriviality alone does not establish \(c_W>0\). One must separately prove that no similarity-time slice has zero gradient norm (or supply a quantitative uniform lower bound).

## 2. Correct full-limit statement

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), and suppose the rescaled tracking estimate gives
\[
\|\nabla_y(U-W)(s)\|_2\le C\tau^\kappa,\qquad \kappa>0.
\]
The exact scaling is
\[
\|\nabla_x u(t)\|_2
=\tau^{-1/4}\|\nabla_y U(s)\|_2.
\]
If the additional nonvanishing hypothesis
\[
\inf_s\|\nabla W(s)\|_2=c_W>0
\]
is proved, the reverse triangle inequality yields
\[
\|\nabla_xu(t)\|_2
\ge \tau^{-1/4}(c_W-C\tau^\kappa)
\ge \tfrac12c_W\tau^{-1/4}
\]
for all sufficiently late times. This proves the full limit divergence and the stated rate.

A sufficient route to \(c_W>0\) is to prove that \(s\mapsto\nabla W(s)\) is continuous in \(L^2\), periodic, and never the zero element of \(L^2\). The last condition is a separate PDE/uniqueness obligation; it does not follow from nontriviality at one phase.

## 3. What follows from nontrivial periodicity alone

Suppose only that \(W\) is continuous and periodic in \(L^2\), and
\[
B:=\frac1{S_0}\int_0^{S_0}\|\nabla W(s)\|_2^2\,ds>0.
\]
Then there exists a phase \(s_*\in[0,S_0]\) with
\[
\|\nabla W(s_*)\|_2\ge\sqrt B.
\]
By periodicity, the same lower bound holds at \(s_n=s_*+nS_0\). Since the tracking error tends to zero,
\[
\|\nabla_yU(s_n)\|_2\ge\tfrac12\sqrt B
\]
for all sufficiently large \(n\). Therefore
\[
\|\nabla_xu(t_n)\|_2
\ge\tfrac12\sqrt B\,(T-t_n)^{-1/4}\to\infty,
\qquad
T-t_n=T e^{-s_n}.
\]
This proves
\[
\limsup_{t\uparrow T}\|\nabla_xu(t)\|_2=\infty,
\]
but not necessarily the full limit or a lower bound at every sufficiently late time.

This distinction is useful: an averaged positive profile norm is enough for a sequence blow-up conclusion, while a positive infimum is needed for the all-times conclusion.

## 4. PDE-specific route to close the gap

For a candidate recurrent profile, investigate whether the profile equation plus its solution class implies a zero-slice rigidity statement:
\[
\nabla W(s_0)=0\text{ in }L^2
\quad\Longrightarrow\quad
W\equiv0
\]
(up to any permitted spatial constant/gauge, which must be excluded by decay or normalization).

A valid proof must state the evolution equation in similarity time, the regularity class, pressure normalization, domain, and uniqueness/backward-uniqueness result used. Do not infer this from ordinary periodicity.

For a torus-localized tracking theorem, use the corresponding fixed physical ball estimate and uniform profile-tail control; the same logical distinction remains between a uniform-in-phase lower bound and a subsequence lower bound.

## 5. Scope and conclusion

This audit does not invalidate a theorem that independently proves \(c_W>0\). It corrects the inference from periodicity and nontriviality alone. The proof ledger should record one of the following:
- **Full-rate established:** a uniform positive infimum is proved from explicit hypotheses.
- **Limsup established:** only a positive period-averaged squared norm is known.
- **Unresolved:** neither quantitative statement has been justified.

No claim about existence of a Navier–Stokes singularity follows from this logical correction.

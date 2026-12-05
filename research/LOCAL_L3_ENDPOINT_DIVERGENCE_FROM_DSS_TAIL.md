# Endpoint \(L^\infty_tL^3_x\) divergence from a non-\(L^3\) DSS profile

**Status:** conditional endpoint lemma. The key unresolved input is a certificate-level or analytic proof that the DSS profile is not in strong \(L^3(\mathbb R^3)\), for example through a nonzero \(1/|y|\) far-field tail. A decay upper bound alone is insufficient.

## Hypotheses

Use the same field-reading map \(V:X\to L^6(\mathbb R^3)\), DSS orbit \(w(s+P)=\rho_Qw(s)\), and transfer estimate as in the local concentration notes. Assume:

1. \(w\) is weakly continuous in \(X\) (or, more minimally, each local profile norm below is lower semicontinuous at a chosen phase \(s_0\)).
2. The local strong-\(L^3\) profile norms are unbounded:
   \[
   N_R=\|V(w(s_0))\|_{L^3(B_R)}\longrightarrow\infty
   \quad\text{as }R\to\infty.
   \]

This is equivalent to \(V(w(s_0))\notin L^3(\mathbb R^3)\), since it is locally in \(L^6\).

## Why the transfer error is controllable

For every finite \(R\), Hölder on \(B_R\) gives

\[
\|g\|_{L^3(B_R)}
\le |B_R|^{1/6}\|g\|_{L^6(B_R)}
=|B_1|^{1/6}R^{1/2}\|g\|_{L^6(B_R)}.
\]

Thus the global \(L^6\) transfer estimate implies a local \(L^3\) error bounded by

\[
C_0 R^{1/2}\mu^\kappa,
\qquad C_0=|B_1|^{1/6}\|V\|C.
\]

The \(L^3\) dilation is exactly critical:

\[
\|D_\mu f\|_{L^3(B_R)}
=\|f\|_{L^3(B_{\sqrt\mu R})}.
\]

There is no extra power of \(\mu\) to lose when transferring the profile's local \(L^3\) mass to physical variables.

## Positive-measure endpoint divergence

Choose radii \(R_k\to\infty\) with \(N_{R_k}\ge4k\). Weak continuity of \(w\), bounded linear field reading/restriction, and weak lower semicontinuity of the \(L^3(B_{R_k})\) norm give a phase width \(0<\delta_k<P/4\) such that

\[
\|V(w(s_0+\tau))\|_{L^3(B_{R_k})}
>\frac34N_{R_k}
\quad (|\tau|\le\delta_k).
\]

DSS rotation preserves centered balls, so this lower bound repeats around every \(s_0+nP\). Choose an increasing sequence \(n_k\) large enough that the transfer error is at most \(N_{R_k}/4\) throughout the corresponding phase band:

\[
C_0R_k^{1/2}e^{-\kappa(s_0+n_kP-\delta_k)}
\le N_{R_k}/4.
\]

For \(s\in[s_0+n_kP-\delta_k,s_0+n_kP+\delta_k]\), set \(\mu=e^{-s}\), \(t=T-\mu\). The triangle inequality and critical \(L^3\) dilation then give

\[
\|u(t)\|_{L^3(B_{R_k\sqrt{T-t}})}
\ge \frac12N_{R_k}\ge2k.
\]

The corresponding physical-time interval has positive length. The intervals can be made disjoint by taking \(n_k\) increasing and \(\delta_k<P/4\). They accumulate at \(T\), and the global \(L^3\) norm dominates the local norm. Therefore

\[
\boxed{
\operatorname*{ess\,sup}_{t<T}
\|u(t)\|_{L^3(\mathbb R^3)}=\infty.
}
\]

This is the endpoint obstruction required by the Escauriaza–Seregin–Šverák \(L^\infty_tL^3_x\) regularity criterion. It is stronger than a lower bound at a countable sequence of times because the weak-continuity step supplies positive-measure time intervals.

## A sufficient far-field certificate

A concrete sufficient condition is a nonzero inverse-radius tail on a cone of positive solid angle: for some \(c>0\), \(R_0>0\), and cone \(\Gamma\),

\[
|V(w(s_0))(y)|\ge \frac{c}{|y|}
\quad (y\in\Gamma,\ |y|\ge R_0).
\]

Then

\[
N_R^3\ge c^3|\Gamma\cap S^2|\log(R/R_0),
\]

so \(N_R\gtrsim(\log R)^{1/3}\to\infty\). The actual certificate must establish a lower tail or another proof of non-\(L^3\) behavior. The upper bound \(|W(y)|\le C/(1+|y|)\) alone does not do this.

## Audit boundaries

- Weak-\(L^3\) membership does not by itself imply failure of strong \(L^3\); the non-\(L^3\) claim must be checked.
- If weak continuity is unavailable, the argument yields at most a pointwise sequence unless a separate lower-semicontinuity/phase-persistence result is proved.
- This lemma does not validate the numerical certificate or establish the DSS profile's tail.
- Compare the tail condition with the exact far-field data and asymptotic constraints in the certificate before drawing conclusions.

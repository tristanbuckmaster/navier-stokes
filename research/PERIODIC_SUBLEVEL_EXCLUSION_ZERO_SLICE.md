# Periodic sublevel exclusion, including zero slices

**Date:** 2026-12-05  
**Status:** elementary scalar lemma closing the zero-endpoint case in the uniform enstrophy barrier.  
**Scope:** conditional on the differential inequality already derived for the profile; does not establish profile existence or blow-up.

## Lemma

Let \(G\in C^1(\mathbb R)\) be nonnegative and \(P\)-periodic. Let \(L>0\). If
\[
G'(s)<0\qquad\text{whenever }0<G(s)<L,
\tag{1}
\]
then either \(G\equiv0\) or \(G(s)\ge L\) for every \(s\).

## Proof

Suppose \(G\not\equiv0\) and \(\min G<L\). By periodicity, \(G\) attains its minimum \(m\ge0\) and maximum \(M>0\) on a compact period interval.

If \(m>0\), then \(m<L\). At a point of minimum, \(G'=0\), contradicting (1).

It remains to consider \(m=0\). Choose a point \(s_0\) where \(G(s_0)=0\), and a point \(s_1\) in the forward period with \(G(s_1)>0\). Choose any \(a\) with
\[
0<a<\min\{L,G(s_1)\}.
\]
By continuity, there is a first point \(b\in(s_0,s_1)\) at which \(G(b)=a\). Let \(c\) be the last point in \([s_0,b]\) at which \(G(c)=0\). Then \(G(s)\in(0,a)\subset(0,L)\) for every \(s\in(c,b)\), while \(G(c)=0\) and \(G(b)=a\). The mean value theorem gives a point \(\xi\in(c,b)\) with
\[
G'(\xi)=\frac{G(b)-G(c)}{b-c}=\frac{a}{b-c}>0,
\]
contradicting (1). Thus no value below \(L\) is possible unless \(G\equiv0\). \(\square\)

## Application to the periodic-profile enstrophy barrier

For \(G(s)=\|\nabla W(s)\|_2^2\), the profile enstrophy identity and strain/Sobolev estimate establish
\[
G'(s)<0\quad\text{whenever}\quad 0<G(s)<X_c^2.
\]
Since orthogonal discrete similarity-periodicity makes \(G\) periodic and \(G\ge0\), the lemma yields the dichotomy
\[
W\equiv0
\quad\text{or}\quad
\inf_s\|\nabla W(s)\|_2\ge X_c.
\]
This handles zero slices without invoking forward uniqueness for a profile whose velocity may have a non-\(L^2\) \(1/|y|\) tail. It also makes explicit why periodicity, not merely nonnegativity, is essential: a nonperiodic \(G\) can decrease through the sublevel interval and approach zero.

## Scope

This lemma is purely one-dimensional and does not strengthen the value of \(X_c\). It closes the scalar endpoint logic once the PDE-derived differential inequality is valid. The pressure/tail integrations, Betchov identity, Sobolev estimate, and profile hypotheses remain separate dependencies. No blow-up theorem follows from this lemma alone.

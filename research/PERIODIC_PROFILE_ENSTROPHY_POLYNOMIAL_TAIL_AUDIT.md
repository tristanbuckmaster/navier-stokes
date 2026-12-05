# Enstrophy balance under the theorem's polynomial profile decay

**Date:** 2026-12-05
**Status:** conditional pointwise and period-averaged identities proved by cutoff under the stated profile bounds; not an existence or blow-up theorem.
**Target:** the unforced three-dimensional incompressible Navier–Stokes similarity-profile class.

## 1. Exact profile hypotheses

Let \(W(s,y)\) and \(q(s,y)\) be smooth and solve
\[
\partial_s W-\nu\Delta W+(W\cdot\nabla)W
+\frac12(y\cdot\nabla)W+\frac12W+\nabla q=0,
\qquad \nabla\cdot W=0,
\]
with \(\nu>0\). Suppose that for some \(S>0\) and an orthogonal linear map \(Q\),
\[
W(s+S,y)=QW(s,Q^{-1}y).
\]
Assume, uniformly in \(s\), that
\[
|\nabla^j W(s,y)|\le C(1+|y|)^{-1-j},
\quad j=0,1,2,
\qquad
|\nabla q(s,y)|\le C(1+|y|)^{-3}.
\]

These are the stronger formal profile bounds documented for PeriodicSimilarityProfileExists in lean/README.md: the formal hypothesis records the j=0,1,2 velocity bounds and the pressure-gradient bound. This note proves the period-averaged identity for that class; it does not infer these bounds from an arbitrary numerical approximation.

The equation itself gives the additional estimate
\[
|\partial_s W(s,y)|\le C'(1+|y|)^{-1}.
\]
Indeed, solve for \(\partial_sW\); the drift \(y\cdot\nabla W\) and the zeroth-order term \(W\) are \(O(|y|^{-1})\), while \(\Delta W\), \((W\cdot\nabla)W\), and \(\nabla q\) are \(O(|y|^{-3})\).

The pressure can be normalized so that \(q=O(|y|^{-2})\). Along each ray, the radial derivative \(O(r^{-3})\) gives a limit \(q_\infty(\theta)\) with error \(O(r^{-2})\). Its angular derivative tends to zero because \(|\nabla_{\mathbb S^2}q(r,\theta)|\le r|\nabla q|=O(r^{-2})\), so \(q_\infty\) is constant on the sphere; subtract that constant. This gauge does not change the equation.

In this class, \(\nabla W,\Delta W\in L^2(\mathbb R^3)\) and the cubic integrand below is in \(L^1\). In contrast, \(W=O(r^{-1})\) does not imply \(W\in L^2(\mathbb R^3)\). Thus an unweighted kinetic-energy pairing with \(W\) is not justified by these hypotheses; the enstrophy pairing with \(-\Delta W\) is.

## 2. Radial cutoff and the period boundary

Choose a smooth radial cutoff \(\chi_R(y)=\chi(|y|/R)\), equal to one on \(|y|\le R\) and zero on \(|y|\ge2R\). On its annular support,
\[
|\nabla\chi_R|\le C R^{-1},\qquad
|y\cdot\nabla\chi_R|\le C,\qquad
|\operatorname{supp}\nabla\chi_R|=O(R^3).
\]
Multiply the profile equation by \(-\chi_R\Delta W\), integrate over \(y\in\mathbb R^3\) and one period \(s\in[0,S]\), and then let \(R\to\infty\).

For the time term, integration by parts in \(y\) gives
\[
\int_0^S\!\!\int \chi_R\,\partial_sW\cdot(-\Delta W)
=
\frac12\int\!\!\int_0^S\chi_R\,\partial_s|\nabla W|^2
+\int_0^S\!\!\int \nabla\chi_R:\!(\partial_sW\otimes\nabla W).
\]
The first term is zero: the radial cutoff is invariant under \(Q\), and the similarity-periodicity up to \(Q\) preserves the cutoff enstrophy integral at \(s=0,S\). The second term is \(O(R^{-1})\), since its annular integrand is \(O(R^{-1}R^{-1}R^{-2})\) and the annulus has volume \(O(R^3)\). Hence the time contribution tends to zero without assuming a separately stated decay bound for \(\nabla\partial_sW\).

## 3. The remaining terms

The viscous term converges by dominated convergence to
\[
\nu\int_0^S\|\Delta W(s)\|_2^2\,ds.
\]

For the nonlinear term, integration by parts gives the limit
\[
N(W(s))=
\int_{\mathbb R^3}
\sum_{i,j,k}
(\partial_jW_k)(\partial_kW_i)(\partial_jW_i)\,dy.
\]
The discarded annular terms are
\[
\int \nabla\chi_R\cdot\big((W\cdot\nabla)W\,\nabla W\big)
-\frac12\int (W\cdot\nabla\chi_R)|\nabla W|^2,
\]
up to the displayed index contractions. Each is \(O(R^{-3})\). The cubic integral is absolutely convergent because \(|\nabla W|^3=O(r^{-6})\).

For the dilation term, one integration by parts yields
\[
\int (y\cdot\nabla W)\cdot(-\Delta W)
=
\left(1-\frac d2\right)\|\nabla W\|_2^2
\]
in dimension \(d\). With its coefficient \(1/2\), the three-dimensional contribution is \(-\frac14\|\nabla W\|_2^2\). The cutoff errors are \(O(R^{-1})\): they contain either \(\nabla\chi_R\,(y\cdot\nabla W)\,\nabla W\), or \((y\cdot\nabla\chi_R)|\nabla W|^2\).

The amplitude term contributes
\[
\frac12\int W\cdot(-\Delta W)\,dy
=\frac12\|\nabla W\|_2^2.
\]
Its cutoff error \(\frac12\int \nabla\chi_R\cdot(W\otimes\nabla W)\) is \(O(R^{-1})\). Combining amplitude and dilation therefore gives \(+\frac14\|\nabla W\|_2^2\).

Finally, the pressure term vanishes. Since \(\nabla\cdot\Delta W=0\),
\[
\int \chi_R\nabla q\cdot(-\Delta W)\,dy
=\int q\,\nabla\chi_R\cdot\Delta W\,dy.
\]
The normalized pressure is \(O(R^{-2})\), \(\Delta W=O(R^{-3})\), and \(\nabla\chi_R=O(R^{-1})\) on an annulus of volume \(O(R^3)\), so this is \(O(R^{-3})\).

## 4. Necessary period-averaged identity

Passing to the limit in the cutoff equation gives
\[
\int_0^S\left[
\nu\|\Delta W(s)\|_2^2
+N(W(s))
+\frac14\|\nabla W(s)\|_2^2
\right]ds=0.
\]
Equivalently,
\[
\boxed{\;
\frac1S\int_0^S N(W(s))\,ds
=-\nu\frac1S\int_0^S\|\Delta W(s)\|_2^2\,ds
-\frac14\frac1S\int_0^S\|\nabla W(s)\|_2^2\,ds.
\;}
\]

A nonzero profile in this decaying class cannot have \(\nabla W\equiv0\), so its period-averaged cubic stretching contribution must be strictly negative. This is a necessary condition, not a contradiction: the cubic term has no fixed sign.

## 5. Boundary-order ledger

The cutoff proof uses the following annular orders, where the final \(+3\) is the shell-volume factor:

| Error term | Factors | Net power of \(R\) |
|---|---:|---:|
| Time cutoff | \(R^{-1}R^{-1}R^{-2}R^3\) | \(R^{-1}\) |
| Dilation cutoff | \(R^{-1}R^{-1}R^{-2}R^3\) | \(R^{-1}\) |
| Dilation divergence | \(R^0R^{-4}R^3\) | \(R^{-1}\) |
| Amplitude cutoff | \(R^{-1}R^{-1}R^{-2}R^3\) | \(R^{-1}\) |
| Nonlinear cutoff | \(R^{-1}R^{-1}R^{-2}R^{-2}R^3\) | \(R^{-3}\) |
| Nonlinear divergence | \(R^{-1}R^{-1}R^{-4}R^3\) | \(R^{-3}\) |
| Pressure cutoff | \(R^{-2}R^{-1}R^{-3}R^3\) | \(R^{-3}\) |

Every boundary contribution vanishes. The exact-rational companion script checks these exponents and the \(1/4\) coefficient.

## 6. Research use and limitations

For a candidate profile or certificate, evaluate the period averages of \(N(W)\), \(\|\Delta W\|_2^2\), and \(\|\nabla W\|_2^2\), with outward-rounded error bounds. Compute \(N\) both from its Laplacian pairing and its cubic-gradient form as an independent numerical check. A rigorous positive lower bound for the full integrand average
\[
\operatorname{avg}_s\!\left[N(W)+\nu\|\Delta W\|_2^2+\frac14\|\nabla W\|_2^2\right]
\]
would rule out that candidate in this profile class. Agreement with zero is only a necessary-condition check; it does not construct a profile.

This cutoff extension makes the enstrophy identity applicable under the polynomial decay bounds recorded for the formal PeriodicSimilarityProfileExists hypothesis, rather than relying on Schwartz decay. It does not supply the missing certificate, prove the profile exists, establish the profile-to-smooth-data implication, or prove blow-up or global regularity.

## 7. The pointwise identity is also justified by the same tails

The cutoff argument above gives more than the period average. Define
\[
G(s)=\|\nabla W(s)\|_2^2,\qquad
G_R(s)=\int\chi_R|\nabla W(s,y)|^2\,dy.
\]
For finite \(R\), smoothness gives \(G_R\in C^1\). Integration by parts gives
\[
G_R'(s)
=-2\int\chi_R\,\Delta W\cdot\partial_sW\,dy
-2\int\nabla\chi_R\cdot(\nabla W\,\partial_sW)\,dy.
\]
The convergence \(G_R\to G\) is uniform, with tail \(O(R^{-1})\), because
\(|\nabla W|^2=O(r^{-4})\). Also \(G_R'\) converges uniformly to
\[
H(s)=-2\int\Delta W\cdot\partial_sW\,dy:
\]
the omitted tail has integrand \(O(r^{-3}r^{-1})=O(r^{-4})\), and the cutoff
term has annular size
\(O(R^{-1}R^{-2}R^{-1}R^3)=O(R^{-1})\). The limit \(H\) is continuous by
dominated convergence. Uniform convergence of \(G_R\) and \(G_R'\) therefore
shows that \(G\in C^1\) and
\[
\frac12G'(s)=\int\partial_sW\cdot(-\Delta W)\,dy.
\]

Now perform the spatial cutoff pairing at each fixed \(s\), rather than first
integrating over a period. The same boundary estimates in Sections 2–5 apply
uniformly in \(s\); the time term converges to \(G'(s)/2\). Thus
\[
\boxed{\;
\frac12G'(s)+\nu\|\Delta W(s)\|_2^2
+N(W(s))+\frac14G(s)=0
\quad\text{for every }s.
\;}
\]
Since \(G(s+S)=G(s)\) under the orthogonal similarity-periodicity, \(G\) attains
a maximum at some \(s_*\), and \(G'(s_*)=0\). This validates pointwise-at-the-
maximum arguments, including the peak-amplitude estimate, under the exact
polynomial profile bounds. No separate decay assumption on
\(\nabla\partial_sW\) is needed.

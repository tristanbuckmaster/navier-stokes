# Lp uniqueness for every p>3 and a positive DSS profile-gradient floor

**Date:** 2026-12-05  
**Status:** conditional analytic lemma; generalizes the L4 zero-slice argument; not a blow-up proof.  
**Parent:** unforced backward discretely self-similar profile programme.

## 1. Hypotheses

Let \(W(s,y)\) be a smooth divergence-free profile on \(\mathbb R^3\), satisfying the unforced similarity equation
\[
\partial_sW-\nu\Delta W+(W\cdot\nabla)W
+\tfrac12(y\cdot\nabla)W+\tfrac12W+\nabla q=0.
\]
Assume exact relative discrete self-similarity
\[
W(s+P,y)=QW(s,Q^{-1}y),\qquad P>0,\quad Q\in O(3),
\]
and uniform decay
\[
|W(s,y)|\le C(1+|y|)^{-1},\qquad
|\nabla W(s,y)|\le C(1+|y|)^{-2}.
\tag{1}
\]
For the final gradient-floor conclusion, assume smoothness in \(s,y\) and the uniform gradient bound in (1), so that \(s\mapsto\nabla W(s)\) is continuous into \(L^2\) on one period. No finite kinetic-energy assumption on \(W\) is made.

## 2. The profile belongs to every finite Lp with p>3

For every finite real \(p>3\), the velocity tail gives
\[
\begin{aligned}
\|W(s)\|_p^p
&\le 4\pi C^p\int_0^\infty\frac{r^2}{(1+r)^p}\,dr\\
&=4\pi C^p\left(\frac1{p-3}-\frac2{p-2}+\frac1{p-1}\right)\\
&=\frac{8\pi C^p}{(p-1)(p-2)(p-3)}.
\end{aligned}
\tag{2}
\]
Thus \(\sup_s\|W(s)\|_p<\infty\) for every finite \(p>3\). At \(p=3\), the radial integral diverges logarithmically; the \(1/r\) tail is not in \(L^3\), nor in \(L^2\).

## 3. Physical reconstruction and scaling

Set \(\tau=T-t\), \(s=-\log(\tau/T)\), and
\[
u(t,x)=\tau^{-1/2}W\left(s,\frac{x}{\sqrt\tau}\right).
\tag{3}
\]
For every finite \(p>3\), change of variables gives
\[
\|u(t)\|_p
=\tau^{-1/2+3/(2p)}\|W(s)\|_p
=\tau^{-\gamma_p}\|W(s)\|_p,\qquad
\gamma_p:=\frac{p-3}{2p}.
\tag{4}
\]
Consequently \(u\in L^\infty([t_0,t_1];L^p(\mathbb R^3))\) on every compact interval with \(t_1<T\). The norm may diverge as \(t\uparrow T\), which is consistent with the proposed singularity.

## 4. Mild uniqueness in L-infinity-time Lp-space

Let \(u,v\) be two mild solutions on \([t_0,t_1]\) with the same initial data and
\[
u,v\in L^\infty([t_0,t_1];L^p(\mathbb R^3)),\qquad 3<p<\infty.
\]
Put \(w=u-v\). The Leray-projected difference formula is
\[
w(t)=-\int_{t_0}^t e^{\nu(t-s)\Delta}\mathbb P
\nabla\cdot\big(u\otimes w+w\otimes v\big)(s)\,ds.
\tag{5}
\]
Since \(p/2>1\), the Leray projection is bounded on \(L^{p/2}\). The heat-gradient estimate, with the Leray projection applied to each vector column of the tensor, is
\[
\|e^{\nu(t-s)\Delta}\mathbb P\nabla\cdot F\|_p
\le C_{\nu,p}(t-s)^{-\alpha_p}\|F\|_{p/2},
\qquad
\alpha_p=\frac12+\frac32\left(\frac2p-\frac1p\right)
=\frac12+\frac{3}{2p},
\tag{6}
\]
and therefore yields
\[
\|w(t)\|_p\le C_{\nu,p}\int_{t_0}^t
(t-s)^{-\alpha_p}
(\|u(s)\|_p+\|v(s)\|_p)\|w(s)\|_p\,ds.
\tag{7}
\]
The exponent is integrable exactly when
\[
\alpha_p<1\quad\Longleftrightarrow\quad p>3.
\]
Let \(M=\|u\|_{L^\infty L^p}+\|v\|_{L^\infty L^p}\). On an interval of length \(\delta\), (7) gives
\[
\|w\|_{L^\infty L^p}
\le \frac{C_{\nu,p}M}{1-\alpha_p}
\delta^{1-\alpha_p}\|w\|_{L^\infty L^p}.
\]
Choose \(\delta>0\) so the coefficient is below one. Then \(w=0\) on that interval. Iterating over finitely many subintervals proves uniqueness on \([t_0,t_1]\).

For reference,
\[
1-\alpha_p=\frac{p-3}{2p}=\gamma_p,\qquad
\frac1{1-\alpha_p}=\frac{2p}{p-3}.
\tag{8}
\]
For \(M>0\), an explicit contraction interval is
\[
\delta_*=
\left(\frac{1-\alpha_p}{2C_{\nu,p}M}\right)^{1/(1-\alpha_p)}
=
\left(\frac{p-3}{4pC_{\nu,p}M}\right)^{2p/(p-3)}.
\tag{9}
\]
On any subinterval of length at most \(\delta_*\), the contraction coefficient is at most \(1/2\). Thus a compact interval of length \(L\) can be covered by at most \(\lceil L/\delta_*\rceil\) uniqueness steps. As \(p\downarrow3\), the integrability margin tends to zero and this explicit step size degenerates; there is no uniform endpoint limit.

At \(p=4\), the kernel is \((t-s)^{-7/8}\) and \(\delta_*=(16C_{\nu,4}M)^{-8}\). At \(p=6\), the kernel is \((t-s)^{-3/4}\) and \(\delta_*=(8C_{\nu,6}M)^{-4}\). Both kernels are integrable.
## 5. No nontrivial DSS profile can vanish at one phase

Suppose \(W(s_0,\cdot)=0\). The reconstructed physical solution then has \(u(t_0,\cdot)=0\), where \(t_0=T(1-e^{-s_0})\). On any compact interval \([t_0,t_1]\) with \(t_1<T\), (4) places \(u\) in \(L^\infty_tL^p_x\) for any chosen finite \(p>3\).

The classical profile solution satisfies the Leray-projected mild formula on this interval: \(u\otimes u\in L^\infty_tL^{p/2}_x\), \(p/2>1\), and the heat-gradient kernel in (6) is time-integrable. The uniform \(1/r\) tail and smoothness also give strong \(L^p\) continuity on compact time intervals by dominated convergence. Apply uniqueness with \(v\equiv0\). It follows that \(u\equiv0\) on \([t_0,t_1]\). Since \(t_1<T\) is arbitrary,
\[
W(s,\cdot)=0\qquad(s\ge s_0).
\]
For any phase \(s\), choose an integer \(n\) with \(s+nP\ge s_0\). Iterating the DSS recurrence gives
\[
W(s+nP,y)=Q^nW(s,Q^{-n}y).
\]
The left side is zero, hence \(W(s,\cdot)=0\). Thus \(W\) is identically zero.

Therefore every nontrivial smooth relative-DSS profile satisfies
\[
W(s,\cdot)\not\equiv0\qquad\text{for every }s.
\tag{9}
\]

## 6. Strict positive lower bound for the profile gradient

If \(\|\nabla W(s_0)\|_2=0\), smoothness implies \(\nabla W(s_0,y)=0\) everywhere. Connectedness makes \(W(s_0,\cdot)\) spatially constant, and the decay in (1) forces that constant to be zero. This contradicts (9). Hence
\[
\|\nabla W(s)\|_2>0\qquad\text{for every }s.
\tag{10}
\]

The uniform gradient tail in (1) gives an \(L^2\) dominating function:
\[
|\nabla W(s,y)|^2\le C^2(1+|y|)^{-4}\in L^1(\mathbb R^3).
\]
Smoothness and dominated convergence make \(s\mapsto\|\nabla W(s)\|_2\) continuous on a period. Differentiating the recurrence gives
\[
\nabla W(s+P,y)=Q\,\nabla W(s,Q^{-1}y)\,Q^{-1}.
\]
Orthogonality of \(Q\) preserves the Frobenius norm and Lebesgue measure, so \(\|\nabla W(s+P)\|_2=\|\nabla W(s)\|_2\). A positive continuous periodic function has a positive minimum:
\[
\boxed{c_W:=\inf_{s\in\mathbb R}\|\nabla W(s)\|_2>0.}
\tag{11}
\]

## 7. Conditional consequence for the claimed blow-up rate

Suppose a separate stability theorem constructs a physical solution with similarity profile \(U\) and
\[
\|\nabla(U-W)(s)\|_2\le C e^{-\kappa s},\qquad\kappa>0.
\]
By (11), for all sufficiently large \(s\),
\[
\|\nabla U(s)\|_2\ge c_W-Ce^{-\kappa s}\ge\tfrac12c_W.
\]
Since \(\nabla_xu=\tau^{-1}\nabla_yU\) and \(dx=\tau^{3/2}dy\),
\[
\boxed{\|\nabla_xu(t)\|_2\ge
\tfrac12c_W(T-t)^{-1/4}.}
\tag{12}
\]
Thus the nonvanishing-profile-gradient sub-obligation in a global \(\dot H^1\)-tracking theorem follows from subcritical \(L^p\) uniqueness for any finite \(p>3\).

## 8. The p=3 endpoint is a genuine boundary of this argument

At \(p=3\), the profile tail gives a logarithmically divergent radial integral and the heat-gradient exponent in (6) becomes \(\alpha_3=1\). The short-time contraction factor no longer has a positive power of \(\delta\). This method therefore stops exactly at the critical \(L^3\) endpoint. It does not prove failure of uniqueness in \(L^3\), nor does it exclude other endpoint methods.

## 9. Scope

This lemma assumes the smooth DSS profile and its uniform decay. It does not prove profile existence, verify the numerical certificate, establish the weak-to-smooth upgrade, prove the stability theorem, or construct smooth finite-energy initial data. It is a conditional uniqueness and nonvanishing result that removes a separate gradient-floor obligation once those upstream hypotheses are available.

**Conclusion:** the L4 argument extends to every finite \(p>3\). The exact threshold \(p>3\) appears both in tail integrability and in the time-integrability of the mild uniqueness kernel.

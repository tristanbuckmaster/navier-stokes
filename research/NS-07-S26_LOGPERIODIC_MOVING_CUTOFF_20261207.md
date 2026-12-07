# NS-07-S26 — Log-periodic leading tails under a fixed-physical-radius Bogovskii cutoff

**Date:** 2026-12-07
**Status:** exact kinematic transport identity plus conditional corrector estimate; no profile or blow-up construction.
**Parents:** \`DSS_LOG_PERIODIC_LEADING_TAIL_AUDIT.md\`, \`MOVING_CUTOFF_DILATION_CANCELLATION.md\`, and NS-07-S25.

## 1. Motivation

The earlier moving-cutoff argument used a stationary homogeneous leading tail
\(W_\infty(y)=|y|^{-1}w(\hat y)\). But the log-cylinder audit shows that the leading transport equation permits
\[
W_0(s,r,\omega)=r^{-1}G(\xi,\omega),\qquad
\xi=\log r-\frac{s}{2},
\tag{1}
\]
where \(G\) can be nonconstant and periodic in \(\xi\). Such a tail is not homogeneous in \(r\), and the stationary-homogeneous ansatz cannot simply be imposed.

A fixed physical cutoff nevertheless follows curves of constant \(\xi\). This gives a natural extension of the moving-cutoff cancellation without assuming that \(G\) is independent of log radius.

## 2. Exact leading-tail cancellation

Choose
\[
R(s)=\ell e^{s/2},\qquad z=y/R(s),
\]
so the physical cutoff radius is fixed. Define
\[
\widetilde W_R(s,z)=R(s)W(s,R(s)z).
\]
For the leading tail (1),
\[
\begin{aligned}
R W_0(s,Rz)
&=|z|^{-1}G\left(\log(R|z|)-\frac{s}{2},\hat z\right)\\
&=|z|^{-1}G(\log(\ell|z|),\hat z)
=:W_{\rm ann}(z).
\end{aligned}
\tag{2}
\]
Thus the leading scaled annular field is exactly independent of \(s\), even when \(G\) is nonconstant and log-periodic.

Equivalently, the similarity transport operator
\[
\mathcal L_{\rm sim}=\partial_s+\frac12(1+y\cdot\nabla_y)
\]
annihilates \(W_0\). This is the same characteristic transport identity that generates the log-periodic leading tail.

## 3. Conditional Bogovskii estimate

Write \(W=W_0+E\), and assume on the fixed scaled annulus \(\mathcal A=\{1<|z|<2\}\), uniformly in \(s\),
\[
\|R E(s,Rz)\|_{L^2_z(\mathcal A)}
+\|R\mathcal L_{\rm sim}E(s,Rz)\|_{L^2_z(\mathcal A)}
\le C R^{-\sigma},\qquad \sigma>0.
\tag{3}
\]
The second term is the differentiated remainder condition; the value estimate alone does not imply it.

Let \(\mathcal B\) be a fixed bounded Bogovskii operator on \(\mathcal A\), and set
\[
b_R=\mathcal B[-\nabla\chi\cdot\widetilde W_R],\qquad
b_{\rm ann}=\mathcal B[-\nabla\chi\cdot W_{\rm ann}].
\]
By (2)–(3) and boundedness of \(\mathcal B\),
\[
\|b_R-b_{\rm ann}\|_{H^1}
+\|\partial_s b_R\|_{H^1}
\le C R^{-\sigma}.
\tag{4}
\]
For the physical-radius choice \(R'=R/2\), the exact scale-covariant correction \(B_R(s,y)=R^{-1}b_R(s,y/R)\) satisfies
\[
\mathcal L_{\rm sim}B_R=R^{-1}\partial_s b_R(s,y/R).
\]
Since \(dy=R^3dz\),
\[
\boxed{\|\mathcal L_{\rm sim}B_R\|_{L^2_y}
\le C R^{1/2-\sigma}.}
\tag{5}
\]
Therefore the correction residual vanishes in similarity \(L^2_y\) whenever \(\sigma>1/2\), with no requirement that \(G\) be constant in log radius.

## 4. Physical \(L^2\) threshold

The physical PDE residual corresponding to a similarity residual \(F(s,y)\) scales as \(\tau^{-3/2}F(s,x/\sqrt\tau)\). Hence in dimension three
\[
\|F_{\rm phys}\|_{L^2_x}
=\tau^{-3/4}\|F\|_{L^2_y}.
\]
For \(R=\ell/\sqrt\tau\), (5) becomes
\[
\boxed{
\|F_{\rm phys}\|_{L^2_x}
\lesssim \ell^{-3/2}R^{2-\sigma}.
}
\tag{6}
\]
Consequently:
- similarity \(L^2\) decay requires \(\sigma>1/2\);
- physical \(L^2\) decay requires \(\sigma>2\);
- \(\sigma=2\) is neutral in physical \(L^2\);
- \(\sigma<2\) gives no vanishing physical \(L^2\) bound.

The S4 estimate \(O(R^{-3/2}\log R)\) corresponds to the borderline \(\sigma=2\) with a logarithmic loss. Its physical \(L^2\) upper bound is \(O(\log R)\), in agreement with NS-07-S25.

## 5. What this improves

The leading annular Bogovskii source is stationary along the fixed-physical-radius flow even for a nonconstant log-periodic \(G\). Therefore the moving-cutoff cancellation does not require the unproved reduction from a log-periodic tail to a homogeneous angular tail.

This separates three independent obligations:
1. prove the leading transport representation (1) and the differentiated remainder (3) for the actual profile;
2. obtain the similarity-space corrector decay (5);
3. obtain the stronger \(\sigma>2\) remainder (or another cancellation) if physical \(L^2\) residual convergence is required.

The result does not prove that the candidate profile has a log-periodic leading tail, that its remainder satisfies (3), or that the complete nonlinear/pressure/transition residual vanishes.

## 6. Exact-rational regression

\`test_ns07_s26_logperiodic_moving_cutoff.py\` checks the similarity and physical \(L^2\) exponents with exact rational arithmetic for \(\sigma=1/2,1,3/2,2,5/2\). It confirms the two distinct thresholds and the neutral physical \(L^2\) case at \(\sigma=2\).

Run:
\[
\texttt{python3 -B -W error research/test\_ns07\_s26\_logperiodic\_moving\_cutoff.py}
\]
The checker verifies scaling only; the analytic hypotheses (1)–(4) remain to be established for the candidate profile.

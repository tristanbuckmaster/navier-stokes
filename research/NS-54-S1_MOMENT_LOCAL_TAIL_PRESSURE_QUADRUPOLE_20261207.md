# NS-54-S1: moment/local-tail pressure quadrupole expansion

Date: 2026-12-07
Parent: NS-54
Evidence: R1 conditional whole-space pressure theorem; R1 explicit smooth finite-energy obstruction; R2 exact-rational structural regression.

## Main theorem

Let \(T\in C^2(\mathbb R^3;\operatorname{Sym}_3)\) and define
\[
M_1=\int_{\mathbb R^3}(1+|y|)|T(y)|\,dy<\infty,
\]
\[
M_0=\sup_{|y|\ge1}|y|^4|\operatorname{tr}T(y)|<\infty,
\qquad
M_2=\sup_{|y|\ge1}|y|^6|D^2T(y)|<\infty.
\]
Let \(G(x)=(4\pi|x|)^{-1}\), and define the canonical pressure distribution by
\[
p=\partial_i\partial_jG*T_{ij}.
\]
Then, for \(r=|x|\ge2\) and \(\omega=x/r\),
\[
p(r\omega)=\frac{3\,\omega^TS^\circ\omega}{4\pi r^3}
+O\!\left((M_1+M_0+M_2)r^{-4}\right),
\qquad
S=\int_{\mathbb R^3}T,\quad
S^\circ=S-\tfrac13(\operatorname{tr}S)I.
\]

The constant is absolute up to the fixed tensor-norm convention. Compared with NS-54, this removes every pointwise decay assumption on \(T\) itself except the trace bound needed for the distributional delta term, removes the first-derivative tail bound entirely, and replaces the strict \(r^{-4-\varepsilon-k}\) envelopes by a finite first moment and the endpoint Hessian bound \(D^2T=O(r^{-6})\).

## Proof

For \(z\ne0\), set
\[
K_{ij}(z)=\frac{3z_iz_j-|z|^2\delta_{ij}}{4\pi|z|^5}.
\]
Distributionally,
\[
\partial_i\partial_jG=\operatorname{p.v.}K_{ij}
-\tfrac13\delta_{ij}\delta_0.
\]
Thus the local term in \(p(x)\) is \(-\operatorname{tr}T(x)/3\).

Fix \(r=|x|\ge2\) and split the principal-value integral into
\[
\{|y|\le r/2\},\quad
\{|y|>r/2,\ |x-y|\ge r/4\},\quad
\{|x-y|<r/4\}.
\]

### Core region

On \(|y|\le r/2\), the segment from \(x\) to \(x-y\) stays at distance at least \(r/2\) from zero. Homogeneity gives
\[
|K(x-y)-K(x)|\le C|y|r^{-4}.
\]
Its integral against \(T\) is at most \(CM_1r^{-4}\). Replacing the truncated stress moment by \(S\) costs
\[
|K(x)|\int_{|y|>r/2}|T(y)|\,dy
\le Cr^{-3}\frac{2M_1}{r}
=CM_1r^{-4}.
\]

### Far region away from the kernel singularity

Here \(|K(x-y)|\le Cr^{-3}\), and the same first-moment estimate gives
\[
\int_{\substack{|y|>r/2\\|x-y|\ge r/4}}
|K(x-y)||T(y)|\,dy
\le CM_1r^{-4}.
\]

### Near-singular region

Write \(z=x-y\). If \(|z|<r/4\), then \(|x-\theta z|\ge3r/4\) for \(0\le\theta\le1\). Taylor's formula gives
\[
T(x-z)=T(x)-DT(x)[z]+\mathcal E(x,z),
\qquad
|\mathcal E(x,z)|\le CM_2r^{-6}|z|^2.
\]
The constant term integrates to zero on every centered sphere because
\[
\int_{S^2}(3\omega_i\omega_j-\delta_{ij})\,d\omega=0.
\]
The linear term integrates to zero because \(K\) is even and \(z\mapsto DT(x)[z]\) is odd. No bound on \(DT(x)\) is needed. The remainder satisfies
\[
\int_{|z|<r/4}|K(z)||\mathcal E(x,z)|\,dz
\le CM_2r^{-6}\,4\pi\int_0^{r/4}\rho\,d\rho
\le CM_2r^{-4}.
\]
The distributional delta term is bounded by \(M_0r^{-4}/3\).

Combining the three regions yields \(p(x)=K(x):S+O((M_1+M_0+M_2)r^{-4})\). Finally,
\[
K(x):S
=\frac{3\omega^TS\omega-\operatorname{tr}S}{4\pi r^3}
=\frac{3\omega^TS^\circ\omega}{4\pi r^3}.
\]
This proves the claim.

## Why finite energy and a first moment are not enough

The local tail hypotheses cannot simply be deleted. Choose a nonzero
\(\phi\in C_c^\infty((1,2)\times(-1,1))\) and let
\[
v(y)=\phi(\rho,y_3)e_\theta,
\]
where \((\rho,\theta,y_3)\) are cylindrical coordinates. This is a smooth, compactly supported, divergence-free pure swirl, supported away from the axis. It satisfies \(y\cdot v(y)=0\) and \(v(0)=0\). Consequently its pressure at the origin is
\[
p_v(0)=\int K_{ij}(-y)v_i(y)v_j(y)\,dy
=-\frac1{4\pi}\int\frac{|v(y)|^2}{|y|^3}\,dy
=-c_v<0.
\]
Since \(|y|^2\le5\) on the support,
\[
c_v\ge\frac{\|v\|_2^2}{4\pi\,5^{3/2}}.
\]

Set \(a_n=2^{-n-4}\), \(x_n=10n e_1\), and
\[
u_n(x)=v\!\left(\frac{x-x_n}{a_n}\right),
\qquad u(x)=\sum_{n\ge1}u_n(x).
\]
The supports are disjoint and escape to infinity, so the sum is locally finite, smooth, and divergence-free. Moreover,
\[
\|u\|_2^2=\|v\|_2^2\sum_n a_n^3<\infty,
\qquad
\int |x||u(x)|^2\,dx
\le \|v\|_2^2\sum_n(10n+3a_n)a_n^3<\infty.
\]
Thus \(T=u\otimes u\) is a smooth positive-semidefinite stress in \(L^1_1\).

The pressure contribution of the \(n\)-th bump at its center is exactly \(p_v(0)=-c_v\), because the double-Riesz kernel is homogeneous of degree \(-3\). For \(m\ne n\), the kernel matrix has operator norm \(1/(2\pi|z|^3)\), and
\[
|x_n-y|\ge5|n-m|
\]
on the \(m\)-th support. Therefore
\[
|p_{\rm cross}(x_n)|
\le\frac{4\|v\|_2^2}{\pi\,10^3}
\sum_{m\ne n}\frac{a_m^3}{|m-n|^3}
\le\frac{12a_1^3\|v\|_2^2}{\pi\,10^3}.
\]
The exact-rational checker verifies
\[
\left(\frac{48\,5^{3/2}a_1^3}{10^3}\right)^2<\frac14,
\]
so the cross contribution is less than \(c_v/2\). Hence
\[
|p(x_n)|\ge c_v/2\quad\hbox{for every }n.
\]
But \(S=\int u\otimes u\) is finite and \(K(x_n):S=O(n^{-3})\). Thus
\[
p(x_n)-K(x_n):S\not\longrightarrow0.
\]
A smooth divergence-free finite-energy field with finite first weighted energy moment need not have even an \(o(r^{-3})\) pressure-quadrupole remainder. Its missing ingredient is local tail regularity near the observation point, not an additional global stress moment.

Finite partial sums give smooth compactly supported divergence-free fields with uniformly bounded energy and first moment, while their outermost bump still has an order-one local pressure. Therefore no uniform far-field onset radius can be controlled by those two global quantities alone.

## Navier–Stokes interpretation

For \(T=u\otimes u\), the hypotheses become a weighted kinetic-energy moment, a pointwise velocity-square bound \(|u(x)|^2=O(|x|^{-4})\), and a bound on \(D^2(u\otimes u)=O(|x|^{-6})\). A sufficient velocity envelope is
\[
|D^ku(x)|\le C_k|x|^{-2-k},\qquad k=0,1,2,
\]
together with \(\int(1+|x|)|u|^2<\infty\). The theorem then gives the pressure quadrupole expansion at that time.

These estimates are not consequences of the energy inequality alone. The counterexample is a field-space obstruction, not a Navier–Stokes trajectory or blow-up example. To use this result in DSS gluing, one must still derive the stated weighted/local bounds for the actual solution uniformly on the required time interval.

## Validation and limitations

Run python3 -B -W error research/test_ns54_s1_moment_local_pressure_quadrupole.py. The checker uses exact rational arithmetic for the tail-moment sums, kernel cancellation identities, radial Taylor integral, and separated-bump cross-pressure budget. It does not numerically integrate the chosen smooth bump or verify a Navier–Stokes solution.

Evidence: R1 for the conditional pressure expansion and explicit smooth finite-energy obstruction; R2 for exact-rational structural/scaling checks. No candidate DSS profile, external certificate, finite-energy gluing, or blow-up theorem is established.

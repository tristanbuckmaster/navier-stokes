# DSS expanding-domain pressure matching: exact physical-reach obstruction

**Date:** 2026-12-07
**Status:** exact conditional compatibility theorem; not a profile-existence or blow-up theorem.
**Parent ideas:** finite-energy annular pressure-monopole estimate; negative-definite DSS pressure-monopole identity; similarity-to-physical matching-radius conversion.

## 1. Purpose and notation

This note combines the finite-energy pressure estimate with the DSS pressure-monopole identity and makes the similarity-domain reach threshold explicit. It supplies a falsifiable test for a profile-to-solution theorem: how far in physical space can a finite-energy solution match a nonzero \(r^{-1}\) DSS velocity tail in the canonical pressure monopole?

For a smooth divergence-free \(u\in L^2(\mathbb R^3)\), use the canonical pressure
\[
p=\partial_i\partial_jG*(u_i u_j),\qquad -\Delta G=\delta_0,\quad
G(x)=\frac1{4\pi|x|}.
\]
Let
\[
m_p(r)=\frac1{4\pi}\int_{S^2}p(r\omega)\,d\omega,\qquad
E_{>R}=\frac12\int_{|x|>R}|u(x)|^2\,dx.
\]
For \(\Lambda>1\), define the normalized annular pressure-monopole functional
\[
\mathcal P_\Lambda[p;R]
=\frac1R\int_R^{\Lambda R}r^2|m_p(r)|\,dr.
\]

For backward similarity variables, put \(\tau=T-t\), \(y=x/\sqrt{\tau}\), and
\[
p(t,x)=\tau^{-1}q(s,y),
\]
where \(s\) is any standard logarithmic time normalization. If \(\rho=R/\sqrt{\tau}\), then
\[
m_p(t,r)=\tau^{-1}m_q(s,r/\sqrt{\tau})
\]
and the exact scaling identity is
\[
\boxed{\mathcal P_\Lambda[p(t);R]
=\mathcal P_\Lambda[q(s);\rho].}
\tag{1}
\]
The same identity holds for the pressure difference between a physical solution and a comparison profile.
## 2. Finite-energy upper bound

Newton's shell theorem gives
\[
J_{0,r}(y)=\int_{S^2}G(r\omega-y)\,d\omega
=\frac1{\max(r,|y|)}.
\]
Writing \(\rho=|y|\) and \(n=y/\rho\), its distributional Hessian is
\[
D^2J_{0,r}
=\mathbf 1_{\rho>r}\frac{3n\otimes n-I}{\rho^3}
-\frac{n\otimes n}{r^2}\delta(\rho-r).
\]
The surface term is the jump in the radial derivative and must not be discarded. Contracting with \(u\otimes u\) yields
\[
m_p(r)=\frac1{4\pi}\left[
\int_{\rho>r}\frac{3(u\cdot n)^2-|u|^2}{\rho^3}\,dy
-\frac1{r^2}\int_{\rho=r}(u\cdot n)^2\,dS
\right].
\]
Since \(|3(u\cdot n)^2-|u|^2|\le 2|u|^2\),
\[
|m_p(r)|\le \frac{E_{>r}}{\pi r^3}
+\frac1{4\pi r^2}\int_{\rho=r}|u|^2\,dS.
\]
Integrating over any fixed-ratio annulus and using monotonicity of \(E_{>r}\) and coarea gives
\[
\boxed{
\mathcal P_\Lambda[p;R]
\le \frac{\log\Lambda+1/2}{\pi}\frac{E_{>R}}R
\le \frac{\log\Lambda+1/2}{\pi}\frac{E_0}R,
}
\tag{2}
\]
whenever \(\sup_{t<T}\|u(t)\|_2^2/2\le E_0\). The constant \(1/2\) comes from the spherical interface trace:
\[
\frac1{4\pi R}\int_{R<|y|<\Lambda R}|u|^2\,dy
\le \frac{E_{>R}}{2\pi R}.
\]
This estimate is for the canonical pressure; an arbitrary spatially constant pressure gauge would invalidate the annular functional.
## 3. Nonzero DSS tail has a negative pressure-monopole mean

Assume the leading physical velocity tail has the form
\[
u_*(r,\omega)=r^{-1}V(\xi,\omega),\qquad \xi=\log r,
\]
where \(V\) is smooth and \(L\)-periodic in \(\xi\), or periodic up to an orthogonal spatial rotation. Write
\[
V_r=V\cdot\omega,\qquad V_T=V-V_r\omega,
\]
and let \(p_*\) be its canonical Newtonian pressure. The shell identity above gives, with
\[
B(\xi)=\int_{S^2}|V_r(\xi,\omega)|^2\,d\omega,\qquad
C(\xi)=\int_{S^2}|V_T(\xi,\omega)|^2\,d\omega,
\]
\[
f_*(\xi):=e^{2\xi}m_{p_*}(e^\xi)
=\frac1{4\pi}\left[
\int_0^\infty e^{-2a}\big(2B(\xi+a)-C(\xi+a)\big)\,da-B(\xi)
\right].
\]
Averaging over one logarithmic period and using
\(\int_0^\infty e^{-2a}\,da=1/2\) gives
\[
\frac1L\int_0^L f_*(\xi)\,d\xi
=-\alpha,\qquad
\boxed{\alpha=\frac1{8\pi L}\int_0^L\int_{S^2}|V_T|^2\,d\omega\,d\xi.}
\tag{3}
\]
For a nonzero divergence-free periodic tail, \(\alpha>0\): if \(V_T=0\), incompressibility gives \(\partial_\xi V_r+V_r=0\), whose only periodic solution is zero. For an orthogonal twist, the induced action on angular \(L^2(S^2)\) is unitary, while the radial ODE would multiply the norm by \(e^{-L}\); hence the radial-only twisted-periodic solution is also zero.

For \(\Lambda=e^L\), periodicity and \(e^a\ge1\) imply
\[
\begin{aligned}
\mathcal P_{e^L}[p_*;R]
&=\int_0^L e^a|f_*(\log R+a)|\,da\\
&\ge \int_0^L|f_*(\log R+a)|\,da\\
&\ge \left|\int_0^L f_*(\log R+a)\,da\right|
=L\alpha.
\end{aligned}
\tag{4}
\]
For an asymptotic profile tail \(u_{\rm prof}=r^{-1}V+w\), assume the uniform remainder condition
\[
\epsilon_R:=\sup_{\rho\ge R,\,\omega}\rho|w(\rho,\omega)|\longrightarrow0,
\qquad \sup_{\xi,\omega}|V(\xi,\omega)|<\infty.
\]
Then
\[
|u_{\rm prof}\otimes u_{\rm prof}-u_0\otimes u_0|
\le (2C\epsilon_R+\epsilon_R^2)\rho^{-2}
\]
on \(\rho\ge R\), where \(u_0=\rho^{-1}V\). Substitution in the bulk and sphere terms of the shell identity gives
\[
r^2|m_{p_{\rm prof}}(r)-m_{p_0}(r)|=O(\epsilon_r),
\]
uniformly in logarithmic phase. Thus (4) becomes \(L\alpha-o_R(1)\). This is a sufficient tail-to-pressure estimate; the uniform remainder must be certified from the candidate profile, and does not follow from a pointwise upper decay bound alone.
## 4. Expanding-domain pressure-matching theorem

Let \(u(t)\) be a smooth finite-energy physical solution with canonical pressure \(p(t)\) and \(\sup_{t<T}\|u(t)\|_2^2/2\le E_0\). Let \(p_*(t)\) be a comparison DSS profile whose canonical pressure monopole satisfies (3)–(4). Suppose pressure matching is asserted on a similarity ball \(|y|\le Y(t)\).

For any physical annulus \([R,e^L R]\) contained in that similarity ball, i.e.
\[
e^L R\le \sqrt{\tau}\,Y(t),
\]
define its normalized weighted monopole error
\[
\varepsilon(t,R)=\frac1R\int_R^{e^L R}
r^2|m_{p(t)}(r)-m_{p_*(t)}(r)|\,dr.
\]
The reverse triangle inequality, (2), and (4) give the explicit necessary bound
\[
\boxed{
\varepsilon(t,R)\ge
L\alpha-\frac{L+1/2}{\pi}\frac{E_0}{R}
}
\tag{5}
\]
for an exact leading tail; for an asymptotic tail, subtract the additional \(o_R(1)\) term.

Consequently, for all sufficiently large physical radii, the weighted pressure error cannot be small. In the exact-tail case, if
\[
\varepsilon(t,R)\le \frac{L\alpha}{2},
\]
then necessarily
\[
\boxed{
R\le R_*:=\frac{2(L+1/2)}{\pi L\alpha}E_0.
}
\tag{6}
\]
Thus the physical solution can match the nonzero DSS pressure monopole to this accuracy only up to a bounded physical radius. This is a quantitative outer-transition constraint, not a contradiction to local similarity convergence.
## 5. Sharp similarity-domain reach threshold

The similarity ball reaches physical radius
\[
R_{\rm reach}(t)=\sqrt{\tau}\,Y(t).
\]
To contain the full annulus \([R,e^L R]\), its maximum admissible starting radius is \(R_{\rm reach}(t)e^{-L}\). Therefore a sequence of matched annuli with starting radii \(R_n\to\infty\) can exist only if
\[
\sqrt{\tau_n}\,Y(t_n)\longrightarrow\infty.
\]
If \(Y(t)\asymp \tau^{-\beta}\), then
\[
R_{\rm reach}(t)\asymp \tau^{1/2-\beta}.
\]
Hence:
- \(\beta<1/2\): physical reach shrinks to zero;
- \(\beta=1/2\): physical reach remains bounded;
- \(\beta>1/2\): physical reach expands without bound.

Combining this with (5), if there are \(t_n\uparrow T\) and \(R_n\to\infty\) such that
\[
e^L R_n\le\sqrt{\tau_n}Y(t_n),
\qquad
\varepsilon(t_n,R_n)\to0,
\]
then (5) forces \(L\alpha\le0\), contradicting \(\alpha>0\). Thus a nonzero DSS \(r^{-1}\) tail cannot be matched with vanishing normalized weighted pressure error on annuli whose physical radii escape to infinity.

For a power-law similarity radius \(Y(t)\asymp\tau^{-\beta}\), \(\beta>1/2\) is necessary for this expanding-annulus contradiction to be available. At \(\beta=1/2\), only a fixed physical scale is reached; the finite-radius energy threshold (6) remains relevant. For \(\beta<1/2\), this pressure argument does not access any fixed positive physical annulus.
## 6. Proof boundary and certificate audit

This result is conditional and does not establish or refute the Alpöge–Buckmaster construction. Its application requires all of the following:

1. Extract the actual leading \(r^{-1}\) velocity coefficient \(V\), its logarithmic period \(L\), and any orthogonal twist from the released profile/certificate.
2. Certify the tangential energy \(\alpha>0\) in (3), rather than infer it from symmetry alone.
3. Verify that the profile pressure is the canonical Newtonian pressure with a consistent gauge.
4. Derive the actual similarity matching radius \(Y(t)\) in the profile-to-solution theorem.
5. Determine whether the theorem controls the weighted spherical pressure error \(\varepsilon(t,R)\) on annuli reaching \(e^L R\le\sqrt{\tau}Y(t)\).
6. Prove the pressure remainder needed to pass from the exact periodic tail to the certified profile.

Compact-ball convergence in similarity variables does not imply the weighted pressure matching hypothesis. A construction may remain compatible with this result by making an outer transition at bounded physical radius, or by having no small pressure error in the weighted annular norm.

The exact similarity identity (1), the finite-energy estimate (2), and the DSS average (3) are separate inputs. The new conclusion is their explicit combination (5)–(6), together with the sharp \(\beta=1/2\) reach threshold. The accompanying regression checks only algebraic scaling and exponent cases; it is not a numerical Navier–Stokes experiment or a proof of profile existence.

**Conclusion:** any proposed smooth-data DSS blow-up construction with a nonzero \(r^{-1}\) tail must account quantitatively for a nonvanishing weighted pressure-monopole mismatch before its similarity domain reaches arbitrarily large physical radii. This supplies a concrete, certificate-auditable outer-matching obligation.

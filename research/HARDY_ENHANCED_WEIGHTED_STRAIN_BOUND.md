# Hardy-enhanced weighted-strain bound and space-time strain audit

**Date:** 2026-12-05

**Status:** derived necessary conditions for the strong smooth periodic profile; not a profile-existence or blow-up theorem.

## 1. Setup

Let \(W,q\) be a smooth backward similarity profile, periodic up to an orthogonal isometry over period \(P\), with \(\nu=1\):
\[
\partial_sW+\frac12W+\frac12(y\cdot\nabla)W
 +(W\cdot\nabla)W+\nabla q=\Delta W,\qquad \nabla\cdot W=0.
\]
Write \(\omega=\nabla\times W\) and
\[
S=\frac12(\nabla W+\nabla W^\mathsf T).
\]
The strong-profile decay assumptions imply \(\omega=O((1+|y|)^{-2})\) and \(\nabla\omega=O((1+|y|)^{-3})\), uniformly in \(s\). Define
\[
A^2=\int_0^P\int_{\mathbb R^3}|\omega|^2,\qquad
B^2=\int_0^P\int_{\mathbb R^3}|\nabla\omega|^2,
\]
and the weighted strain norm
\[
\Lambda=\operatorname*{ess\,sup}_{(s,y)\in[0,P]\times\mathbb R^3}
(1+|y|)^2|S(s,y)|_{\mathrm F}.
\]
For a nonzero profile, \(A,B>0\).

## 2. Periodic profile enstrophy identity

The vorticity equation is
\[
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega
=(\omega\cdot\nabla)W+\Delta\omega.
\]
Pair with \(\omega\), integrate over one period and \(B_R\), and let \(R\to\infty\). Periodicity up to isometry removes the time endpoint term. The stated decay makes the drift, transport, and diffusion boundary terms vanish. The antisymmetric part of \(\nabla W\) contributes zero to \(\omega^\mathsf T(\nabla W)\omega\). Thus
\[
\boxed{\mathcal T:=\int_0^P\int_{\mathbb R^3}\omega^\mathsf TS\omega
=\frac14A^2+B^2.}
\]
This is the global identity recorded in VORTICITY_PROFILE_ENSTROPHY_BALANCE.md.
## 3. Hardy enhancement of the weighted \(L^\infty\) strain bound

Pointwise,
\[
\omega^\mathsf TS\omega
\le |S|_{\mathrm F}|\omega|^2
\le \Lambda(1+|y|)^{-2}|\omega|^2.
\]
Let
\[
I=\int_0^P\int_{\mathbb R^3}(1+|y|)^{-2}|\omega|^2.
\]
Then \(\mathcal T\le\Lambda I\). Two independent upper bounds on \(I\) are available:
\[
I\le A^2
\]
because \((1+|y|)^{-2}\le1\), and
\[
I\le\int_0^P\int_{\mathbb R^3}\frac{|\omega|^2}{|y|^2}
\le4B^2
\]
by the three-dimensional Hardy inequality, applied componentwise at each \(s\) and then integrated over \(s\). The strong-profile decay gives \(\omega(s,\cdot)\in H^1(\mathbb R^3)\), so this application is legitimate.

Consequently,
\[
\boxed{\Lambda\ge\frac14+\frac{B^2}{A^2},\qquad
\Lambda\ge\frac14+\frac{A^2}{16B^2}.}
\]
With \(x=B^2/A^2>0\),
\[
\boxed{\Lambda\ge\frac14+\max\left\{x,\frac1{16x}\right\}
\ge\frac12.}
\]
The last minimum occurs at \(x=1/4\). This improves the earlier \(1/4\) threshold to a universal \(1/2\) threshold for every nonzero strong profile in this class.

A useful equivalent constraint is
\[
\boxed{\frac{1}{16(\Lambda-\frac14)}
\le\frac{B^2}{A^2}\le\Lambda-\frac14.}
\]
If a certificate supplies only an upper enclosure \(\Lambda\le\overline\Lambda\), the ratio interval must intersect
\[
\left[\frac{1}{16(\overline\Lambda-\frac14)},
\overline\Lambda-\frac14\right].
\]
In particular, a rigorous upper bound \(\overline\Lambda<1/2\) rules out a nonzero profile satisfying the hypotheses. Passing this test does not prove profile existence.
## 4. Correction to the space-time \(L^4\) interpolation used in the earlier \(L^2\)-strain note

The spatial inequality
\[
\|\omega(s)\|_{L^4_y}^4
\le\|\omega(s)\|_{L^2_y}\|\omega(s)\|_{L^6_y}^3
\le C_S^3\|\omega(s)\|_{L^2_y}\|\nabla\omega(s)\|_{L^2_y}^3
\]
holds at each time. It does **not**, by itself, imply
\[
\|\omega\|_{L^4_{s,y}}^2\le C A^{1/2}B^{3/2}
\]
from the two space-time \(L^2\) quantities \(A,B\) alone. A smooth time-concentration example
\[
\omega_\epsilon(s,y)=\epsilon^{-1/2}
\phi((s-s_0)/\epsilon)\psi(y),
\]
periodically extended in \(s\), has \(A\) and \(B\) independent of \(\epsilon\), while
\(\|\omega_\epsilon\|_{L^4_{s,y}}^2\asymp\epsilon^{-1/2}\). This example is a functional counterexample to the interpolation step, not a solution of the vorticity profile equation. The PDE may supply additional time control, but that control must be proved and included.

### Valid replacements with explicit time-uniform data

Let
\[
M=\operatorname*{ess\,sup}_{0\le s\le P}\|\omega(s)\|_{L^2_y},
\quad
Q=\operatorname*{ess\,sup}_{0\le s\le P}\|\nabla\omega(s)\|_{L^2_y},
\quad
N=\operatorname*{ess\,sup}_{0\le s\le P}\|\omega(s)\|_{L^6_y}.
\]
Using the spatial inequality above and the time-uniform bounds \(M,Q\),
\[
\|\omega\|_{L^4_{s,y}}^4
\le C_S^3 M\int_0^P\|\nabla\omega(s)\|_2^3ds
\le C_S^3 M Q B^2.
\]
Hence
\[
\|\omega\|_{L^4_{s,y}}^2
\le C_S^{3/2}(MQ)^{1/2}B.
\]
Alternatively,
\[
\|\omega\|_{L^4_{s,y}}^4
\le N^3\int_0^P\|\omega(s)\|_2ds
\le N^3P^{1/2}A,
\]
so
\[
\|\omega\|_{L^4_{s,y}}^2
\le N^{3/2}P^{1/4}A^{1/2}.
\]
The pointwise decay bound \(|\omega|\le C_\omega(1+|y|)^{-2}\) also gives the simple valid estimate
\[
\|\omega\|_{L^4_{s,y}}^2\le C_\omega A.
\]
Combining these,
\[
K_4:=\min\{C_S^{3/2}(MQ)^{1/2}B,
N^{3/2}P^{1/4}A^{1/2},C_\omega A\}
\]
is a valid upper bound for \(\|\omega\|_{L^4_{s,y}}^2\). Therefore Hölder gives the corrected strain estimate
\[
\boxed{\|S\|_{L^2_{s,y}}\ge
\frac{\frac14A^2+B^2}{K_4}.}

The strong-profile pointwise bounds make \(M,N,Q\) finite. From
\(|\omega|\le C_\omega(1+r)^{-2}\) and
\(|\nabla\omega|\le C_{\nabla\omega}(1+r)^{-3}\), one obtains
\[
M\le C_\omega\left(\frac{4\pi}{3}\right)^{1/2},\quad
N\le C_\omega\left(\frac{4\pi}{495}\right)^{1/6},\quad
Q\le C_{\nabla\omega}\left(\frac{2\pi}{15}\right)^{1/2}.
\]
These follow by integrating \((1+r)^{-4}\), \((1+r)^{-12}\), and \((1+r)^{-6}\), respectively, against \(4\pi r^2dr\). They are profile-dependent enclosures, not universal numerical values.

## 5. Certificate-ready observables

For an interval certificate or an independent validated profile computation, record outward-rounded enclosures of:
- \(A^2=\int|\omega|^2\) and \(B^2=\int|\nabla\omega|^2\);
- \(\Lambda=\operatorname{ess\,sup}(1+|y|)^2|S|_{\mathrm F}\);
- \(M=\sup_s\|\omega(s)\|_2\), \(N=\sup_s\|\omega(s)\|_6\), and the pointwise decay constant \(C_\omega\);
- \(\|S\|_{L^2_{s,y}}\) and the enstrophy residual
  \(\mathcal T-(A^2/4+B^2)\).

Necessary rejection checks:
1. \(\Lambda\ge1/2\);
2. \(B^2/A^2\) lies in the ratio interval implied by the certified upper bound for \(\Lambda\);
3. the certified upper bound for \(\|S\|_2\) is not below the corrected lower bound above;
4. the enstrophy residual interval contains zero.

Use analytic tail bounds and outward-rounded interval integration; a floating-point grid maximum is not a certified \(L^\infty\) bound.

## 8. Scope

These are necessary conditions for the **strong smooth profile**. They do not apply directly to the weak profile until the paper's regularity/decay upgrade is established. They do not verify the missing Arb/FLINT certificate, prove the profile exists, or prove finite-time blow-up. The correction to the earlier \(L^2\)-strain note is substantive: its \(A,B\)-only space-time Gagliardo–Nirenberg step needs the additional time-uniform control made explicit here.


## 7. Joint weighted-\(L^\infty\) / unweighted-\(L^2\) strain envelope

Let \(x=B^2/A^2\) and \(a=\overline\Lambda-\frac14\), where \(\overline\Lambda\) is a certified upper bound for the actual weighted strain norm. Section 3 forces
\[
\frac1{16a}\le x\le a,\qquad a\ge\frac14.
\]
The valid \(M,Q\)-based estimate from Section 4 becomes
\[
\|S\|_{L^2_{s,y}}
\ge
\frac{A}{C_S^{3/2}(MQ)^{1/2}}
\frac{\frac14+x}{\sqrt{x}}.
\]
The admissible interval always contains \(x=1/4\); the scalar factor has its minimum \(1\) there. Thus
\[
\|S\|_{L^2_{s,y}}\ge
\frac{A}{C_S^{3/2}(MQ)^{1/2}}.
\]
This bound is valid but is not strengthened by \(\overline\Lambda\), because \(x=1/4\) remains admissible for every \(\overline\Lambda\ge1/2\).

The other two valid \(L^4\) bounds in Section 4 do give \(\overline\Lambda\)-dependent checks:
\[
\|S\|_{L^2_{s,y}}
\ge\frac{A^{3/2}}{N^{3/2}P^{1/4}}\left(\frac14+x\right),
\qquad
\|S\|_{L^2_{s,y}}
\ge\frac{A}{C_\omega}\left(\frac14+x\right).
\]
Using \(x\ge1/(16a)\), a joint necessary lower bound is
\[
\boxed{
\|S\|_{L^2_{s,y}}\ge
\max\left\{
\frac{A}{C_S^{3/2}(MQ)^{1/2}},
\frac{A^{3/2}}{N^{3/2}P^{1/4}}\left(\frac14+\frac1{16a}\right),
\frac{A}{C_\omega}\left(\frac14+\frac1{16a}\right)
\right\}.}
\]
These are certificate-ready only when \(A,B,\overline\Lambda,M,N,Q,C_\omega\) are rigorously enclosed. They compare different strain observables and do not establish profile existence.


## 9. Curl-equation audit correction

The vorticity equation associated with the velocity profile equation in Section 1 must have coefficient \(1\), not \(1/2\), on the zero-order \(\omega\) term:
\[
\partial_s\omega+\omega+\frac12(y\cdot\nabla)\omega
 +(W\cdot\nabla)\omega
=(\omega\cdot\nabla)W+\Delta\omega.
\]
The extra \(\frac12\omega\) comes from
\(\nabla\times((y\cdot\nabla)W)=(y\cdot\nabla)\omega+\omega\).
The enstrophy identity used in this note remains correct; its derivation is written out in VORTICITY_PROFILE_ENSTROPHY_BALANCE.md.

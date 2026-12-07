# NS-60-S2 — A nonperiodic radial-moment criterion for the critical solenoidal tail

**Date:** 2026-12-07
**Parent:** NS-60 / NS-60-S1
**Base:** canonical main at \`a81fd0f432397d453fc98886c8d6745949070894\`
**Evidence:** R1 analytic theorem and explicit smooth divergence-free counterexample; R2 exact subsequence/algebra regression.
**Scope:** exterior/full-ball momentum-trace compatibility only. No profile existence or blow-up result.

## 1. Question

The degree-minus-three endpoint in NS-60-S1 is controlled by the radial degree-one moment. The log-periodic analysis in NS-70 shows that a nonconstant periodic critical moment produces a nonconvergent momentum defect. This note addresses a distinct, nonperiodic issue:

> If the critical radial moment itself converges, is that enough to make the momentum defect converge?

No. A bounded derivative that oscillates at an increasing logarithmic frequency can leave the moment convergent while its derivative, and hence the defect, fails to converge.

## 2. Exact radial-moment reduction

Let \(E\in C^1(\mathbb R^3;\mathbb R^3)\) be divergence-free. For \(r>0\), define
\[
c_E(r)=\int_{S^2}\omega\,(E(r\omega)\cdot\omega)\,d\omega,
\qquad
m(s)=e^{3s}c_E(e^s),\quad s=\log r.
\]
The divergence theorem applied to \((a\cdot x)E\), for arbitrary constant \(a\), gives
\[
\int_{B_R}E\,dx=R^3c_E(R).
\]
Differentiating gives
\[
\int_{S^2}E(R\omega)\,d\omega=3c_E(R)+R c_E'(R).
\]
Consequently the full-ball momentum defect
\[
H_R(E)=\int_{B_R}E\,dx-\frac R2\int_{\partial B_R}E\,dS
\]
satisfies the exact identity
\[
\boxed{H_R(E)=-\frac12R^3(c_E(R)+Rc_E'(R))
=-\frac12(m'(\log R)-2m(\log R)).}
\]
All vector identities are componentwise.

## 3. Theorem: finite-energy radial-moment convergence criterion

Assume \(E\in L^2(\{|x|>r_0\})\), in addition to the smoothness and divergence-free hypotheses above. Put
\[
q(s)=m'(s)-2m(s).
\]
Then the following are equivalent:

1. \(q(s)\) has a finite limit \(q_\infty\) as \(s\to\infty\), equivalently the full-ball defect \(H_R(E)\) converges.
2. \(m(s)\) has a finite limit \(m_\infty\) and \(m'(s)\to0\).

In that case
\[
\boxed{m_\infty=-\frac12q_\infty,\qquad
\lim_{R\to\infty}H_R(E)=m_\infty.}
\]

### Proof

First, finite kinetic energy controls a weighted radial-moment norm with a sharp angular constant. For every unit vector \(a\),
\[
|a\cdot c_E(r)|
=\left|\int_{S^2}(a\cdot\omega)(E(r\omega)\cdot\omega)\,d\omega\right|
\le\left(\frac{4\pi}{3}\right)^{1/2}
\left(\int_{S^2}|E(r\omega)|^2\,d\omega\right)^{1/2},
\]
because \(\int_{S^2}(a\cdot\omega)^2\,d\omega=4\pi/3\). Taking the supremum over unit \(a\) gives
\[
|c_E(r)|^2\le\frac{4\pi}{3}\int_{S^2}|E(r\omega)|^2\,d\omega.
\]
Since \(m(\log r)=r^3c_E(r)\), changing variables \(s=\log r\) gives the sharp weighted estimate
\[
\boxed{\int_{\log r_0}^{\infty}e^{-3s}|m(s)|^2\,ds
=\int_{r_0}^{\infty}r^2|c_E(r)|^2\,dr
\le\frac{4\pi}{3}\int_{|x|>r_0}|E(x)|^2\,dx<\infty.}
\]
The constant \(4\pi/3\) is sharp even within the divergence-free exterior class: equality holds for \(E(r\omega)=Cr^{-2}(a\cdot\omega)\omega\), since \(f'(r)+2f(r)/r=0\) for \(f(r)=Cr^{-2}\). Section 5 realizes this tail by a smooth global divergence-free curl field after a radial cutoff near the origin.

Now suppose \(q(s)\to q_\infty\). The ODE \(m'-2m=q\) has the representation
\[
m(s)=C e^{2s}-\int_s^\infty e^{-2(t-s)}q(t)\,dt,
\]
where
\[
C=e^{-2s_0}m(s_0)+\int_{s_0}^{\infty}e^{-2t}q(t)\,dt.
\]
The integral defining \(C\) converges because \(q\) is bounded on the tail. If \(C\ne0\), then \(m(s)=Ce^{2s}+O(1)\), contradicting the weighted \(L^2(e^{-3s}ds)\) bound, since \(e^{-3s}|Ce^{2s}|^2\) grows like \(e^s\). Hence \(C=0\), and the terminal representation follows from finite kinetic energy rather than pointwise boundedness.

The kernel has mass \(1/2\), so \(q(s)\to q_\infty\) implies \(m(s)\to-q_\infty/2\). Then \(m'=q+2m\to0\). Conversely, if \(m\to m_\infty\) and \(m'\to0\), then \(q=m'-2m\to-2m_\infty\). The exact identity for \(H_R\) completes the proof.

The representation gives the quantitative tail estimate
\[
\boxed{\left|m(s)+\frac12q_\infty\right|
\le\frac12\sup_{t\ge s}|q(t)-q_\infty|,}
\qquad
|m'(s)|\le2\sup_{t\ge s}|q(t)-q_\infty|.
\]

Thus finite kinetic energy removes the exponentially growing \(e^{2s}\) homogeneous mode whenever the defect converges. Within the energy class, convergence of the full-ball defect is equivalent to convergence of the moment together with vanishing logarithmic derivative. Moment convergence alone is still insufficient.

## 4. Smooth finite-energy counterexample: convergent moment, nonconvergent defect

Fix \(a\ne0\), \(M\in\mathbb R\), and define
\[
\mu(s)=M+e^{-s}\sin(e^s),\qquad s\ge s_0.
\]
Then \(\mu(s)\to M\), while
\[
\mu'(s)=\cos(e^s)-e^{-s}\sin(e^s)
\]
is bounded but has no limit. In particular, along
\[
s_n=\log(2\pi n),\qquad t_n=\log((2n+1)\pi),
\]
we have
\[
\mu(s_n)\to M,\quad \mu(t_n)\to M,\quad
\mu'(s_n)=1,\quad\mu'(t_n)=-1.
\]
Hence
\[
q(s_n)\to1-2M,\qquad q(t_n)\to-1-2M,
\]
so \(q=\mu'-2\mu\) does not converge.

This scalar example is realized by a smooth divergence-free vector field. Choose a smooth radial cutoff \(\chi\) that vanishes near the origin and equals one for \(r\ge r_0>0\), set
\[
h(r)=\chi(r)r^{-3}\mu(\log r),\qquad
E(x)=\nabla\times\big(h(|x|)(a\times x)\big).
\]
Then \(\nabla\cdot E=0\). Direct differentiation gives, for \(\omega=x/r\),
\[
E(r\omega)=(2h+rh')a-rh'(a\cdot\omega)\omega.
\]
Since \(\int_{S^2}(a\cdot\omega)\omega\,d\omega=(4\pi/3)a\),
\[
c_E(r)=\frac{8\pi}{3}h(r)a,
\qquad
m(\log r)=\frac{8\pi}{3}\mu(\log r)a
\quad (r\ge r_0).
\]
Therefore the radial moment converges to \((8\pi/3)Ma\), but
\[
H_R(E)=-\frac{4\pi}{3}
\big(\mu'(\log R)-2\mu(\log R)\big)a
\]
has two distinct subsequential limits separated by \((8\pi/3)a\).

For \(r\ge r_0\), \(\mu,\mu'\) are bounded, so \(E=O(r^{-3})\). The derivative satisfies \(\nabla E=O(r^{-3})\) (the second logarithmic derivative of \(\mu\) grows at most like \(r\)). Thus \(E\in L^2(\mathbb R^3)\cap L^6(\mathbb R^3)\) and \(\nabla E\in L^2(\mathbb R^3)\); the cutoff makes the field smooth at the origin. This is an energy-class counterexample to the inference that convergence of the critical radial moment alone implies convergence of the momentum trace.

## 5. Finite energy does not imply pointwise boundedness of the moment

The finite-energy theorem does not assume that \(m(s)\) is pointwise bounded. Such boundedness is not a consequence of kinetic energy or enstrophy.

For \(r\ge r_0\), take \(h(r)=r^{-2}\) in the same curl construction
\[
E=\nabla\times(h(r)(a\times x)).
\]
The explicit formula reduces to
\[
E(r\omega)=2r^{-2}(a\cdot\omega)\omega,
\qquad
c_E(r)=\frac{8\pi}{3}r^{-2}a,
\qquad
m(\log r)=\frac{8\pi}{3}r\,a.
\]
A smooth radial cutoff near the origin preserves divergence-freeness. The tail satisfies
\[
E=O(r^{-2}),\qquad \nabla E=O(r^{-3}),
\]
so \(E\in L^2\cap L^6\) and \(\nabla E\in L^2\). Nevertheless \(m\) grows linearly and
\[
H_R(E)=\frac{4\pi}{3}R\,a
\]
for all sufficiently large \(R\). Here \(q=m'-2m=-m\) diverges, so the example does not contradict the theorem. It shows that finite energy alone does not make the defect converge or bound the moment pointwise; rather, finite energy excludes the \(e^{2s}\) homogeneous mode only after convergence of \(q\) has been established.

## 6. Consequence for DSS tail matching

For a critical tail written as
\[
E(r,\omega)=r^{-3}B(\log r,\omega),
\]
the moment \(m(s)\) is precisely the first radial angular moment of \(B(s,\cdot)\). The full-ball defect is controlled by \(m'-2m\), not by \(m\) alone.

- Exact periodicity is one special case: a periodic \(m\) with convergent defect must be constant (the NS-70 obstruction).
- Nonperiodic convergence of \(m\) is still insufficient without \(m'\to0\).
- A sufficient matching hypothesis is \(m(s)\to m_\infty\) and \(m'(s)\to0\), which gives \(H_R\to m_\infty\).
- Vanishing of the full-ball defect requires the stronger condition \(m_\infty=0\), in addition to \(m'\to0\).

The smooth core fixes the value of the limiting moment through the exact full-ball identity; it cannot be silently discarded when passing from an exterior-tail remainder to the full-ball defect.

## 7. Proof boundary

**Established:** exact divergence-free radial-moment identity; necessary-and-sufficient finite-energy convergence criterion; quantitative tail estimate; smooth divergence-free finite-energy counterexamples showing (i) moment convergence alone does not imply defect convergence and (ii) finite energy alone does not imply defect convergence.

**Not established:** that the actual DSS candidate has a convergent full-ball defect, that its logarithmic derivative vanishes, that the core/transition matching satisfies these conditions, that a global profile exists, or that any smooth finite-energy Navier–Stokes solution blows up.

This is a sharp compatibility diagnostic for one missing tail-to-core implication, not a blow-up theorem.

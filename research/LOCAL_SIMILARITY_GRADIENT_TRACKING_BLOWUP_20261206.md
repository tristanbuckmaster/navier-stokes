# Local similarity-gradient tracking implies global physical gradient blow-up

**Date:** 2026-12-06  
**Status:** exact conditional lemma; no profile, stability theorem, or certificate is constructed.

## Statement

Let $T>0$, $\tau=T-t$, $s=-\log(\tau/T)$, $y=x/\sqrt{\tau}$, and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad U=W+E.
\]
Fix $R>0$ and $1\le p<\infty$. Suppose there are $s_n\to\infty$ and
$c_0>0$ such that
\[
\|\nabla W(s_n)\|_{L^p(B_R)}\ge c_0,
\qquad
\|\nabla E(s_n)\|_{L^p(B_R)}\to0.
\]
Then, writing $t_n=T-Te^{-s_n}$ and $\tau_n=T-t_n$, for all sufficiently large $n$,
\[
\boxed{\|\nabla_xu(t_n)\|_{L^p(\mathbb R^3)}
\ge \frac{c_0}{2}\tau_n^{-1+3/(2p)}.}
\]
In particular, the global physical $L^p$ norm of $\nabla u$ diverges along
$t_n\uparrow T$ whenever $p>3/2$.

For $p=\infty$, the same conclusion holds with exponent $-1$, using the
essential-supremum scaling identity and local $L^\infty(B_R)$ tracking.

## Proof

The reverse triangle inequality on the fixed similarity ball gives
\[
\|\nabla U(s_n)\|_{L^p(B_R)}
\ge \|\nabla W(s_n)\|_{L^p(B_R)}
      -\|\nabla E(s_n)\|_{L^p(B_R)}\ge c_0/2
\]
for sufficiently large $n$. Since $\nabla_xu=\tau^{-1}\nabla_yU$ and
$dx=\tau^{3/2}dy$, the exact change of variables on the corresponding
shrinking physical ball is
\[
\|\nabla_xu(t_n)\|_{L^p(B_{R\sqrt{\tau_n}})}
=\tau_n^{-1+3/(2p)}
  \|\nabla_yU(s_n)\|_{L^p(B_R)}.
\]
The global norm dominates its restriction to this ball. Combining these
inequalities proves the result. The $p=\infty$ identity follows directly
from invariance of the essential supremum under dilation.

## Consequences and thresholds

- $p>3/2$: the scaling exponent is negative and the global physical gradient norm blows up.
- $p=3/2$: only a positive scale-invariant lower bound follows; no divergence is implied.
- $p<3/2$: this lower bound decays and gives no blow-up conclusion.
- $p=2$: local $W^{1,2}$ tracking on one fixed similarity ball suffices for global physical $\dot H^1$ blow-up at least at the $\tau^{-1/4}$ rate along the sequence.
- $p=\infty$: local gradient tracking gives the $\tau^{-1}$ lower rate for the global physical gradient essential supremum.

## DSS recurrence

If $W$ is discretely self-similar up to an orthogonal map, balls centered at the origin are invariant under that map. Thus a nonzero gradient phase in $B_R$ recurs with the same $L^p(B_R)$ norm at times $s_*+nP$. This supplies the lower-bound sequence, provided the profile has the stated local regularity and the recurrence identity holds on the ball.

## Why this is a strict weakening of global tracking

The hypotheses involve only the fixed bounded similarity ball $B_R$. No global $L^p$ norm of $E$ or $\nabla E$ is assumed, and no global integrability of $\nabla W$ is needed. Nevertheless, the conclusion concerns the global physical norm because it dominates the norm on every shrinking physical ball.

This does not produce the profile or prove that a candidate stability theorem supplies local $W^{1,p}$ convergence. It isolates a weaker sufficient stability topology that can be checked directly against the exact paper theorem and Lean declarations. It is not an independent blow-up proof.

## Audit checklist

1. Confirm the candidate's similarity reconstruction has the stated amplitude and length scaling.
2. Establish a recurrent phase with nonzero $L^p(B_R)$ gradient.
3. Prove tracking error convergence in $W^{1,p}(B_R)$ (or the corresponding gradient norm), not merely convergence of velocity in $L^p_{loc}$.
4. Verify the recurrence is compatible with the ball and its orthogonal action.
5. Keep the profile-existence, stability, smooth-data, and unforced-equation gates separate.


## Nontriviality supplies a suitable ball

Suppose at some recurrent phase $s_*$ the profile $W(s_*,\cdot)$ is
continuous, tends to zero at spatial infinity, and is not identically
zero. Then $\nabla W(s_*,\cdot)$ cannot vanish everywhere: otherwise
$W(s_*,\cdot)$ would be constant on the connected domain $\mathbb R^3$,
and decay would force that constant to be zero. Hence there is a point
where the gradient is nonzero. By continuity, there is a finite-radius
ball $B_R$ on which its $L^p$ norm is strictly positive (for finite $p$);
for $p=\infty$, its essential supremum is positive.

If the DSS relation is
\[
W(s_*+P,y)=QW(s_*,Q^{-1}y),\qquad Q\in O(3),
\]
then $Q(B_R)=B_R$ and the gradient norm on $B_R$ is unchanged. Therefore
the same positive lower bound recurs at $s_n=s_*+nP$. The local tracking
lemma then applies whenever the error tends to zero in the corresponding
local gradient norm along that sequence.

This corollary only selects the ball and recurrent phase. It does not
supply the required tracking estimate or profile existence.

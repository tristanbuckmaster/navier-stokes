# Paper-matched L2 tracking criterion for profile blow-up

**Date:** 2026-12-05  
**Status:** conditional lemma and proof-audit correction; no independent validation of the missing numerical certificate.

## 1. Why a norm-matched criterion matters

`SELF_SIMILAR_TRACKING_BLOWUP_LEMMA.md` gives a sufficient local criterion based on convergence of the rescaled gradient in (L^\infty(K)). That is mathematically valid but stronger than needed for the Alpöge–Buckmaster construction.

The paper's Theorem 1.1, equations (1.6) and (1.7), supplies the relevant convergence in the gradient (L^2) norm:
- On \(\mathbb R^3\), \(\|\nabla(u-u_T^*)\|_2\le C(T-t)^{\kappa-1/4}\).
- On the torus, the corresponding \(H^1\) error is controlled on a fixed physical ball.

This is sufficient for blow-up of the global gradient norm and avoids any unsupported upgrade from an energy/Sobolev norm to pointwise gradient control.

## 2. Whole-space L2 tracking lemma

Let \(\tau=T-t\), \(s=-\log(\tau/T)\), \(y=x/\sqrt\tau\), and
\[
u(t,x)=\tau^{-1/2}U(s,y),\qquad
u_T^*(t,x)=\tau^{-1/2}W(s,y).
\]
Then the exact change of variables gives
\[
\|\nabla_x(u-u_T^*)(t)\|_{L^2_x}
=\tau^{-1/4}\|\nabla_y(U-W)(s)\|_{L^2_y}.
\]
Suppose
\[
\|\nabla_x(u-u_T^*)(t)\|_2\le C\tau^{\kappa-1/4},
\qquad \kappa>0,
\]
and the recurrent profile satisfies
\[
c_W:=\inf_s\|\nabla W(s)\|_2>0.
\]
Then
\[
\|\nabla_y(U-W)(s)\|_2\le C\tau^\kappa\to0.
\]
By the reverse triangle inequality,
\[
\|\nabla_yU(s)\|_2\ge c_W-C\tau^\kappa\ge c_W/2
\]
for all sufficiently late times. Consequently,
\[
\boxed{
\|\nabla_xu(t)\|_2\ge (c_W/2)(T-t)^{-1/4}\longrightarrow\infty.
}
\]
Thus the paper's (L^2)-gradient tracking estimate is already strong enough to establish the claimed \(\dot H^1\) blow-up rate. No local \(C^1\) tracking hypothesis is needed for this conclusion.

For a profile periodic up to an orthogonal isometry, \(s\mapsto\|\nabla W(s)\|_2\) is periodic. If it is continuous and not identically zero, its minimum over a period is strictly positive. The paper identifies this positivity and periodicity in its proof following equation (1.6).

## 3. Torus localization

For the periodic solution, the paper's equation (1.7) gives
\[
\|u_{\rm per}(t)-u_T^*(t)\|_{H^1(B_{1/16})}
\le C\tau^{\kappa-1/4}.
\]
After rescaling, this is a gradient comparison on
\[
B_{1/(16\sqrt\tau)}
\]
in similarity coordinates, with error at most \(C\tau^\kappa\). The radius tends to infinity. Since the profile gradient is square-integrable with uniform decay and has positive global \(L^2\) norm, its norm on these expanding balls is bounded below by a positive constant for sufficiently small \(\tau\). The reverse triangle inequality therefore gives the same \(\tau^{-1/4}\) lower bound for the physical gradient on the fixed physical ball, and hence for the torus \(H^1\) norm.

This torus deduction requires uniform tail control of \(\nabla W\) over a similarity period; the pointwise decay \(|\nabla W(s,y)|\le C(1+|y|)^{-2}\) supplies it.

## 4. Comparison with the formalization

The repository's `lean/README.md` explicitly notes that the formal top-level breakdown statements do not include the paper's stronger smooth-profile convergence or explicit \((T-t)^{-1/4}\) rate. The conditional profile-to-breakdown implication is formalized, but the paper's localization estimate and quantitative rate are not represented by those top-level statements.

The proof audit should therefore keep three separate obligations:
1. Certificate data and interval computation establish a nonzero recurrent profile.
2. The localization theorem establishes smooth finite-energy data and the stated (L^2)-gradient tracking.
3. Similarity scaling and positive periodic profile gradient norm yield the \((T-t)^{-1/4}\) divergence.

Do not replace item 2 with a stronger pointwise convergence claim unless the proof actually supplies it.

## 5. Scope

This closes the norm mismatch between the earlier sufficient (L^\infty(K)) tracking lemma and the quantitative (L^2) estimate stated in the paper. It is a conditional deduction from the paper's Theorem 1.1 estimates, not an independent verification of the certificate, the profile construction, or the full theorem.

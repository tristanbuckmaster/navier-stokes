# DSS canonical pressure: trace-free core moment and differentiated far field

**Date:** 2026-12-07
**Classification: conditional singular-integral asymptotic; not a profile construction or blow-up theorem.

## Statement

Let (g:mathbb R^3	omathbb R^{3	imes3}) be symmetric and (C^2), with
[
|D^k g(x)|le C_k(1+|x|)^{-4-k},qquad k=0,1,2.
]
Let (Tg=R_iR_jg_{ij}) be the canonical whole-space double-Riesz pressure, with the usual distributional local term and fixed (L^2) normalization. Define
[
M_{ij}=int_{mathbb R^3}g_{ij}(y),dy,qquad
M^circ=M-	frac13(operatorname{tr}M)I.
]
Then, for (R=|x|	oinfty) and each fixed (0<eta<1),
[
Tg(x)=K(x):M^circ+O(R^{-3-eta}),qquad

abla Tg(x)=
abla K(x):M^circ+O(R^{-4-eta}),
]
where
[
K_{ij}(x)=rac{3x_ix_j-|x|^2delta_{ij}}{4pi|x|^5}.
]
The constants depend on the decay bounds and (eta). The leading core multipole depends on only the five-dimensional symmetric trace-free part of (M); the isotropic trace is invisible because (sum_iK_{ii}=0).

If (M^circ=0), then (Tg=O(R^{-3-eta})) and (
abla Tg=O(R^{-4-eta})). This is conditional; it does not assert that a candidate DSS profile has isotropic core moment.

## Proof outline

The decay gives (gin L^1) and (int |y|^eta|g(y)|dy<infty) for (eta<1). In the core (|y|le R/2), the kernel estimate
[
|K(x-y)-K(x)|le C|y|R^{-4}
le C|y|^eta R^{-3-eta}
]
yields (K(x):M+O(R^{-3-eta})), after extending the moment to all space and bounding the omitted tail. The exterior region away from (x) contributes (O(R^{-4})), since (g(y)=O(|y|^{-4})). In the local ball (|x-y|<R/2), principal-value cancellation permits subtraction of (g(x)); the first derivative bound gives (O(R^{-4})). The distributional local term is (O(R^{-4})). These errors are (O(R^{-3-eta})).

For the gradient, use the distributional commutation identity
[
partial_k(Tg)=T(partial_k g).
]
Set (h=partial_k g). Then (h=O(R^{-5})), (int h=0), and integration by parts gives
[
int y_ell h(y),dy=-delta_{kell}M.
]
The first-moment expansion of (K*h) is therefore
[
K*h(x)=K(x)int h-partial_ell K(x)int y_ell h
+O(R^{-4-eta})
=partial_kK(x):M+O(R^{-4-eta}).
]
The remainder follows from (int |y|^{1+eta}|h(y)|dy<infty) for (eta<1), together with the same local/exterior kernel decomposition. Finally (K:M=K:M^circ), and likewise for every derivative of (K), because the kernel is trace-free.

## Relevance to the DSS pressure audit

For (g=Wotimes W-f_infty), the hypotheses follow if the differentiated remainder genuinely gives (D^kg=O(r^{-4-k})) through order two and the core is smooth. The moment that must be enclosed is (M^circ), not all six independent entries of a symmetric tensor. A certificate showing (M^circ=0) would remove the (r^{-3}) pressure core multipole and improve the pressure/gradient remainder by any power (0<eta<1).

The actual profile's differentiated tail, moment convergence, canonical pressure gauge, and any vanishing of (M^circ) remain separate proof obligations. No such profile or certificate is established here.

## Verification boundary

The companion exact-rational regression checks the algebraic trace-free projection, kernel homogeneity, and contraction identities. It does not prove the singular-integral estimates, certify a profile, or imply blow-up.

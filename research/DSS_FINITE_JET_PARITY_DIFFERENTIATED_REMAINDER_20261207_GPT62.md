# Finite-jet parity with differentiated remainder: pressure resonance cutoff

Date: 2026-12-07
Status: conditional asymptotic theorem; candidate-specific hypotheses remain unverified.
Parent: DSS_ALL_ORDERS_PARITY_EXCLUSION_PRESSURE_RESONANCES_20261207_GPT62.md

## Theorem

Fix N >= 1. On {|x| >= R0}, suppose
W(x) = sum_{j=1}^N U_j(x) + R_N(x),
where U_j is smooth and homogeneous of degree -j, with inversion parity
U_j(-x)=(-1)^j U_j(x). Assume the differentiated remainder estimates
|D^m R_N(x)| <= C_m |x|^{-(N+1+m)}, m=0,1,2.
Assume also |D^m U_j(x)| <= C_{j,m}|x|^{-(j+m)} for m<=2.

Let S(W)=partial_a partial_b(W_a W_b), the pressure source. Then
S(W) = sum_{1<=j,k<=N} S_{jk} + E_N,
S_{jk}=partial_a partial_b((U_j)_a(U_k)_b),
and |E_N(x)| <= C |x|^{-(N+4)}.

For every retained pair (j,k), put ell=j+k-1. The degree -(ell+3) spherical projection of S_{jk} onto harmonics of degree ell vanishes identically. Thus no logarithmic pressure term forced by any retained quadratic pair occurs at its decaying-harmonic resonance through total jet order j+k<=N+1. All omitted homogeneous pairs and all terms involving R_N contribute only O(r^{-(N+4)}) to the source.

## Proof

Leibniz' rule and the stated bounds give
D^2(U_j tensor U_k)=O(r^{-(j+k+2)}).
The same rule gives
D^2(U_j tensor R_N)=O(r^{-(j+N+3)}), hence at most O(r^{-(N+4)}) because j>=1. Also D^2(R_N tensor R_N)=O(r^{-(2N+4)})=O(r^{-(N+4)}).
The omitted homogeneous pairs with j+k>=N+2 are O(r^{-(N+4)}). This proves the source remainder bound.

For a retained pair, U_j tensor U_k has parity (-1)^(j+k); two derivatives preserve inversion parity. Its source is homogeneous of degree -(j+k+2). The resonant harmonic index is ell=j+k-1, whose parity is (-1)^(j+k-1), the opposite parity. Orthogonality on the sphere therefore makes the degree-ell projection zero.

The decaying harmonic pressure exponent is -(ell+1)=-(j+k). Its resonant source exponent is -(ell+3)=-(j+k+2), exactly the degree of S_jk. Since the corresponding angular coefficient is zero, the associated r^(-ell-1) log(r) Y_ell particular solution is not forced by this pair.

## Important scope

1. This controls the local asymptotic source coefficients, not the full canonical pressure.
2. Interior data can generate decaying harmonic multipoles in q; these are homogeneous solutions, not logarithmic resonances forced by the exterior source.
3. The O(r^(-(N+4))) remainder may itself produce pressure terms at later orders; it cannot be discarded in an infinite-order argument.
4. The estimates on D^m R_N are essential. A bare R_N=O(r^(-N-1)) without derivative control does not justify the source estimate.
5. The theorem does not prove the Alpöge–Buckmaster profile has this expansion, parity, or differentiated remainder. The actual certificate and theorem hypotheses must supply them.
6. For rotating DSS, apply the parity statement in a frame where the homogeneous coefficients and monodromy are represented consistently; do not suppress a Floquet boundary term by ordinary time averaging.

## Falsifiable application

Extract the candidate's asymptotic expansion and prove the three differentiated remainder bounds in its stated weighted spaces. Then compare its allowed derivative order and decay exponents with the theorem above. If only a zeroth-order remainder bound is available, this lemma cannot be invoked.

No profile construction, certificate verification, or blow-up theorem is claimed.

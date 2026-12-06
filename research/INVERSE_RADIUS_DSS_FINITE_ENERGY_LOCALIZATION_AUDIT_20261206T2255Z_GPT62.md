# Inverse-radius DSS tails: finite-energy and solenoidal localization audit

Date: 2026-12-06 22:55 UTC
Status: exact conditional tail calculation; not a profile obstruction theorem and not a blow-up theorem.
Parent programme: unforced DSS profile / moving-test continuation.

## 1. Tail hypothesis

Let a smooth vector profile on R^3 satisfy, on a cone Gamma of positive solid angle and for r >= R0,
```
W(s,r omega) = r^{-1} a(s,omega) + E(s,r,omega),
|E(s,r,omega)| <= C r^{-1-delta}, delta>0,
```
uniformly in s over the similarity-time set under consideration. Assume
`A2(s)=integral_Gamma |a(s,omega)|^2 d omega > 0`.
If needed, take a smaller cone and a phase interval on which A2(s) >= a0 > 0.

## 2. Exact energy-tail consequence

For fixed s, polar coordinates give
```
integral_{R0<|y|<R, omega in Gamma} |r^{-1}a|^2 dy
 = A2(s) (R-R0).
```
The cross term from E is bounded by
```
C' integral_{R0}^R r^{-delta} dr,
```
and the E^2 term by
```
C'' integral_{R0}^R r^{-2delta} dr.
```
Both are o(R) for every delta>0. Therefore
```
integral_{R0<|y|<R, omega in Gamma} |W(s,y)|^2 dy
 = A2(s) R + o(R).
```
In particular W(s) is not in L2(R^3). This is a lower-tail statement; an upper bound |W| <= C/r alone does not imply it.

If also |nabla W| <= C r^-2, then
```
integral_{|y|>R} |nabla W|^2 dy <= 4 pi C^2/R,
```
so the profile can have finite gradient energy while having infinite kinetic energy. There is no contradiction: the homogeneous tail is at the L2-critical velocity decay boundary for this integral.

## 3. Physical scaling consequence

For u(t,x)=(T-t)^(-1/2) W(s,x/sqrt(T-t)), the exact change of variables is
```
||u(t)||_2^2 = (T-t)^(1/2) ||W(s)||_2^2.
```
If the profile is used globally with the nonzero inverse-radius tail, the physical velocity is not in L2 at any t<T, since multiplying an infinite integral by a positive finite factor leaves it infinite. Thus a smooth finite-energy physical solution cannot be the unmodified global similarity transform of such a profile.

This does not refute a construction that localizes, truncates, glues, or corrects the profile. It makes that reconstruction step essential rather than cosmetic.

## 4. Cost of a naive cutoff

Let chi_R(y)=chi(y/R), where chi is 1 on B_1 and 0 outside B_2, and suppose |W| <= C/r on the transition annulus R<r<2R. Then
```
div(chi_R W) = grad(chi_R) dot W,
|grad chi_R| <= Cchi/R,
|W| <= C/R,
```
so the divergence defect is O(R^-2) pointwise on a volume O(R^3). Consequently
```
||div(chi_R W)||_2 = O(R^-1/2),
||div(chi_R W)||_1 = O(R).
```
The cutoff is not divergence-free. A Bogovskii or other solenoidal correction is required, and its norm must be estimated with the correct domain scaling; the displayed defect norms alone do not prove that the correction is small in every topology.

The truncated kinetic energy has the lower bound
```
||chi_R W||_2^2 >= A2(s) R + o(R),
||chi_R W||_2 = O(R^(1/2)),
```
where the upper bound constant depends on the fixed cutoff profile. The transition annulus contributes another nonnegative term of order R in general, so its coefficient must not be silently omitted.

For a scale-covariant Bogovskii right inverse on the annulus, if f_R=div(chi_R W) has zero mean and the domain family has a uniform scaled Lipschitz geometry, the standard rescaling gives
```
||B_R f_R||_2 <= C R ||f_R||_2 = O(R^(1/2)),
||nabla B_R f_R||_2 <= C ||f_R||_2 = O(R^(-1/2)).
```
These are size bounds, not a proof that the correction cancels the leading kinetic tail or that the corrected field has a small Navier--Stokes residual.

Thus any physical localization radius R=R(t) must be balanced against the prefactor (T-t)^(1/2). Merely sending R(t) to infinity does not automatically preserve a uniform physical energy bound: at the leading order, bounded kinetic energy requires (T-t)^(1/2) R(t) = O(1), unless the construction modifies/cancels the tail in a more structured way.

## 5. Implications for certificate and localization audits

For a proposed DSS certificate with a nonzero r^-1 angular coefficient, independently establish:

1. whether the profile is a whole-space field or a local/periodic-similarity cell object;
2. the exact lower-tail coefficient and angular support;
3. the localization radius as a function of physical time;
4. the divergence-free correction and its L2, H1, and equation-residual bounds;
5. whether the correction's energy and residual remain controlled uniformly up to T;
6. whether the construction uses a nontrivial outer solution rather than a raw cutoff.

Do not infer that a 1/r upper bound is a nonzero tail. Do not infer that finite profile enstrophy implies finite profile kinetic energy. Do not infer that a small L2 divergence defect yields a small L2 velocity correction.

## 6. Exact scope

The polar-coordinate tail calculation and cutoff-divergence scaling above are direct estimates under the stated hypotheses. They identify a concrete reconstruction obligation for any inverse-radius DSS profile. They neither validate nor refute the Alpöge–Buckmaster construction, whose exact localization mechanism must be checked in the paper and certificate. No claim about existence of a singular solution follows.

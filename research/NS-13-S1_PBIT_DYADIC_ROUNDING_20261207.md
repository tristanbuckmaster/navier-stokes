# NS-13-S1 — P-significant-bit dyadic rounding and midpoint-radius enclosure

- **Date:** 2026-12-07
- **Parent task:** NS-13, exact-rational interval reference
- **Initial base commit:** d3215e16aa6828b27b3a7471fcf498bb1d1ccb16
- **Synchronized current main:** ff3839d9591b6266e43d6e86e0d63a87de94eb2d
- **Branch:** research/NS-13-S1-pbit-interval-reference-hardening-20261207
- **Evidence:** R1 — exact rational rounding/enclosure theorem with deterministic regression tests
- **Status:** implementation and validation complete; PR review pending

## 1. Mathematical statement

Let (p\ge 2) be an integer and (x\in\mathbb Q\setminus\{0\}). Put
\[
e=\lfloor\log_2|x|\rfloor,\qquad q_p(x)=2^{e-p+1}.
\]
Define
\[
\operatorname{rd}_p(x)=q_p(x)\left\lfloor x/q_p(x)\right\rfloor,
\qquad
\operatorname{ru}_p(x)=q_p(x)\left\lceil x/q_p(x)\right\rceil.
\]
For (x=0), both rounded values are exactly zero.

**Theorem.** For every rational (x),
\[
\operatorname{rd}_p(x)\le x\le\operatorname{ru}_p(x).
\]
Both rounded endpoints are dyadic rationals with at most (p) significant binary digits. The nearest-rounding operation uses ties-to-even.

**Proof.** Since (q_p(x)>0), the defining floor/ceiling inequalities give
\[
\lfloor x/q_p(x)\rfloor\le x/q_p(x)
\le\lceil x/q_p(x)\rceil.
\]
Multiplication by (q_p(x)) proves enclosure. The quantum is a power of two, so both rounded values are dyadic. By the definition of (e), (|x|/q_p(x)\in[2^{p-1},2^p)); its floor or ceiling has at most (p) significant bits, with the possible endpoint (2^p) reducing to one significant bit after normalization. The negative case follows from the same floor/ceiling inequalities on the signed quotient.

## 2. Square-root enclosure

For (x\ge0), (x>0), set
\[
q^{\sqrt{}}_p(x)=2^{\lfloor\lfloor\log_2 x\rfloor/2\rfloor-p+1},
\qquad
n=\operatorname{isqrt}\!\left(
\left\lfloor x/(q^{\sqrt{}}_p(x))^2\right\rfloor
\right).
\]
Then
\[
nq^{\sqrt{}}_p(x)\le\sqrt{x}
<(n+1)q^{\sqrt{}}_p(x).
\]
The implementation returns the lower endpoint (nq), and returns the upper endpoint (nq) when exact or ((n+1)q) otherwise. The zero case is exact. Negative inputs are rejected.

## 3. Midpoint-radius encoding

For a rational interval (I=[\ell,u]), choose
\[
m=\operatorname{nearest}_p((\ell+u)/2),\qquad
r=\operatorname{ru}_p(\max(m-\ell,u-m)).
\]
Then (r\ge0), (r\ge m-\ell), and (r\ge u-m). Therefore
\[
[m-r,m+r]\supseteq[\ell,u].
\]
The implementation stores (m,r\in\mathbb Q) exactly and rejects float/bool input. Ball addition and multiplication are performed by converting to exact endpoint intervals, applying the exact interval operation, and re-encoding outward. This is sound but may be wider than a library-specific Arb result.

## 4. Implementation and tests

Extended `research/exact_rational_interval.py` with:
- strict-integer `DyadicContext.precision` validation;
- exact p-significant-bit floor, ceiling and ties-to-even rounding;
- integer-square-root p-bit lower/upper bounds;
- outward interval enclosure;
- strict exact-rational `RationalBall` midpoint-radius encoding and add/multiply helpers.

Moved the `unittest.main()` guard to the end of `research/test_exact_rational_interval.py`. Before this correction, direct script execution ran only the first 12 tests because later test classes were defined below the guard; module discovery ran 25. After the correction and the new tests, both invocation modes run the complete 34-test suite.

## 5. Reproducible validation

From `research/`:
- `python3 -B test_exact_rational_interval.py` — 34 tests pass.
- `python3 -O -B test_exact_rational_interval.py` — 34 tests pass.
- `python3 -OO -B test_exact_rational_interval.py` — 34 tests pass.
- `python3 -B -m unittest -q test_exact_rational_interval` — 34 tests pass.
- `python3 -B -m py_compile exact_rational_interval.py test_exact_rational_interval.py` — pass.
- `python3 -B check_interval_float_equality_collision.py` — confirms two distinct exact decimal endpoints collapse to the same binary64 value.

## 6. Dependencies, limitations and next obligations

This is a reference-arithmetic result only. It does not verify a Navier–Stokes profile, replay the missing Appendix B certificate, reproduce Arb's internal rounding path, or establish blow-up. It depends on the exact endpoint semantics in the parent NS-13 kernel and is motivated by the NS-41 audit of the external verifier.

Next: pin the certificate's exact FLINT/Arb version; inspect the corresponding Arf/Arb source; differential-test rational/dyadic operations against that version; replay the complete certificate when its bytes and schema are publicly available.

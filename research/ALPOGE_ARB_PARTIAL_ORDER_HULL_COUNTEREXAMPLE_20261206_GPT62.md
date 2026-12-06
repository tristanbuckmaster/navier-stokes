# Arb partial-order interval multiplication: exact hull counterexample

**Date:** 2026-12-06
**Status:** static audit plus exact-rational regression. This identifies a generic soundness hazard in an external certificate verifier; no claim is made that the missing Alpöge–Buckmaster certificate exercises this path.

## Finding

The public [`JCMax1A1/ns-cert-verifier`](https://github.com/JCMax1A1/ns-cert-verifier) source currently implements `Iv.__mul__` in `verify_certificate.py:45-48` by forming four Arb endpoint products and selecting the lower and upper candidates with Python `min()` and `max()` directly on Arb balls. Its `Iv.__lt__` and `Iv.__gt__` methods at lines 33-36 use definite interval ordering.

Arb balls are not totally ordered. A definite comparison (A<B) is true only when the entire ball (A) lies below the entire ball (B). Overlapping balls are unordered: both comparisons can be false. Python's `min`/`max` nevertheless return one of the candidates, which is not the hull of the candidate set.

This is an ordering/selection defect, not a rounding-error estimate.

## Exact dyadic counterexample

Take endpoint balls
[
a_\ell=[-9/8,-7/8],\quad a_h=[-7/8,-5/8],
\qquad
b_\ell=[7/8,9/8],\quad b_h=[9/8,11/8].
]
They define the exact intervals
[
A=[-9/8,-5/8],\qquad B=[7/8,11/8].
]

The four endpoint-product enclosures are
[
egin{aligned}
I_1=a_\ell b_\ell&=[-81/64,-49/64],\\
I_2=a_\ell b_h&=[-99/64,-63/64],\\
I_3=a_h b_\ell&=[-63/64,-35/64],\\
I_4=a_h b_h&=[-77/64,-45/64].
end{aligned}
]
Each candidate overlaps (I_1). Therefore the Arb-style definite comparisons (I_k<I_1) and (I_k>I_1) are both false for (k=2,3,4). With this candidate order, Python `min` and `max` both retain (I_1), producing the purported hull
[
[-81/64,-49/64].
]
But the true hull is
[
\left[\min_k\inf I_k,\max_k\sup I_k\right]
=[-99/64,-35/64].
]
The naive selection misses both the lower and upper extremes.

## Correct pattern

For every candidate ball (c_k), first obtain exact outward-rounded point bounds
[
\ell_k=\operatorname{lower}(c_k),\qquad
h_k=\operatorname{upper}(c_k).
]
Convert those point bounds exactly (for Arb binary endpoints, via integer mantissa and power-of-two exponent), then compute
[
\ell=\min_k\ell_k,\qquad h=\max_k h_k.
]
Alternatively use an Arb operation whose documented semantics explicitly construct the hull of a collection of balls. Do not use Python `min`/`max` on overlapping Arb balls.

The repository's `research/exact_rational_interval.py` provides a safe reference route: it converts outward Arb endpoint bounds to exact rational intervals and then multiplies intervals using the totally ordered field (mathbb Q). The companion regression models Arb's definite ordering and checks the reference hull against the exact counterexample and 250 deterministic dyadic interval products.

## Scope and proof status

- This is a generic verifier-correctness finding in the audited external helper.
- It does not establish that the absent author certificate contains overlapping candidates that trigger the defect.
- It does not prove or disprove the Alpöge–Buckmaster profile or blow-up claim.
- The actual python-flint package was unavailable on the X48 host during this run; the regression uses exact dyadic endpoints and a transparent partial-order model. The separate optional python-flint integration test remains useful when that dependency is installed.

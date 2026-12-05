# Exact-rational regression for the uniform enstrophy barrier

**Date:** 2026-12-05
**Branch:** unforced discretely self-similar profile audit
**Status:** algebraic verification companion; not a PDE theorem or profile certificate.

## Scope

This companion checks the algebraic part of the uniform lower bound in
`PERIODIC_PROFILE_UNIFORM_ENSTROPHY_BARRIER.md`. It tests the weighted
AM-GM inequality, the unique minimizer of the one-variable quotient,
the Sobolev/strain constants after removing their irrational factors,
and the similarity-time integrability of the predicted gradient growth.

## Exact inequality

For (z>0), weighted AM-GM gives

[
z+\frac{1}{4z^3}
=3\frac z3+\frac{1}{4z^3}
\geq 4\left(\frac z3\right)^{3/4}
\left(\frac{1}{4z^3}\right)^{1/4}
=\left(\frac43\right)^{3/4}.
]

The fourth-power comparison is rational:

[
\left(z+\frac{1}{4z^3}\right)^4\geq\frac{64}{27}.
]

For
[
h(r)=\nu r^{1/2}+\frac14r^{-3/2},
]
the derivative has the sign of (4\nu r^2-3), so its unique minimum is at
(r_*=(3/(4\nu))^{1/2}), with
[
\min_{r>0}h(r)=(4\nu/3)^{3/4}.
]

Combining this with
[
|N(W)|\leq \frac{2}{3^{9/4}\pi}X^{3/2}Y^{3/2}
]
gives the threshold
[
X_c=3\sqrt6\,\pi\,\nu^{3/4}.
]

## Reproduction

Run:

```sh
python3 -B research/check_uniform_enstrophy_barrier.py
```

The checker uses Python `Fraction` only. It has no third-party dependency and
does not perform a numerical PDE simulation.

## Limitations

Passing the checker verifies only finite algebraic identities and rational
test cases. It does not establish the profile decay assumptions, justify
integration by parts, verify the Betchov identity for a candidate, construct
a similarity-periodic solution, or establish finite-time blow-up.

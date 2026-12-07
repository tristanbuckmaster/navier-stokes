# Rational-twist invariant-mode compatibility obstructs nontrivial axisymmetric toroidal cross-stress tails

Date: 2026-12-07. Evidence: R1 analytic recurrence/Parseval obstruction; R2 exact-rational regression.

## Setup and inherited source functional

Let `F(c)=sum_{l>=0} f_l P_l(c)` be in `L2(-1,1)`. In a time-periodic profile, interpret `F` as the period average of the angular amplitude, since the invariant `n=0` Floquet compatibility condition acts on the temporal mean. For the axisymmetric toroidal cross-stress family in NS-56, the degree-`l` pressure-source coefficient is

`h_l[F] = 2 l(l-1)/(2l-1) * ( f_l - ((2l+1)/(2l-3)) f_(l-2) )`, `l>=2`.

Under rational rotational monodromy `rho=p/q`, every axisymmetric harmonic has `m=0`, hence Floquet frequency `lambda=omega_1 n`. Its `n=0` coefficient is invariant. The scalar profile equation at `lambda=0` requires the total source coefficient to vanish. If this isolated cross-stress channel is required to satisfy that compatibility by itself, then its period-averaged coefficient obeys `h_l[bar F]=0` for every `l>=2`. Since `h_l` is linear in `F`, the recurrence below applies to the Legendre coefficients of `bar F`.

## Theorem — no nonzero L2 solution of the isolated cancellation recurrence

The conditions `h_l[bar F]=0` for all `l>=2` imply

`f_l = ((2l+1)/(2l-3)) f_(l-2)`.

The recurrence has the explicit solutions

`f_(2k) = (4k+1) f_0`,

`f_(2k+1) = ((4k+3)/3) f_1`.

Since Legendre polynomials satisfy `||P_l||^2_(L2(-1,1))=2/(2l+1)`, Parseval requires

`sum_l 2 |f_l|^2/(2l+1) < infinity`.

The even subsequence contributes `2(4k+1)|f_0|^2` at index `2k`; the odd subsequence contributes `2(4k+3)|f_1|^2/9` at index `2k+1`. Either series diverges unless its initial coefficient is zero. Therefore `f_0=f_1=0`, and the recurrence forces every `f_l=0`. Hence the period-averaged angular amplitude `bar F=0` in `L2(-1,1)`.

## Interpretation

The rational-twist spectral gap in NS-58 is conditional on compatibility of all exact invariant modes. For this particular axisymmetric toroidal cross-stress family, its period-averaged resonant coefficient cannot vanish at every degree for any nonzero square-integrable mean angular profile. Thus this channel cannot independently satisfy all rational-twist invariant-mode compatibility conditions unless it is absent.

This is not a no-go theorem for general Navier–Stokes profiles. Other self-interaction, poloidal, non-axisymmetric, temporal and cross-channel terms can contribute to the total pressure source and may cancel this family. The result isolates a necessary cancellation burden for the candidate and motivates a complete multi-channel compatibility audit.

## Validation

Run `python3 -B research/test_ns61_axisymmetric_rational_resonance_compatibility.py`. The checker verifies the exact recurrence solution, the rational Legendre Parseval partial sums, and their quadratic growth for nonzero even/odd initial coefficients. The all-degree conclusion follows from the explicit closed forms and Parseval, not from a finite truncation.

No DSS profile, smooth finite-energy initial data or finite-time blow-up solution is constructed.

# Time-shifted inversion gives a Fourier-mode parity rule, not fixed-time parity

Date: 2026-12-07
Status: conditional exact selection rule; the required finite-order generator relation has not been extracted from the AB certificate.

## Motivation

The public profile interface permits a space-time symmetry
[
W(s+1/2,Qy)=QW(s,y)
]
together with period one in (s). This is not the same as fixed-time oddness under (y\mapsto-y). Even if a power of (Q) equals (-I), the resulting inversion is generally accompanied by a half-period time shift.

The distinction matters when applying the homogeneous pressure-resonance cancellation.

## Conditional hypothesis and derivation

Assume a homogeneous coefficient (U_j(s,x)) in a tail expansion has degree (-j) in (x), is period one in (s), and inherits
[
U_j(s+1/2,Qx)=Q U_j(s,x).
]
Suppose, for some odd positive integer (n), that (Q^n=-I). Iterating the symmetry (n) times gives
[
U_j(s+n/2,-x)=-U_j(s,x).
]
Since (n) is odd and (U_j) is period one,
[
oxed{U_j(s+1/2,-x)=-U_j(s,x).}
]
This is a space-time parity relation, not (U_j(s,-x)=-U_j(s,x)).

Write the temporal Fourier expansion, in a topology where it is legitimate,
[
U_j(s,x)=sum_{m\in\mathbb Z}e^{2\pi i m s}U_{j,m}(x).
]
Comparing Fourier coefficients in the combined parity identity yields
[
oxed{U_{j,m}(-x)=(-1)^{m+1}U_{j,m}(x).}
]
Thus spatial parity depends on temporal frequency.

## Corrected resonance selection rule

Consider a quadratic pressure source formed from modes (U_{j,m}) and (U_{k,n}):
[
F_{jk}^{m,n}
=\partial_a\partial_b\big((U_{j,m})_a(U_{k,n})_b\big).
]
Its homogeneity degree is (-(j+k+2)), and its inversion parity is ((-1)^{m+n}), because two spatial derivatives preserve inversion parity.

The decaying harmonic pressure resonance has degree (-\ell-1), with
[
\ell=j+k-1.
]
The resonant spherical projection therefore vanishes whenever
[
oxed{m+n\not\equiv j+k-1\pmod 2.}
]
It is not justified to set every resonant coefficient to zero from the combined symmetry alone.

For the time-averaged component, (m+n=0), so the resonance is excluded when (j+k) is even and is not excluded by parity when (j+k) is odd. In particular, the leading (j=k=1), (ell=1) time-averaged resonance is excluded under these conditional assumptions.

## Proof boundaries

1. The actual generator must satisfy (Q^n=-I) for an odd (n); the abstract half-period isometry field does not assert this.
2. Each homogeneous coefficient must inherit the symmetry; this requires uniqueness/validity of the asymptotic expansion.
3. Fourier expansion, coefficient comparison, spatial differentiation and spherical projection must be justified in a common function space.
4. Pressure's canonical nonlocal contribution and interior harmonic part must be tracked separately.
5. A time average cannot be substituted for a pointwise-in-time identity without controlling all nonzero temporal modes.
6. This selection rule is not a profile-existence theorem and does not prove blow-up.

## Exact finite-index check

The accompanying checker enumerates the parity condition for finite ranges of homogeneous orders and temporal frequencies. It verifies only the integer congruence, not any PDE profile or convergence hypothesis.

## Next falsifiable task

From the actual candidate's symmetry matrices, test whether an odd power equals (-I). If so, use the mode-dependent parity rule above when auditing the pressure resonances; otherwise retain the general isometry/Floquet relation without imposing inversion parity.

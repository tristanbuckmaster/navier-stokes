# All-degree angular Sobolev gain for periodic DSS pressure resolvents

Date: 2026-12-07

Status: exact linear pressure-resolvent theorem. This is a mapping estimate for the scalar pressure Poisson equation under a periodic log-radius hypothesis; it is not a nonlinear Navier–Stokes profile or a blow-up construction.

## Theorem

Let P>0, let omega_1=2 pi/P, and write a_l=2l+1 and L_l=1+l(l+1). Suppose the spherical-harmonic/log-radius source H_lm(t) is P-periodic and has zero time mean for every (l,m). For the zero-time-mean periodic solution of

    Q_lm'' - a_l Q_lm' = -H_lm,

the Fourier multipliers at omega_n=2 pi n/P, n != 0, are

    (Q_lm)_n = (H_lm)_n / (omega_n^2 + i a_l omega_n),
    (Q_lm')_n = (H_lm)_n / (a_l - i omega_n).

Use the standard spherical Sobolev norm with weight L_l^s and normalized period L2 norm. Then

    ||Q||_{L2_t H^{s+1}_S2} <= C_Q(P) ||H||_{L2_t H^s_S2},
    ||Q'||_{L2_t H^{s+1}_S2} <= C_D(P) ||H||_{L2_t H^s_S2},

where, with omega=omega_1,

    C_Q(P) = max{ 1/[omega sqrt(1+omega^2)], 1/(2 omega) },
    C_D(P) = max{ 1/sqrt(1+omega^2), 1/2 }.

These are sharp operator norms (the high-degree endpoint is a supremum approached as l tends to infinity; the l=0 endpoint is attained whenever it is the larger one).

## Proof

For each (l,m,n), Parseval reduces the squared multiplier after one angular derivative to

    L_l / [omega_n^2 (a_l^2+omega_n^2)]       for Q,
    L_l / [a_l^2+omega_n^2]                   for Q'.

For fixed l both decrease with |n|, so the worst temporal frequency is |n|=1. Put x=l(l+1)>=0, so L_l=x+1 and a_l^2=4x+1. The remaining squared factors are

    F_Q(x)=(x+1)/[omega^2(4x+1+omega^2)],
    F_D(x)=(x+1)/(4x+1+omega^2).

Their derivatives have the sign of omega^2-3, since

    d/dx [(x+1)/(4x+1+omega^2)]
      = (omega^2-3)/(4x+1+omega^2)^2.

Thus each supremum over x>=0 is the larger of its value at x=0 and its limit at infinity. Taking square roots gives C_Q and C_D. Summing over l,m,n is justified by Parseval and the uniform multiplier bound. Equality at the l=0 endpoint is realized by a degree-zero, first-time-harmonic source; the limiting high-degree endpoint is approached by a sequence of single spherical harmonics with |n|=1.

## Why this matters

The fixed-degree periodic resolvent estimate previously controlled each angular mode separately but left the infinite angular sum open. This theorem closes that linear summation gap: one full angular derivative is gained uniformly across all spherical degrees, with an explicit dependence on the log-radius period.

The estimate is not uniform as P tends to infinity, but its precise loss is important. As omega_1 tends to zero, the displayed all-degree constants satisfy C_Q(P) ~ 1/omega_1 = P/(2 pi), while C_D(P) tends to 1. Thus the all-degree one-angular-derivative gain costs only linearly in the log-radius period for Q and remains uniformly bounded for Q'. The same linear-in-P growth is consistent with the fixed-degree Q multiplier; the new result is the uniform control of the infinite angular sum after one Sobolev derivative. Nor does it prove that the nonlinear Navier–Stokes pressure source has zero temporal mean in every co-rotating spherical mode, has the required Sobolev regularity, or obeys a uniform period bound. For relative-periodic profiles, the source must first be expressed in the co-rotating frame. The global harmonic pressure component and core/boundary matching remain separate obligations.

## Exact regression

`test_dss_all_degree_angular_sobolev_resolvent.py` checks the multiplier identities, monotonicity endpoint alternatives, sharp constants and representative mode ratios using exact rational arithmetic.

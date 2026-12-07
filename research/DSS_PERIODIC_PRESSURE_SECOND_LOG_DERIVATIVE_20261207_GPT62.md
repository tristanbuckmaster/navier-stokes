# Second log-radius derivative bound for the all-degree periodic DSS pressure resolvent

Date: 2026-12-07
Task: NS-37-S2
Evidence: R1 (exact multiplier theorem under stated periodic/zero-mean hypotheses)

## Theorem

Let P>0, omega_n=2 pi n/P, a_l=2l+1, and L_l=1+l(l+1). For each spherical harmonic coefficient, let H_lm be P-periodic with zero temporal mean and let Q_lm be the unique zero-mean periodic solution of

    Q_lm'' - a_l Q_lm' = -H_lm.

For every real s, with normalized period L2 norms and the standard spherical Sobolev norm, the solution satisfies

    ||Q''||_{L2_t H^{s+1}(S2)} <= C_D(P) ||partial_t H||_{L2_t H^s(S2)},

where omega_1=2 pi/P and C_D(P)=max{1/sqrt(1+omega_1^2), 1/2}. This is the sharp operator norm. Uniformly over all periods P, the best constant is 1 (a supremum approached as P tends to infinity with ell=0 and |n|=1).

## Proof

For n != 0, the Fourier multiplier is

    Q_lmn = H_lmn / (omega_n^2 + i a_l omega_n).

Consequently

    (Q'')_lmn = -omega_n^2 H_lmn / (omega_n^2 + i a_l omega_n),

so

    |(Q'')_lmn| = |omega_n| / sqrt(a_l^2+omega_n^2) * |H_lmn|.

After taking one angular Sobolev derivative, the squared multiplier relative to |(partial_t H)_lmn| is

    L_l / (a_l^2 + omega_n^2).

For fixed P, the squared multiplier is L_l/(a_l^2+omega_n^2). As a function of x=l(l+1), its derivative has the sign of omega_n^2-3, so its supremum over x>=0 is the larger of its endpoint values 1/(1+omega_n^2) and 1/4. The expression decreases with |n|, so |n|=1 is worst. Parseval gives the stated C_D(P). Taking the supremum over P gives the period-uniform constant 1. The zero temporal mode of H is excluded by hypothesis; the zero mode of Q is fixed by normalization. The identity is first proved for finite Fourier-harmonic sums; the multiplier bound extends it by density to the stated Sobolev spaces, with Q defined as the zero-mean periodic inverse. Sharpness at fixed P is attained at ell=0 when the first endpoint dominates, and is approached as ell tends to infinity when the high-degree endpoint dominates. Uniform-in-P sharpness follows by taking ell=0 and P to infinity.

## Full log-time derivative hierarchy

The same multiplier identity gives a stronger family. For every integer k >= 0 for which the right-hand side is finite,

    ||partial_t^(k+1) Q||_{L2_t H^{s+1}(S2)}
        <= C_D(P) ||partial_t^k H||_{L2_t H^s(S2)}.

Indeed, on each nonzero temporal frequency, the ratio of the (k+1)-st derivative of Q to the k-th derivative of H is `1/sqrt(a_l^2+omega_n^2)`: the factor `|omega_n|^k` cancels after using `|omega_n^2+i a_l omega_n|=|omega_n|sqrt(a_l^2+omega_n^2)`. After the angular Sobolev weight, the squared multiplier is `L_l/(a_l^2+omega_n^2)`, as used above. The zero mode is absent by the mean-zero hypothesis. The same statement holds for every real sigma >= 0 in periodic homogeneous fractional Sobolev spaces:

    || |D_t|^sigma Q' ||_{L2_t H^{s+1}}
        <= C_D(P) || |D_t|^sigma H ||_{L2_t H^s}.

This is the fractional-time version of the existing Q-prime estimate; the Q-double-prime estimate above is its k=1 derivative form. These extensions are consequences of the same diagonal multiplier bound, not additional nonlinear Navier–Stokes estimates.

## Companion estimates and interpretation

The existing NS-37 theorem gives

    ||Q||_{L2_t H^{s+1}} <= C_Q(P)||H||_{L2_t H^s},
    ||Q'||_{L2_t H^{s+1}} <= C_D(P)||H||_{L2_t H^s},

with sharp constants. This result adds control of Q'' using one time derivative of H, with the same sharp period-dependent constant C_D(P) as the existing Q-prime estimate; moreover C_D(P) <= 1 uniformly in P. It is useful when a candidate DSS pressure source is differentiable in log-radius and one needs a differentiated pressure remainder without losing a factor proportional to the DSS period.

The estimate does not imply that the nonlinear Navier–Stokes pressure source has zero mean, belongs to H^1 in log-radius, or obeys a uniform bound along a candidate profile. For a relative-periodic profile, all coefficients must first be expressed in the co-rotating frame. The global harmonic pressure component and core/boundary matching remain separate obligations. This is a linear pressure-resolvent estimate, not a profile construction or blow-up theorem.

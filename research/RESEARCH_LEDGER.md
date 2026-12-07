

## 2026-12-05 late session — D19 resonance and vector coupling

- Derived the exact D19 plus half-period screw selection rule for the Alpöge–Buckmaster profile: m=19j, n congruent to j mod 2.
- Proved that the odd pressure mean-resonance subspace is absent through radial order k=18; the first possible mean is k=19, ell=39, |m|=38.
- Corrected the applicability of the unrestricted axisymmetric l=1/L=3 log-resonance example: its l=1 velocity tail and pressure dipole are excluded by the candidate's half-turn symmetry.
- Constructed divergence-free poloidal model modes at (a,ell,m,n)=(9,19,19,1) and (10,20,19,-1). Corrected exact Gaussian-rational differentiation gives cross source (6403/210) cos(theta) sin(theta)^38 exp(i38phi), with a positive exact projection onto (k,ell,m,n)=(19,39,38,0); the earlier stale expected polynomial was caught and replaced.
- Added exact-integer/rational checkers for both the symmetry selection rule and the vector coupling. These verify algebra only, not the actual profile coefficients or the full source sum.
- Hardened Moana admission policy to require aarch64 and .24xlarge instance suffix; dispatch remains disabled because only two physical .24xlarge endpoints are currently identified and the private X48↔X24 route/worker enrollment is unverified.


## 2026-12-05 — D19 pressure stress-multipole improvement

- Derived the divergence-free stress identity (\partial_iU_j\partial_jV_i+\partial_iV_j\partial_jU_i=\partial_i\partial_j(U_jV_i+V_jU_i)).
- Proved that at the resonant homogeneity (\lambda_1+\lambda_2=L+1), the annular harmonic projection equals a logarithmic radial factor times a stress-Hessian moment; the boundary flux terms cancel exactly between the two spheres.
- Extended the identity to opposite logarithmic-radius Fourier modes, giving a gradient-free representation of the complete D19 order-19, (L=39), (m=38), zero-frequency pressure coefficient.
- Added a separate exact-rational stress-Hessian checker, sharing the existing polynomial arithmetic helpers but using a different contraction identity from the gradient-matrix calculation. It recovers (C=6403/210) from the stress moment for the (9,10) poloidal model pair and computes the associated pressure-log coefficient (C/79=6403/16590).
- This improves the certificate-facing computation by replacing profile-gradient contractions with profile-value/stress-Hessian contractions. It does not evaluate the actual certificate coefficients or prove that the full resonant sum is nonzero.


## 2026-12-05 — D19 stress-multipole spectral truncation theorem

- Computed the Cartesian Hessian of \(H_{39,38}=z(x+iy)^{38}\) and proved the uniform bound \(\sup_{S^2}\|D^2H\|_F\leq76\sqrt{37}(37/38)^{18}\).
- Derived explicit \(O((N+1)^{-\alpha})\) angular spectral-tail and \(O((1+\xi_{M+1}^2)^{-\alpha/2})\) log-periodic Fourier-tail bounds for the ordered stress-multipole coefficient.
- Combined the bounds over all 20 ordered radial splits \(a+b=19\) to obtain a finite approximation plus certified tail \(E_{N,M}\).
- Established the exact nonvanishing criterion \(|\mathcal R_{N,M}|>E_{N,M}\Rightarrow\mathcal R_{39,38}^{(0)}\neq0\).
- Added an exact-integer checker for the Hessian constant. The theorem is conditional on profile-coefficient Sobolev norms; those norms and the finite truncated coefficient remain to be extracted from the certificate.


## 2026-12-06 — D19 bilinear high-high spectral-tail refinement

- Proved that every Cartesian component of the D19 stress kernel \(\partial_i\partial_j\overline H_{39,38}\) is a spherical harmonic of degree 37.
- Used the Gaunt triangle rule to show that a mode above angular cutoff \(N\) can only couple to a partner above \(N-37\). This yields a two-sided angular error with factors \((N+1)^{-\alpha}(N-36)^{-\beta}+(N-36)^{-\alpha}(N+1)^{-\beta}\).
- Used opposite-frequency pairing in the stationary stress coefficient to show that both factors are high whenever either frequency is omitted. Weighted Cauchy--Schwarz yields the time-tail factor \((1+\xi_{M+1}^2)^{-(\alpha+\beta)/2}\).
- With equal regularity on both factors, the angular and Fourier tails improve from \(O(N^{-\alpha})\), \(O(M^{-\alpha})\) to \(O(N^{-2\alpha})\), \(O(M^{-2\alpha})\), respectively. The symmetric Fourier improvement requires certified time Sobolev bounds on both paired factors; the previous one-sided estimate remains available otherwise.
- Added an exact-rational checker and nine regression tests for the degree-37 cutoff shift, sharp triangle-rule boundary, symmetric frequency pairing, and weighted Cauchy factors.

**Classification:** exact conditional refinement of the infinite-tail error budget. It does not supply the missing profile norms, finite interval sum, complete resonance sign, or any blow-up conclusion.

Companion files: \`DSS_D19_BILINEAR_HIGH_HIGH_SPECTRAL_TAIL_20261206.md\`, \`check_dss_d19_bilinear_high_high_tail.py\`, and \`test_dss_d19_bilinear_high_high_tail.py\`.


## 2026-12-06 — D19 radial-pair symmetry reduction

- Used symmetry of the Hessian kernel and the full symmetric Fourier sum to prove \(B_{b,a,-n}=B_{a,b,n}\).
- Reduced the order-19 resonant stress coefficient from twenty ordered radial-split contractions to ten unordered pairs with an exact factor of two.
- Recorded the even-order diagonal rule so that a central pair is never doubled.
- Recorded real-source conjugacy of target harmonics \(M=\pm38\); only one target sign needs an independent nonvanishing certificate.
- Added a Gaussian-rational checker for \(1\le k\le19\), three symmetric Fourier bands, and a nonsymmetric-kernel counterexample.
- This is a bookkeeping reduction only. All profile coefficient fields, angular/time modes, vector sectors, spectral tails, and the actual resonance sign remain to be certified.


## 2026-12-06 — full-vector D19 divergence-free angular sharpness

- Constructed D19/Floquet-compatible real harmonic seeds of degrees 39 and 2 and their exact divergence-free poloidal fields at radial orders 9 and 10.
- Decomposed Cartesian components into degrees (40,38) and (3,1).
- Verified the degree-40-by-degree-3 stress-Hessian interaction is nonzero and the degree-40-by-degree-1 interaction vanishes.
- Independently evaluated all four component-pair contractions. The complete vector contraction is nonzero, and the entire omitted high tail paired with the full second field equals the nonzero degree-3 partner term.
- This proves the uniform angular shift 37 cannot be narrowed to 36 using only D19/Floquet symmetry and incompressibility. It remains a model witness, not an actual-profile coefficient or blow-up proof.


## 2026-12-06 — quantitative DSS fixed-shell vorticity floor

- Used g=div(W tensor W) to move derivatives onto the off-support Leray kernel in the interior/exterior regions; the middle region is controlled after scaling in C^alpha. This removes the generic logarithmic loss and gives the projected nonlinear tail O(r^-3).
- Fixed the canonical pressure gauge by integrating the harmonic pressure difference over an arbitrary finite profile-time interval and applying Liouville to the resulting decaying entire harmonic field.
- Integrated the characteristic equation to obtain W=r^-1 F+O(r^-3). A log-cylinder C1 interpolation, using only j=0,1,2 spatial bounds, gives |E|+|grad E|=O(r^-3).
- Imported Barker--Prange Corollary 1.1 for the exact identity-periodic DSS profile to obtain Gamma_BP >= S/exp(exp(M^1025)). Combined it with half-period moment conversion, |F|<=C_W, and the Hodge/Fourier spectral gap Gamma_omega >= (4/3) Gamma_2 to obtain Gamma_omega >= 8S/(3 C_W exp(exp(M^1025))).
- Derived a parameter-explicit fixed-shell radius and local shrinking-shell lower bounds for vorticity on every critical pair 2/p+3/q=2.
- Added a 10-test exact-rational/algebraic/scaling regression; it passes in normal, -O, and -OO Python modes. git diff --check passes.
- Classification: conditional analytic corollary only. The actual profile certificate, exact profile symmetries, certified constants, and independent audit of the imported theorem hypotheses remain outstanding. No blow-up theorem is claimed.


## 2026-12-06 — quantitative logarithmic critical-vorticity divergence

- From the D19 fixed-shell estimate, used finite-measure Holder on the shrinking parabolic shell to obtain the full critical-line lower bound ||omega||_Lq(E_t) >= c_q (T-t)^(-1+3/(2q)).
- Used 2/p+3/q=2 to verify p(1-3/(2q))=1, then integrated the tau^-1 lower bound to obtain the explicit logarithmic divergence coefficient c_q^p.
- The statement includes the BKM endpoint (1,infinity), enstrophy endpoint (4,2), and (2,3); global-space norms dominate the shell norms.
- Added a 9-test rational/exponent/log-integration regression. Classification remains conditional on the exact profile and tracked solution.


## 2026-12-07 — NS-07-S22 Theorem 1.1 tracking dependency audit

- Audited Alpoge–Buckmaster Theorem 1.1, equation (1.6): the paper's physical gradient-error estimate is ||grad_x(u-u_*)||_2 <= C tau^(kappa-1/4), with 0<kappa<1/4.
- Under u-u_* = tau^(-1/2)(U-W)(s,x/sqrt(tau)), the exact Jacobian/gradient scaling is ||grad_x(u-u_*)||_2 = tau^(-1/4)||grad_y(U-W)||_2. Hence ||grad_y(U-W)||_2 <= C tau^kappa = C exp(-kappa*s).
- This closes the qualitative tracking dependency used by NS-07-S21, conditionally on the exact DSS profile. Theorem 1.1 also supplies smooth finite-energy initial data and physical-time blow-up once the profile exists.
- The public Lean development does not encode the full quantitative rate; exact profile existence and the missing Appendix B certificate remain the decisive proof gate.
- Validation: `check_ns07_s22_theorem11_tracking.py` passes in normal, `-O`, and `-OO` modes. It checks exponent bookkeeping only.
- Evidence: R2 source/scale dependency audit; no independent proof of Theorem 1.1, certificate, or unconditional blow-up.

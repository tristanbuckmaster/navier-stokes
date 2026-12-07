# NS-PNP-S3: real D19 and screw symmetry do not prevent finite-model cancellation

**Date:** 2026-12-07 UTC. **Task:** NS-PNP-S3.  
**Dependency base:** 43ebc1bc1d175b7d878042f246c1e863b144a310.  
**Publication base:** c115776f148d1fdfd4fb4b89a4a1b6660830ec61.  
**Evidence:** R1 finite model identities; R2 independent exact algebraic checks.  
**Scope:** real, divergence-free homogeneous fields on r>0 with an independent
periodic phase. No finite-energy initial data, actual profile, PDE solution,
or Navier–Stokes blow-up is constructed.

## Result

The complex cancellation in NS-PNP-S2 [1] persists after imposing real-valued
fields, D19 equivariance, and the half-period screw selection. The real model
has **24 typed Fourier modes and 16 unordered pairs** contributing to its
radial-order-19, degree-39, m=38, phase-frequency-zero source coefficient.

Let the six real amplitude parameters be
\(x_P,x_T,y_{P20},y_{T20},y_{P21},y_{T21}\). Define
\[
Q=\frac{6403}{210}x_Py_{P20}-60040x_Ty_{T20}
  -20828x_Py_{T21}+\frac{4203484}{231}x_Ty_{P21}.
\]
The complex coefficient multiplying the positive-m target harmonic is
\[
C_+(\sigma)=iQ\cos^2\sigma.
\]
Its phase mean is \(iQ/2\), and its n=2 and n=-2 coefficients are both \(iQ/4\).
The mean coefficient of the real sine target is \(-Q\).

For unit amplitude parameters,
\[
Q=-\frac{6890467}{110},\qquad
\langle C_+\rangle_\sigma=-\frac{6890467}{220}i,
\qquad
\text{mean real sine coefficient}=\frac{6890467}{110}.
\]
Yet the strictly positive parameter choice
\[
x_P=x_T=y_{T20}=y_{T21}=1,\qquad
y_{P20}=\frac{663600}{337},\qquad
y_{P21}=\frac{29337}{25631}
\]
gives \(Q=0\). All 24 Fourier amplitudes remain nonzero. The entire target
channel vanishes for every phase, including n=-2, 0, 2. Other angular or
radial source channels can survive.

This is a finite-model counterexample to inferring target noncancellation
from the individual nonzero pair couplings, reality, and these symmetries.
It says nothing about whether an actual candidate satisfying its profile
equations has this cancellation.

## 1. Fields and reality

Use the P/T fields from [1], with
\[
H_{19}=(x+iy)^{19},\quad H_{20}=z(x+iy)^{19},\quad
H_{21}=(x^2+y^2-40z^2)(x+iy)^{19}.
\]
For radial order a, set \(\lambda=1+2a\),
\(c=(2-\lambda)/[\ell(\ell+1)]\), \(d=1-c\ell\), and
\[
B_{P,\ell,+}^{(a)}
=c r^{1-\lambda-\ell}\nabla H_\ell+
 d r^{-1-\lambda-\ell}H_\ell\,\mathbf x,\qquad
B_{T,\ell,+}^{(a)}
=r^{-\lambda-\ell}\mathbf x\times\nabla H_\ell.
\]
Define \(B_{F,\ell,-}^{(a)}=\overline{B_{F,\ell,+}^{(a)}}\).
These fields are divergence-free by the checked identities in [1].
The six family/radial/degree triples are P/T at (a,l)=(9,19),
(10,20), and (10,21).

Set \(q_{19}=q_{21}=1\), \(q_{20}=i\), and form
\[
U(\mathbf x,\sigma)
 =\cos\sigma\sum_j A_j
   \left(q_{\ell_j}B_{j,+}(\mathbf x)
        +\overline{q_{\ell_j}}B_{j,-}(\mathbf x)\right).
\]
The amplitudes \(A_j\) are real. Hence U is real. The phase \(\sigma\) is an
**independent parameter held fixed in spatial differentiation**; it is not
a logarithm of radius, and no profile evolution equation is assumed.

Expanding cos(sigma), the (m=19,n=1) and (m=19,n=-1) amplitudes are both
\(q_\ell A_j/2\). The two m=-19 amplitudes are their conjugates.
Six triples times two azimuthal signs times two phase signs give 24 modes.
The exact reality identity is
\[
a_{F,a,\ell,-m,-n}=\overline{a_{F,a,\ell,m,n}}.
\]

## 2. D19 and screw covariance

Let \(R_\alpha\) rotate about the z-axis and let
\(S=\operatorname{diag}(1,-1,-1)\) be the half-turn about the x-axis.
All these rotations are proper, so the cross product defining T transforms
as a vector without an extra orientation sign.

The solid-harmonic identities and their vector consequences are
\[
H_{\ell,+}(R_\alpha\mathbf x)=e^{19i\alpha}H_{\ell,+}(\mathbf x),
\qquad
B_{j,+}(R_\alpha\mathbf x)=e^{19i\alpha}R_\alpha B_{j,+}(\mathbf x),
\]
\[
H_{\ell,+}(S\mathbf x)=h_\ell\overline{H_{\ell,+}(\mathbf x)},
\qquad
B_{j,+}(S\mathbf x)=h_\ell S B_{j,-}(\mathbf x),
\qquad
h_\ell=(-1)^{\ell+19}.
\]
Thus h is +1 for degrees 19 and 21, and -1 for degree 20.
Our phases satisfy \(h_\ell q_\ell=\overline{q_\ell}\). Consequently,
\[
U(R_{2\pi/19}\mathbf x,\sigma)=R_{2\pi/19}U(\mathbf x,\sigma),
\qquad
U(S\mathbf x,\sigma)=S U(\mathbf x,\sigma).
\]
These generators establish D19 equivariance.

The screw relation is
\[
U(R_{\pi/19}\mathbf x,\sigma+\pi)
 =R_{\pi/19}U(\mathbf x,\sigma).
\]
Each positive or negative m basis field gains -1 under the spatial angle
pi/19, and cos(sigma) gains -1 under the phase half-turn. Equivalently,
every mode satisfies \(m\in19\mathbb Z\) and \(n+m/19\in2\mathbb Z\).

The checker independently expands the full three-variable polynomials
\((x+iy)^{19}\), \(z(x+iy)^{19}\), and
\((x^2+y^2-40z^2)(x+iy)^{19}\). For all six vector fields it checks both
the displayed half-turn covariance and
\[
(x\partial_y-y\partial_x)B_{j,+}-J_zB_{j,+}=19iB_{j,+},
\qquad J_z(v_x,v_y,v_z)=(-v_y,v_x,0).
\]
The generator identity integrates to the rotation relation. Radial factors
are invariant under these rotations, so checking the polynomial expressions
at r=1 establishes the same covariance on r>0. This does not rely on
floating-point samples of a nineteenth root of unity.

The inventory checker additionally verifies every exact conjugate and
half-turn coefficient pairing. In particular, a real degree-20 amplitude
instead of the required imaginary phase fails half-turn covariance even
when the Fourier reality condition still holds.

## 3. Complete coefficient and normalization

Use the scalar source \(+\operatorname{tr}((\nabla U)^2)\), corresponding
to \(-\Delta p\). One unordered pair contributes
\(2\operatorname{tr}(G_aG_b)\). That factor is already present in all eight
P/T couplings derived independently in [1]; it must not be added again.

Only radial orders 9 and 10 sum to 19. For m=38 both factors must have m=19.
For n=0 their phase frequencies must be opposite. The candidate set is
therefore \(2\cdot4\cdot2=16\) unordered typed pairs. All are included,
including eight rows with zero target coupling. The conjugate m=-19 modes
supply the real field's negative-m target coefficient; they do not enter
the positive-m pair sum.

The degree-20 phase factor i converts the two real P-P/T-T couplings in [1]
to imaginary couplings; the degree-21 mixed couplings were already imaginary.
Thus their full sum at fixed phase is exactly \(iQ\cos^2\sigma\).
The independent phase expansion
\[
\cos^2\sigma=\frac12+\frac14 e^{2i\sigma}+\frac14 e^{-2i\sigma}
\]
accounts for the mean and the two nonzero-frequency coefficients.

The target angular convention is
\[
Y_+(\vartheta,\phi)
 =\cos\vartheta\,\sin^{38}\vartheta\,e^{38i\phi}.
\]
The complex positive-m source is \(C_+Y_+\); its conjugate is added in the
real field. For a purely imaginary coefficient,
\[
C_+Y_++\overline{C_+Y_+}
 =-2\operatorname{Im}(C_+)\cos\vartheta\,
   \sin^{38}\vartheta\,\sin(38\phi).
\]
The mean real sine coefficient is therefore -Q. Equivalently, the complex
target norm has azimuthal factor 2pi, whereas the real sine norm has factor
pi. This accounts for the factor two without changing the pair convention.

The new checker assembles the positive-m order-9 and order-10 Cartesian
gradient matrices for each phase frequency **before** forming the source
and projecting. This route does not read the pair coupling table.
Its n=-2, 0, 2 projections agree with the complete-pair computation and
the displayed formula. The underlying eight couplings are also rechecked
through the independent spherical-gradient route from [1].

## 4. Reproduction and boundary of the result

~~~sh
python3 -B research/test_d19_real_screw_model.py -v
python3 -B research/check_d19_real_screw_model.py
~~~

Eight focused tests pass in 0.560 seconds in the local review environment.
They cover full Cartesian symmetries, complete inventories, reality versus
half-turn phases, conjugate errors, invalid basis identities, missing
zero-coupling rows, a separate rational amplitude check, and evidence flags.
The generated report is d19_real_screw_model_20261207.json.

Both amplitude cases pass the NS-PNP-S1 finite-coverage sidecar [2] and the
D19 arithmetic pack [3] with example-only-computed status. Their content
digests bind only these synthetic artifacts. The finite model has no
unlisted model modes; this is not a bound on omitted actual-profile modes.

The fields have radial homogeneities r^-19 and r^-21 and are singular at
the origin. No finite-energy reconstruction, profile evolution, viscous
balance, stability, actual candidate coefficients or PDE tail bound is
established. Reality and symmetry flags are true only for this explicit
finite model. Finite-energy, actual-profile, PDE-solution and blow-up
flags remain false. No P=NP statement is assumed or obtained.

## Pinned source dependencies

All paths are in MatthewUtzig/navier-stokes at
43ebc1bc1d175b7d878042f246c1e863b144a310.

1. research/check_d19_complete_typed_model.py, Git blob
   ef585abe334f6db45476b726e273878669aed0ce, source SHA-256
   d5f09824f4fa5ca6a15abcaa76a73d04c043594bfb898fea3dae0898cd29e9ff.
   Proof: research/NS-PNP-S2_COMPLETE_TYPED_D19_MODEL_CANCELLATION_20261207.md.
   Merged in PR #1521 at 278b2f612164277e8174ce874b438b3506ea20b7.
2. research/check_d19_finite_inventory.py, Git blob
   feb3a2ca91ad451094cd9330132c7398563c8fe9, merged in PR #1514.
3. moana-kernel/packs/navier_stokes/d19_order19_resonance/verify.py,
   Git blob 8e8fbbcfba3abe1b544024ed45b90c36e2e9db6b.

Source tree:
https://github.com/MatthewUtzig/navier-stokes/tree/43ebc1bc1d175b7d878042f246c1e863b144a310/research


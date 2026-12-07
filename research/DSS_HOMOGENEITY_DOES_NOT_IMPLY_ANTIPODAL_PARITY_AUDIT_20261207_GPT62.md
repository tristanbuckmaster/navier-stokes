# Audit correction: homogeneity does not imply antipodal parity of a DSS velocity tail

Date: 2026-12-07
Classification: counterexample to a parity inference in the pressure-dipole cancellation argument; does not decide the blow-up problem.

## Finding

The note `DSS_PRESSURE_DIPOLE_ANGULAR_CUTOFF_IDENTITY_20261207_GPT62.md` correctly proves that an even angular stress (A(-\omega)=A(\omega)) has zero leading dipole cutoff functional. Its Navier–Stokes application then states that homogeneity of degree (-1) gives (V(-\omega)=-V(\omega)), hence (V\otimes V) is even.

That inference is false. Positive homogeneity only says (U(r\omega)=r^{-1}V(\omega)) for (r>0); it imposes no antipodal parity on (V). Divergence-free homogeneous degree-(-1) fields need not have a fixed even or odd parity, and sums of even- and odd-parity fields give a stress that is not antipodally even.

## Explicit smooth-away-from-origin counterexample

Let (a=e_1), (b=e_2), and define
[
U_e(x)=\nabla\times\left(a\times\frac{x}{|x|}\right)
=\frac1r\left(a+\omega(a\cdot\omega)\right),
]
[
U_o(x)=\nabla\times\left(a\,(b\cdot\omega)^2\right)
=\frac1r\left(2\omega_2(e_2-\omega_2\omega)\right)\times a,
\qquad \omega=x/r.
]
Both are divergence-free because they are curls, smooth on \(\mathbb R^3\setminus\{0\}\), and homogeneous of degree (-1). The first is even under (x\mapsto-x); the second is odd. Therefore (U=U_e+U_o) is homogeneous and divergence-free but has no fixed antipodal parity.

At \(\omega=(3/5,4/5,0)\),
[
V_e=(34/25,12/25,0),\qquad
V_o=(0,0,-72/125).
]
Thus
[
V(\omega)\otimes V(\omega)-V(-\omega)\otimes V(-\omega)
=2(V_e\otimes V_o+V_o\otimes V_e)\ne0.
]
So (A=V\otimes V) is not necessarily even, and the previous automatic cancellation conclusion does not follow from homogeneity and incompressibility alone.

## What remains valid

1. The angular cutoff identity itself remains valid for symmetric bounded (A).
2. Exact cancellation remains valid when antipodal evenness of the full leading stress is separately established.
3. For a pure parity velocity (even or odd), (V\otimes V) is even and the leading dipole term cancels.
4. For a general DSS profile, the odd component of the angular stress must be retained and its explicit angular functional evaluated. Rotating/Floquet phase dependence and cross terms cannot be dropped.

## Required repair

Replace the claim “homogeneity gives (V(-\omega)=-V(\omega))” with an explicit hypothesis or a theorem deriving parity from the actual candidate-profile construction. Until then, the general leading tail dipole cancellation is unresolved. The exact functional should be applied to the full stress, including mixed-parity and all profile components.

## Reproducibility

Run `python3 research/check_dss_homogeneity_parity_counterexample_20261207.py`. The checker uses exact rational arithmetic at a rational point on the sphere and verifies both divergence-free curl constructions' parity formulas and the nonzero stress defect.

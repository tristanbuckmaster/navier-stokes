

## Follow-on algebraic result

The mixed \(l=1+l=2\) axisymmetric example now has an explicit pressure solution
\[
Q=-\tfrac1{10}P_0-\tfrac13P_1+\tfrac5{14}P_2+\tfrac3{10}P_3+\tfrac8{105}P_4.
\]
For amplitude \(\lambda A\) and general viscosity,
\[
c_2(\lambda)=\frac{2\pi}{315}\lambda^2(840\nu-131\lambda).
\]
The exact-rational checker uses the normalized case \(\nu=1\).
Thus the cubic radial-mass coefficient changes sign. This rules out any universal sign claim based only on the divergence-free homogeneous leading-field condition. The exact-rational checker now verifies the angular pressure equation, dipole coefficient, and this sign change.


## Energy-tail diagnostic

Connected the \(c_2\) expansion to the previously established renormalized energy identity. When \(4\nu D=\int_0^\infty(m-m_\infty)\,dr\) applies, the tail obeys
\[
\int_R^\infty(m-m_\infty)\,dr=2c_2/R+o(R^{-1}).
\]
This gives a finite-cutoff estimator \(R[4\nu D-\int_0^R(m-m_\infty)\,dr]\to2c_2\), useful for checking numerical profile tails.


A second exact angular example uses \(A_r=P_2(z)\), \(A_T=(z/2)(e_3-z\theta)\). It is odd under inversion, has \(b=0\), and gives \(c_2(\lambda)=(\pi/7)\lambda^2(28\nu-\lambda)\). Thus sign-indefiniteness persists even with zero pressure dipole and odd parity. The checker verifies this example in the normalized \(\nu=1\) case.


The dipole formula also yields the simple enclosure \(|b|\le(2\pi)^{-1}\int_{\mathbb S^2}|A|^2\,d\theta\). The note records the odd-parity vanishing condition and the checker tests the bound on the mixed-mode example.

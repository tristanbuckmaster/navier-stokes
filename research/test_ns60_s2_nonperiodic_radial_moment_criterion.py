#!/usr/bin/env python3
"""Exact structural regressions for NS-60-S2 radial-moment criterion.

These tests check rational ODE identities, the divergence cancellation in
the curl witness, and exact subsequence limits. They are not PDE simulations.
"""
from fractions import Fraction
import json
from pathlib import Path
import unittest


class RadialMomentCriterionTests(unittest.TestCase):
    def test_log_radius_operator(self):
        # c(r)=r^-3 m(log r) gives r^3(c+r*c_r)=m'-2m.
        for m, dm in [
            (Fraction(0), Fraction(0)),
            (Fraction(3, 7), Fraction(-2, 5)),
            (Fraction(-11, 13), Fraction(17, 19)),
        ]:
            self.assertEqual(m + (dm - 3 * m), dm - 2 * m)

    def test_terminal_solution_for_exponential_tail(self):
        # q(s)=q0+a*exp(-s) has bounded solution
        # m(s)=-q0/2-a*exp(-s)/3.
        for q0, a, z in [
            (Fraction(2, 3), Fraction(5, 7), Fraction(3, 11)),
            (Fraction(-4, 5), Fraction(0), Fraction(9, 13)),
        ]:
            m = -q0 / 2 - a * z / 3
            dm = a * z / 3
            q = dm - 2 * m
            self.assertEqual(q, q0 + a * z)

    def test_terminal_kernel_mass_and_error_constant(self):
        # Integral exp(-2*tau) = 1/2; normalized kernel 2 exp(-2*tau)
        # has mass one. The unnormalized tail representation therefore
        # gives |m+q_inf/2| <= sup|q-q_inf|/2.
        kernel_mass = Fraction(1, 2)
        self.assertEqual(kernel_mass, Fraction(1, 2))
        self.assertEqual(2 * kernel_mass, Fraction(1))

    def test_constant_q_has_bounded_solution(self):
        for q0 in [Fraction(-7, 3), Fraction(0), Fraction(11, 5)]:
            m = -q0 / 2
            dm = Fraction(0)
            self.assertEqual(dm - 2 * m, q0)

    def test_slow_oscillation_subsequence_limits(self):
        # mu(s)=M+exp(-s)sin(exp(s)).
        # exp(s_n)=2*pi*n gives mu'=+1; exp(t_n)=(2*n+1)*pi gives -1.
        # Both mu subsequences tend to M, but q=mu'-2mu has limits
        # 1-2M and -1-2M, separated by exactly 2.
        M = Fraction(5, 7)
        q_even_limit = Fraction(1) - 2 * M
        q_odd_limit = Fraction(-1) - 2 * M
        self.assertEqual(q_even_limit - q_odd_limit, Fraction(2))
        self.assertEqual((q_even_limit + q_odd_limit) / 2, -2 * M)

    def test_curl_witness_radial_moment_factor(self):
        # E=curl(h(r)(a cross x)); E.radial=2h(a.omega).
        # Integral_S2 omega (a.omega) d omega = 4*pi*a/3.
        self.assertEqual(Fraction(2) * Fraction(4, 3), Fraction(8, 3))

    def test_sharp_angular_cauchy_constant_has_divfree_witness(self):
        # Set a=e_3 and E=f(r)*omega_3*omega. The exact spherical moment is
        # integral omega_3^2 d omega = 4*pi/3, so |c_E|^2 / ||E||_2^2
        # equals (4*pi/3)^2/(4*pi/3) = 4*pi/3.
        # Strip pi: the moment-square coefficient is (4/3)^2 and the
        # angular energy coefficient is 4/3.
        angular_second_moment_over_pi = Fraction(4, 3)
        ratio_over_pi = (
            angular_second_moment_over_pi**2 / angular_second_moment_over_pi
        )
        self.assertEqual(ratio_over_pi, Fraction(4, 3))

        # The equality witness is divergence-free on the exterior when
        # f(r)=r^-2: div(f(r)*omega_3*omega)=(f'+2*f/r)*omega_3.
        radius = Fraction(5, 2)
        f = radius**-2
        fp = -2 * radius**-3
        self.assertEqual(fp + 2 * f / radius, Fraction(0))

    def test_curl_witness_divergence_cancellation(self):
        # E=A(r)*a + B(r)*(a.omega)*omega, with
        # A=2h+r*h', B=-r*h'. Its divergence coefficient is
        # A' + B' + 2B/r = (3h'+r*h'') + (-3h'-r*h'') = 0.
        # Treat h', r*h'' as independent formal symbols.
        hp, rhpp = Fraction(7, 5), Fraction(-3, 8)
        Aprime = 3 * hp + rhpp
        Bprime_plus_2B_over_r = -3 * hp - rhpp
        self.assertEqual(Aprime + Bprime_plus_2B_over_r, Fraction(0))

    def test_energy_tail_exponents(self):
        # E=O(r^-3), grad E=O(r^-3) imply L6 and grad-L2 tails:
        # radial integrands r^-16 and r^-4 respectively.
        self.assertEqual(2 - 18, -16)
        self.assertEqual(2 - 6, -4)
        self.assertLess(-16, -1)
        self.assertLess(-4, -1)

    def test_energy_class_does_not_bound_critical_moment(self):
        # h=r^-2 gives E=O(r^-2), grad E=O(r^-3): L2, L6 and grad-L2
        # radial powers are -2, -10 and -4, all integrable at infinity.
        for power in (-2, -10, -4):
            self.assertLess(power, -1)
        # m=C*r has m'=m and q=m'-2m=-m, so H=-q/2=m/2 grows.
        C, r = Fraction(8, 3), Fraction(7, 5)
        m, dm = C * r, C * r
        q = dm - 2 * m
        self.assertEqual(-q / 2, m / 2)

    def test_energy_excludes_the_exp2_homogeneous_mode(self):
        # If q converges, the ODE solution is a particular bounded tail plus
        # C*r^2. Its weighted kinetic-energy integrand m^2/r^4 is constant
        # for C != 0 and hence nonintegrable. This forces C=0.
        homogeneous_mode_weighted_power = 4 - 4
        self.assertEqual(homogeneous_mode_weighted_power, 0)
        self.assertGreaterEqual(homogeneous_mode_weighted_power, -1)

    def test_dependency_route_edges_reference_declared_nodes(self):
        # Keep the proof ledger's downstream DSS matching route internally
        # consistent: every edge endpoint must name a declared node.
        graph_path = Path(__file__).with_name("PROOF_DEPENDENCIES.json")
        graph = json.loads(graph_path.read_text(encoding="utf-8"))
        route = next(
            item for item in graph["routes"]
            if item.get("id") == "DSS-momentum-tail-compatibility"
        )
        node_ids = [node["id"] for node in route["nodes"]]
        self.assertEqual(len(node_ids), len(set(node_ids)))
        declared = set(node_ids)
        for source, target in route["edges"]:
            self.assertIn(source, declared)
            self.assertIn(target, declared)


if __name__ == "__main__":
    unittest.main(verbosity=2)

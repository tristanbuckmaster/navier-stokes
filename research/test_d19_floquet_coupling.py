#!/usr/bin/env python3
"""Independent Cartesian derivatives and adversarial coupling-replay tests."""
import copy
from fractions import Fraction as Q
from math import comb
import unittest
from unittest.mock import patch

import d19_floquet_coupling as replay
import check_d19_finite_inventory as coverage


# Independent sparse Cartesian algebra in w=x+iy, v=x-iy, z.  No spherical
# derivative or integration function from the implementation is used here.
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))
I = (Q(0), Q(1))


def ca(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cs(a, b):
    return (a[0] * b, a[1] * b)


def pa(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = ca(out.get(key, ZERO), value)
    return {k: v for k, v in out.items() if v != ZERO}


def ps(a, c):
    return {k: v for k, value in a.items() if (v := cm(value, c)) != ZERO}


def pm(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(x + y for x, y in zip(ka, kb))
            out[key] = ca(out.get(key, ZERO), cm(va, vb))
    return {k: v for k, v in out.items() if v != ZERO}


def pd(a, axis):
    out = {}
    for key, value in a.items():
        if key[axis]:
            dest = list(key)
            dest[axis] -= 1
            out[tuple(dest)] = cs(value, key[axis])
    return out


def dx(a, axis):
    if axis == 0:
        return pa(pd(a, 0), pd(a, 1))
    if axis == 1:
        return ps(pa(pd(a, 0), ps(pd(a, 1), (Q(-1), Q(0)))), I)
    return pd(a, 2)


X = [{(1, 0, 0): (Q(1, 2), Q(0)), (0, 1, 0): (Q(1, 2), Q(0))},
     {(1, 0, 0): (Q(0), Q(-1, 2)), (0, 1, 0): (Q(0), Q(1, 2))},
     {(0, 0, 1): ONE}]
R2 = {(1, 1, 0): ONE, (0, 0, 2): ONE}


def cartesian_gradient(family, ell, radial, n, kappa):
    if ell == 19:
        harmonic = {(19, 0, 0): ONE}
    elif ell == 20:
        harmonic = {(19, 0, 1): ONE}
    elif ell == 21:
        harmonic = {(20, 1, 0): ONE, (19, 0, 2): (Q(-40), Q(0))}
    else:
        raise ValueError("independent reference only supports the three examples")
    lam = (Q(1 + 2 * radial), -kappa * n)
    dh = [dx(harmonic, axis) for axis in range(3)]
    if family == "poloidal":
        tangent = cs(ca((Q(2), Q(0)), cs(lam, -1)), Q(1, ell * (ell + 1)))
        normal = ca(ONE, cs(tangent, -ell))
        vector = [pa(ps(pm(x, harmonic), normal), ps(pm(R2, h), tangent))
                  for x, h in zip(X, dh)]
        exponent = ca(lam, (Q(ell + 1), Q(0)))
    else:
        vector = [pa(pm(X[(i + 1) % 3], dh[(i + 2) % 3]),
                     ps(pm(X[(i + 2) % 3], dh[(i + 1) % 3]), (Q(-1), Q(0))))
                  for i in range(3)]
        exponent = ca(lam, (Q(ell), Q(0)))
    # If U=r^-p V, its gradient at r=1 is d_j V_i - p*x_j*V_i.
    return [[pa(dx(vector[i], j), ps(pm(X[j], vector[i]), cs(exponent, -1)))
             for j in range(3)] for i in range(3)]


def sphere_integral_over_2pi(poly):
    total = ZERO
    for (w, v, z), coefficient in poly.items():
        if w == v and z % 2 == 0:
            # Integrate c^z*(1-c^2)^w by the binomial theorem.
            moment = sum((Q(2 * (-1) ** j * comb(w, j), z + 2 * j + 1)
                          for j in range(w + 1)), Q(0))
            total = ca(total, cs(coefficient, moment))
    return total


def cartesian_coupling(family_a, family_b, ell_b, kappa):
    a = cartesian_gradient(family_a, 19, 9, 1, kappa)
    b = cartesian_gradient(family_b, ell_b, 10, -1, kappa)
    source = {}
    for i in range(3):
        for j in range(3):
            source = pa(source, ps(pm(a[i][j], b[j][i]), (Q(2), Q(0))))
    numerator = sphere_integral_over_2pi(pm(source, {(0, 38, 1): ONE}))
    denominator = sphere_integral_over_2pi({(38, 38, 2): ONE})[0]
    return cs(numerator, 1 / denominator)


def mode(name, radial, ell, m, n, family="poloidal"):
    return {"mode_id": name, "family": family, "radial_order": radial,
            "ell": ell, "m": m, "n": n,
            "amplitude": {"real": "1", "imag": "0"}}


def rebind(inventory, certificate, binding):
    binding["inventory_sha256"] = coverage.canonical_sha256(inventory)
    binding["certificate_sha256"] = coverage.canonical_sha256(certificate)


def fixture(kappa="1"):
    certificate = replay._aggregate_verifier().example_certificate()
    modes = [mode("a", 9, 19, 19, 1), mode("b", 10, 20, 19, -1)]
    inventory = {"schema_version": coverage.INVENTORY_SCHEMA,
                 "target": dict(coverage.TARGET), "basis_convention": replay.BASIS,
                 "modes": modes}
    value = replay.coupling(*modes, Q(kappa))
    row = certificate["pair_contributions"][0]
    row["coupling"] = replay.gaussian_text(value)
    binding = {"schema_version": coverage.BINDING_SCHEMA,
               "inventory_sha256": "", "certificate_sha256": "",
               "pairs": [{"pair_id": row["pair_id"],
                          "mode_a_id": "a", "mode_b_id": "b"}]}
    rebind(inventory, certificate, binding)
    return inventory, certificate, binding


class FloquetCouplingTests(unittest.TestCase):
    def test_closed_polynomials_against_independent_cartesian_gradients(self):
        for kappa in map(Q, (0, 1, 2, 3, 4)):
            examples = [
                ("poloidal", "poloidal", 20,
                 (Q(6403, 210) + Q(1561, 210) * kappa ** 2, -Q(267, 35) * kappa)),
                ("toroidal", "toroidal", 20, (Q(-60040), Q(0))),
                ("poloidal", "toroidal", 21, (Q(5740) * kappa, Q(-20828))),
            ]
            for first, second, ell, expected in examples:
                with self.subTest(kappa=kappa, families=(first, second)):
                    left = mode("a", 9, 19, 19, 1, first)
                    right = mode("b", 10, ell, 19, -1, second)
                    self.assertEqual(replay.coupling(left, right, kappa), expected)
                    self.assertEqual(cartesian_coupling(first, second, ell, kappa), expected)

    def test_nonintegral_frequency_and_orientation(self):
        left, right = fixture()[0]["modes"]
        kappa = Q(1, 3)
        expected = (Q(6403, 210) + Q(1561, 210) / 9, -Q(89, 35))
        self.assertEqual(replay.coupling(left, right, kappa), expected)
        self.assertEqual(replay.coupling(right, left, kappa), expected)

    def test_radial_fourier_derivative_is_required_for_solenoidality(self):
        # Old real tangential coefficient with the true complex radial
        # derivative leaves exactly i*kappa*n*Y in the divergence.
        for kappa in (Q(1, 3), Q(1), Q(7, 2)):
            ell, a, n = 19, 9, 1
            old_tangent = Q(1 - 2 * a, ell * (ell + 1))
            lam = (Q(1 + 2 * a), -kappa * n)
            residue = ca(ca((Q(2), Q(0)), cs(lam, -1)),
                         (Q(-ell * (ell + 1)) * old_tangent, Q(0)))
            self.assertEqual(residue, (Q(0), kappa * n))

    def test_success_keeps_profile_and_blowup_claims_false(self):
        result = replay.verify_floquet_couplings(*fixture(), "1")
        self.assertEqual(result["status"], "finite-couplings-replayed")
        self.assertTrue(result["finite_pair_coverage_verified"])
        self.assertTrue(result["finite_model_replay_verified"])
        self.assertTrue(result["finite_sum_matches_aggregate"])
        self.assertEqual(result["derived_finite_sum"],
                         {"real": "3982/105", "imag": "-267/35"})
        for key in ("profile_basis_and_period_verified", "profile_coefficients_verified",
                    "full_D19_half_turn_and_reality_verified",
                    "profile_inventory_completeness_verified", "tail_error_bound_verified",
                    "blowup_claim"):
            self.assertFalse(result[key])

    def test_static_model_coupling_cannot_pass_nonzero_floquet_frequency(self):
        inventory, certificate, binding = fixture()
        certificate["pair_contributions"][0]["coupling"] = {
            "real": "6403/210", "imag": "0"}
        rebind(inventory, certificate, binding)
        result = replay.verify_floquet_couplings(inventory, certificate, binding, "1")
        self.assertEqual(result["status"], "coupling-mismatch")
        self.assertFalse(result["declared_basis_couplings_match"])
        self.assertFalse(result["finite_sum_matches_aggregate"])

    def test_basis_family_and_kappa_are_explicit(self):
        inventory, certificate, binding = fixture()
        inventory["basis_convention"] = "synthetic-v1"
        with self.assertRaisesRegex(ValueError, "basis"):
            replay.verify_floquet_couplings(inventory, certificate, binding, "1")
        inventory, certificate, binding = fixture()
        inventory["modes"][0]["family"] = "P"
        rebind(inventory, certificate, binding)
        with self.assertRaisesRegex(ValueError, "family"):
            replay.verify_floquet_couplings(inventory, certificate, binding, "1")
        for invalid in (True, 1, 1.0, "0", "-1", "2/2", "0.5", "NaN"):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                replay.verify_floquet_couplings(*fixture(), invalid)

    def test_finite_coverage_remains_mandatory(self):
        inventory, certificate, binding = fixture()
        twin = copy.deepcopy(inventory["modes"][0])
        twin.update(mode_id="a_toroidal", family="toroidal")
        inventory["modes"].append(twin)
        rebind(inventory, certificate, binding)
        result = replay.verify_floquet_couplings(inventory, certificate, binding, "1")
        self.assertEqual(result["status"], "finite-coverage-mismatch")
        self.assertEqual(result["missing_pairs"], [["a_toroidal", "b"]])
        self.assertIsNone(result["derived_finite_sum"])

    def test_parity_zero_pair_still_requires_explicit_row(self):
        inventory, certificate, binding = fixture()
        inventory["modes"][1]["ell"] = 21
        row = certificate["pair_contributions"][0]
        row["mode_b"]["ell"] = 21
        row["coupling"] = {"real": "0", "imag": "0"}
        rebind(inventory, certificate, binding)
        result = replay.verify_floquet_couplings(inventory, certificate, binding, "1")
        self.assertTrue(result["declared_basis_couplings_match"])
        self.assertEqual(result["derived_finite_sum"], {"real": "0", "imag": "0"})

    def test_negative_m_and_n_conjugate_the_gradient(self):
        # These labels are the reality partners, not the same-n spatial
        # half-turn partners. A full profile's symmetry is not inferred.
        positive = replay.mode_gradient("poloidal", 9, 19, 19, 1, Q(1, 3))
        negative = replay.mode_gradient("poloidal", 9, 19, -19, -1, Q(1, 3))
        for i in range(3):
            for j in range(3):
                conjugated = {q: {p: (c[0], -c[1]) for p, c in poly.items()}
                              for q, poly in positive[i][j].items()}
                self.assertEqual(negative[i][j], conjugated)

    def test_mode_bounds_are_checked_before_cached_value(self):
        replay.mode_gradient("poloidal", 1, 19, 19, 1, Q(1))
        for args in (("poloidal", True, 19, 19, 1, Q(1)),
                     ("poloidal", 1, 19, 19, True, Q(1)),
                     ("poloidal", 1, 0, 0, 0, Q(1)),
                     ("poloidal", 1, 65, 19, 1, Q(1)),
                     ("poloidal", 1, 19, 19, 65, Q(1))):
            with self.subTest(args=args), self.assertRaises(ValueError):
                replay.mode_gradient(*args)

    def test_content_binding_is_checked_before_replay(self):
        inventory, certificate, binding = fixture()
        certificate["pair_contributions"][0]["coupling"]["imag"] = "0"
        with self.assertRaisesRegex(ValueError, "does not bind"):
            replay.verify_floquet_couplings(inventory, certificate, binding, "1")

    def test_mutating_a_returned_gradient_cannot_poison_the_cache(self):
        args = ("poloidal", 9, 19, 19, 1, Q(1))
        first = replay.mode_gradient(*args)
        expected = copy.deepcopy(first)
        first[0][0].clear()
        self.assertEqual(replay.mode_gradient(*args), expected)

    def test_aggregate_disagreement_blocks_acceptance(self):
        inputs = fixture()
        verifier = replay._aggregate_verifier()
        original = verifier.verify_certificate
        def corrupted(data):
            result = original(data)
            result["source_sum_exact"] = {"real": "0", "imag": "0"}
            return result
        verifier.verify_certificate = corrupted
        with patch.object(replay, "_aggregate_verifier", return_value=verifier):
            result = replay.verify_floquet_couplings(*inputs, "1")
        self.assertEqual(result["status"], "aggregate-mismatch")
        self.assertTrue(result["declared_basis_couplings_match"])
        self.assertFalse(result["finite_model_replay_verified"])


if __name__ == "__main__":
    unittest.main()

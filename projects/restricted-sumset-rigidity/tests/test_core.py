import unittest

from rsr import (
    RSRInputError,
    affine_image,
    quadratic_residues,
    quadratic_residue_decomposition,
    affine_stabilizer,
    canonical_affine_representative,
    complement_duality_check,
    enumerate_extremal_affine_classes,
    is_affine_arithmetic_progression,
    is_prime,
    restricted_sumset,
    subset_sum_witnesses,
)


class FiniteFieldBasicsTests(unittest.TestCase):
    def test_prime_check(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(23))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(21))

    def test_reject_composite_modulus(self):
        with self.assertRaises(RSRInputError):
            restricted_sumset({0, 1, 2}, 9, 2)

    def test_reject_duplicate_residues(self):
        with self.assertRaises(RSRInputError):
            restricted_sumset([0, 1, 18], 17, 2)

    def test_reject_invalid_h(self):
        with self.assertRaises(RSRInputError):
            restricted_sumset({0, 1, 2}, 7, 4)

    def test_affine_action_preserves_sumset_cardinality(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        base = restricted_sumset(A, 17, 3)
        for u, v in [(1, 5), (2, 7), (16, 3), (8, 0)]:
            transformed = affine_image(A, 17, u, v)
            self.assertEqual(len(base), len(restricted_sumset(transformed, 17, 3)))

    def test_complement_duality(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        self.assertTrue(complement_duality_check(A, 17, 3))
        self.assertEqual(restricted_sumset(A, 17, 3),
                         {(sum(A) - x) % 17 for x in restricted_sumset(A, 17, 5)})

    def test_progression_formula(self):
        A = tuple(range(7))
        self.assertEqual(restricted_sumset(A, 31, 3), frozenset(range(3, 16)))
        self.assertTrue(is_affine_arithmetic_progression(A, 31))

    def test_canonical_affine_representative(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        B = affine_image(A, 17, 5, 9)
        self.assertEqual(canonical_affine_representative(A, 17),
                         canonical_affine_representative(B, 17))


class ExceptionalExtremizerTests(unittest.TestCase):
    def test_order_17_nonprogression_extremizer(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        sums = restricted_sumset(A, 17, 3)
        self.assertEqual(len(sums), 16)
        self.assertEqual(set(range(17)) - set(sums), {4})
        self.assertFalse(is_affine_arithmetic_progression(A, 17))

    def test_order_11_nonprogression_extremizer(self):
        A = (0, 1, 2, 4, 5, 7)
        sums = restricted_sumset(A, 11, 3)
        self.assertEqual(len(sums), 10)
        self.assertEqual(set(range(11)) - set(sums), {4})
        self.assertFalse(is_affine_arithmetic_progression(A, 11))

    def test_witnesses_cover_all_attained_residues(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        witnesses = subset_sum_witnesses(A, 17, 3)
        self.assertEqual(set(witnesses), set(range(17)) - {4})
        for residue, choice in witnesses.items():
            self.assertEqual(len(choice), 3)
            self.assertEqual(len(set(choice)), 3)
            self.assertEqual(sum(choice) % 17, residue)

    def test_exhaustive_search_finds_one_exceptional_affine_class(self):
        result = enumerate_extremal_affine_classes(17, 8, 3)
        self.assertEqual(result["dsh_bound"], 16)
        self.assertEqual(result["affine_extremal_classes"], 2)
        self.assertEqual(result["non_ap_classes"], 1)

    def test_small_search_finds_order_11_exception(self):
        result = enumerate_extremal_affine_classes(11, 6, 3)
        self.assertEqual(result["affine_extremal_classes"], 2)
        self.assertEqual(result["non_ap_classes"], 1)


if __name__ == "__main__":
    unittest.main()


class QuadraticResidueStructureTests(unittest.TestCase):
    def test_quadratic_residue_subgroups(self):
        self.assertEqual(quadratic_residues(11), frozenset({1, 3, 4, 5, 9}))
        self.assertEqual(quadratic_residues(17), frozenset({1, 2, 4, 8, 9, 13, 15, 16}))

    def test_order_11_exception_is_center_plus_qr_coset(self):
        A = (0, 1, 2, 4, 5, 7)
        desc = quadratic_residue_decomposition(A, 11)
        self.assertEqual(desc["type"], "center-plus-quadratic-residue-coset")
        self.assertEqual((desc["center"], desc["scale"]), (5, 2))
        Q = quadratic_residues(11)
        self.assertEqual(restricted_sumset(Q, 11, 2), frozenset(range(1, 11)))
        self.assertEqual(restricted_sumset(Q, 11, 3), frozenset(range(1, 11)))

    def test_order_17_exception_is_qr_coset(self):
        A = (0, 1, 2, 4, 10, 12, 13, 14)
        desc = quadratic_residue_decomposition(A, 17)
        self.assertEqual(desc["type"], "quadratic-residue-coset")
        self.assertEqual((desc["center"], desc["scale"]), (7, 3))
        Q = quadratic_residues(17)
        self.assertEqual(restricted_sumset(Q, 17, 3), frozenset(range(1, 17)))

    def test_affine_stabilizers_have_qr_multipliers(self):
        for p, A in [
            (11, (0, 1, 2, 4, 5, 7)),
            (17, (0, 1, 2, 4, 10, 12, 13, 14)),
        ]:
            stabilizer = affine_stabilizer(A, p)
            self.assertEqual({u for u, _ in stabilizer}, set(quadratic_residues(p)))
            self.assertEqual(len(stabilizer), (p - 1) // 2)

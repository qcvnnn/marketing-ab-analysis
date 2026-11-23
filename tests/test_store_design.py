import unittest

from src.store_design import plan_stores


class StoreDesignTests(unittest.TestCase):
    def test_independent_customers(self):
        plan = plan_stores(500, 0)
        self.assertEqual(plan["design_effect"], 1)
        self.assertEqual(plan["stores_per_arm"], 28)
        self.assertGreaterEqual(plan["approximate_power"], 0.8)

    def test_positive_icc_increases_store_count(self):
        plan = plan_stores(500, 0.01)
        self.assertAlmostEqual(plan["design_effect"], 5.99)
        self.assertEqual(plan["stores_per_arm"], 166)
        self.assertEqual(plan["customers_per_arm"], 83_000)
        self.assertGreaterEqual(plan["approximate_power"], 0.8)

    def test_invalid_inputs(self):
        for customers, icc in [(0, 0), (500, -0.01), (500, 1)]:
            with self.subTest(customers=customers, icc=icc):
                with self.assertRaises(ValueError):
                    plan_stores(customers, icc)

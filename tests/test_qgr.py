import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import qgr_engine


class TestQGREngine(unittest.TestCase):
    def setUp(self):
        self.default_inputs = {
            "revenue": 1000000.0,
            "cogs": 600000.0,
            "opex": 200000.0,
            "da": 50000.0,
            "interest": 20000.0,
            "tax_rate": 0.25,
            "total_assets": 1500000.0,
            "total_debt": 400000.0,
            "total_equity": 800000.0,
            "share_price": 12.0,
            "shares": 100000.0,
            "risk_free_rate": 0.065,
            "market_risk_premium": 0.055,
            "beta": 1.2,
            "country_risk_premium": 0.01,
        }

    def test_compute_metrics(self):
        res = qgr_engine.compute_metrics(self.default_inputs)
        self.assertIn("wacc", res)
        self.assertIn("altman_z", res)
        self.assertIn("beneish_m", res)
        self.assertGreater(res["wacc"], 0.05)
        self.assertLess(res["wacc"], 0.25)
        self.assertGreater(res["altman_z"], 0.0)

    def test_run_dcf(self):
        metrics = qgr_engine.compute_metrics(self.default_inputs)
        dcf = qgr_engine.run_dcf(self.default_inputs, metrics["wacc"], metrics["nopat"])
        self.assertIn("value_per_share", dcf)
        self.assertGreater(dcf["enterprise_value"], 0.0)

    def test_run_monte_carlo(self):
        metrics = qgr_engine.compute_metrics(self.default_inputs)
        mc = qgr_engine.run_monte_carlo(self.default_inputs, metrics["wacc"], metrics["nopat"], 50)
        self.assertEqual(mc["simulations"], 50)
        self.assertIn("median", mc)
        self.assertIn("p10", mc)
        self.assertIn("p90", mc)


if __name__ == "__main__":
    unittest.main()

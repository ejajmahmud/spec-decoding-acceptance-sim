import unittest
from spec_decoding_acceptance_sim import evaluate_spec_decoding, find_optimal_gamma


class TestSpecDecodingAcceptanceSim(unittest.TestCase):
    def test_optimal_gamma_scales_with_alpha(self):
        low = find_optimal_gamma(alpha=0.35, draft_cost_ratio=0.10)
        high = find_optimal_gamma(alpha=0.88, draft_cost_ratio=0.04)
        self.assertGreater(high.gamma, low.gamma)
        self.assertGreater(high.speedup_x, 2.0)

    def test_boundary_alpha_one(self):
        pt = evaluate_spec_decoding(alpha=1.0, gamma=5, draft_cost_ratio=0.0)
        self.assertEqual(pt.expected_tokens_per_step, 6.0)
        self.assertEqual(pt.speedup_x, 6.0)


if __name__ == "__main__":
    unittest.main()

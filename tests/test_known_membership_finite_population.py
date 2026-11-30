"""Coverage tests for candidate finite-population confidence bounds."""

from __future__ import annotations

import importlib.util
import pathlib
import unittest

from scipy.stats import hypergeom

_PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "scripts"
    / "known_membership_finite_population.py"
)
_spec = importlib.util.spec_from_file_location("kmfp", _PATH)
kmfp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kmfp)


class FinitePopulationBoundTests(unittest.TestCase):
    def test_input_validation(self) -> None:
        with self.assertRaises(ValueError):
            kmfp.lower_rate(0, 1, 0, 0.05)
        with self.assertRaises(ValueError):
            kmfp.upper_rate(10, 11, 0, 0.05)
        with self.assertRaises(ValueError):
            kmfp.lower_rate(10, 5, 6, 0.05)

    def test_boundary_cases(self) -> None:
        self.assertEqual(kmfp.lower_success_count(20, 5, 0, 0.05), 0)
        self.assertEqual(kmfp.upper_success_count(20, 5, 5, 0.05), 20)

    def test_bounds_are_ordered_and_contain_observed_feasible_range(self) -> None:
        for N in (10, 20, 40):
            for n in range(1, N):
                for x in range(n + 1):
                    low = kmfp.lower_success_count(N, n, x, 0.05)
                    high = kmfp.upper_success_count(N, n, x, 0.05)
                    self.assertLessEqual(low, high)
                    self.assertGreaterEqual(low, x)
                    self.assertLessEqual(high, N - n + x)

    def test_one_sided_coverage_exhaustively_on_small_populations(self) -> None:
        alpha = 0.05
        for N in range(2, 26):
            for n in range(1, N + 1):
                for K in range(N + 1):
                    x_lo = max(0, n - (N - K))
                    x_hi = min(n, K)
                    lower_coverage = 0.0
                    upper_coverage = 0.0
                    for x in range(x_lo, x_hi + 1):
                        probability = float(hypergeom.pmf(x, N, K, n))
                        if kmfp.lower_success_count(N, n, x, alpha) <= K:
                            lower_coverage += probability
                        if K <= kmfp.upper_success_count(N, n, x, alpha):
                            upper_coverage += probability

                    self.assertGreaterEqual(
                        lower_coverage + 1e-12,
                        1.0 - alpha,
                        msg=f"lower coverage failed: N={N}, n={n}, K={K}",
                    )
                    self.assertGreaterEqual(
                        upper_coverage + 1e-12,
                        1.0 - alpha,
                        msg=f"upper coverage failed: N={N}, n={n}, K={K}",
                    )

    def test_raid_matched_geometry_is_numerically_defined(self) -> None:
        alpha = 0.05 / 63
        for x in (0, 1, 100, 432, 863, 864):
            low = kmfp.lower_rate(1464, 864, x, alpha)
            high = kmfp.upper_rate(1464, 864, x, alpha)
            self.assertGreaterEqual(low, 0.0)
            self.assertLessEqual(high, 1.0)
            self.assertLessEqual(low, high)


if __name__ == "__main__":
    unittest.main()

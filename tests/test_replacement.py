
"""
Tests for Page Replacement Algorithms
Owner: Kwame Joel Yorm
"""

import unittest

from modules.page_replacement import (
    fifo_page_replacement,
    lru_page_replacement,
    optimal_page_replacement,
    clock_page_replacement,
    compare_algorithms
)


class TestPageReplacement(unittest.TestCase):

    def setUp(self):
        self.pages = [1, 2, 3, 1, 4, 5]
        self.frames = 3

        self.algorithms = [
            fifo_page_replacement,
            lru_page_replacement,
            optimal_page_replacement,
            clock_page_replacement
        ]

    def test_fifo(self):
        result = fifo_page_replacement(self.pages, self.frames)
        self.assertEqual(result["page_faults"], 5)
        self.assertEqual(result["page_hits"], 1)

    def test_lru(self):
        result = lru_page_replacement(self.pages, self.frames)
        self.assertEqual(result["page_faults"], 5)
        self.assertEqual(result["page_hits"], 1)

    def test_optimal(self):
        result = optimal_page_replacement(self.pages, self.frames)
        self.assertEqual(result["page_faults"], 5)
        self.assertEqual(result["page_hits"], 1)

    def test_clock(self):
        result = clock_page_replacement(self.pages, self.frames)
        self.assertEqual(result["page_faults"], 5)
        self.assertEqual(result["page_hits"], 1)

    def test_invalid_frame_count(self):
        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                with self.assertRaises(ValueError):
                    algorithm(self.pages, 0)

    def test_non_integer_frame_count(self):
        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                with self.assertRaises(ValueError):
                    algorithm(self.pages, 2.5)

    def test_invalid_page_values(self):
        invalid_pages = [
            [1, -2, 3],
            [1, "two", 3],
            [1, 2.5, 3]
        ]

        for algorithm in self.algorithms:
            for pages in invalid_pages:
                with self.subTest(
                    algorithm=algorithm.__name__,
                    pages=pages
                ):
                    with self.assertRaises(ValueError):
                        algorithm(pages, 3)

    def test_pages_must_be_a_list(self):
        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                with self.assertRaises(ValueError):
                    algorithm((1, 2, 3), 3)

    def test_single_frame_edge_case(self):
        pages = [5, 5, 5, 2, 2, 5, 3, 3]

        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(pages, 1)
                self.assertEqual(result["page_faults"], 4)
                self.assertEqual(result["page_hits"], 4)

    def test_classic_sequence(self):
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]

        expected_faults = {
            "FIFO": 10,
            "LRU": 9,
            "Optimal": 7,
            "Clock": 9
        }

        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(pages, 3)

                self.assertEqual(
                    result["page_faults"],
                    expected_faults[result["algorithm"]]
                )

                self.assertEqual(
                    result["page_faults"] + result["page_hits"],
                    len(pages)
                )

    def test_repeated_pages(self):
        pages = [4, 4, 4, 4, 4]

        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(pages, 3)
                self.assertEqual(result["page_faults"], 1)
                self.assertEqual(result["page_hits"], 4)

    def test_frames_exceed_distinct_pages(self):
        pages = [1, 2, 1, 2, 3, 1, 2, 3]

        for algorithm in self.algorithms:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(pages, 5)
                self.assertEqual(result["page_faults"], 3)
                self.assertEqual(result["page_hits"], 5)

    def test_comparison_results(self):
        pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]

        results = compare_algorithms(pages, 3)

        self.assertEqual(len(results), 4)

        for result in results:
            self.assertIn("algorithm", result)
            self.assertIn("page_faults", result)
            self.assertIn("page_hits", result)
            self.assertIn("fault_rate", result)
            self.assertIn("hit_rate", result)

            self.assertAlmostEqual(
                result["fault_rate"] + result["hit_rate"],
                100.0
            )


if __name__ == "__main__":
    unittest.main()

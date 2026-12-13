import unittest

from modules.beladys_anomaly import (
    compare_fifo_frames,
    find_beladys_anomaly
)


class TestBeladysAnomaly(unittest.TestCase):

    def setUp(self):
        self.pages = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]

    def test_fifo_frame_comparison(self):
        results = compare_fifo_frames(self.pages, 6)

        expected = [12, 12, 9, 10, 5, 5]

        actual = [row["page_faults"] for row in results]

        self.assertEqual(actual, expected)

    def test_beladys_anomaly_detection(self):
        results = compare_fifo_frames(self.pages, 6)

        anomalies = find_beladys_anomaly(results)

        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]["from_frames"], 3)
        self.assertEqual(anomalies[0]["to_frames"], 4)

    def test_no_beladys_anomaly(self):
        pages = [1, 2, 1, 2, 1, 2]

        results = compare_fifo_frames(pages, 3)

        anomalies = find_beladys_anomaly(results)

        self.assertEqual(anomalies, [])

    def test_invalid_frame_count(self):
        with self.assertRaises(ValueError):
            compare_fifo_frames(self.pages, 0)


if __name__ == "__main__":
    unittest.main()
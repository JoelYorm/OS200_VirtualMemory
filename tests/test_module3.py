import unittest
from io import StringIO
from unittest.mock import patch

from module3 import (
    fifo_page_faults,
    compare_frame_counts,
    find_beladys_anomaly,
    print_frame_table,
)


class TestModule3(unittest.TestCase):

    def test_fifo_known_answer(self):
        faults, _ = fifo_page_faults([1, 2, 3, 4, 1], 3)
        self.assertEqual(faults, 5)

    def test_beladys_anomaly_example(self):
        references = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        results = compare_frame_counts(references, 4)

        self.assertEqual(results[2]["page_faults"], 9)
        self.assertEqual(results[3]["page_faults"], 10)
        self.assertTrue(find_beladys_anomaly(results))

    def test_repeated_page_is_one_fault(self):
        faults, _ = fifo_page_faults([7, 7, 7, 7], 2)
        self.assertEqual(faults, 1)

    def test_zero_frames_rejected(self):
        with self.assertRaises(ValueError):
            fifo_page_faults([1, 2], 0)

    def test_one_frame(self):
        faults, _ = fifo_page_faults([1, 2, 1, 3, 1], 1)
        self.assertEqual(faults, 5)

    def test_empty_reference_string(self):
        faults, steps = fifo_page_faults([], 3)
        self.assertEqual(faults, 0)
        self.assertEqual(steps, [])

    def test_frame_table_information(self):
        faults, steps = fifo_page_faults([1, 2, 1], 2)

        self.assertEqual(faults, 2)
        self.assertEqual(steps[0]["frames"], [1])
        self.assertEqual(steps[1]["frames"], [1, 2])
        self.assertTrue(steps[0]["fault"])
        self.assertFalse(steps[2]["fault"])

    def test_no_beladys_anomaly(self):
        results = compare_frame_counts([1, 2, 3, 1, 2, 3], 4)
        anomalies = find_beladys_anomaly(results)

        self.assertEqual(anomalies, [])

    def test_frame_table_output(self):
        with patch("sys.stdout", new_callable=StringIO) as output:
            print_frame_table([1, 2, 1], 2)

        displayed_text = output.getvalue()

        self.assertIn("FAULT", displayed_text)
        self.assertIn("HIT", displayed_text)
        self.assertIn("Total page faults: 2", displayed_text)


if __name__ == "__main__":
    unittest.main()
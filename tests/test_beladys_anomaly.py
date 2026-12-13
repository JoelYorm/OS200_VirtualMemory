import unittest

from modules.beladys_anomaly import (
    compare_fifo_frames,
    find_beladys_anomaly,
    save_fifo_fault_graph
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


    def test_empty_results(self):
        anomalies = find_beladys_anomaly([])

        self.assertEqual(anomalies, [])

    def test_invalid_results_type(self):
        with self.assertRaises(ValueError):
            find_beladys_anomaly("invalid")

    def test_missing_result_keys(self):
        results = [
            {"frames": 1}
        ]

        with self.assertRaises(ValueError):
            find_beladys_anomaly(results)

    def test_negative_page_faults(self):
        results = [
            {"frames": 1, "page_faults": -5}
        ]

        with self.assertRaises(ValueError):
            find_beladys_anomaly(results)  

    def test_non_dictionary_result(self):
        results = ["invalid"]

        with self.assertRaises(ValueError):
            find_beladys_anomaly(results)

    def test_invalid_frame_value(self):
        results = [
            {"frames": 0, "page_faults": 5}
        ]

        with self.assertRaises(ValueError):
            find_beladys_anomaly(results)  

    def test_non_consecutive_frame_counts(self):
        results = [
            {"frames": 1, "page_faults": 5},
            {"frames": 3, "page_faults": 7}
        ]

        with self.assertRaises(ValueError):
            find_beladys_anomaly(results)

    def test_empty_graph_results(self):
        with self.assertRaises(ValueError):
            save_fifo_fault_graph([])
    
    def test_graph_missing_result_keys(self):
        results = [
            {"frames": 1}
        ]

        with self.assertRaises(ValueError):
            save_fifo_fault_graph(results)

    def test_graph_negative_page_faults(self):
        results = [
            {"frames": 1, "page_faults": -5}
        ]

        with self.assertRaises(ValueError):
            save_fifo_fault_graph(results)
    
    def test_graph_invalid_frame_count(self):
        results = [
            {"frames": 0, "page_faults": 5}
        ]

        with self.assertRaises(ValueError):
            save_fifo_fault_graph(results)        
    
    def test_graph_non_consecutive_frame_counts(self):
        results = [
            {"frames": 1, "page_faults": 12},
            {"frames": 3, "page_faults": 9}
        ]

        with self.assertRaises(ValueError):
            save_fifo_fault_graph(results)
    
if __name__ == "__main__":
    unittest.main()
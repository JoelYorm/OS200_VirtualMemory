
import unittest
from tlb import TLB


class TestTLBReplacement(unittest.TestCase):

    # Test 1: Basic FIFO replacement
    def test_fifo_replacement(self):
        tlb = TLB(capacity=2)

        tlb.insert(0, 5)
        tlb.insert(1, 2)
        tlb.insert(2, 7)

        self.assertNotIn(0, tlb.entries)
        self.assertIn(1, tlb.entries)
        self.assertIn(2, tlb.entries)
        self.assertEqual(len(tlb.entries), 2)

    # Test 2: Lookup must not change FIFO insertion order
    def test_lookup_does_not_change_fifo_order(self):
        tlb = TLB(capacity=2)

        tlb.insert(0, 5)
        tlb.insert(1, 2)

        tlb.lookup(0)
        tlb.insert(2, 7)

        self.assertNotIn(0, tlb.entries)
        self.assertIn(1, tlb.entries)
        self.assertIn(2, tlb.entries)

    # Test 3: Replacement preserves insertion order
    def test_replacement_preserves_insertion_order(self):
        tlb = TLB(capacity=3)

        tlb.insert(0, 5)
        tlb.insert(1, 2)
        tlb.insert(2, 7)
        tlb.insert(3, 1)

        self.assertEqual(list(tlb.entries.keys()), [1, 2, 3])

    # Test 4: Existing entries must not be inserted twice
    def test_existing_entry_is_not_inserted_twice(self):
        tlb = TLB(capacity=3)

        tlb.insert(0, 5)
        tlb.insert(1, 2)
        tlb.insert(0, 7)

        self.assertEqual(len(tlb.entries), 2)
        self.assertEqual(tlb.entries[0], 5)
        self.assertEqual(list(tlb.entries.keys()), [0, 1])

    # Test 5: Repeated replacements remove the oldest entry
    def test_repeated_replacements_remove_oldest_entry(self):
        tlb = TLB(capacity=2)

        tlb.insert(0, 5)
        tlb.insert(1, 2)
        tlb.insert(2, 7)

        self.assertNotIn(0, tlb.entries)

        tlb.insert(3, 1)

        self.assertNotIn(1, tlb.entries)
        self.assertEqual(list(tlb.entries.keys()), [2, 3])
        self.assertEqual(len(tlb.entries), 2)

    # Test 6: Zero capacity is invalid
    def test_zero_capacity_is_invalid(self):
        with self.assertRaises(ValueError):
            TLB(capacity=0)

    # Test 7: Negative capacity is invalid
    def test_negative_capacity_is_invalid(self):
        with self.assertRaises(ValueError):
            TLB(capacity=-1)

    # Test 8: Non-integer capacity is invalid
    def test_non_integer_capacity_is_invalid(self):
        with self.assertRaises(ValueError):
            TLB(capacity=2.5)

    # Test 9: Boolean capacity is invalid
    def test_boolean_capacity_is_invalid(self):
        with self.assertRaises(ValueError):
            TLB(capacity=True)

    # Test 10: Valid capacity is accepted
    def test_valid_capacity(self):
        tlb = TLB(capacity=4)
        self.assertEqual(tlb.capacity, 4)

    # Test 11: Statistics are calculated correctly
    def test_statistics(self):
        tlb = TLB(capacity=2)

        tlb.insert(0, 5)
        tlb.lookup(0)
        tlb.lookup(1)

        stats = tlb.get_statistics()

        self.assertEqual(stats["hits"], 1)
        self.assertEqual(stats["misses"], 1)
        self.assertEqual(stats["total"], 2)
        self.assertEqual(stats["hit_rate"], 50.0)


if __name__ == "__main__":
    unittest.main()


# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

import unittest

from tlb import TLB


class TestTLBReplacement(unittest.TestCase):

    def test_fifo_replacement(self):

        tlb = TLB(capacity=2)

        tlb.insert(0, 5)
        tlb.insert(1, 2)

        # Insert a third entry when the TLB is full
        tlb.insert(2, 7)

        # The oldest entry should be removed
        self.assertNotIn(0, tlb.entries)

        # The newer entries should remain
        self.assertEqual(tlb.entries[1], 2)
        self.assertEqual(tlb.entries[2], 7)

        # TLB must not exceed its capacity
        self.assertEqual(len(tlb.entries), 2)

    def test_invalid_capacity(self):

        invalid_capacities = [0, -1, 1.5, "4", True]

        for capacity in invalid_capacities:
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    TLB(capacity=capacity)

    def test_valid_capacity(self):

        tlb = TLB(capacity=1)

        self.assertEqual(tlb.capacity, 1)
        self.assertEqual(len(tlb.entries), 0)

if __name__ == "__main__":
    unittest.main()

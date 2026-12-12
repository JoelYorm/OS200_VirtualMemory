
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

import unittest

from page_table import PageTable
from tlb import TLB
from address_translation import AddressTranslator


class TestAddressTranslation(unittest.TestCase):

    def setUp(self):

        self.page_table = PageTable()

        self.page_table.map_page(0, 5)
        self.page_table.map_page(1, 2)
        self.page_table.map_page(2, 7)
        self.page_table.map_page(3, 1)

        self.tlb = TLB(capacity=4)

        self.translator = AddressTranslator(
            self.page_table,
            self.tlb,
            page_size=1024
        )

    def test_correct_physical_address(self):

        result = self.translator.translate(2500)

        self.assertEqual(result, 7620)

    def test_tlb_hit(self):

        self.translator.translate(2500)
        self.translator.translate(2500)

        self.assertEqual(self.tlb.hits, 1)

    def test_page_fault(self):

        result = self.translator.translate(4500)

        self.assertIsNone(result)

    def test_negative_address(self):

        with self.assertRaises(ValueError):
            self.translator.translate(-100)


if __name__ == "__main__":
    unittest.main()

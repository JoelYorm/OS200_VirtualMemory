
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

import unittest

from page_table import PageTable
from tlb import TLB
from address_translation import AddressTranslator


class TestTranslationResultRecording(unittest.TestCase):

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

    def test_successful_translation_is_recorded(self):
        self.translator.translate(2500)

        result = self.translator.translation_results[0]

        self.assertEqual(result["virtual_address"], 2500)
        self.assertEqual(result["virtual_page"], 2)
        self.assertEqual(result["offset"], 452)
        self.assertEqual(result["physical_frame"], 7)
        self.assertEqual(result["physical_address"], 7620)
        self.assertEqual(result["status"], "TLB MISS")

    def test_tlb_hit_is_recorded(self):
        self.translator.translate(2500)
        self.translator.translate(2500)

        result = self.translator.translation_results[1]

        self.assertEqual(result["status"], "TLB HIT")
        self.assertEqual(result["physical_address"], 7620)

    def test_tlb_miss_is_recorded(self):
        self.translator.translate(1500)

        result = self.translator.translation_results[0]

        self.assertEqual(result["status"], "TLB MISS")
        self.assertEqual(result["physical_frame"], 2)

    def test_page_fault_is_recorded(self):
        self.translator.translate(4500)

        result = self.translator.translation_results[0]

        self.assertEqual(result["virtual_address"], 4500)
        self.assertEqual(result["virtual_page"], 4)
        self.assertIsNone(result["physical_frame"])
        self.assertIsNone(result["physical_address"])
        self.assertEqual(result["status"], "PAGE FAULT")

    def test_multiple_translations_are_recorded_in_order(self):
        addresses = [2500, 1500, 4500]

        for address in addresses:
            self.translator.translate(address)

        recorded_addresses = [
            result["virtual_address"]
            for result in self.translator.translation_results
        ]

        self.assertEqual(recorded_addresses, addresses)
        self.assertEqual(len(self.translator.translation_results), 3)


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

    def test_invalid_address_types(self):

        invalid_addresses = [1.5, "2500", True, None]

        for address in invalid_addresses:
            with self.subTest(address=address):
                with self.assertRaises(ValueError):
                    self.translator.translate(address)

    def test_invalid_page_sizes(self):

        invalid_sizes = [0, -1, 1.5, "1024", True]

        for size in invalid_sizes:
            with self.subTest(size=size):
                with self.assertRaises(ValueError):
                    AddressTranslator(
                        self.page_table,
                        self.tlb,
                        page_size=size
                    )

    def test_valid_zero_address(self):

        result = self.translator.translate(0)

        self.assertEqual(result, 5120)



class TestPageTableValidation(unittest.TestCase):

    def setUp(self):
        self.page_table = PageTable()

    def test_valid_page_mapping(self):
        self.page_table.map_page(2, 7)

        self.assertEqual(self.page_table.get_frame(2), 7)

    def test_negative_virtual_page(self):
        with self.assertRaises(ValueError):
            self.page_table.map_page(-1, 5)

    def test_negative_physical_frame(self):
        with self.assertRaises(ValueError):
            self.page_table.map_page(1, -5)

    def test_invalid_virtual_page_type(self):
        invalid_pages = [1.5, "2", True]

        for page in invalid_pages:
            with self.subTest(page=page):
                with self.assertRaises(ValueError):
                    self.page_table.map_page(page, 5)

    def test_invalid_physical_frame_type(self):
        invalid_frames = [1.5, "5", True]

        for frame in invalid_frames:
            with self.subTest(frame=frame):
                with self.assertRaises(ValueError):
                    self.page_table.map_page(1, frame)


class TestJSONInputValidation(unittest.TestCase):

    def setUp(self):
        from main import validate_input_data

        self.validate = validate_input_data

        self.valid_data = {
            "page_size": 1024,
            "tlb_capacity": 4,
            "page_table": [
                {"virtual_page": 0, "physical_frame": 5},
                {"virtual_page": 1, "physical_frame": 2}
            ],
            "test_addresses": [0, 2500, 2600]
        }

    def test_valid_input(self):
        self.assertTrue(self.validate(self.valid_data))

    def test_missing_required_field(self):
        data = self.valid_data.copy()
        del data["page_size"]

        with self.assertRaises(ValueError):
            self.validate(data)

    def test_invalid_page_size(self):
        for value in [0, -1, 1.5, "1024", True]:
            with self.subTest(value=value):
                data = self.valid_data.copy()
                data["page_size"] = value

                with self.assertRaises(ValueError):
                    self.validate(data)

    def test_invalid_tlb_capacity(self):
        for value in [0, -1, 2.5, "4", True]:
            with self.subTest(value=value):
                data = self.valid_data.copy()
                data["tlb_capacity"] = value

                with self.assertRaises(ValueError):
                    self.validate(data)

    def test_page_table_must_be_list(self):
        data = self.valid_data.copy()
        data["page_table"] = {}

        with self.assertRaises(ValueError):
            self.validate(data)

    def test_missing_page_mapping_field(self):
        data = self.valid_data.copy()
        data["page_table"] = [
            {"virtual_page": 0}
        ]

        with self.assertRaises(ValueError):
            self.validate(data)

    def test_duplicate_virtual_page(self):
        data = self.valid_data.copy()
        data["page_table"] = [
            {"virtual_page": 0, "physical_frame": 5},
            {"virtual_page": 0, "physical_frame": 7}
        ]

        with self.assertRaises(ValueError):
            self.validate(data)

    def test_invalid_test_addresses(self):
        for address in [-1, 1.5, "2500", True, None]:
            with self.subTest(address=address):
                data = self.valid_data.copy()
                data["test_addresses"] = [address]

                with self.assertRaises(ValueError):
                    self.validate(data)

    def test_test_addresses_must_be_list(self):
        data = self.valid_data.copy()
        data["test_addresses"] = 2500

        with self.assertRaises(ValueError):
            self.validate(data)

    def test_input_must_be_dictionary(self):
        with self.assertRaises(ValueError):
            self.validate([1024, 4])


class TestJSONFileLoading(unittest.TestCase):

    def setUp(self):
        import tempfile
        from pathlib import Path
        from main import run_simulator

        self.temp_directory = tempfile.TemporaryDirectory()
        self.test_folder = Path(self.temp_directory.name)
        self.run_simulator = run_simulator

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_missing_json_file(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest.mock import patch

        missing_file = self.test_folder / "missing.json"
        output = StringIO()

        with patch("main.display_visualization") as mock_visualization:
            with redirect_stdout(output):
                self.run_simulator(missing_file)

        self.assertIn("Input file not found", output.getvalue())
        mock_visualization.assert_not_called()

    def test_malformed_json_file(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest.mock import patch

        invalid_file = self.test_folder / "malformed.json"
        invalid_file.write_text("{ invalid json }", encoding="utf-8")

        output = StringIO()

        with patch("main.display_visualization") as mock_visualization:
            with redirect_stdout(output):
                self.run_simulator(invalid_file)

        self.assertIn("Invalid JSON file", output.getvalue())
        mock_visualization.assert_not_called()

    def test_invalid_json_configuration(self):
        import json
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest.mock import patch

        invalid_file = self.test_folder / "invalid_config.json"

        invalid_data = {
            "tlb_capacity": 4,
            "page_table": [],
            "test_addresses": [100]
        }

        invalid_file.write_text(
            json.dumps(invalid_data),
            encoding="utf-8"
        )

        output = StringIO()

        with patch("main.display_visualization") as mock_visualization:
            with redirect_stdout(output):
                self.run_simulator(invalid_file)

        self.assertIn("Missing required field: page_size", output.getvalue())
        mock_visualization.assert_not_called()


if __name__ == "__main__":
    unittest.main()

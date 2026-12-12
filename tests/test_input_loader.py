
import json
import os
import tempfile
import unittest

from modules.input_loader import load_test_case


class TestInputLoader(unittest.TestCase):

    def create_json_file(self, data):
        """Create a temporary JSON file for testing."""
        temporary_file = tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False,
            encoding="utf-8"
        )

        json.dump(data, temporary_file)
        temporary_file.close()

        self.addCleanup(
            lambda: os.path.exists(temporary_file.name)
            and os.remove(temporary_file.name)
        )

        return temporary_file.name

    def test_valid_input(self):
        file_path = self.create_json_file({
            "pages": [1, 2, 3, 1],
            "num_frames": 3
        })

        pages, frames = load_test_case(file_path)

        self.assertEqual(pages, [1, 2, 3, 1])
        self.assertEqual(frames, 3)

    def test_missing_pages(self):
        file_path = self.create_json_file({
            "num_frames": 3
        })

        with self.assertRaises(ValueError):
            load_test_case(file_path)

    def test_missing_num_frames(self):
        file_path = self.create_json_file({
            "pages": [1, 2, 3]
        })

        with self.assertRaises(ValueError):
            load_test_case(file_path)

    def test_empty_pages(self):
        file_path = self.create_json_file({
            "pages": [],
            "num_frames": 3
        })

        with self.assertRaises(ValueError):
            load_test_case(file_path)

    def test_negative_page_number(self):
        file_path = self.create_json_file({
            "pages": [1, -2, 3],
            "num_frames": 3
        })

        with self.assertRaises(ValueError):
            load_test_case(file_path)

    def test_invalid_frame_count(self):
        file_path = self.create_json_file({
            "pages": [1, 2, 3],
            "num_frames": 0
        })

        with self.assertRaises(ValueError):
            load_test_case(file_path)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_test_case("missing_test_file.json")

    def test_invalid_json(self):
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False,
            encoding="utf-8"
        ) as temporary_file:
            temporary_file.write("{invalid json")
            file_path = temporary_file.name

        self.addCleanup(os.remove, file_path)

        with self.assertRaises(json.JSONDecodeError):
            load_test_case(file_path)


if __name__ == "__main__":
    unittest.main()

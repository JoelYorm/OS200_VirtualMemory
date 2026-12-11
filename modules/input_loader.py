
"""
Module: JSON Input Loader
Owner: Kwame Joel Yorm

Loads page-reference sequences and frame counts from JSON files.
"""

import json


def load_test_case(file_path):
    """Load and validate a page replacement test case."""

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if "pages" not in data or "num_frames" not in data:
        raise ValueError("JSON must contain pages and num_frames.")

    pages = data["pages"]
    num_frames = data["num_frames"]

    if not isinstance(pages, list) or not pages:
        raise ValueError("Pages must be a non-empty list.")

    if any(type(page) is not int or page < 0 for page in pages):
        raise ValueError("Every page must be a non-negative integer.")

    if type(num_frames) is not int or num_frames <= 0:
        raise ValueError("Number of frames must be a positive integer.")

    return pages, num_frames

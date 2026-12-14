
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

import json
import sys

from pathlib import Path

from page_table import PageTable
from tlb import TLB
from address_translation import AddressTranslator
from visualization import display_visualization


def validate_input_data(data):
    """Validate the structure and values of simulator JSON input."""

    if not isinstance(data, dict):
        raise ValueError("Input must contain a JSON object")

    required_fields = [
        "page_size",
        "tlb_capacity",
        "page_table",
        "test_addresses"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")

    page_size = data["page_size"]
    tlb_capacity = data["tlb_capacity"]

    if (
        isinstance(page_size, bool)
        or not isinstance(page_size, int)
        or page_size <= 0
    ):
        raise ValueError("page_size must be a positive integer")

    if (
        isinstance(tlb_capacity, bool)
        or not isinstance(tlb_capacity, int)
        or tlb_capacity <= 0
    ):
        raise ValueError("tlb_capacity must be a positive integer")

    page_table = data["page_table"]

    if not isinstance(page_table, list):
        raise ValueError("page_table must be a list")

    mapped_pages = set()

    for index, entry in enumerate(page_table):

        if not isinstance(entry, dict):
            raise ValueError(
                f"Page table entry {index} must be an object"
            )

        if "virtual_page" not in entry:
            raise ValueError(
                f"Page table entry {index} is missing virtual_page"
            )

        if "physical_frame" not in entry:
            raise ValueError(
                f"Page table entry {index} is missing physical_frame"
            )

        virtual_page = entry["virtual_page"]
        physical_frame = entry["physical_frame"]

        if (
            isinstance(virtual_page, bool)
            or not isinstance(virtual_page, int)
            or virtual_page < 0
        ):
            raise ValueError(
                f"Entry {index}: virtual_page must be a non-negative integer"
            )

        if (
            isinstance(physical_frame, bool)
            or not isinstance(physical_frame, int)
            or physical_frame < 0
        ):
            raise ValueError(
                f"Entry {index}: physical_frame must be a non-negative integer"
            )

        if virtual_page in mapped_pages:
            raise ValueError(
                f"Duplicate virtual page mapping: {virtual_page}"
            )

        mapped_pages.add(virtual_page)

    test_addresses = data["test_addresses"]

    if not isinstance(test_addresses, list):
        raise ValueError("test_addresses must be a list")

    for index, address in enumerate(test_addresses):

        if (
            isinstance(address, bool)
            or not isinstance(address, int)
            or address < 0
        ):
            raise ValueError(
                f"Test address {index} must be a non-negative integer"
            )

    return True


def run_simulator(input_file):

    input_path = Path(input_file)

    if not input_path.exists():
        print("Error: Input file not found:", input_path)
        return

    # Load configuration from JSON
    try:
        with input_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        validate_input_data(data)

    except json.JSONDecodeError as error:
        print("Error: Invalid JSON file:", error)
        return

    except (OSError, ValueError) as error:
        print("Error:", error)
        return

    page_size = data["page_size"]
    tlb_capacity = data["tlb_capacity"]

    # Create and populate page table
    page_table = PageTable()

    for entry in data["page_table"]:
        page_table.map_page(
            entry["virtual_page"],
            entry["physical_frame"]
        )

    # Create TLB
    tlb = TLB(capacity=tlb_capacity)

    # Create address translator
    translator = AddressTranslator(
        page_table,
        tlb,
        page_size=page_size
    )

    print("\n================================")
    print("VIRTUAL MEMORY SIMULATOR")
    print("================================")

    print("Input file:", input_path.name)
    print("Page size:", page_size)
    print("TLB capacity:", tlb_capacity)

    page_table.display()

    # Translate all test addresses
    for address in data["test_addresses"]:

        try:
            translator.translate(address)

        except ValueError as error:
            print("Invalid address:", error)

    # Display TLB and statistics
    tlb.display()
    tlb.statistics()

    # Display visual charts
    print("\nOpening visualization...")

    display_visualization(
        page_table,
        tlb,
        translator.translation_results
    )


if __name__ == "__main__":

    selected_file = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "inputs/test_input_1.json"
    )

    run_simulator(selected_file)

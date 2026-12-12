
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


def run_simulator(input_file):

    input_path = Path(input_file)

    if not input_path.exists():
        print("Error: Input file not found:", input_path)
        return

    # Load configuration from JSON
    with input_path.open("r", encoding="utf-8") as file:
        data = json.load(file)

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

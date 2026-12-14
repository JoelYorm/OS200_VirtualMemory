
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

from page_table import PageTable
from tlb import TLB


class AddressTranslator:

    def __init__(self, page_table, tlb, page_size=1024):

        # Validate page size
        if (
            isinstance(page_size, bool)
            or not isinstance(page_size, int)
            or page_size <= 0
        ):
            raise ValueError("Page size must be a positive integer")

        self.page_table = page_table
        self.tlb = tlb
        self.page_size = page_size

        self.translation_results = []

    def translate(self, virtual_address):

        # Validate virtual address
        if (
            isinstance(virtual_address, bool)
            or not isinstance(virtual_address, int)
            or virtual_address < 0
        ):
            raise ValueError(
                "Virtual address must be a non-negative integer"
            )

        virtual_page = virtual_address // self.page_size
        offset = virtual_address % self.page_size

        print("\nADDRESS TRANSLATION")
        print("--------------------------")
        print("Virtual Address:", virtual_address)
        print("Virtual Page:", virtual_page)
        print("Offset:", offset)

        physical_frame = self.tlb.lookup(virtual_page)

        if physical_frame is None:

            status = "TLB MISS"

            physical_frame = self.page_table.get_frame(virtual_page)

            if physical_frame is None:

                print("PAGE FAULT: Page not found in memory")

                self.translation_results.append({
                    "virtual_address": virtual_address,
                    "virtual_page": virtual_page,
                    "offset": offset,
                    "physical_frame": None,
                    "physical_address": None,
                    "status": "PAGE FAULT"
                })

                return None

            self.tlb.insert(virtual_page, physical_frame)

        else:
            status = "TLB HIT"

        physical_address = (
            physical_frame * self.page_size
        ) + offset

        print("Physical Frame:", physical_frame)
        print("Physical Address:", physical_address)

        self.translation_results.append({
            "virtual_address": virtual_address,
            "virtual_page": virtual_page,
            "offset": offset,
            "physical_frame": physical_frame,
            "physical_address": physical_address,
            "status": status
        })

        return physical_address


if __name__ == "__main__":

    page_table = PageTable()

    page_table.map_page(0, 5)
    page_table.map_page(1, 2)
    page_table.map_page(2, 7)
    page_table.map_page(3, 1)

    tlb = TLB(capacity=4)

    translator = AddressTranslator(
        page_table,
        tlb,
        page_size=1024
    )

    test_addresses = [2500, 2600, 1500, 2500, 4500]

    for address in test_addresses:
        translator.translate(address)

    tlb.display()
    tlb.statistics()

    print("\nRECORDED TRANSLATION RESULTS")
    print("--------------------------")

    for result in translator.translation_results:
        print(result)

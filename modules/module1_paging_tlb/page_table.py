
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

class PageTable:

    def __init__(self):
        self.entries = {}

    def map_page(self, virtual_page, physical_frame):

        # Validate virtual page number
        if (
            isinstance(virtual_page, bool)
            or not isinstance(virtual_page, int)
            or virtual_page < 0
        ):
            raise ValueError("Virtual page must be a non-negative integer")

        # Validate physical frame number
        if (
            isinstance(physical_frame, bool)
            or not isinstance(physical_frame, int)
            or physical_frame < 0
        ):
            raise ValueError("Physical frame must be a non-negative integer")

        self.entries[virtual_page] = physical_frame

    def get_frame(self, virtual_page):
        return self.entries.get(virtual_page)

    def display(self):
        print("\nPAGE TABLE")
        print("--------------------------")
        print("Virtual Page | Physical Frame")

        for page, frame in self.entries.items():
            print(f"{page:^12} | {frame:^15}")


if __name__ == "__main__":

    page_table = PageTable()

    page_table.map_page(0, 5)
    page_table.map_page(1, 2)
    page_table.map_page(2, 7)
    page_table.map_page(3, 1)

    page_table.display()

    print("\nFrame for virtual page 2:", page_table.get_frame(2))


# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

class TLB:

    def __init__(self, capacity=4):

        if (
            isinstance(capacity, bool)
            or not isinstance(capacity, int)
            or capacity <= 0
        ):
            raise ValueError("TLB capacity must be a positive integer")

        self.capacity = capacity
        self.entries = {}
        self.hits = 0
        self.misses = 0

    def _validate_page_number(self, virtual_page):

        if (
            isinstance(virtual_page, bool)
            or not isinstance(virtual_page, int)
            or virtual_page < 0
        ):
            raise ValueError(
                "Virtual page must be a non-negative integer"
            )

    def _validate_frame_number(self, physical_frame):

        if (
            isinstance(physical_frame, bool)
            or not isinstance(physical_frame, int)
            or physical_frame < 0
        ):
            raise ValueError(
                "Physical frame must be a non-negative integer"
            )

    def lookup(self, virtual_page):

        self._validate_page_number(virtual_page)

        if virtual_page in self.entries:
            self.hits += 1
            print("TLB HIT!")
            return self.entries[virtual_page]

        self.misses += 1
        print("TLB MISS!")
        return None

    def insert(self, virtual_page, physical_frame):

        self._validate_page_number(virtual_page)
        self._validate_frame_number(physical_frame)

        if virtual_page in self.entries:
            return

        if len(self.entries) >= self.capacity:
            oldest_page = next(iter(self.entries))
            del self.entries[oldest_page]

        self.entries[virtual_page] = physical_frame

    def display(self):

        print("\nTLB ENTRIES")
        print("--------------------------")

        for page, frame in self.entries.items():
            print(f"Virtual Page {page} -> Frame {frame}")

    def get_statistics(self):

        total = self.hits + self.misses

        hit_rate = (
            self.hits / total * 100
            if total else 0
        )

        return {
            "hits": self.hits,
            "misses": self.misses,
            "total": total,
            "hit_rate": round(hit_rate, 2)
        }

    def statistics(self):

        stats = self.get_statistics()

        print("\nTLB STATISTICS")
        print("--------------------------")
        print("Hits:", stats["hits"])
        print("Misses:", stats["misses"])
        print("Hit Rate:", stats["hit_rate"], "%")


if __name__ == "__main__":

    tlb = TLB(capacity=4)

    tlb.insert(2, 7)

    tlb.lookup(2)
    tlb.lookup(3)

    tlb.display()
    tlb.statistics()

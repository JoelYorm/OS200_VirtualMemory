
# Module Owner: Yirenkyi Prince
# Student Index: 225CS02000335
# Module: Module 1 - Paging Address Translation with TLB

import matplotlib.pyplot as plt


def display_visualization(page_table, tlb, translation_results):

    fig, axes = plt.subplots(1, 3, figsize=(16, 6))

    fig.suptitle(
        "Virtual Memory: Paging Address Translation with TLB",
        fontsize=15,
        fontweight="bold"
    )

    # 1. Page Table Mapping
    pages = list(page_table.entries.keys())
    frames = list(page_table.entries.values())

    axes[0].bar(
        [str(page) for page in pages],
        frames
    )

    axes[0].set_title("Page Table Mapping")
    axes[0].set_xlabel("Virtual Page")
    axes[0].set_ylabel("Physical Frame")
    axes[0].grid(axis="y", alpha=0.3)

    # 2. TLB Statistics
    hits = tlb.hits
    misses = tlb.misses

    axes[1].bar(
        ["Hits", "Misses"],
        [hits, misses]
    )

    axes[1].set_title("TLB Performance")
    axes[1].set_ylabel("Number of Lookups")
    axes[1].grid(axis="y", alpha=0.3)

    # 3. Address Translation Results
    addresses = [
        str(result["virtual_address"])
        for result in translation_results
    ]

    physical_addresses = [
        result["physical_address"]
        if result["physical_address"] is not None
        else 0
        for result in translation_results
    ]

    labels = [
        result["status"]
        for result in translation_results
    ]

    axes[2].bar(
        addresses,
        physical_addresses
    )

    axes[2].set_title("Address Translation Results")
    axes[2].set_xlabel("Virtual Address")
    axes[2].set_ylabel("Physical Address")
    axes[2].tick_params(axis="x", rotation=45)

    for index, label in enumerate(labels):

        axes[2].text(
            index,
            physical_addresses[index],
            label,
            ha="center",
            va="bottom",
            fontsize=8
        )

    axes[2].grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.show()

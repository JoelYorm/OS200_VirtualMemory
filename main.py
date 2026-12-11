
"""
Virtual Memory Simulator
Main Program
"""

import matplotlib.pyplot as plt

from modules.input_loader import load_test_case
from modules.page_replacement import (
    compare_algorithms,
    fifo_page_replacement,
    lru_page_replacement,
    optimal_page_replacement,
    clock_page_replacement
)


def display_frame_history(result):
    """Display the step-by-step frame history of an algorithm."""

    print("\n" + "=" * 60)
    print(result["algorithm"].upper())
    print("=" * 60)

    print(f'{"Page":<12} {"Frames":<30} {"Status":<12}')
    print("-" * 60)

    for step in result["history"]:
        page = step["page"]
        frames = str(step["frames"])
        status = step["status"]

        print(f"{page:<12} {frames:<30} {status:<12}")

    print("-" * 60)
    print("Total faults:", result["page_faults"])
    print("Total hits:", result["page_hits"])


def main():
    print("=" * 45)
    print("       VIRTUAL MEMORY SIMULATOR")
    print("=" * 45)

    # Select test case
    while True:
        try:
            choice = int(input("Select test case (1, 2, or 3): "))

            if choice in [1, 2, 3]:
                break

            print("Please select 1, 2, or 3.")

        except ValueError:
            print("Invalid input. Enter a number.")

    # Load selected test case
    file_path = f"data/test_case_{choice}.json"
    pages, default_frames = load_test_case(file_path)

    print("\nSelected Test Case:", choice)
    print("Page Reference Sequence:", pages)
    print("Default Number of Frames:", default_frames)

    # Change frame count
    while True:
        frame_input = input(
            "\nEnter number of frames "
            "(press Enter to use default): "
        )

        if frame_input.strip() == "":
            frames = default_frames
            break

        try:
            frames = int(frame_input)

            if frames > 0:
                break

            print("Number of frames must be greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")

    print("\nUsing", frames, "frames.")

    # Run all algorithms
    algorithm_functions = [
        fifo_page_replacement,
        lru_page_replacement,
        optimal_page_replacement,
        clock_page_replacement
    ]

    detailed_results = [
        algorithm(pages, frames)
        for algorithm in algorithm_functions
    ]

    # Display frame histories
    for result in detailed_results:
        display_frame_history(result)

    # Compare algorithms
    results = compare_algorithms(pages, frames)

    print("\n" + "=" * 60)
    print("FINAL ALGORITHM COMPARISON")
    print("=" * 60)

    for result in results:
        print(
            f'{result["algorithm"]}: '
            f'{result["page_faults"]} faults, '
            f'{result["page_hits"]} hits, '
            f'Fault rate: {result["fault_rate"]}%, '
            f'Hit rate: {result["hit_rate"]}%'
        )

    # Create chart
    algorithms = [result["algorithm"] for result in results]
    faults = [result["page_faults"] for result in results]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(algorithms, faults)

    plt.title(f"Page Fault Comparison ({frames} Frames)")
    plt.xlabel("Page Replacement Algorithms")
    plt.ylabel("Number of Page Faults")
    plt.ylim(0, max(faults) + 3)
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            str(int(height)),
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    chart_name = f"page_fault_comparison_case_{choice}.png"
    plt.savefig(chart_name)

    print("\nChart saved as", chart_name)

    plt.show()


if __name__ == "__main__":
    main()

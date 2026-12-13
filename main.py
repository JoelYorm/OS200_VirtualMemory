
"""
Virtual Memory Simulator
Central Main Program

Modules:
1. Paging Address Translation with TLB
2. Page Replacement Algorithms
3. Belady's Anomaly Analysis
"""

import subprocess
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from modules.input_loader import load_test_case
from modules.page_replacement import (
    compare_algorithms,
    fifo_page_replacement,
    lru_page_replacement,
    optimal_page_replacement,
    clock_page_replacement
)

from modules.beladys_anomaly import (
    compare_fifo_frames,
    find_beladys_anomaly,
    print_anomaly_results,
    print_fifo_frame_table,
    save_fifo_fault_graph
)


PROJECT_DIR = Path(__file__).resolve().parent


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


def run_page_replacement():
    """Run Module 2: Page Replacement."""

    print("\n" + "=" * 45)
    print("       PAGE REPLACEMENT MODULE")
    print("=" * 45)

    while True:
        try:
            choice = int(input("Select test case (1, 2, or 3): "))

            if choice in [1, 2, 3]:
                break

            print("Please select 1, 2, or 3.")

        except ValueError:
            print("Invalid input. Enter a number.")

    file_path = PROJECT_DIR / "data" / f"test_case_{choice}.json"
    pages, default_frames = load_test_case(file_path)

    print("\nSelected Test Case:", choice)
    print("Page Reference Sequence:", pages)
    print("Default Number of Frames:", default_frames)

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

    for result in detailed_results:
        display_frame_history(result)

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
    plt.savefig(PROJECT_DIR / chart_name)

    print("\nChart saved as", chart_name)

    plt.show()


def run_beladys_anomaly():
    """Run Module 3: Belady's Anomaly."""

    print("\n" + "=" * 45)
    print("       BELADY'S ANOMALY MODULE")
    print("=" * 45)

    file_path = PROJECT_DIR / "data" / "belady_anomaly.json"
    pages, default_frames = load_test_case(file_path)

    print("\nPage Reference Sequence:", pages)

    while True:
        try:
            max_frames = int(input("Enter maximum number of frames to test: "))

            if max_frames > 0:
                break

            print("Enter a number greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")

    results = compare_fifo_frames(pages, max_frames)

    anomalies = find_beladys_anomaly(results)

    print_anomaly_results(results, anomalies)

    while True:
        try:
            frame_count = int(input("\nEnter frames for the step-by-step table: "))

            if 1 <= frame_count <= max_frames:
                break

            print(f"Enter a number between 1 and {max_frames}.")

        except ValueError:
            print("Please enter a valid whole number.")

    print_fifo_frame_table(pages, frame_count)

    save_fifo_fault_graph(results)


def run_paging_tlb():
    """Run Module 1: Paging Address Translation with TLB."""

    print("\nStarting Module 1: Paging Address Translation with TLB...")

    module_directory = PROJECT_DIR / "modules" / "module1_paging_tlb"

    subprocess.run(
        [sys.executable, "main.py"],
        cwd=module_directory,
        check=False
    )


def main():
    """Display the central simulator menu."""

    while True:
        print("\n" + "=" * 50)
        print("          VIRTUAL MEMORY SIMULATOR")
        print("=" * 50)
        print("1. Paging Address Translation with TLB")
        print("2. Page Replacement Algorithms")
        print("3. Belady's Anomaly Analysis")
        print("0. Exit")
        print("=" * 50)

        choice = input("Select a module: ").strip()

        if choice == "1":
           run_paging_tlb()

        elif choice == "2":
           run_page_replacement()

        elif choice == "3":
            run_beladys_anomaly()

        elif choice == "0":
            print("\nExiting Virtual Memory Simulator. Goodbye!")
            break

        else:
            print("\nInvalid selection. Please choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()

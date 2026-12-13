"""
Module 3: Belady's Anomaly and Page Faults vs Number of Frames
Owner: Abitty Samuel Kekeli

This module runs FIFO for a range of frame counts, reports page faults,
detects Belady's Anomaly, displays a step-by-step frame table,
and optionally saves a graph.
"""

import argparse
import json


def fifo_page_faults(reference_string, frame_count):
    """Return (fault_count, step_rows) for FIFO page replacement."""

    if frame_count < 1:
        raise ValueError("The number of frames must be at least 1.")

    frames = []
    next_to_replace = 0
    faults = 0
    steps = []

    for page in reference_string:
        page_fault = page not in frames

        if page_fault:
            faults += 1

            if len(frames) < frame_count:
                frames.append(page)
            else:
                frames[next_to_replace] = page
                next_to_replace = (next_to_replace + 1) % frame_count

        steps.append({
            "page": page,
            "frames": frames.copy(),
            "fault": page_fault,
            "total_faults": faults
        })

    return faults, steps


def print_frame_table(reference_string, frame_count):
    """Display the step-by-step FIFO frame table."""

    faults, steps = fifo_page_faults(reference_string, frame_count)

    print(f"\nFIFO STEP-BY-STEP FRAME TABLE ({frame_count} FRAMES)")
    print("=" * 65)

    print(f"{'Page':<10}", end="")

    for i in range(frame_count):
        print(f"{'Frame ' + str(i + 1):<12}", end="")

    print(f"{'Result':<12}{'Total Faults'}")
    print("-" * 65)

    for step in steps:
        print(f"{str(step['page']):<10}", end="")

        for i in range(frame_count):
            if i < len(step["frames"]):
                value = step["frames"][i]
            else:
                value = "-"

            print(f"{str(value):<12}", end="")

        result = "FAULT" if step["fault"] else "HIT"

        print(
            f"{result:<12}"
            f"{step['total_faults']}"
        )

    print("-" * 65)
    print(f"Total page faults: {faults}")


def compare_frame_counts(reference_string, max_frames):
    """Run FIFO using 1 through max_frames frames."""

    if max_frames < 1:
        raise ValueError("Maximum frames must be at least 1.")

    results = []

    for count in range(1, max_frames + 1):
        faults, _ = fifo_page_faults(reference_string, count)

        results.append({
            "frames": count,
            "page_faults": faults
        })

    return results


def find_beladys_anomaly(results):
    """Return frame-count transitions where more frames caused more faults."""

    anomalies = []

    for previous, current in zip(results, results[1:]):
        if current["page_faults"] > previous["page_faults"]:
            anomalies.append({
                "from_frames": previous["frames"],
                "from_faults": previous["page_faults"],
                "to_frames": current["frames"],
                "to_faults": current["page_faults"]
            })

    return anomalies


def load_reference_string(file_path):
    """Load a JSON file containing a reference_string list."""

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    reference_string = data.get("reference_string")

    if not isinstance(reference_string, list) or not reference_string:
        raise ValueError(
            "Input JSON must contain a non-empty reference_string list."
        )

    if any(not isinstance(page, (int, str)) for page in reference_string):
        raise ValueError(
            "Each page reference must be a number or a string."
        )

    return reference_string


def print_results(results, anomalies):
    """Display page faults for different frame counts."""

    print("\nFIFO: PAGE FAULTS VERSUS NUMBER OF FRAMES")
    print("----------------------------------------")
    print(f"{'Frames':<12}{'Page faults':<12}")

    for row in results:
        print(f"{row['frames']:<12}{row['page_faults']:<12}")

    if anomalies:
        print("\nBELADY'S ANOMALY DETECTED!")

        for item in anomalies:
            print(
                f"Increasing frames from {item['from_frames']} to "
                f"{item['to_frames']} increased page faults from "
                f"{item['from_faults']} to {item['to_faults']}."
            )

    else:
        print("\nNo Belady's Anomaly detected for this input and frame range.")


def save_graph(results, output_path="page_faults_graph.png"):
    """Save a line graph of frame count against page faults."""

    try:
        import matplotlib.pyplot as plt

    except ImportError as error:
        raise RuntimeError(
            "Matplotlib is missing. Install it with: "
            "python -m pip install matplotlib"
        ) from error

    frame_counts = [row["frames"] for row in results]
    page_faults = [row["page_faults"] for row in results]

    plt.figure(figsize=(8, 5))
    plt.plot(frame_counts, page_faults, marker="o")
    plt.title("FIFO: Page Faults vs Number of Frames")
    plt.xlabel("Number of Frames")
    plt.ylabel("Number of Page Faults")
    plt.xticks(frame_counts)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

    print(f"\nGraph saved as: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Demonstrate Belady's Anomaly using FIFO page replacement."
    )

    parser.add_argument(
        "input_file",
        help="Path to a JSON input file."
    )

    parser.add_argument(
        "--max-frames",
        type=int,
        default=6,
        help="Run experiments from 1 frame up to this number."
    )

    parser.add_argument(
        "--frames",
        type=int,
        default=3,
        help="Number of frames to use in the step-by-step table."
    )

    parser.add_argument(
        "--graph",
        action="store_true",
        help="Save a page-fault comparison graph."
    )

    args = parser.parse_args()

    reference_string = load_reference_string(args.input_file)

    print("Reference string:", reference_string)

    # Display the step-by-step frame table.
    print_frame_table(reference_string, args.frames)

    # Compare page faults across different frame counts.
    results = compare_frame_counts(
        reference_string,
        args.max_frames
    )

    anomalies = find_beladys_anomaly(results)

    print_results(results, anomalies)

    if args.graph:
        save_graph(results)


if __name__ == "__main__":
    main()
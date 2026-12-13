"""
Module 3: Belady's Anomaly
Owner: Abitty Samuel Kekeli
"""

from modules.page_replacement import fifo_page_replacement


def compare_fifo_frames(pages, max_frames):
    """Compare FIFO page faults using different frame counts."""

    if type(max_frames) is not int or max_frames <= 0:
        raise ValueError("Maximum frames must be a positive integer.")

    results = []

    for frame_count in range(1, max_frames + 1):
        result = fifo_page_replacement(pages, frame_count)

        results.append({
            "frames": frame_count,
            "page_faults": result["page_faults"]
        })

    return results


def find_beladys_anomaly(results):
    """Detect Belady's Anomaly."""

    if not isinstance(results, list):
        raise ValueError("Results must be provided as a list.")

    anomalies = []

    # Validate the results.
    for row in results:
        if not isinstance(row, dict):
            raise ValueError("Each result must be a dictionary.")

        if "frames" not in row or "page_faults" not in row:
            raise ValueError(
                "Each result must contain frames and page_faults."
            )

        if type(row["frames"]) is not int or row["frames"] <= 0:
            raise ValueError("Frame count must be a positive integer.")

        if type(row["page_faults"]) is not int or row["page_faults"] < 0:
            raise ValueError("Page faults must be a non-negative integer.")

    # Check that frame counts are consecutive and start at 1.
    for index, row in enumerate(results):
        expected_frames = index + 1

        if row["frames"] != expected_frames:
            raise ValueError(
                "Frame counts must be consecutive and start at 1."
            )

    # Detect increases in page faults.
    for previous, current in zip(results, results[1:]):
        if current["page_faults"] > previous["page_faults"]:
            anomalies.append({
                "from_frames": previous["frames"],
                "from_faults": previous["page_faults"],
                "to_frames": current["frames"],
                "to_faults": current["page_faults"]
            })

    return anomalies


def print_anomaly_results(results, anomalies):
    """Display the comparison and anomaly results."""

    print("\nFIFO: PAGE FAULTS VS NUMBER OF FRAMES")
    print("-------------------------------------")
    print(f'{"Frames":<15} {"Page Faults":<15}')

    for row in results:
        print(f'{row["frames"]:<15} {row["page_faults"]:<15}')

    if anomalies:
        print("\nBELADY'S ANOMALY DETECTED!")

        for anomaly in anomalies:
            print(
                f'Increasing frames from {anomaly["from_frames"]} '
                f'to {anomaly["to_frames"]} increased faults from '
                f'{anomaly["from_faults"]} to {anomaly["to_faults"]}.'
            )
    else:
        print("\nNo Belady's Anomaly detected.")


def print_fifo_frame_table(pages, frame_count):
    """Display FIFO execution step by step."""

    result = fifo_page_replacement(pages, frame_count)

    print("\nFIFO STEP-BY-STEP FRAME TABLE")
    print("=" * 60)
    print(f'{"Page":<12} {"Frames":<25} {"Status":<12}')
    print("-" * 60)

    for step in result["history"]:
        print(
            f'{step["page"]:<12} '
            f'{str(step["frames"]):<25} '
            f'{step["status"]:<12}'
        )

    print("-" * 60)
    print("Total page faults:", result["page_faults"])
    print("Total page hits:", result["page_hits"])


def save_fifo_fault_graph(results, output_path="beladys_anomaly.png"):
    """Generate a graph showing FIFO page faults for different frame counts."""

    if not isinstance(results, list) or not results:
        raise ValueError("Results must be a non-empty list.")

    # Validate graph input.
    for row in results:
        if not isinstance(row, dict):
            raise ValueError("Each result must be a dictionary.")

        if "frames" not in row or "page_faults" not in row:
            raise ValueError(
                "Each result must contain frames and page_faults."
            )

        if type(row["frames"]) is not int or row["frames"] <= 0:
            raise ValueError("Frame count must be a positive integer.")

        if type(row["page_faults"]) is not int or row["page_faults"] < 0:
            raise ValueError("Page faults must be a non-negative integer.")

    # Check that frame counts are consecutive and start at 1.
    for index, row in enumerate(results):
        expected_frames = index + 1

        if row["frames"] != expected_frames:
            raise ValueError(
                "Frame counts must be consecutive and start at 1."
            )

    import matplotlib.pyplot as plt

    # Extract frame counts and page faults.
    frames = [row["frames"] for row in results]
    faults = [row["page_faults"] for row in results]

    # Identify the points where page faults increase.
    anomaly_frames = []
    anomaly_faults = []

    for index in range(1, len(faults)):
        if faults[index] > faults[index - 1]:
            anomaly_frames.append(frames[index])
            anomaly_faults.append(faults[index])

    # Create the graph.
    plt.figure(figsize=(9, 5))

    # Draw the normal FIFO page-fault line.
    plt.plot(
        frames,
        faults,
        color="blue",
        marker="o",
        label="FIFO Page Faults"
    )

    # Highlight Belady's Anomaly points in red.
    if anomaly_frames:
        plt.scatter(
            anomaly_frames,
            anomaly_faults,
            color="red",
            s=100,
            label="Belady's Anomaly",
            zorder=3
        )

        # Label each anomaly point.
        for frame, fault in zip(anomaly_frames, anomaly_faults):
            plt.annotate(
                "Belady's Anomaly",
                (frame, fault),
                textcoords="offset points",
                xytext=(0, 10),
                ha="center"
            )

    # Add graph details.
    plt.title("Belady's Anomaly - FIFO Page Faults")
    plt.xlabel("Number of Frames")
    plt.ylabel("Number of Page Faults")

    plt.xticks(frames)
    plt.grid(True)
    plt.legend()

    # Save and display the graph.
    plt.savefig(output_path)

    print(f"\nGraph saved successfully as {output_path}")

    plt.show()
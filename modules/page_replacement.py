
"""
Module: Page Replacement Algorithms
Owner: Kwame Joel Yorm

Implements FIFO, LRU, Optimal, and Clock page replacement.
"""


def _validate_inputs(pages, num_frames):
    """Validate page references and frame count."""

    if type(num_frames) is not int or num_frames <= 0:
        raise ValueError("Number of frames must be a positive integer.")

    if not isinstance(pages, list):
        raise ValueError("Pages must be provided as a list.")

    if any(type(page) is not int or page < 0 for page in pages):
        raise ValueError("Every page must be a non-negative integer.")


def fifo_page_replacement(pages, num_frames):
    """Simulate FIFO page replacement."""

    _validate_inputs(pages, num_frames)

    frames = []
    page_faults = 0
    page_hits = 0
    history = []

    for page in pages:
        if page in frames:
            page_hits += 1
            status = "Hit"
        else:
            page_faults += 1
            status = "Fault"

            if len(frames) < num_frames:
                frames.append(page)
            else:
                frames.pop(0)
                frames.append(page)

        history.append({
            "page": page,
            "frames": frames.copy(),
            "status": status
        })

    return {
        "algorithm": "FIFO",
        "page_faults": page_faults,
        "page_hits": page_hits,
        "history": history
    }


def lru_page_replacement(pages, num_frames):
    """Simulate LRU page replacement."""

    _validate_inputs(pages, num_frames)

    frames = []
    last_used = {}
    page_faults = 0
    page_hits = 0
    history = []

    for current_time, page in enumerate(pages):

        if page in frames:
            page_hits += 1
            status = "Hit"
        else:
            page_faults += 1
            status = "Fault"

            if len(frames) < num_frames:
                frames.append(page)
            else:
                least_recently_used = min(
                    frames,
                    key=lambda p: last_used[p]
                )
                frames.remove(least_recently_used)
                frames.append(page)

        last_used[page] = current_time

        history.append({
            "page": page,
            "frames": frames.copy(),
            "status": status
        })

    return {
        "algorithm": "LRU",
        "page_faults": page_faults,
        "page_hits": page_hits,
        "history": history
    }


def optimal_page_replacement(pages, num_frames):
    """Simulate Optimal page replacement."""

    _validate_inputs(pages, num_frames)

    frames = []
    page_faults = 0
    page_hits = 0
    history = []

    for current_index, page in enumerate(pages):

        if page in frames:
            page_hits += 1
            status = "Hit"
        else:
            page_faults += 1
            status = "Fault"

            if len(frames) < num_frames:
                frames.append(page)
            else:
                future_pages = pages[current_index + 1:]

                next_uses = {}

                for frame_page in frames:
                    if frame_page in future_pages:
                        next_uses[frame_page] = future_pages.index(frame_page)
                    else:
                        next_uses[frame_page] = float("inf")

                page_to_replace = max(
                    frames,
                    key=lambda p: next_uses[p]
                )

                frames.remove(page_to_replace)
                frames.append(page)

        history.append({
            "page": page,
            "frames": frames.copy(),
            "status": status
        })

    return {
        "algorithm": "Optimal",
        "page_faults": page_faults,
        "page_hits": page_hits,
        "history": history
    }


def clock_page_replacement(pages, num_frames):
    """Simulate Clock page replacement."""

    _validate_inputs(pages, num_frames)

    frames = [None] * num_frames
    reference_bits = [0] * num_frames

    pointer = 0
    page_faults = 0
    page_hits = 0
    history = []

    for page in pages:

        if page in frames:
            page_hits += 1
            status = "Hit"

            page_index = frames.index(page)
            reference_bits[page_index] = 1

        else:
            page_faults += 1
            status = "Fault"

            while (
                frames[pointer] is not None
                and reference_bits[pointer] == 1
            ):
                reference_bits[pointer] = 0
                pointer = (pointer + 1) % num_frames

            frames[pointer] = page
            reference_bits[pointer] = 1

            pointer = (pointer + 1) % num_frames

        history.append({
            "page": page,
            "frames": frames.copy(),
            "reference_bits": reference_bits.copy(),
            "status": status
        })

    return {
        "algorithm": "Clock",
        "page_faults": page_faults,
        "page_hits": page_hits,
        "history": history
    }


def compare_algorithms(pages, num_frames):
    """Compare all four page replacement algorithms."""

    _validate_inputs(pages, num_frames)

    algorithms = [
        fifo_page_replacement,
        lru_page_replacement,
        optimal_page_replacement,
        clock_page_replacement
    ]

    comparison = []

    for algorithm in algorithms:
        result = algorithm(pages, num_frames)

        total = len(pages)

        fault_rate = (
            result["page_faults"] / total * 100
            if total else 0
        )

        hit_rate = (
            result["page_hits"] / total * 100
            if total else 0
        )

        comparison.append({
            "algorithm": result["algorithm"],
            "page_faults": result["page_faults"],
            "page_hits": result["page_hits"],
            "fault_rate": round(fault_rate, 2),
            "hit_rate": round(hit_rate, 2)
        })

    return comparison

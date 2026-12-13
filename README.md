# OS200 Virtual Memory Simulator – Module 3

**Module:** Belady's Anomaly and Page Faults versus Number of Frames  
**Module Owner:** Abitty Samuel Kekeli

## 1. Introduction

This module demonstrates the FIFO (First-In, First-Out) page replacement algorithm.

It shows how page faults change when the number of available memory frames increases. It also demonstrates Belady's Anomaly, which occurs when increasing the number of frames unexpectedly increases the number of page faults.

## 2. Features

- Implements the FIFO page replacement algorithm.
- Displays a step-by-step frame table.
- Counts total page faults.
- Compares page faults across different numbers of frames.
- Detects Belady's Anomaly.
- Generates a graph of page faults versus number of frames.
- Supports JSON input files.
- Includes 9 unit tests.

## 3. Requirements

You need:

- Python 3 installed.
- Matplotlib for graph generation.

## 4. Installation

Open a terminal inside the project folder.

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## 5. Running the Simulator

To run the simulator using the Belady's Anomaly example:

```bash
python module3.py inputs/belady_anomaly.json --max-frames 6 --frames 3 --graph
```

### Command options

- `inputs/belady_anomaly.json`: The input file containing the reference string.
- `--max-frames 6`: Tests frame counts from 1 to 6.
- `--frames 3`: Displays the step-by-step frame table using 3 frames.
- `--graph`: Generates a graph showing page faults against the number of frames.

You can change the number of frames. For example:

```bash
python module3.py inputs/belady_anomaly.json --max-frames 6 --frames 4 --graph
```

## 6. Input Files

The `inputs` folder contains three test cases:

| File                  | Purpose                                   |
| --------------------- | ----------------------------------------- |
| `belady_anomaly.json` | Demonstrates Belady's Anomaly.            |
| `normal_case.json`    | Tests a normal page replacement scenario. |
| `edge_case.json`      | Tests an edge case.                       |

## 7. Running Unit Tests

To execute the unit tests, run:

```bash
python -m unittest discover -s tests -v
```

The test suite contains 9 tests covering:

1. FIFO known-answer verification.
2. Belady's Anomaly detection.
3. Repeated page references.
4. Invalid frame counts.
5. One-frame scenarios.
6. Empty reference strings.
7. Frame table information.
8. Scenarios without Belady's Anomaly.
9. Frame table output.

All 9 tests should pass.

## 8. Understanding Belady's Anomaly

The following reference string demonstrates Belady's Anomaly:

```text
1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5
```

Using FIFO:

| Number of Frames | Page Faults |
| ---------------: | ----------: |
|                1 |          12 |
|                2 |          12 |
|                3 |           9 |
|                4 |          10 |
|                5 |           5 |
|                6 |           5 |

Notice that increasing the number of frames from 3 to 4 increases page faults from 9 to 10.

This demonstrates Belady's Anomaly.

## 9. Project Structure

```text
module3/
│
├── module3.py
├── requirements.txt
├── README.md
│
├── inputs/
│   ├── belady_anomaly.json
│   ├── normal_case.json
│   └── edge_case.json
│
└── tests/
    └── test_module3.py
```

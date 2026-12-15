# OS200 Group Semester Project – Virtual Memory Simulator

## 1. Project Overview

The Virtual Memory Simulator is a Python-based application developed for the OS200 Operating Systems group semester project at Valley View University.

The project demonstrates important virtual memory management concepts, including paging with a Translation Lookaside Buffer (TLB), page replacement algorithms, and Belady's anomaly.

The application provides step-by-step simulation results, performance statistics, and graphical visualizations to help users understand how operating systems manage memory.

The simulator integrates three modules into one central application, allowing users to select and run each module independently.

## 2. Project Objectives

The main objectives are to:

- Demonstrate how virtual memory works.
- Simulate paging and address translation using a TLB.
- Implement different page replacement algorithms.
- Calculate page faults and page hits.
- Compare the performance of replacement algorithms.
- Demonstrate Belady's anomaly using FIFO page replacement.
- Display step-by-step frame changes.
- Provide graphical visualizations of simulation results.
- Test the correctness of the implemented modules.

## 3. Project Members and Responsibilities

| Member               | Module   | Responsibility                      |
| -------------------- | -------- | ----------------------------------- |
| Prince Yirenkyi      | Module 1 | Paging Address Translation with TLB |
| Kwame Joel Yorm      | Module 2 | Page Replacement Algorithms         |
| Abitty Samuel Kekeli | Module 3 | Belady's Anomaly                    |

Each member is responsible for implementing, testing, documenting, and explaining their assigned module.

## 4. Implemented Features

### Module 1: Paging Address Translation with TLB

**Implemented by Prince Yirenkyi.**

Features include:

- Logical address translation.
- Page table implementation.
- Translation Lookaside Buffer (TLB) simulation.
- TLB hit and miss tracking.
- Physical address calculation.
- Page fault handling.
- Graphical visualization of translation results.
- Configurable page size and TLB capacity using JSON input.
- Input validation and error handling.
- TLB performance statistics.

### Module 2: Page Replacement Algorithms

**Implemented by Kwame Joel Yorm.**

The module implements four page replacement algorithms:

1. **FIFO (First-In, First-Out):** Replaces the page that entered memory first.
2. **LRU (Least Recently Used):** Replaces the page that has not been used for the longest time.
3. **Optimal Page Replacement:** Replaces the page whose next use is furthest in the future.
4. **Clock Page Replacement:** Uses reference bits and a circular pointer to select pages for replacement.

Other features include:

- JSON-based test case loading.
- User-selected frame count.
- Step-by-step frame history.
- Page fault and page hit calculations.
- Fault rate and hit rate calculations.
- Algorithm performance comparison.
- Graphical comparison using Matplotlib.
- Unit testing using Python's `unittest` framework.

### Module 3: Belady's Anomaly

**Implemented by Abitty Samuel Kekeli.**

This module demonstrates Belady's anomaly using the FIFO page replacement algorithm.

Features include:

- A predefined page reference sequence.
- User-selected maximum number of frames to test.
- FIFO page fault calculation for different frame counts.
- Detection of Belady's anomaly.
- Identification of cases where increasing the number of frames increases page faults.
- Step-by-step FIFO frame table.
- Page fault and page hit totals.
- Graphical visualization of page faults against the number of frames.
- Graphical highlighting of Belady's anomaly points.

The module uses the following page reference sequence:

```text
[1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
```

For this sequence, the simulation demonstrates:

| Number of Frames | FIFO Page Faults |
| ---------------: | ---------------: |
|                1 |               12 |
|                2 |               12 |
|                3 |                9 |
|                4 |               10 |

The results demonstrate Belady's anomaly because increasing the number of frames from 3 to 4 increases the number of page faults from 9 to 10.

## 5. Project Folder Structure

The integrated project is organized as follows:

```text
OS200_VirtualMemory/
|
|-- data/
|   |-- test_case_1.json
|   |-- test_case_2.json
|   |-- test_case_3.json
|   |-- belady_anomaly.json
|
|-- modules/
|   |-- module1_paging_tlb/
|   |   |-- inputs/
|   |   |-- address_translation.py
|   |   |-- main.py
|   |   |-- page_table.py
|   |   |-- tlb.py
|   |   |-- visualization.py
|   |   |-- test_address_translation.py
|   |   |-- test_tlb_replacement.py
|   |   |-- README.md
|   |
|   |-- input_loader.py
|   |-- page_replacement.py
|   |-- beladys_anomaly.py
|
|-- tests/
|   |-- test_replacement.py
|   |-- test_beladys_anomaly.py
|
|-- main.py
|-- hand_worked_example.md
|-- page_fault_comparison_case_1.png
|-- page_fault_comparison_case_2.png
|-- page_fault_comparison_case_3.png
|-- README.md
|-- .gitignore
```

## 6. Software Requirements

The following software is required:

- Python 3
- pip package manager
- Matplotlib
- Git
- Visual Studio Code or another Python-compatible editor

## 7. Installation and Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Install Matplotlib

Open a terminal in the project directory and run:

```bash
python -m pip install matplotlib
```

### Step 3: Open the Project

Open the project folder in Visual Studio Code.

## 8. Running the Simulator

Start the central application using:

```bash
python main.py
```

The central menu provides the following options:

### Option 1: Paging Address Translation with TLB

- Runs Module 1.
- Demonstrates virtual address translation.
- Displays page table and TLB operations.
- Shows TLB hits and misses.
- Calculates physical addresses.
- Opens the Module 1 visualization.

### Option 2: Page Replacement Algorithms

- Runs Module 2.
- Allows the user to select a JSON test case.
- Allows the user to change the number of frames.
- Displays FIFO, LRU, Optimal, and Clock results.
- Shows step-by-step frame changes.
- Calculates page faults, page hits, fault rates, and hit rates.
- Generates page fault comparison charts.

### Option 3: Belady's Anomaly Analysis

- Runs Module 3.
- Displays the page reference sequence.
- Allows the user to select the maximum number of frames to test.
- Calculates FIFO page faults for different frame counts.
- Detects and reports Belady's anomaly when it occurs.
- Displays a step-by-step FIFO frame table.
- Generates a graph showing page faults against the number of frames.
- Highlights Belady's anomaly points on the graph.

### Option 0: Exit

Closes the simulator.

## 9. Running Unit Tests

The project uses Python's built-in `unittest` framework.

### Shared Project Tests

Run:

```bash
python -m unittest discover -s tests -v
```

The shared project test suite currently reports **37 passing tests**.

These tests cover:

- Page replacement algorithms.
- Input loading and validation.
- Belady's anomaly detection.
- FIFO frame comparison.
- Invalid frame count handling.
- Cases where Belady's anomaly does not occur.
- Graph input validation and edge cases.

### Module 1 Tests

Run:

```bash
python -m unittest discover -s modules/module1_paging_tlb -p "test_*.py" -v
```

The Module 1 test suite currently reports **49 passing tests**.

These tests cover:

- Correct physical address calculation.
- Invalid address handling.
- Page fault handling.
- TLB hit and miss functionality.
- FIFO TLB replacement.
- TLB input validation.
- Page table validation.
- JSON input validation.
- Translation result recording.
- TLB statistics reporting.

### Overall Test Results

| Test Suite           | Passing Tests |
| -------------------- | ------------: |
| Shared Project Tests |            37 |
| Module 1             |            49 |
| **Total**            |        **86** |

Both test suites passed during the latest verification, with **86 tests passing in total**.

## 10. Test Cases

### Module 1

Module 1 includes JSON inputs for:

- Standard address translation.
- Different page sizes and TLB capacities.
- Boundary addresses and page faults.

### Module 2

Module 2 includes three test cases:

- Basic page replacement.
- A page sequence that demonstrates differences between replacement algorithms.
- An edge case involving one frame and repeated pages.

### Module 3

Module 3 uses `belady_anomaly.json` to provide a page reference sequence for demonstrating Belady's anomaly.

## 11. Hand-Worked Example

The file `hand_worked_example.md` contains manual, step-by-step calculations for the four page replacement algorithms.

It includes:

- Frame contents.
- Page faults.
- Page hits.
- Performance rates.

These calculations provide a manual reference for understanding and checking the simulation results.

## 12. Performance Comparison

Module 2 compares the four page replacement algorithms using total page faults, total page hits, page fault rate, and page hit rate.

For test case 2 using three frames, the results are:

| Algorithm | Page Faults | Page Hits | Fault Rate | Hit Rate |
| --------- | ----------: | --------: | ---------: | -------: |
| FIFO      |          10 |         3 |     76.92% |   23.08% |
| LRU       |           9 |         4 |     69.23% |   30.77% |
| Optimal   |           7 |         6 |     53.85% |   46.15% |
| Clock     |           9 |         4 |     69.23% |   30.77% |

The results show that Optimal Page Replacement produces the fewest page faults for this particular test case.

Matplotlib is used to generate graphical comparisons of page faults.

## 13. Belady's Anomaly Results

Module 3 demonstrates how FIFO can produce more page faults even when the number of available frames increases.

Using the reference sequence:

```text
[1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
```

The FIFO results are:

| Number of Frames | Page Faults |
| ---------------: | ----------: |
|                1 |          12 |
|                2 |          12 |
|                3 |           9 |
|                4 |          10 |
|                5 |           5 |

The results show that increasing the number of frames from 3 to 4 increases page faults from 9 to 10. This demonstrates Belady's anomaly.

A graph is generated to visualize the relationship between the number of frames and the number of FIFO page faults, with the anomaly points highlighted.

## 14. Version Control and Collaboration

Git and GitHub are used to manage the project source code and group contributions.

The project is maintained in a shared GitHub repository. Members contribute to their assigned modules, and changes are shared through branches and pull requests for review and integration.

Repository:

https://github.com/JoelYorm/OS200_VirtualMemory

The three modules have been integrated into the central application.

## 15. Conclusion

The Virtual Memory Simulator provides a practical demonstration of important operating system memory management concepts.

The integrated application contains three modules:

1. Paging Address Translation with TLB.
2. Page Replacement Algorithms.
3. Belady's Anomaly Analysis.

The simulator demonstrates address translation, TLB operations, four page replacement algorithms, page fault and hit calculations, and Belady's anomaly.

Step-by-step simulation tables, performance statistics, graphical visualizations, and unit tests help users understand and evaluate the behaviour of the implemented memory management techniques.

The latest verification confirmed that the two test suites passed a combined total of **86 tests**.

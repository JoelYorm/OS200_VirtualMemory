# OS200 Group Semester Project – Virtual Memory Simulator

## 1. Project Overview

The Virtual Memory Simulator is a Python-based application developed for the OS200 Operating Systems group semester project at Valley View University.

The project demonstrates important virtual memory management concepts, including paging with a Translation Lookaside Buffer (TLB), page replacement algorithms, and Belady's anomaly.

The application provides step-by-step simulation results, performance statistics, and graphical visualizations to help users understand how operating systems manage memory.

## 2. Project Objectives

The main objectives are to:

- Demonstrate how virtual memory works.
- Simulate paging and address translation using a TLB.
- Implement different page replacement algorithms.
- Calculate page faults and page hits.
- Compare the performance of replacement algorithms.
- Display step-by-step frame changes.
- Provide graphical comparisons.
- Test the correctness of the implemented modules.

## 3. Project Members and Responsibilities

| Member | Module | Responsibility |
|---|---|---|
| Prince Yirenkyi | Module 1 | Paging Address Translation with TLB |
| Kwame Joel Yorm | Module 2 | Page Replacement Algorithms |
| Abitty Samuel Kekeli | Module 3 | Belady's Anomaly |

Each member is responsible for implementing, testing, documenting, and explaining their assigned module.

## 4. Implemented Features

### Module 1: Paging Address Translation with TLB

Implemented by Prince Yirenkyi.

Features include:

- Logical address translation.
- Page table implementation.
- TLB simulation.
- TLB hit and miss tracking.
- Physical address calculation.
- Page fault handling.
- Graphical visualization of translation results.

### Module 2: Page Replacement Algorithms

Implemented by Kwame Joel Yorm.

The module includes:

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
- Unit testing using Python's unittest framework.

### Module 3: Belady's Anomaly

Assigned to Abitty Samuel Kekeli.

This module is currently under development and will be integrated into the central application after implementation and testing.

## 5. Project Folder Structure

```text
OS200_VirtualMemory/
|
|-- data/
|   |-- test_case_1.json
|   |-- test_case_2.json
|   |-- test_case_3.json
|
|-- modules/
|   |-- __init__.py
|   |-- input_loader.py
|   |-- page_replacement.py
|   |
|   |-- module1_paging_tlb/
|       |-- inputs/
|       |-- address_translation.py
|       |-- main.py
|       |-- page_table.py
|       |-- tlb.py
|       |-- visualization.py
|       |-- test_address_translation.py
|       |-- test_tlb_replacement.py
|
|-- tests/
|   |-- test_replacement.py
|
|-- main.py
|-- main_backup.py
|-- hand_worked_example.md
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

The central menu provides these options:

1. **Paging Address Translation with TLB**
   - Runs Module 1.
   - Displays address translation results and TLB statistics.
   - Opens the Module 1 visualization.

2. **Page Replacement Algorithms**
   - Runs Module 2.
   - Allows the user to select a test case.
   - Allows the user to change the number of frames.
   - Displays FIFO, LRU, Optimal, and Clock results.
   - Generates a page fault comparison chart.

0. **Exit**
   - Closes the simulator.

## 9. Running Unit Tests

The project uses Python's built-in unittest framework.

### Module 2 and Input Loader Tests

Run:

```bash
python -m unittest discover -s tests -v
```

At the current integration checkpoint, these tests report 21 passing tests.

### Module 1 Tests

Run:

```bash
python -m unittest discover -s modules/module1_paging_tlb -p "test_*.py" -v
```

At the current integration checkpoint, these tests report 5 passing tests.

The two test suites have therefore passed a total of 26 tests when run separately.

## 10. Test Cases

Module 2 currently includes three JSON test cases:

| Test Case | Description |
|---|---|
| test_case_1.json | Basic page replacement test |
| test_case_2.json | Classic page replacement comparison |
| test_case_3.json | Edge case involving one frame and repeated pages |

Module 1 also includes JSON inputs for address translation testing, including an edge case.

## 11. Hand-Worked Example

The file `hand_worked_example.md` contains manual, step-by-step calculations for:

- FIFO
- LRU
- Optimal
- Clock

It includes frame contents, page faults, page hits, and performance rates.

## 12. Performance Comparison

Module 2 compares the algorithms using total page faults, total page hits, page fault rate, and page hit rate.

For test case 2 using three frames, the results are:

| Algorithm | Page Faults | Page Hits | Fault Rate | Hit Rate |
|---|---:|---:|---:|---:|
| FIFO | 10 | 3 | 76.92% | 23.08% |
| LRU | 9 | 4 | 69.23% | 30.77% |
| Optimal | 7 | 6 | 53.85% | 46.15% |
| Clock | 9 | 4 | 69.23% | 30.77% |

Matplotlib is used to generate graphical comparisons of page faults.

## 13. Version Control and Collaboration

Git and GitHub are used to manage the project source code and group contributions.

Each member works on assigned development tasks. Changes are shared through GitHub branches and pull requests for review and integration.

Repository:

https://github.com/JoelYorm/OS200_VirtualMemory

## 14. Conclusion

The Virtual Memory Simulator provides a practical demonstration of important operating system memory management concepts.

The current integrated application includes paging with TLB and four page replacement algorithms. Testing and graphical visualization help demonstrate the behaviour and performance of the implemented modules.

The Belady's anomaly module remains under development and will be incorporated into the application after completion and testing.
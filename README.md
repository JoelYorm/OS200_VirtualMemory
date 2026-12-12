# OS200 Group Semester Project – Virtual Memory Simulator

## 1. Project Overview

The Virtual Memory Simulator is a Python-based application developed for the OS200 Operating Systems group semester project at Valley View University.

The project aims to demonstrate important virtual memory management concepts, including page replacement, paging with Translation Lookaside Buffer (TLB), and Belady's anomaly. These concepts are being developed collaboratively by the three group members as separate modules.

The simulator is being developed to help users understand how operating systems manage memory and handle page faults through practical simulations.

## 2. Project Objectives

The main objectives are to:

- Demonstrate how virtual memory works.
- Simulate different page replacement algorithms.
- Calculate page faults and page hits.
- Compare the performance of different algorithms.
- Display step-by-step frame changes.
- Provide graphical comparisons of algorithm performance.
- Test the correctness of the implemented algorithms.

## 3. Project Members and Responsibilities

| Member | Module | Responsibility |
|---|---|---|
| Prince Yirenkyi | Module 1 | Paging Address Translation with TLB |
| Kwame Joel Yorm | Module 2 | Page Replacement Algorithms |
| Abitty Samuel Kekeli | Module 3 | Belady's Anomaly |

Each member is responsible for implementing, testing, documenting, and explaining their assigned module.

## 4. Implemented Features

The current page replacement implementation includes:

### Page Replacement Algorithms

1. **FIFO (First-In, First-Out):** Replaces the page that entered memory first.
2. **LRU (Least Recently Used):** Replaces the page that has not been used for the longest time.
3. **Optimal Page Replacement:** Replaces the page whose next use is furthest in the future.
4. **Clock Page Replacement:** Uses reference bits and a circular pointer to select pages for replacement.

### Other Features

- JSON-based test case loading.
- User-selected frame count.
- Step-by-step frame history.
- Page fault and page hit calculations.
- Fault rate and hit rate calculations.
- Algorithm performance comparison.
- Graphical page fault comparison using Matplotlib.
- Unit testing using Python's unittest framework.

## 5. Project Folder Structure

```text
OS200_VirtualMemory/
│
├── data/
│   ├── test_case_1.json
│   ├── test_case_2.json
│   └── test_case_3.json
│
├── modules/
│   ├── __init__.py
│   ├── input_loader.py
│   └── page_replacement.py
│
├── tests/
│   └── test_replacement.py
│
├── main.py
├── hand_worked_example.md
├── page_fault_comparison.png
├── page_fault_comparison_case_2.png
├── README.md
└── .gitignore
```

## 6. Software Requirements

The following software is required:

- Python 3
- Python package manager (pip)
- Matplotlib
- Git
- Visual Studio Code or another Python-compatible editor

## 7. Installation and Setup

### Step 1: Install Python

Download and install Python from:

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

Open the project folder in Visual Studio Code:

```bash
cd OS200_VirtualMemory
```

## 8. Running the Simulator

Run the main application using:

```bash
python main.py
```

The application will ask the user to select a test case:

- Test Case 1
- Test Case 2
- Test Case 3

The user can then enter a preferred number of frames or press Enter to use the default.

The simulator displays the results of FIFO, LRU, Optimal, and Clock algorithms, including frame history, page faults, and page hits.

A graphical comparison chart is also generated.

## 9. Running Unit Tests

The project uses Python's built-in unittest framework.

Run all available tests using:

```bash
python -m unittest discover -s tests -v
```

The tests check the correctness of the page replacement algorithms, input validation, and edge cases.

## 10. Test Cases

The project currently includes three JSON test cases:

| Test Case | Description |
|---|---|
| test_case_1.json | Basic page replacement test |
| test_case_2.json | Classic page replacement comparison |
| test_case_3.json | Edge case involving one frame and repeated pages |

These test cases help evaluate algorithm behaviour under different conditions.

## 11. Hand-Worked Example

The file `hand_worked_example.md` contains manual, step-by-step calculations for:

- FIFO
- LRU
- Optimal
- Clock

It includes frame contents, page faults, page hits, and performance rates.

## 12. Performance Comparison

The simulator compares the algorithms using:

- Total page faults
- Total page hits
- Page fault rate
- Page hit rate

The generated charts provide a visual comparison of page faults.

## 13. Version Control

Git and GitHub are used to manage the project source code and group contributions.

Each member works on an assigned branch and submits changes through pull requests for review before merging into the main branch.

Repository: https://github.com/JoelYorm/OS200_VirtualMemory

## 14. Conclusion

The Virtual Memory Simulator provides a practical demonstration of virtual memory management concepts. Through simulation, testing, and graphical comparisons, users can observe how different page replacement strategies affect memory performance.

The project is being developed collaboratively, with each member responsible for an assigned module.
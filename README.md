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

| Member               | Module   | Responsibility                      |
| -------------------- | -------- | ----------------------------------- |
| Prince Yirenkyi      | Module 1 | Paging Address Translation with TLB |
| Kwame Joel Yorm      | Module 2 | Page Replacement Algorithms         |
| Abitty Samuel Kekeli | Module 3 | Belady's Anomaly                    |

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
- Configurable page size and TLB capacity using JSON input.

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

Implemented by Abitty Samuel Kekeli.

Features include:

- Simulation of FIFO page replacement with different frame counts.
- Calculation of page faults for each frame count.
- Detection of Belady's anomaly.
- Step-by-step frame simulation.
- Graphical visualization of page faults against frame counts.

## 5. Project Folder Structure

```text
OS200_VirtualMemory/
|
|-- data/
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
|   |
|   |-- input_loader.py
|   |-- page_replacement.py
|   |
|-- tests/
|-- main.py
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
   - Generates page fault comparison charts.

3. **Belady's Anomaly Analysis**
   - Runs Module 3.
   - Compares page faults across different frame counts.
   - Detects whether increasing frames increases page faults.
   - Displays the step-by-step simulation and graph.

4. **Exit**
   - Closes the simulator.

## 9. Running Unit Tests

The project uses Python's built-in unittest framework.

### Shared Project Tests

Run:

```bash
python -m unittest discover -s tests -v
```

At the latest integration checkpoint, these tests reported **25 passing tests**.

### Module 1 Tests

Run:

```bash
python -m unittest discover -s modules/module1_paging_tlb -v
```

At the latest integration checkpoint, these tests reported **5 passing tests**.

The two test suites therefore reported **30 passing tests in total**, with no failures or errors.

## 10. Test Cases

The project includes multiple test cases for address translation and page replacement.

Module 1 includes JSON inputs for:

- Standard address translation.
- Different page sizes and TLB capacities.
- Boundary addresses and page faults.

Module 2 includes three test cases:

- Basic page replacement.
- A page sequence that demonstrates differences between replacement algorithms.
- An edge case involving one frame and repeated pages.

Module 3 includes a page-reference sequence used to demonstrate Belady's anomaly.

## 11. Performance Comparison

Module 2 compares the algorithms using total page faults, total page hits, page fault rate, and page hit rate.

For test case 2 using three frames, the results are:

| Algorithm | Page Faults | Page Hits | Fault Rate | Hit Rate |
| --------- | ----------: | --------: | ---------: | -------: |
| FIFO      |          10 |         3 |     76.92% |   23.08% |
| LRU       |           9 |         4 |     69.23% |   30.77% |
| Optimal   |           7 |         6 |     53.85% |   46.15% |
| Clock     |           9 |         4 |     69.23% |   30.77% |

## 12. Belady's Anomaly Results

The integrated Module 3 simulation demonstrated Belady's anomaly using the reference sequence:

`[1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]`

The FIFO results were:

| Number of Frames | Page Faults |
| ---------------: | ----------: |
|                1 |          12 |
|                2 |          12 |
|                3 |           9 |
|                4 |          10 |
|                5 |           5 |

The results show that increasing the number of frames from 3 to 4 increased page faults from 9 to 10. This demonstrates Belady's anomaly.

## 13. Version Control and Collaboration

Git and GitHub are used to manage the project source code and group contributions.

Each member works on assigned development tasks. Changes are shared through GitHub branches and pull requests for review and integration.

Repository:

https://github.com/JoelYorm/OS200_VirtualMemory

## 14. Conclusion

The Virtual Memory Simulator provides a practical demonstration of important operating system memory management concepts.

The integrated application includes paging with TLB, four page replacement algorithms, and Belady's anomaly analysis. Testing and graphical visualization help demonstrate the behaviour and performance of the implemented modules.

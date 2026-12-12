# Module 1: Paging Address Translation with TLB

## Project Information

- **Project:** OS Concept Simulator
- **Option:** 3 - Virtual Memory Simulator
- **Module:** Module 1 - Paging Address Translation with TLB
- **Module Owner:** Yirenkyi Prince
- **Student Index:** 225CS02000335
- **Programming Language:** Python

## 1. Introduction

This module simulates paging address translation using a Page Table and a Translation Lookaside Buffer (TLB).

It accepts virtual addresses, separates each address into a virtual page number and an offset, checks the TLB, and then uses the page table when the TLB does not contain the required mapping.

It calculates the corresponding physical address when the page is available in memory. If the page is not found, it reports a page fault.

## 2. Features

- Page table creation and management.
- TLB lookup and insertion.
- TLB hit and miss detection.
- FIFO-based TLB entry replacement when the TLB is full.
- Virtual-to-physical address translation.
- Page fault detection.
- TLB hit, miss and hit-rate statistics.
- JSON input configuration.
- Graphical visualization using Matplotlib.
- Automated unit testing.

## 3. Project Structure

```text
module1_paging_tlb/
│
├── page_table.py
├── tlb.py
├── address_translation.py
├── test_address_translation.py
├── test_tlb_replacement.py
├── main.py
├── visualization.py
│
├── inputs/
│   ├── test_input_1.json
│   ├── test_input_2.json
│   └── test_input_edge.json
│
└── README.md
```

## 4. Requirements

Install the following:

- Python 3
- Matplotlib

Install Matplotlib using:

```bash
py -m pip install matplotlib
```

## 5. How to Run the Simulator

Open a terminal in the `module1_paging_tlb` directory.

Run the default test configuration:

```bash
py main.py
```

Run a specific JSON input file:

```bash
py main.py inputs/test_input_1.json
```

```bash
py main.py inputs/test_input_2.json
```

```bash
py main.py inputs/test_input_edge.json
```

The simulator displays the page table, address translation operations, TLB statistics and graphical charts.

## 6. Changing Simulator Parameters

The simulator reads its settings from JSON files in the `inputs` folder.

Example:

```json
{
  "page_size": 1024,
  "tlb_capacity": 4,
  "page_table": [
    { "virtual_page": 0, "physical_frame": 5 },
    { "virtual_page": 1, "physical_frame": 2 },
    { "virtual_page": 2, "physical_frame": 7 },
    { "virtual_page": 3, "physical_frame": 1 }
  ],
  "test_addresses": [2500, 2600, 1500, 2500]
}
```

You can change:

- `page_size`: The size of each memory page.
- `tlb_capacity`: The maximum number of entries in the TLB.
- `page_table`: The virtual page to physical frame mappings.
- `test_addresses`: The virtual addresses to translate.

Keep the JSON structure and data types valid when editing the configuration.

## 7. Address Translation Formula

The virtual page number is calculated using:

```text
Virtual Page = Virtual Address // Page Size
```

The offset is calculated using:

```text
Offset = Virtual Address % Page Size
```

The physical address is calculated using:

```text
Physical Address = (Physical Frame × Page Size) + Offset
```

Example:

```text
Virtual Address = 2500
Page Size = 1024

Virtual Page = 2500 // 1024 = 2
Offset = 2500 % 1024 = 452

Physical Frame = 7

Physical Address = (7 × 1024) + 452
Physical Address = 7620
```

## 8. How to Run Unit Tests

Run all unit tests using:

```bash
py -m unittest -v
```

The tests check:

1. Correct physical address calculation.
2. TLB hit detection.
3. Page fault detection.
4. Negative virtual address validation.
5. FIFO TLB replacement.

## 9. Test Results

The module has five passing unit tests.

Test configurations:

| Input file           | TLB hits | TLB misses | Hit rate |
| -------------------- | -------: | ---------: | -------: |
| test_input_1.json    |        2 |          2 |      50% |
| test_input_2.json    |        1 |          4 |      20% |
| test_input_edge.json |        1 |          3 |      25% |

The edge-case input checks address zero, a page-boundary address and a missing page.

## 10. Visualization

The module uses Matplotlib to display:

- Page table mappings.
- TLB hits and misses.
- Address translation results.

## 11. Module Ownership

**Yirenkyi Prince** is responsible for Module 1: Paging Address Translation with TLB.

Responsibilities include implementing the page table, TLB, address translation, FIFO TLB replacement, unit tests, JSON input handling and visualization.

## 12. Notes

This module is part of the OS200 Virtual Memory Simulator group project.

The other group members are responsible for their assigned modules. The modules will be integrated into the complete group simulator.

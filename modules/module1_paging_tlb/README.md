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

When a virtual page is available in memory, the simulator calculates its corresponding physical address. If the page is not mapped, the simulator reports a page fault.

## 2. Features

- Page table creation and management.
- TLB lookup and insertion.
- TLB hit and miss detection.
- FIFO-based TLB entry replacement when the TLB is full.
- Virtual-to-physical address translation.
- Page fault detection.
- TLB hit, miss, and hit-rate statistics.
- Configurable JSON input files.
- JSON structure and parameter validation.
- Handling of missing and malformed JSON files.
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

## 4. Requirements and Installation

The module requires:

- Python 3
- Matplotlib

Install Matplotlib using:

```bash
py -m pip install matplotlib
```

Check your Python installation:

```bash
py --version
```

## 5. How to Run the Simulator

Open a terminal in the `module1_paging_tlb` directory.

Run the default configuration:

```bash
py main.py
```

Run a specific JSON configuration:

```bash
py main.py inputs/test_input_1.json
```

```bash
py main.py inputs/test_input_2.json
```

```bash
py main.py inputs/test_input_edge.json
```

The simulator displays the page table, address translation operations, TLB statistics, and graphical charts.

## 6. Changing Simulator Parameters

The simulator reads its configuration from JSON files in the `inputs` folder.

Example configuration:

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

### Configuration Parameters

| Parameter        | Description                                         |
| ---------------- | --------------------------------------------------- |
| `page_size`      | Size of each memory page.                           |
| `tlb_capacity`   | Maximum number of entries the TLB can store.        |
| `page_table`     | List of virtual page to physical frame mappings.    |
| `virtual_page`   | Virtual page number being mapped.                   |
| `physical_frame` | Physical memory frame assigned to the virtual page. |
| `test_addresses` | Virtual addresses to be translated.                 |

### Configuration Rules

When editing a JSON file:

1. `page_size` must be a positive integer.
2. `tlb_capacity` must be a positive integer.
3. `page_table` must be a list of mappings.
4. Each mapping must contain `virtual_page` and `physical_frame`.
5. Virtual page numbers and physical frame numbers must be non-negative integers.
6. A virtual page must not appear more than once in the page table.
7. `test_addresses` must be a list of non-negative integers.
8. The JSON file must follow valid JSON syntax.

The simulator validates the configuration before performing address translation.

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

### Example

```text
Virtual Address = 2500
Page Size = 1024

Virtual Page = 2500 // 1024 = 2
Offset = 2500 % 1024 = 452

Physical Frame = 7

Physical Address = (7 × 1024) + 452

Physical Address = 7620
```

## 8. TLB Operation and Replacement

The Translation Lookaside Buffer (TLB) stores recently used virtual-page-to-physical-frame mappings.

When a virtual address is translated:

1. The simulator calculates its virtual page number and offset.
2. It checks whether the virtual page exists in the TLB.
3. If found, a TLB hit is recorded.
4. If not found, a TLB miss is recorded and the page table is checked.
5. If the page exists in the page table, its mapping can be inserted into the TLB.
6. If the TLB is full, the FIFO replacement policy removes the oldest entry.
7. If the page is not mapped, a page fault is reported.

### TLB Statistics

The simulator reports:

- Total TLB hits.
- Total TLB misses.
- Total TLB lookups.
- TLB hit rate.

The hit rate is calculated using:

```text
TLB Hit Rate = (TLB Hits / Total TLB Lookups) × 100
```

## 9. JSON Input Error Handling

The simulator checks input files before running the translation process.

It handles situations such as:

- A JSON file that does not exist.
- A JSON file containing invalid syntax.
- Missing required configuration fields.
- Invalid page sizes or TLB capacities.
- Invalid page-table mappings.
- Duplicate virtual-page mappings.
- Invalid virtual addresses.

For invalid configurations, the simulator reports an error instead of continuing with address translation.

Visualization is not started when the input file or configuration is invalid.

## 10. How to Run Unit Tests

### From the Module 1 Directory

Open a terminal inside `module1_paging_tlb` and run:

```bash
py -m unittest -v
```

### From the Main Repository Directory

Run:

```bash
py -m unittest discover -s modules\module1_paging_tlb -v
```

The tests cover:

1. Correct physical address calculation.
2. TLB hit and miss detection.
3. Page fault detection.
4. Negative and invalid virtual address validation.
5. Page-size validation.
6. TLB capacity validation.
7. Page-table mapping validation.
8. TLB statistics reporting.
9. JSON configuration validation.
10. Missing and malformed JSON file handling.
11. Invalid JSON configuration handling.
12. FIFO TLB replacement.

**Latest recorded Module 1 test result: 32 tests passed.**

## 11. Test Configurations

The module includes three JSON test configurations.

| Input file             | Purpose                                                 |
| ---------------------- | ------------------------------------------------------- |
| `test_input_1.json`    | Standard address translation and repeated page access.  |
| `test_input_2.json`    | Address translation with a smaller TLB capacity.        |
| `test_input_edge.json` | Boundary addresses, zero address, and an unmapped page. |

### Edge-Case Configuration

The edge-case configuration uses these virtual addresses:

```json
"test_addresses": [0, 511, 512, 2047, 2048]
```

With a page size of 512, these values test:

- Address zero.
- The last address in the first page.
- The first address in the second page.
- A later page boundary.
- An address belonging to an unmapped virtual page.

## 12. Visualization

The module uses Matplotlib to display graphical information about address translation.

The visualization includes:

- Page table mappings.
- TLB hits and misses.
- Address translation results.
- Relevant translation statistics.

## 13. Module Ownership

**Yirenkyi Prince** is responsible for Module 1: Paging Address Translation with TLB.

Responsibilities include:

- Page table implementation.
- TLB implementation.
- FIFO TLB replacement.
- Virtual-to-physical address translation.
- Page fault detection.
- JSON input handling and validation.
- Visualization.
- Unit testing and documentation.

## 14. Notes

This module is part of the OS200 Virtual Memory Simulator group project.

The other group members are responsible for their assigned modules. All modules are integrated into the complete group simulator.

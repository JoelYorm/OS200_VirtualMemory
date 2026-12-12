
# OS200 Virtual Memory Simulator
## Module 2: Hand-Worked Example

**Module Owner:** Kwame Joel Yorm

### 1. Input

Reference string:

7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2

Number of available frames: 3

### 2. Expected Results

| Algorithm | Page Faults | Page Hits |
|---|---:|---:|
| FIFO | 10 | 3 |
| LRU | 9 | 4 |
| Optimal | 7 | 6 |
| Clock | 9 | 4 |

### 3. Explanation

**FIFO (First-In, First-Out):**

Replaces the page that entered memory earliest.

**LRU (Least Recently Used):**

Replaces the page that has not been used for the longest time.

**Optimal Page Replacement:**

Replaces the page whose next use is furthest in the future, or which will not be used again.

**Clock Page Replacement:**

Uses reference bits and a circular pointer to select a page for replacement.

### 4. Conclusion

The Optimal algorithm produces the fewest page faults for this reference string. FIFO produces the most page faults among the four algorithms in this example.

This demonstrates how different page replacement strategies affect memory performance.
  

## 5. Detailed Hand-Worked Calculation

### A. FIFO (First-In, First-Out)

**Reference string:** 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2

**Number of frames:** 3

FIFO replaces the page that entered memory earliest whenever a page fault occurs and all frames are occupied.

| Step | Page | Frame 1 | Frame 2 | Frame 3 | Result |
|---:|---:|---:|---:|---:|---|
| 1 | 7 | 7 | - | - | Fault |
| 2 | 0 | 7 | 0 | - | Fault |
| 3 | 1 | 7 | 0 | 1 | Fault |
| 4 | 2 | 2 | 0 | 1 | Fault |
| 5 | 0 | 2 | 0 | 1 | Hit |
| 6 | 3 | 2 | 3 | 1 | Fault |
| 7 | 0 | 2 | 3 | 0 | Fault |
| 8 | 4 | 4 | 3 | 0 | Fault |
| 9 | 2 | 4 | 2 | 0 | Fault |
| 10 | 3 | 4 | 2 | 3 | Fault |
| 11 | 0 | 0 | 2 | 3 | Fault |
| 12 | 3 | 0 | 2 | 3 | Hit |
| 13 | 2 | 0 | 2 | 3 | Hit |

**Final results:**
- Total page faults: 10
- Total page hits: 3
- Page fault rate: 76.92%
- Page hit rate: 23.08%

**Explanation:** FIFO experiences 10 page faults because it always replaces the page that has been in memory the longest, regardless of how recently that page was used.

### B. LRU (Least Recently Used)

LRU replaces the page that has not been accessed for the longest period of time.

**Reference string:** 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2

**Number of frames:** 3

| Step | Page | Frame 1 | Frame 2 | Frame 3 | Result |
|---:|---:|---:|---:|---:|---|
| 1 | 7 | 7 | - | - | Fault |
| 2 | 0 | 7 | 0 | - | Fault |
| 3 | 1 | 7 | 0 | 1 | Fault |
| 4 | 2 | 2 | 0 | 1 | Fault |
| 5 | 0 | 2 | 0 | 1 | Hit |
| 6 | 3 | 2 | 0 | 3 | Fault |
| 7 | 0 | 2 | 0 | 3 | Hit |
| 8 | 4 | 4 | 0 | 3 | Fault |
| 9 | 2 | 4 | 0 | 2 | Fault |
| 10 | 3 | 4 | 3 | 2 | Fault |
| 11 | 0 | 0 | 3 | 2 | Fault |
| 12 | 3 | 0 | 3 | 2 | Hit |
| 13 | 2 | 0 | 3 | 2 | Hit |

**Final results:**
- Total page faults: 9
- Total page hits: 4
- Page fault rate: 69.23%
- Page hit rate: 30.77%

**Explanation:** LRU uses recent access history to decide which page to replace. It replaces the page that has remained unused for the longest time.


### C. Optimal Page Replacement

Optimal replaces the page whose next use is furthest in the future. If a page will not be used again, it can be selected for replacement.

**Reference string:** 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2

**Number of frames:** 3

| Step | Page | Frame 1 | Frame 2 | Frame 3 | Result |
|---:|---:|---:|---:|---:|---|
| 1 | 7 | 7 | - | - | Fault |
| 2 | 0 | 7 | 0 | - | Fault |
| 3 | 1 | 7 | 0 | 1 | Fault |
| 4 | 2 | 2 | 0 | 1 | Fault |
| 5 | 0 | 2 | 0 | 1 | Hit |
| 6 | 3 | 2 | 0 | 3 | Fault |
| 7 | 0 | 2 | 0 | 3 | Hit |
| 8 | 4 | 2 | 4 | 3 | Fault |
| 9 | 2 | 2 | 4 | 3 | Hit |
| 10 | 3 | 2 | 4 | 3 | Hit |
| 11 | 0 | 2 | 0 | 3 | Fault |
| 12 | 3 | 2 | 0 | 3 | Hit |
| 13 | 2 | 2 | 0 | 3 | Hit |

**Final results:**
- Total page faults: 7
- Total page hits: 6
- Page fault rate: 53.85%
- Page hit rate: 46.15%

**Explanation:** Optimal achieves the lowest number of page faults in this example because it uses knowledge of future page references to make replacement decisions.


### D. Clock Page Replacement

Clock uses a circular pointer and reference bits to select a page for replacement.

- A reference bit of 1 means the page has been recently accessed.
- A reference bit of 0 means the page is eligible for replacement.
- When the pointer encounters a page with reference bit 1, it changes the bit to 0 and moves forward.
- When it encounters a page with reference bit 0, that page is replaced.
- After a page is accessed or loaded, its reference bit becomes 1.

**Reference string:** 7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2

**Number of frames:** 3

| Step | Page | Frame 1 | Frame 2 | Frame 3 | Result |
|---:|---:|---:|---:|---:|---|
| 1 | 7 | 7 | - | - | Fault |
| 2 | 0 | 7 | 0 | - | Fault |
| 3 | 1 | 7 | 0 | 1 | Fault |
| 4 | 2 | 2 | 0 | 1 | Fault |
| 5 | 0 | 2 | 0 | 1 | Hit |
| 6 | 3 | 2 | 0 | 3 | Fault |
| 7 | 0 | 2 | 0 | 3 | Hit |
| 8 | 4 | 4 | 0 | 3 | Fault |
| 9 | 2 | 4 | 2 | 3 | Fault |
| 10 | 3 | 4 | 2 | 3 | Hit |
| 11 | 0 | 4 | 2 | 0 | Fault |
| 12 | 3 | 3 | 2 | 0 | Fault |
| 13 | 2 | 3 | 2 | 0 | Hit |

**Final results:**
- Total page faults: 9
- Total page hits: 4
- Page fault rate: 69.23%
- Page hit rate: 30.77%

**Explanation:** Clock gives recently accessed pages a second chance by clearing their reference bits before replacing them. This helps avoid replacing pages that have been accessed recently.
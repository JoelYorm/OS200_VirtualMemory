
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

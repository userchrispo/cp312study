# Insertion Sort — Deep Dive

## The Core Idea

Insertion Sort works like **sorting a hand of cards**. You pick up one card at a time and slide it into its correct position among the cards you've already sorted. The left portion of the array is always sorted; you grow it one element at a time.

## When to Use It

- **Small arrays** — fast in practice due to low overhead
- **Nearly sorted data** — runs in near-linear time O(n)
- **Online sorting** — can sort elements as they arrive (doesn't need all data upfront)

## Step-by-Step Algorithm

```
1. Start from the second element (index 1) — a single element is trivially sorted
2. Store the current element as `key`
3. Compare `key` with each element to its left
4. Shift elements that are greater than `key` one position to the right
5. Insert `key` into the gap
6. Repeat for all remaining elements
```

## Pseudocode (from CLRS)

```
INSERTION-SORT(A):
    for j = 1 to A.length - 1
        key = A[j]
        // Insert A[j] into the sorted subarray A[0..j-1]
        i = j
        while i > 0 and A[i-1] > key
            A[i] = A[i-1]    // shift right
            i = i - 1
        A[i] = key
```

## Worked Example

**Input:** `A = [5, 2, 4, 6, 1, 3]`

| Pass (j) | key | Action | Array after pass |
|---|---|---|---|
| j=1 | 2 | 5 > 2, shift 5 right. Insert 2 at index 0 | `[2, 5, 4, 6, 1, 3]` |
| j=2 | 4 | 5 > 4, shift 5 right. 2 < 4, stop. Insert 4 at index 1 | `[2, 4, 5, 6, 1, 3]` |
| j=3 | 6 | 5 < 6, no shifts needed. 6 stays in place | `[2, 4, 5, 6, 1, 3]` |
| j=4 | 1 | 6 > 1, 5 > 1, 4 > 1, 2 > 1 — shift all right. Insert 1 at index 0 | `[1, 2, 4, 5, 6, 3]` |
| j=5 | 3 | 6 > 3, 5 > 3, 4 > 3 — shift right. 2 < 3, stop. Insert 3 at index 2 | `[1, 2, 3, 4, 5, 6]` |

**Output:** `[1, 2, 3, 4, 5, 6]` ✅

## Python Code

```python
def insertion_sort(A):
    for j in range(1, len(A)):
        key = A[j]
        i = j
        while i > 0 and A[i-1] > key:
            A[i] = A[i-1]   # shift element right
            i -= 1
        A[i] = key           # insert key into correct position
    return A

# Example
print(insertion_sort([5, 2, 4, 6, 1, 3]))
# Output: [1, 2, 3, 4, 5, 6]
```

## Runtime Analysis

### Counting Operations

For each pass j (from 1 to n-1):
- `key = A[j]` → 1 operation
- The while loop runs at most **j** times (if every element before key is larger)
- Each while iteration does a comparison + a shift → 2 operations
- `A[i] = key` → 1 operation

### Best Case — Already Sorted

The while loop **never executes** (A[i-1] is never > key), so t_j = 1 for every j.

Each pass does a constant amount of work → total = **O(n)**

```
Example: [1, 2, 3, 4, 5]
j=1: key=2, 1 < 2 → no shifts
j=2: key=3, 2 < 3 → no shifts
j=3: key=4, 3 < 4 → no shifts
j=4: key=5, 4 < 5 → no shifts
Total comparisons: 4 = n - 1
```

### Worst Case — Reverse Sorted

The while loop runs **j** times for each pass → the inner loop does 1 + 2 + 3 + ... + (n-1) = **n(n-1)/2** operations.

Total = **O(n²)**

```
Example: [5, 4, 3, 2, 1]
j=1: key=4, shift 5         → 1 comparison
j=2: key=3, shift 5, 4      → 2 comparisons
j=3: key=2, shift 5, 4, 3   → 3 comparisons
j=4: key=1, shift 5,4,3,2   → 4 comparisons
Total comparisons: 1+2+3+4 = 10 = n(n-1)/2
```

### Summary Table

| Case | When | While loop runs | T(n) |
|------|------|-----------------|------|
| **Best** | Already sorted | 0 times each pass | **O(n)** |
| **Average** | Random order | ~j/2 times each pass | **O(n²)** |
| **Worst** | Reverse sorted | j times each pass | **O(n²)** |

## Why O(n²)? The Summation

The worst-case inner loop runs: `1 + 2 + 3 + ... + (n-1)`

This is the formula: **n(n-1)/2 = (n² - n)/2**

Drop the lower-order term and constant → **O(n²)**

## Key Properties

| Property | Value |
|----------|-------|
| **In-place?** | ✅ Yes — only uses O(1) extra space |
| **Stable?** | ✅ Yes — equal elements keep their original order |
| **Comparison-based?** | ✅ Yes — subject to Ω(n lg n) lower bound |
| **Adaptive?** | ✅ Yes — faster on nearly sorted input |
| **Online?** | ✅ Yes — can sort as elements arrive |

## Insertion Sort vs Counting Sort

| | Insertion Sort | Counting Sort |
|---|---|---|
| **Type** | Comparison-based | Non-comparison |
| **Best case** | O(n) | O(n + m) |
| **Worst case** | O(n²) | O(n + m) |
| **Extra space** | O(1) | O(m) |
| **Works on** | Any comparable data | Discrete integers only |
| **Good when** | Small/nearly sorted arrays | Many elements, small value range |

---

## Practice Questions

**Q1:** Trace insertion sort on `A = [3, 7, 2, 5, 1]`. Show the array after each pass.

**Q2:** How many comparisons does insertion sort make on `A = [1, 2, 3, 4, 5]`? What about `A = [5, 4, 3, 2, 1]`?

**Q3:** Why is insertion sort considered "adaptive"? Give an example where it outperforms its worst case.

**Q4:** Can insertion sort ever beat counting sort? If so, give a specific example with values of n and m.

---

## Answers

**Q1:** Trace of `A = [3, 7, 2, 5, 1]`:

| Pass (j) | key | Action | Array after pass |
|---|---|---|---|
| j=1 | 7 | 3 < 7, no shift needed | `[3, 7, 2, 5, 1]` |
| j=2 | 2 | 7 > 2, shift 7 right. 3 > 2, shift 3 right. Insert 2 at index 0 | `[2, 3, 7, 5, 1]` |
| j=3 | 5 | 7 > 5, shift 7 right. 3 < 5, stop. Insert 5 at index 2 | `[2, 3, 5, 7, 1]` |
| j=4 | 1 | 7 > 1, 5 > 1, 3 > 1, 2 > 1 — shift all right. Insert 1 at index 0 | `[1, 2, 3, 5, 7]` |

**Output:** `[1, 2, 3, 5, 7]` ✅

---

**Q2:**

`A = [1, 2, 3, 4, 5]` (best case — already sorted):
- Each pass makes **1 comparison** (the while condition fails immediately)
- 4 passes → **4 comparisons** total (n - 1)

`A = [5, 4, 3, 2, 1]` (worst case — reverse sorted):
- j=1: 1 comparison, j=2: 2, j=3: 3, j=4: 4
- Total = 1 + 2 + 3 + 4 = **10 comparisons** = n(n-1)/2

---

**Q3:** Insertion sort is **adaptive** because its runtime depends on how "pre-sorted" the input is. Specifically, the while loop only runs when elements are out of order. The fewer inversions (out-of-order pairs), the fewer shifts.

**Example:** `A = [1, 2, 3, 5, 4]` — only the last element (4) is out of place.
- j=1 through j=3: no shifts (already in order)
- j=4: key=4, 5 > 4 so shift 5 right, 3 < 4 stop → 1 shift
- Total: **5 comparisons, 1 shift** — essentially O(n), far better than worst case O(n²)

---

**Q4:** **Yes**, insertion sort can beat counting sort when **m >> n** and the array is small or nearly sorted.

**Example:** `A = [2, 1, 1000000]` (n = 3, m = 1,000,000)
- **Insertion sort:** 3 comparisons, 1 shift → done in ~5 operations. O(n) ≈ O(3)
- **Counting sort:** Must create a count array of 1,000,001 elements → O(n + m) ≈ O(1,000,003)

Insertion sort wins by a factor of ~200,000× here. The rule: when m >> n, counting sort wastes massive space and time on the count array.

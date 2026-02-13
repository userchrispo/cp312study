# Bubble Sort — Deep Dive

## The Core Idea

Bubble Sort works by **repeatedly comparing adjacent elements** and swapping them if they're in the wrong order. The largest unsorted element "bubbles up" to its correct position at the end of the array after each pass — like a bubble rising to the surface.

## When to Use It

- Honestly? **Almost never in practice** — it's one of the slowest sorting algorithms
- Useful for **teaching** — it's simple to understand and implement
- Only practical on **very small arrays** or arrays that are already nearly sorted (with the optimized version)

## Step-by-Step Algorithm

```
1. Start from the end of the array
2. Compare each pair of adjacent elements
3. If they're in the wrong order, swap them
4. After one full pass, the smallest element has "bubbled" to the front
5. Repeat, ignoring the already-sorted portion at the front
6. Stop when no more swaps are needed (or after n passes)
```

## Pseudocode (from class)

```
BUBBLE-SORT(A):
    n = length(A)
    for j = 0 to n-1
        for i = n-1 downto j+1
            if A[i] < A[i-1]
                swap A[i] and A[i-1]
```

Note: This version scans **right to left**, bubbling the smallest element to position `j` on each outer pass.

## Worked Example

**Input:** `A = [5, 3, 8, 1, 2]`

### Pass j=0 (bubble smallest to index 0)

Scan from right to left, comparing adjacent pairs:

| Compare | Pair | Swap? | Array after |
|---|---|---|---|
| i=4 | A[4]=2, A[3]=1 | No (2 > 1) | `[5, 3, 8, 1, 2]` |
| i=3 | A[3]=1, A[2]=8 | Yes (1 < 8) | `[5, 3, 1, 8, 2]` |
| i=2 | A[2]=1, A[1]=3 | Yes (1 < 3) | `[5, 1, 3, 8, 2]` |
| i=1 | A[1]=1, A[0]=5 | Yes (1 < 5) | `[1, 5, 3, 8, 2]` |

After pass 0: **1** is in its correct position → `[1, 5, 3, 8, 2]`

### Pass j=1 (bubble next smallest to index 1)

| Compare | Pair | Swap? | Array after |
|---|---|---|---|
| i=4 | A[4]=2, A[3]=8 | Yes (2 < 8) | `[1, 5, 3, 2, 8]` |
| i=3 | A[3]=2, A[2]=3 | Yes (2 < 3) | `[1, 5, 2, 3, 8]` |
| i=2 | A[2]=2, A[1]=5 | Yes (2 < 5) | `[1, 2, 5, 3, 8]` |

After pass 1: **2** is in its correct position → `[1, 2, 5, 3, 8]`

### Pass j=2 (bubble next smallest to index 2)

| Compare | Pair | Swap? | Array after |
|---|---|---|---|
| i=4 | A[4]=8, A[3]=3 | No (8 > 3) | `[1, 2, 5, 3, 8]` |
| i=3 | A[3]=3, A[2]=5 | Yes (3 < 5) | `[1, 2, 3, 5, 8]` |

After pass 2: **3** is in its correct position → `[1, 2, 3, 5, 8]`

### Pass j=3 (bubble next smallest to index 3)

| Compare | Pair | Swap? | Array after |
|---|---|---|---|
| i=4 | A[4]=8, A[3]=5 | No (8 > 5) | `[1, 2, 3, 5, 8]` |

After pass 3: **5** is in its correct position → `[1, 2, 3, 5, 8]`

**Output:** `[1, 2, 3, 5, 8]` ✅

## Python Code

```python
def bubble_sort(A):
    n = len(A)
    for j in range(n):
        for i in range(n - 1, j, -1):
            if A[i] < A[i - 1]:
                A[i], A[i - 1] = A[i - 1], A[i]  # swap
    return A

# Example
print(bubble_sort([5, 3, 8, 1, 2]))
# Output: [1, 2, 3, 5, 8]
```

### Optimized Version (Early Termination)

```python
def bubble_sort_optimized(A):
    n = len(A)
    for j in range(n):
        swapped = False
        for i in range(n - 1, j, -1):
            if A[i] < A[i - 1]:
                A[i], A[i - 1] = A[i - 1], A[i]
                swapped = True
        if not swapped:  # no swaps means array is sorted
            break
    return A
```

## Runtime Analysis

### Counting Comparisons

The inner loop runs:
- Pass j=0: (n-1) comparisons
- Pass j=1: (n-2) comparisons
- Pass j=2: (n-3) comparisons
- ...
- Pass j=n-2: 1 comparison

Total = **(n-1) + (n-2) + ... + 1 = n(n-1)/2**

### All Cases

| Case | When | Comparisons | Swaps | T(n) |
|------|------|-------------|-------|------|
| **Best** | Already sorted | n(n-1)/2 | 0 | **O(n²)** |
| **Average** | Random order | n(n-1)/2 | ~n²/4 | **O(n²)** |
| **Worst** | Reverse sorted | n(n-1)/2 | n(n-1)/2 | **O(n²)** |

**Important:** Unlike insertion sort, basic bubble sort is **O(n²) in ALL cases** — it always makes the same number of comparisons regardless of input order. Only the number of *swaps* changes.

The optimized version with early termination achieves **O(n)** best case (if the array is already sorted, no swaps occur on the first pass, so it stops).

## Key Properties

| Property | Value |
|----------|-------|
| **In-place?** | ✅ Yes — only uses O(1) extra space |
| **Stable?** | ✅ Yes — equal elements keep their original order |
| **Comparison-based?** | ✅ Yes — subject to Ω(n lg n) lower bound |
| **Adaptive?** | ❌ No (basic version) / ✅ Yes (optimized with early termination) |

## Bubble Sort vs Insertion Sort

| | Bubble Sort | Insertion Sort |
|---|---|---|
| **Best case** | O(n²) — still does all comparisons | O(n) — only n-1 comparisons |
| **Worst case** | O(n²) | O(n²) |
| **# of swaps (worst)** | n(n-1)/2 swaps (expensive!) | n(n-1)/2 shifts (cheaper — no swap overhead) |
| **Practical speed** | Slower | Faster |
| **Adaptive?** | No (basic) | Yes |

**Why insertion sort is generally better:** Even though both are O(n²) in the worst case, insertion sort does **shifts** (1 write per move) while bubble sort does **swaps** (3 writes per swap: temp = A[i], A[i] = A[j], A[j] = temp). Plus insertion sort naturally adapts to sorted input.

## Comparison of All Three Week 1 Sorts

| | Counting Sort | Insertion Sort | Bubble Sort |
|---|---|---|---|
| **Type** | Non-comparison | Comparison | Comparison |
| **Best case** | O(n + m) | O(n) | O(n²) |
| **Worst case** | O(n + m) | O(n²) | O(n²) |
| **Space** | O(m) | O(1) | O(1) |
| **Stable?** | ✅ | ✅ | ✅ |
| **Best for** | Many items, small range | Small/nearly sorted | Teaching only |

---

## Practice Questions

**Q1:** Trace bubble sort on `A = [4, 2, 7, 1, 3]`. Show the array after each pass.

**Q2:** How many **comparisons** and how many **swaps** does bubble sort make on `A = [1, 2, 3, 4]`? What about `A = [4, 3, 2, 1]`?

**Q3:** Explain why the basic bubble sort is O(n²) even on an already-sorted array. How does the optimized version fix this?

**Q4:** A student claims "Bubble sort and insertion sort are basically the same because they're both O(n²)." Is this a fair comparison? Explain why insertion sort is generally preferred.

---

## Answers

**Q1:** Trace of `A = [4, 2, 7, 1, 3]` (n = 5, scanning right to left):

**Pass j=0** (bubble smallest to index 0):

| i | Compare | Swap? | Array after |
|---|---|---|---|
| 4 | A[4]=3 vs A[3]=1 | No (3 > 1) | `[4, 2, 7, 1, 3]` |
| 3 | A[3]=1 vs A[2]=7 | Yes (1 < 7) | `[4, 2, 1, 7, 3]` |
| 2 | A[2]=1 vs A[1]=2 | Yes (1 < 2) | `[4, 1, 2, 7, 3]` |
| 1 | A[1]=1 vs A[0]=4 | Yes (1 < 4) | `[1, 4, 2, 7, 3]` |

After pass 0: `[1, 4, 2, 7, 3]` — **1** is in place ✅

**Pass j=1** (bubble next smallest to index 1):

| i | Compare | Swap? | Array after |
|---|---|---|---|
| 4 | A[4]=3 vs A[3]=7 | Yes (3 < 7) | `[1, 4, 2, 3, 7]` |
| 3 | A[3]=3 vs A[2]=2 | No (3 > 2) | `[1, 4, 2, 3, 7]` |
| 2 | A[2]=2 vs A[1]=4 | Yes (2 < 4) | `[1, 2, 4, 3, 7]` |

After pass 1: `[1, 2, 4, 3, 7]` — **2** is in place ✅

**Pass j=2** (bubble next smallest to index 2):

| i | Compare | Swap? | Array after |
|---|---|---|---|
| 4 | A[4]=7 vs A[3]=3 | No (7 > 3) | `[1, 2, 4, 3, 7]` |
| 3 | A[3]=3 vs A[2]=4 | Yes (3 < 4) | `[1, 2, 3, 4, 7]` |

After pass 2: `[1, 2, 3, 4, 7]` — **3** is in place ✅

**Pass j=3**:

| i | Compare | Swap? | Array after |
|---|---|---|---|
| 4 | A[4]=7 vs A[3]=4 | No (7 > 4) | `[1, 2, 3, 4, 7]` |

After pass 3: `[1, 2, 3, 4, 7]` — **4** is in place ✅

**Output:** `[1, 2, 3, 4, 7]` ✅

---

**Q2:**

`A = [1, 2, 3, 4]` (already sorted, n = 4):
- Pass j=0: 3 comparisons, 0 swaps
- Pass j=1: 2 comparisons, 0 swaps
- Pass j=2: 1 comparison, 0 swaps
- Total: **6 comparisons, 0 swaps**

`A = [4, 3, 2, 1]` (reverse sorted, n = 4):
- Pass j=0: 3 comparisons, 3 swaps → `[1, 4, 3, 2]`
- Pass j=1: 2 comparisons, 2 swaps → `[1, 2, 4, 3]`
- Pass j=2: 1 comparison, 1 swap → `[1, 2, 3, 4]`
- Total: **6 comparisons, 6 swaps**

Notice: **same number of comparisons** in both cases! n(n-1)/2 = 4×3/2 = 6. Only the swap count changes.

---

**Q3:** The basic bubble sort is O(n²) even on sorted input because the **nested loops always execute fully** regardless of the input. The outer loop runs n times, and the inner loop runs (n-1) + (n-2) + ... + 1 = n(n-1)/2 comparisons **no matter what**. It doesn't check whether the array is already sorted.

The **optimized version** adds a `swapped` flag. If an entire pass completes with **zero swaps**, it means no adjacent pair was out of order, so the array is sorted. It breaks out of the outer loop early. On a sorted array, the first pass (n-1 comparisons, 0 swaps) triggers the break → **O(n)**.

---

**Q4:** **No, this is not a fair comparison.** While both share O(n²) worst case, they differ in important ways:

1. **Adaptivity:** Insertion sort is O(n) on sorted/nearly sorted input. Basic bubble sort is O(n²) regardless.

2. **Cost per operation:** Insertion sort does **shifts** (1 write: `A[i] = A[i-1]`). Bubble sort does **swaps** (3 writes: `temp = A[i]; A[i] = A[i-1]; A[i-1] = temp`). Swapping is ~3× more expensive per move.

3. **Fewer total operations:** On average, insertion sort makes roughly the same number of comparisons but far fewer data movements.

4. **Early termination is natural:** Insertion sort's inner while loop stops as soon as it finds the right position. Bubble sort's inner for loop always scans the full remaining range.

**Bottom line:** Insertion sort is faster in practice in virtually every case. Bubble sort's only advantage is being easy to explain.

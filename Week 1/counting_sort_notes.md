# Counting Sort — Deep Dive

## The Core Idea

Counting Sort works by **counting how many times each value appears**, then using those counts to place elements directly into their correct positions. It **doesn't compare elements** to each other — that's what makes it special and potentially faster than O(n lg n).

## When to Use It

- Values are **discrete integers** (not floats or strings)
- The **range of values (m)** is small relative to the number of elements (n)
- Ideally **n >> m** (many items, few distinct values)

## Step-by-Step Algorithm

```
1. Find the maximum value m in the array
2. Create a count array of size (m + 1), initialized to zeros
3. For each element x in the input array:
       Count[x] += 1
4. Rebuild the sorted array using the counts
```

## Worked Example

**Input:** `A = [3, 1, 4, 1, 5, 2, 1, 3]`

**Step 1:** Find max → `m = 5`

**Step 2:** Create `Count = [0, 0, 0, 0, 0, 0]` (indices 0–5)

**Step 3:** Scan through A and count:

| Element scanned | Count array after |
|---|---|
| 3 | `[0, 0, 0, 1, 0, 0]` |
| 1 | `[0, 1, 0, 1, 0, 0]` |
| 4 | `[0, 1, 0, 1, 1, 0]` |
| 1 | `[0, 2, 0, 1, 1, 0]` |
| 5 | `[0, 2, 0, 1, 1, 1]` |
| 2 | `[0, 2, 1, 1, 1, 1]` |
| 1 | `[0, 3, 1, 1, 1, 1]` |
| 3 | `[0, 3, 1, 2, 1, 1]` |

Final counts: `Count = [0, 3, 1, 2, 1, 1]` — meaning: zero 0s, three 1s, one 2, two 3s, one 4, one 5.

**Step 4:** Rebuild the array from the counts:

```
Index 0: 0 copies of 0 → nothing
Index 1: 3 copies of 1 → [1, 1, 1]
Index 2: 1 copy of 2  → [1, 1, 1, 2]
Index 3: 2 copies of 3 → [1, 1, 1, 2, 3, 3]
Index 4: 1 copy of 4  → [1, 1, 1, 2, 3, 3, 4]
Index 5: 1 copy of 5  → [1, 1, 1, 2, 3, 3, 4, 5]
```

**Output:** `[1, 1, 1, 2, 3, 3, 4, 5]` ✅

## Python Code

```python
def counting_sort(A):
    m = max(A)
    Count = [0] * (m + 1)    # count array of size m+1
    
    for x in A:               # count each element
        Count[x] += 1
    
    A = []                    # rebuild sorted array
    for i in range(m + 1):
        A += [i] * Count[i]   # append i, Count[i] times
    
    return A

# Example
print(counting_sort([3, 1, 4, 1, 5, 2, 1, 3]))
# Output: [1, 1, 1, 2, 3, 3, 4, 5]
```

## Runtime Analysis

| Step | Cost |
|------|------|
| Find max | O(n) |
| Build count array | O(m) |
| Count elements | O(n) |
| Rebuild array | O(n + m) |
| **Total** | **O(n + m)** |

- If **m = O(n)** (range ≈ number of elements), runtime is **O(n)** — *linear!*
- If **m >> n** (e.g., sorting `[1, 1000000000]`), it's terrible — you'd create a billion-element count array for just 2 numbers.

## Why It Beats Comparison-Based Sorts

Comparison-based sorts (insertion, merge, quick) have a proven **lower bound of Ω(n lg n)**. Counting sort sidesteps this because it **never compares two elements** — it uses the values directly as indices.

---

## Practice Question

**Sort the following array using counting sort. Show the count array at each step and the final sorted output.**

```
A = [2, 5, 3, 0, 2, 3, 0, 3]
```

**Part (a):** What is the count array after processing all elements?

**Part (b):** What is the final sorted array?

**Part (c):** What is the time complexity in terms of n (number of elements) and m (max value)? Would counting sort be a good choice if the input were `[1, 2, 1000000]`? Why or why not?

---

## Answers

**Part (a):** `Count = [2, 0, 2, 3, 0, 1]`

| Element scanned | Count array after |
|---|---|
| 2 | `[0, 0, 1, 0, 0, 0]` |
| 5 | `[0, 0, 1, 0, 0, 1]` |
| 3 | `[0, 0, 1, 1, 0, 1]` |
| 0 | `[1, 0, 1, 1, 0, 1]` |
| 2 | `[1, 0, 2, 1, 0, 1]` |
| 3 | `[1, 0, 2, 2, 0, 1]` |
| 0 | `[2, 0, 2, 2, 0, 1]` |
| 3 | `[2, 0, 2, 3, 0, 1]` |

Two 0s, zero 1s, two 2s, three 3s, zero 4s, one 5.

**Part (b):** `[0, 0, 2, 2, 3, 3, 3, 5]`

**Part (c):** Time complexity is **O(n + m)** where n = 8, m = 5.

For `[1, 2, 1000000]`: **No**, counting sort is a bad choice. Here n = 3 but m = 1,000,000. You'd allocate a count array of 1,000,001 elements just to sort 3 numbers. The runtime becomes O(1,000,003) ≈ O(m), which is far worse than just using a comparison sort at O(n lg n) = O(3 × 1.58) ≈ 5 operations.

# Recurrence Relations — Deep Dive

## What IS a Recurrence Relation?

A recurrence relation is just an equation where **the answer depends on a smaller version of itself**.

### Real-life analogy

Imagine you're counting a line of people:

> "How many people are in this line?"
> "Well, there's **me** (1 person), plus **however many are behind me**."

That's a recurrence! In math:

```
People(n) = 1 + People(n - 1)
People(1) = 1         ← base case (last person)
```

### In algorithms

When a function calls itself on smaller input, its runtime IS a recurrence:

```python
def solve(n):
    if n <= 1:
        return 1              # base case: O(1) work
    
    result = solve(n/2)       # recursive call on half the input
    process(result)           # O(n) extra work
    return result
```

The runtime:
```
T(n) = T(n/2) + O(n)
T(1) = O(1)
```

**Reading this out loud:** "The time to solve a problem of size n is: the time to solve half the problem, PLUS n units of extra work."

---

## The Two Key Examples

### Binary Search

```python
def binary_search(A, key, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if A[mid] == key:
        return mid
    elif key < A[mid]:
        return binary_search(A, key, low, mid - 1)    # search LEFT half
    else:
        return binary_search(A, key, mid + 1, high)    # search RIGHT half
```

**What happens each call:**
1. Do O(1) work (compare, compute mid)
2. Make **1** recursive call on **half** the array

**Recurrence:**
```
T(n) = T(n/2) + O(1)
T(1) = O(1)
```

**Solution:** T(n) = **O(lg n)** — each call halves the problem, and there's no significant work per call.

### Merge Sort

```python
def merge_sort(A):
    if len(A) <= 1:
        return A
    mid = len(A) // 2
    left = merge_sort(A[:mid])       # sort LEFT half
    right = merge_sort(A[mid:])      # sort RIGHT half
    return merge(left, right)        # merge takes O(n)
```

**What happens each call:**
1. Make **2** recursive calls on **half** the array each
2. Do O(n) work to merge

**Recurrence:**
```
T(n) = 2T(n/2) + O(n)
T(1) = O(1)
```

**Solution:** T(n) = **O(n lg n)**

---

## Reading a Recurrence: The Three Parts

Every recurrence has this form:

```
T(n) = a · T(n/b) + f(n)
```

| Part | What it means | Example (merge sort) |
|------|--------------|---------------------|
| **a** | How many recursive calls | **2** (sort left, sort right) |
| **n/b** | Size of each subproblem | **n/2** (each half) |
| **f(n)** | Work done outside the recursion | **O(n)** (merging) |
| **T(1)** | Base case cost | **O(1)** (single element) |

---

## Three Methods to Solve Recurrences

### Method 1: Substitution (Plug and Expand)

**Idea:** Keep replacing T(smaller) with the recurrence formula until you see a pattern.

**Example:** T(n) = 2T(n/2) + cn, T(1) = c

**Step 1:** Expand T(n)

```
T(n) = 2T(n/2) + cn
```

**Step 2:** What is T(n/2)? Plug in n/2:

```
T(n/2) = 2T(n/4) + c(n/2)
```

**Step 3:** Substitute back:

```
T(n) = 2[2T(n/4) + c(n/2)] + cn
     = 4T(n/4) + cn + cn
     = 4T(n/4) + 2cn
```

**Step 4:** Do it again. What is T(n/4)?

```
T(n/4) = 2T(n/8) + c(n/4)

T(n) = 4[2T(n/8) + c(n/4)] + 2cn
     = 8T(n/8) + cn + 2cn
     = 8T(n/8) + 3cn
```

**Step 5:** Spot the pattern!

```
After 1 expansion:  T(n) = 2¹ T(n/2¹) + 1·cn
After 2 expansions: T(n) = 2² T(n/2²) + 2·cn
After 3 expansions: T(n) = 2³ T(n/2³) + 3·cn
...
After k expansions: T(n) = 2ᵏ T(n/2ᵏ) + k·cn
```

**Step 6:** When does it stop? When n/2ᵏ = 1, i.e., **k = lg n**

```
T(n) = 2^(lg n) · T(1) + cn · lg n
     = n · c + cn lg n
     = cn + cn lg n
     = Θ(n lg n)
```

---

### Method 2: Recursion Tree

**Idea:** Draw the recursive calls as a tree, compute work at each level, then sum all levels.

**Example:** T(n) = 2T(n/2) + cn

```
Level 0:              cn                    ← total work: cn
                    /      \
Level 1:        c(n/2)    c(n/2)            ← total work: cn
                /   \      /   \
Level 2:    c(n/4) c(n/4) c(n/4) c(n/4)    ← total work: cn
                ...
Level k:    c(1) c(1) c(1) ... c(1)         ← total work: cn
            └──── n leaves ────┘
```

**Key observations:**
- **Work at each level:** cn (always the same!)
- **Number of levels:** lg n + 1 (tree height = how many times n halves to 1)
- **Total work:** cn × (lg n + 1) = **cn lg n + cn = Θ(n lg n)** ✅

### How to draw a recursion tree:

```
Step 1: Root = f(n) = the non-recursive work at the top level
Step 2: Each node has 'a' children (a = number of recursive calls)
Step 3: Each child's value = f(n/b) (the work at that subproblem size)
Step 4: Keep going until subproblems reach the base case
Step 5: Sum each level's work
Step 6: Sum across all levels
```

---

### Method 3: Master Theorem (the shortcut!)

For recurrences of the form: **T(n) = aT(n/b) + Θ(nᵏ)**

Compare **log_b(a)** vs **k**:

| Condition | Result | Intuition |
|-----------|--------|-----------|
| **log_b(a) > k** | T(n) = Θ(n^(log_b a)) | Recursion dominates — lots of subproblems |
| **log_b(a) = k** | T(n) = Θ(nᵏ lg n) | Balanced — equal work at each level |
| **log_b(a) < k** | T(n) = Θ(nᵏ) | Top-level work dominates |

### Master Theorem — Step by Step

```
1. Identify a, b, and k from: T(n) = a·T(n/b) + Θ(nᵏ)
2. Compute log_b(a)
3. Compare log_b(a) to k
4. Apply the matching case
```

---

## Master Theorem Examples

### Example 1: Merge Sort
```
T(n) = 2T(n/2) + Θ(n)

a = 2, b = 2, k = 1
log_b(a) = log₂(2) = 1
log_b(a) = k = 1  →  Case 2

T(n) = Θ(n¹ · lg n) = Θ(n lg n) ✅
```

### Example 2: Binary Search
```
T(n) = T(n/2) + Θ(1) = 1·T(n/2) + Θ(n⁰)

a = 1, b = 2, k = 0
log_b(a) = log₂(1) = 0
log_b(a) = k = 0  →  Case 2

T(n) = Θ(n⁰ · lg n) = Θ(lg n) ✅
```

### Example 3: T(n) = 4T(n/2) + n
```
a = 4, b = 2, k = 1
log_b(a) = log₂(4) = 2
log_b(a) = 2 > k = 1  →  Case 1

T(n) = Θ(n²) ✅
```

### Example 4: T(n) = 3T(n/4) + n²
```
a = 3, b = 4, k = 2
log_b(a) = log₄(3) ≈ 0.79
log_b(a) ≈ 0.79 < k = 2  →  Case 3

T(n) = Θ(n²) ✅
```

### Example 5: T(n) = 2T(n/2) + 1
```
a = 2, b = 2, k = 0
log_b(a) = log₂(2) = 1
log_b(a) = 1 > k = 0  →  Case 1

T(n) = Θ(n¹) = Θ(n) ✅
```

---

## Summary: When to Use Which Method

| Method | Best for | Pros | Cons |
|--------|---------|------|------|
| **Substitution** | Understanding step-by-step | Shows exactly how expansion works | Tedious, need to verify with induction |
| **Recursion Tree** | Visual learners, non-standard recurrences | Easy to see work at each level | Need to sum series correctly |
| **Master Theorem** | Quick answers on exams | Instant — just plug in a, b, k | Only works for T(n) = aT(n/b) + Θ(nᵏ) form |

---

## Common Recurrences Cheat Sheet

| Recurrence | Solution | Algorithm |
|-----------|----------|-----------|
| T(n) = T(n/2) + O(1) | **O(lg n)** | Binary search |
| T(n) = 2T(n/2) + O(n) | **O(n lg n)** | Merge sort |
| T(n) = 2T(n/2) + O(1) | **O(n)** | Binary tree traversal |
| T(n) = T(n-1) + O(1) | **O(n)** | Linear scan (as recursion) |
| T(n) = T(n-1) + O(n) | **O(n²)** | Insertion/selection sort (recursive) |
| T(n) = 2T(n-1) + O(1) | **O(2ⁿ)** | Fibonacci (naive) |

---

## Practice Questions

**Q1:** Write the recurrence for this code:
```python
def mystery(A, n):
    if n <= 1:
        return A[0]
    mid = n // 2
    x = mystery(A[:mid], mid)
    y = mystery(A[mid:], n - mid)
    return max(x, y)          # O(1) work
```

**Q2:** Solve using the Master Theorem: T(n) = 9T(n/3) + n

**Q3:** Solve using the Master Theorem: T(n) = T(n/2) + n

**Q4:** Draw the recursion tree for T(n) = 2T(n/2) + n² and find the total work.

---

## Answers

**Q1:**
- 2 recursive calls, each on n/2 elements
- O(1) work outside (just `max`)

```
T(n) = 2T(n/2) + O(1)
T(1) = O(1)
```

By Master Theorem: a=2, b=2, k=0 → log₂(2)=1 > 0 → Case 1 → **T(n) = Θ(n)** ✅

**Q2:** T(n) = 9T(n/3) + n
```
a = 9, b = 3, k = 1
log₃(9) = 2
2 > 1  →  Case 1
T(n) = Θ(n²) ✅
```

**Q3:** T(n) = T(n/2) + n
```
a = 1, b = 2, k = 1
log₂(1) = 0
0 < 1  →  Case 3
T(n) = Θ(n) ✅
```

**Q4:** T(n) = 2T(n/2) + n²

Recursion tree:
```
Level 0:               n²                    work = n²
                     /      \
Level 1:        (n/2)²    (n/2)²              work = 2·(n/2)² = n²/2
                /   \      /   \
Level 2:   (n/4)² (n/4)² (n/4)² (n/4)²       work = 4·(n/4)² = n²/4
```

Work at level i: n²/2ⁱ. Levels: lg n.

```
Total = n² + n²/2 + n²/4 + ... = n²(1 + 1/2 + 1/4 + ...)
      = n² · 2    (geometric series with r = 1/2)
      = Θ(n²)
```

Master Theorem confirms: a=2, b=2, k=2 → log₂(2)=1 < 2 → Case 3 → **Θ(n²)** ✅

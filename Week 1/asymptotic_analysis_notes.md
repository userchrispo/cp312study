# Asymptotic Analysis — Deep Dive

## What is Algorithm Analysis?

Algorithm analysis is about determining **how much resources** (time, space) an algorithm uses — **without actually running it**. We want a measure that is:

- **Independent of hardware** (works on any machine)
- **Independent of programming language**
- **Focused on growth** as input size increases

## The RAM Model of Computation

Before analyzing algorithms, we need a **model** — a simplified computer that lets us count operations consistently.

**RAM = Random Access Machine**

| Property | Description |
|---|---|
| **Memory** | Modeled as one big array — any word can be accessed in constant time |
| **Operations** | Each "simple" operation takes **constant time** (O(1)) |
| **Execution** | Sequential — one instruction at a time, no parallelism |

### What counts as a "simple" O(1) operation?

✅ **Constant time:**
- Memory access (read/write a word)
- Arithmetic: `+`, `-`, `*`, `/`
- Comparisons: `<`, `>`, `==`, `<=`, `>=`
- Assignment: `x = y`
- Array indexing: `A[i]`
- If/else (the check itself)
- Function call overhead

❌ **NOT constant time:**
- Loops — depend on how many times they execute
- Subroutine calls — depend on what's inside
- "Sort" is NOT a single operation

### Word Size

- A **word** has `w` bits, where **w ≥ lg n** (n = input size)
- This means a word is large enough to hold an array index
- Large numbers that don't fit in one word are stored across multiple words

## Time Complexity: T(n)

**T(n)** = the number of constant-time operations performed on an input of size **n**

### What is "input size"?

| Problem | Input size (n) |
|---|---|
| Sorting an array | Number of elements in the array |
| Multiplying two matrices | Dimensions of the matrices |
| Graph algorithm | Number of vertices + edges |
| Number theory | Number of bits in the input |

### How to Compute T(n)

1. Assign a **cost** to each line of code
2. Determine **how many times** each line executes
3. Sum up: T(n) = Σ (cost × frequency)

## Worked Example: Insertion Sort Analysis

```
INSERTION-SORT(A):                          cost    times
1.  for j = 1 to n-1                        c₁      n
2.      key = A[j]                           c₂      n-1
3.      // insert A[j] into A[0..j-1]        0       n-1
4.      i = j                                c₄      n-1
5.      while i > 0 and A[i-1] > key         c₅      Σ tⱼ
6.          A[i] = A[i-1]                    c₆      Σ (tⱼ - 1)
7.          i = i - 1                        c₇      Σ (tⱼ - 1)
8.      A[i] = key                           c₈      n-1
```

Where **tⱼ** = number of times the while loop test (line 5) executes for each value of j.

**Key insight:** When a while/for loop exits normally, the test runs **one more time** than the body.

### T(n) = c₁n + c₂(n-1) + c₄(n-1) + c₅·Σtⱼ + c₆·Σ(tⱼ-1) + c₇·Σ(tⱼ-1) + c₈(n-1)

## Best, Worst, and Average Case

For a given input size n, **different inputs** produce different runtimes. We combine them into one number:

| Type | Definition | Meaning |
|------|-----------|---------|
| **Worst case** | max T(n) over all inputs of size n | Upper bound — **guaranteed** performance |
| **Average case** | avg T(n) over all inputs of size n | Expected performance (needs distribution assumption) |
| **Best case** | min T(n) over all inputs of size n | Lower bound — **misleading**, rarely useful |

**We almost always use worst case** because:
- It provides a **guarantee** — "it will never be slower than this"
- Average case requires assumptions about input distribution
- Best case is too optimistic to be useful

### Insertion Sort Cases

**Best case (already sorted):** tⱼ = 1 for all j (while loop test fails immediately)
```
T(n) = c₁n + c₂(n-1) + c₄(n-1) + c₅(n-1) + c₈(n-1)
     = (c₁ + c₂ + c₄ + c₅ + c₈)n - (c₂ + c₄ + c₅ + c₈)
     = an + b    →   LINEAR: O(n)
```

**Worst case (reverse sorted):** tⱼ = j for all j (while loop runs fully each time)
```
Σ tⱼ = 1 + 2 + 3 + ... + (n-1) = n(n-1)/2
Σ (tⱼ-1) = 0 + 1 + 2 + ... + (n-2) = (n-1)(n-2)/2

T(n) = an² + bn + c    →   QUADRATIC: O(n²)
```

## Growth Rate — Why Constants Don't Matter

The key insight of asymptotic analysis: **for large n, only the highest-order term matters**.

### Example:

| n | T₁(n) = n² | T₂(n) = 1000n |
|---|---|---|
| 10 | 100 | 10,000 |
| 100 | 10,000 | 100,000 |
| 1,000 | 1,000,000 | 1,000,000 |
| 10,000 | 100,000,000 | 10,000,000 |
| 100,000 | 10,000,000,000 | 100,000,000 |

Even though T₂ has a huge constant (1000), T₁ = n² eventually **dominates** for large n. After n = 1000, the n² algorithm is always slower.

### What we drop:

1. **Lower-order terms:** In `3n² + 7n + 5`, drop `7n + 5` → focus on `n²`
2. **Constant coefficients:** In `3n²`, drop `3` → just `n²`
3. **Result:** T(n) = 3n² + 7n + 5 → **O(n²)**

## Common Growth Rates (Slowest to Fastest Growing)

| Notation | Name | Example |
|---|---|---|
| O(1) | Constant | Array access, hash lookup |
| O(lg n) | Logarithmic | Binary search |
| O(n) | Linear | Linear search, counting sort (when m = O(n)) |
| O(n lg n) | Linearithmic | Merge sort, quicksort (average) |
| O(n²) | Quadratic | Insertion sort, bubble sort (worst case) |
| O(n³) | Cubic | Naive matrix multiplication |
| O(2ⁿ) | Exponential | Brute-force subsets |
| O(n!) | Factorial | Brute-force permutations |

**Important:** lg n means log₂ n in this course.

### Growth Rate Hierarchy

```
1  <  lg n  <  √n  <  n  <  n lg n  <  n²  <  n³  <  2ⁿ  <  n!
```

Any function on the left **grows slower** (is better) than functions on the right.

## Putting It All Together: Insertion Sort

```
T(n) = c₅ · n(n-1)/2 + c₆ · (n-1)(n-2)/2 + c₇ · (n-1)(n-2)/2 + c₁n + c₂(n-1) + c₄(n-1) + c₈(n-1)
```

This simplifies to: **T(n) = an² + bn + c** for some constants a, b, c.

We write: **T(n) = O(n²)** — meaning as n grows, the runtime grows **at most quadratically**.

---

## Practice Questions

**Q1:** For every line below, state if it is O(1) in the RAM model or not:
- (a) `x = A[5] + 3`
- (b) `for i in range(n): print(i)`
- (c) `if x > y: z = x`
- (d) `A.sort()`

**Q2:** Given T(n) = 5n³ + 100n² + 9999n + 42, what is the asymptotic growth rate?

**Q3:** Algorithm A runs in T(n) = 10000n and Algorithm B runs in T(n) = n². For what value of n does B become slower than A? Which algorithm is "better" asymptotically?

**Q4:** The while loop in insertion sort runs tⱼ times for pass j. Explain what tⱼ equals in the best case, worst case, and what the sum Σtⱼ equals in each case.

---

## Answers

**Q1:**
- (a) **O(1)** — one array access + one addition + one assignment, all constant time
- (b) **NOT O(1)** — the loop runs n times, so this is O(n)
- (c) **O(1)** — one comparison + at most one assignment, constant time
- (d) **NOT O(1)** — sorting takes at least O(n lg n) for comparison-based sorts

---

**Q2:** **O(n³)**

Drop lower-order terms (100n², 9999n, 42) and the constant coefficient (5). The highest-order term n³ dominates for large n.

---

**Q3:**

Set 10000n = n² → n² - 10000n = 0 → n(n - 10000) = 0 → **n = 10,000**

- For **n < 10,000**: Algorithm B (n²) is faster
- For **n > 10,000**: Algorithm A (10000n) is faster
- **Asymptotically, A is better** because O(n) < O(n²)

This illustrates why we drop constants — the linear algorithm wins for large inputs despite the huge constant.

---

**Q4:**

tⱼ = number of times the while loop test executes on pass j.

**Best case (sorted):** The while condition `A[i-1] > key` is false immediately, so **tⱼ = 1** for all j.
- Σtⱼ = 1 + 1 + ... + 1 = **(n - 1)**

**Worst case (reverse sorted):** The while loop compares key against every element before it, so **tⱼ = j** for all j.
- Σtⱼ = 1 + 2 + 3 + ... + (n-1) = **n(n-1)/2**

This is why best case is O(n) and worst case is O(n²).

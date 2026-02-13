# Asymptotic Analysis 3 — Deep Dive

## Overview

This lecture ties everything together: how to **analyze loops systematically**, use **limits** to compare functions, understand **polynomial time**, and work with **multiple variables**. It also reviews logarithm intuition and introduces useful summation formulas.

---

## Techniques for Loop Analysis

### The Recipe

1. **Identify elementary operations** — anything that takes Θ(1) (constant time): assignments, comparisons, arithmetic
2. **Express loop complexity as a sum** — each iteration contributes some cost; total = sum of all iterations
3. **Analyze independent loops separately** — then use the Max Rule to combine
4. **Nested loops: work inside out** — start with the innermost loop, then wrap outward

### Example: Nested Loop with Halving

```
sum = 0
for i = 1 to n do          ← outer: runs n times
    j = i
    while j >= 1 do         ← inner: how many times?
        sum = sum + i/j
        j = floor(j/2)      ← j halves each time
```

**Inner loop analysis:** j starts at i and halves each time: i, i/2, i/4, ..., 1.
- Number of iterations = **⌊lg i⌋ + 1** (how many times you can halve i before reaching 0)

**Total work:**

```
T(n) = Σ (i=1 to n)  (lg i + 1)
     = Σ (i=1 to n) lg i  +  Σ (i=1 to n) 1
     = lg(n!)  +  n
     = Θ(n lg n)  +  n
     = Θ(n lg n)
```

---

## Big-O ≠ Worst Case (Important Clarification!)

A common misconception:

| Statement | Is it correct? |
|---|---|
| "Big-O means worst case" | ❌ **Wrong** |
| "Big-Ω means best case" | ❌ **Wrong** |

**Big-O, Ω, and Θ are about bounding a function.** You can apply them to ANY case:

```
Insertion Sort:
- Worst case is Θ(n²)     ← We can say the worst case IS n², tight bound
- Best case is Θ(n)       ← We can say the best case IS n, tight bound
- Worst case is O(n²)     ✅ True (at most n²)
- Worst case is O(n³)     ✅ Also true! (at most n³ — just not tight)
- Best case is O(n²)      ✅ True (n is certainly ≤ n²)
- Best case is Ω(n)       ✅ True (at least n)
```

**The takeaway:** O/Ω/Θ describe **how you're bounding the function**. Worst/best/average describe **which input scenario** you're analyzing. They're two separate things.

---

## Insertion Sort Full Analysis

### Worst Case: Θ(n²)

Two parts to prove Θ:

**O(n²):** Outer loop runs n times, inner loop runs at most n-1 times each → O(n²)

**Ω(n²):** The reverse-sorted input actually causes n(n-1)/2 operations → Ω(n²)

Combined: **Θ(n²)** ✅

### Best Case: Θ(n)

**O(n):** Inner loop never executes (sorted input), so just n iterations of outer loop → O(n)

**Ω(n):** Even on sorted input, you still scan through all n elements → Ω(n)

Combined: **Θ(n)** ✅

---

## Logarithm Intuition (Review)

### Three ways to think about lg n:

| Perspective | Question answered |
|---|---|
| **Doubling** | How many times can I double 1 until I reach n? |
| **Halving** | How many times can I halve n until I reach 1? |
| **Binary tree** | How tall is a tree with n leaves? |

### Concrete examples from CS:

| Scenario | Why lg n? |
|---|---|
| **Binary search** | Halve the search space each step → lg n steps |
| **Binary tree height** | Each level doubles capacity → lg n levels for n nodes |
| **Number of bits** | Each bit doubles the range → lg n bits for value n |
| **Loops that halve/double** | `while j > 0: j = j/2` runs lg n times |

### The base doesn't matter asymptotically

```
log₂ n = log₃ n × log₂ 3 = log₃ n × 1.585

log₂ n = log₁₀ n × log₂ 10 = log₁₀ n × 3.322
```

They all **differ by a constant factor**, so: **log_a(n) ∈ Θ(log_b(n))** for any bases a, b > 1.

That's why we just write "lg n" in Big-O — the base is irrelevant!

---

## The Limit Method for Comparing Growth Rates

### The Technique

Compute:
```
L = lim (n→∞) f(n) / g(n)
```

| Result | Meaning | Notation |
|--------|---------|----------|
| **L = 0** | f grows **strictly slower** than g | f ∈ o(g) and f ∈ O(g) |
| **L = constant (≠ 0, ≠ ∞)** | f and g grow at the **same rate** | f ∈ Θ(g) |
| **L = ∞** | f grows **strictly faster** than g | f ∈ ω(g) and f ∈ Ω(g) |

### Example 1: Compare f(n) = n² + 17n + 20 vs g(n) = n²

```
lim (n→∞) (n² + 17n + 20) / n²
= lim (n→∞) (1 + 17/n + 20/n²)
= 1 + 0 + 0
= 1
```

L = 1 (a constant) → **f(n) ∈ Θ(g(n))** — same growth rate ✅

### Example 2: Compare n² vs 2ⁿ

```
lim (n→∞) n² / 2ⁿ = 0     (exponential dominates polynomial)
```

L = 0 → **n² ∈ o(2ⁿ)** — n² grows strictly slower ✅

### L'Hôpital's Rule (when you get ∞/∞ or 0/0)

If lim f(n)/g(n) gives ∞/∞, take derivatives of top and bottom:

```
lim f(n)/g(n) = lim f'(n)/g'(n)
```

**Example:** Compare lg n vs n

```
lim (n→∞) lg n / n = ∞/∞     ← indeterminate, use L'Hôpital

Derivatives:  (lg n)' = 1/(n ln 2),    (n)' = 1

lim (n→∞) [1/(n ln 2)] / 1 = lim 1/(n ln 2) = 0
```

L = 0 → **lg n ∈ o(n)** — logarithm grows strictly slower than linear ✅

---

## Polynomial Time

### What is it?

> An algorithm runs in **polynomial time** if T(n) = O(nᵏ) for some constant k.

### Examples:

| Runtime | Polynomial? | Why |
|---------|------------|-----|
| O(n) | ✅ Yes | k = 1 |
| O(n²) | ✅ Yes | k = 2 |
| O(n³) | ✅ Yes | k = 3 |
| O(n lg n) | ✅ Yes | n lg n < n² for large n |
| O(2ⁿ) | ❌ No | Exponential — grows way faster |
| O(n!) | ❌ No | Factorial — even worse |

### Why polynomial time matters

**Polynomial:** If input size grows by a constant factor, runtime grows by a constant factor too.

```
Input doubles (n → 2n):
  O(n)  → runtime doubles          (manageable)
  O(n²) → runtime quadruples       (manageable)
  O(n³) → runtime grows 8×         (still OK)
```

**Exponential:** If input grows by just ONE, runtime DOUBLES.

```
Input grows by 1 (n → n+1):
  O(2ⁿ) → runtime doubles!         (catastrophic)
  O(n!) → runtime grows by (n+1)×   (even worse)
```

### How fast things blow up

On a computer doing **1 million operations per second:**

| T(n) | n = 20 | n = 50 | n = 100 |
|------|--------|--------|---------|
| n² | instant | instant | instant |
| n³ | instant | instant | 1 second |
| 2ⁿ | 1 second | **35 years** | **10¹⁴ centuries** |
| n! | **77,000 years** | ☠️ | ☠️ |

---

## Big-O with Multiple Variables

Sometimes algorithms depend on **two or more** input sizes (e.g., graphs have n vertices and m edges).

### Definition

> f(m, n) ∈ O(g(m, n)) if there exist c > 0, m₀ ≥ 0, n₀ ≥ 0 such that:
> f(m, n) ≤ c · g(m, n) for all n ≥ n₀ or m ≥ m₀

### Example

```
f(m, n) = 32mn² + 17mn + 32n³
```

| Statement | True? | Why |
|---|---|---|
| f(m,n) ∈ O(mn² + n³) | ✅ | Both terms covered |
| f(m,n) ∈ O(mn³) | ✅ | mn³ ≥ mn² and mn³ ≥ n³ when m ≥ 1 |
| f(m,n) ∈ O(n³) | ❓ | Only if m ≤ n (need precondition) |
| f(m,n) ∈ O(mn²) | ❌ | Doesn't cover the n³ term |

**Key idea:** You can't just drop variables. Each variable needs to be bounded by the g(m,n) function.

---

## Useful Summation Formulas

| Sum | Formula | Asymptotic |
|-----|---------|-----------|
| Σ(i=1 to n) 1 | n | Θ(n) |
| Σ(i=1 to n) i | n(n+1)/2 | Θ(n²) |
| Σ(i=1 to n) i² | n(n+1)(2n+1)/6 | Θ(n³) |
| Σ(i=1 to n) iᵏ | — | Θ(nᵏ⁺¹) |
| Σ(i=0 to n) rⁱ (r > 1) | (rⁿ⁺¹ - 1)/(r - 1) | Θ(rⁿ) |
| Σ(i=0 to n) rⁱ (r < 1) | (1 - rⁿ⁺¹)/(1 - r) | Θ(1) |
| Σ(i=1 to n) 1/i | ln n + γ | Θ(lg n) |
| Σ(i=1 to n) lg i | lg(n!) | Θ(n lg n) |

---

## Practice Questions

**Q1:** Analyze the runtime of this code:
```
for i = 1 to n:
    j = n
    while j >= 1:
        j = j / 3
```

**Q2:** True or False: "The best-case runtime of insertion sort is O(n²)."

**Q3:** Use the limit method: Is n³ ∈ O(n² lg n)?

**Q4:** An algorithm processes a graph with n vertices and m edges in time 5mn + 3n². Express this in Big-O with multiple variables. Can you simplify to O(n²) alone?

---

## Answers

**Q1:**
- Inner while loop: j starts at n and divides by 3 each iteration → runs **⌊log₃ n⌋ + 1 = Θ(lg n)** times
- Outer for loop: runs n times
- Total: **n × Θ(lg n) = Θ(n lg n)** ✅

**Q2:** **True.** It sounds weird, but O(n²) is an upper bound. The best case is Θ(n), and n ≤ n², so n ∈ O(n²) is valid. O(n²) is just not a tight bound here. A better statement would be "the best case is Θ(n)." ✅

**Q3:**
```
lim (n→∞) n³ / (n² lg n) = lim n / lg n
```
n grows faster than lg n, so n / lg n → ∞.

L = ∞ → **n³ ∉ O(n² lg n)** — n³ grows strictly faster. ✅

**Q4:**
```
5mn + 3n² ∈ O(mn + n²)
```
Can we simplify to O(n²)? **Only if m ≤ n** (i.e., the graph is sparse). For a dense graph where m = O(n²), the mn term dominates and the tight bound would be O(mn). ✅

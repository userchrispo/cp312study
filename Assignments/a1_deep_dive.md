# Assignment 1 — Deep Dive (How to Solve Each Problem)

This guide walks through the **reasoning and approach** for each A1 problem before you look at solutions.

---

## Problem 1: Time Complexity of Code Snippets

The goal is to count how many times the inner statements execute as a function of n, then express in **Θ notation**.

### (a) Nested loop with doubling outer variable

```c
for (i = 1; i <= n; i = i*2) {
    for (j = 1; j <= i; j++)
        print(j);
}
```

**How to think about it:**

1. The outer loop runs for i = 1, 2, 4, 8, ..., up to n. That's **⌊lg n⌋ + 1** iterations (powers of 2).
2. For each value of i, the inner loop runs **i** times.
3. Total work = 1 + 2 + 4 + 8 + ... + 2^⌊lg n⌋

This is a **geometric series**: 1 + 2 + 4 + ... + 2^k = 2^(k+1) - 1

Since k = ⌊lg n⌋, the sum ≈ 2·n - 1 ≈ **Θ(n)**

**Key insight:** Even though there's a nested loop, the outer loop only runs lg n times, and the geometric sum is dominated by its last term.

---

### (b) Dividing loop

```c
sum = 0;
for (i = n; i > 0; i = i/6)
    sum = sum + i;
```

**How to think about it:**

1. i takes values: n, n/6, n/36, n/216, ... until i ≤ 0 (in integer division, until i = 0)
2. After k iterations, i = n/6^k
3. Loop stops when n/6^k < 1, i.e., 6^k > n, i.e., **k = ⌊log₆ n⌋ + 1**
4. Each iteration does O(1) work

Total = **Θ(log₆ n) = Θ(lg n)** (all logarithm bases differ by a constant factor)

---

### (c) Nested loop with tripling inner variable

```c
sum = 0;
for (i = 1; i <= n; i++)
    for (j = 1; j < i; j = j*3)
        sum = sum + i;
```

**How to think about it:**

1. Outer loop runs **n** times (i = 1, 2, 3, ..., n)
2. For each i, inner loop runs with j = 1, 3, 9, 27, ... while j < i
3. Inner loop runs **⌊log₃ i⌋ + 1** times (since j triples each time)
4. Total = Σ (from i=1 to n) of log₃(i)

This sum = log₃(1) + log₃(2) + ... + log₃(n) = log₃(n!) ∈ **Θ(n lg n)** (by Stirling's approximation)

---

## Problem 2: Algorithm Design

### (a) Insertion Sort on Linked Lists

**The question:** Can you implement insertion sort on a linked list with the same O(n²) time?

**How to think about it:**

- Insertion sort has two key operations: (1) **finding the correct position** and (2) **inserting the element**
- In an array: finding position = O(j) comparisons, inserting = O(j) shifts
- In a linked list: finding position = O(j) comparisons (must traverse), inserting = O(1) (just relink pointers)
- Both versions do O(n²) comparisons total in the worst case
- The difference: linked lists can't do binary search (no random access), but the basic insertion sort doesn't use binary search anyway — it scans linearly

**Answer:** Yes, and the key reasoning is about what operations change vs. stay the same.

---

### (b) Chess Tournament Ordering

**The question:** Order n players so no player appears immediately before someone they lost to.

**How to think about it:**

- Think of this as a sorting problem. If player A beat player B, we prefer A before B.
- This is essentially **sorting by dominance** — like topological sort, but matches can result in cycles (A beats B, B beats C, C beats A).
- The key insight: **any comparison-based sort works** if you define A > B as "A beat B."
- Specifically: use **insertion sort** on the list of players. When inserting player P, compare P with the player immediately before them — if P lost to that player, swap; otherwise stop.
- This is exactly insertion sort where the comparison is the match result.
- Why it works: After sorting, for every adjacent pair (X, Y), X either beat Y or drew with Y. So no player is immediately before someone they lost to.

**Algorithm:** Insertion sort where the comparison function uses match results.

---

## Problem 3: Proofs

### Prove 4^n ∉ O(2^n)

**Strategy:** Use the **definition of Big-O**. Show there is NO constant c > 0 and n₀ such that 4^n ≤ c · 2^n for all n ≥ n₀.

**Key manipulation:** 4^n = (2²)^n = 2^(2n) = (2^n)². So you need 2^(2n) ≤ c · 2^n, which simplifies to 2^n ≤ c. But 2^n grows without bound, so no constant c can bound it.

---

### Prove a^(log_b(x)) = x^(log_b(a))

**Strategy:** Take log base b of both sides and use logarithm properties: log(a^k) = k · log(a).

---

### Prove lg(n!) ∈ Θ(n lg n)

**Strategy:** Show **both directions** — lg(n!) = O(n lg n) **and** lg(n!) = Ω(n lg n).

- **Upper bound:** n! ≤ n^n, so lg(n!) ≤ lg(n^n) = n lg n → O(n lg n)
- **Lower bound:** n! ≥ (n/2)^(n/2) (bottom half of the product), so lg(n!) ≥ (n/2) lg(n/2) = Ω(n lg n)

---

## Problem 4: Ranking Growth Rates

**Strategy:** Convert all 15 functions to comparable forms (preferably powers of n or powers of 2).

**Key identities you'll need:**
- 2^(lg n) = n
- a^(log_b c) = c^(log_b a) (from Problem 3!)
- lg(n!) ∈ Θ(n lg n) (from Problem 3!)
- (lg n)! — use Stirling's approximation
- ln ln n vs lg lg n — differ by a constant

Group the functions into categories (polynomial, exponential, super-exponential) and then refine the ordering within each group.

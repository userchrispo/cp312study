# Assignment 1 — Full Solutions

---

## Problem 1: Time Complexity Analysis

### (a)

```c
for (i = 1; i <= n; i = i*2) {
    for (j = 1; j <= i; j++)
        print(j);
}
```

**Outer loop:** i = 1, 2, 4, 8, ..., 2^⌊lg n⌋. Runs **⌊lg n⌋ + 1** times.

**Inner loop:** For each i, runs **i** times.

**Total operations:**

```
T(n) = 1 + 2 + 4 + 8 + ... + 2^⌊lg n⌋
```

This is a geometric series: Σ(k=0 to ⌊lg n⌋) 2^k = 2^(⌊lg n⌋ + 1) - 1

Since 2^⌊lg n⌋ ≤ n < 2^(⌊lg n⌋ + 1):
- Lower bound: T(n) ≥ n
- Upper bound: T(n) ≤ 2n - 1

Therefore: **T(n) ∈ Θ(n)**

---

### (b)

```c
sum = 0;
for (i = n; i > 0; i = i/6)
    sum = sum + i;
```

**Loop iterations:** i = n, n/6, n/6², ..., n/6^k

**Stops when** n/6^k < 1, i.e., k > log₆(n)

**Number of iterations:** ⌊log₆(n)⌋ + 1

Each iteration does O(1) work.

**T(n) ∈ Θ(log₆ n) = Θ(lg n)**

(Since log₆ n = lg n / lg 6, they differ by a constant factor.)

---

### (c)

```c
sum = 0;
for (i = 1; i <= n; i++)
    for (j = 1; j < i; j = j*3)
        sum = sum + i;
```

**Outer loop:** runs n times (i = 1, 2, 3, ..., n)

**Inner loop:** j = 1, 3, 9, 27, ... while j < i. This runs ⌊log₃(i)⌋ + 1 times for i ≥ 2 (0 times for i = 1 since j = 1 is not < 1).

**Total operations:**

```
T(n) = Σ (i=1 to n) ⌊log₃(i)⌋
```

We can bound this:

**Upper bound:**
```
T(n) ≤ Σ (i=1 to n) log₃(i) = log₃(n!) ∈ O(n lg n)
```

**Lower bound:**
```
T(n) ≥ Σ (i=n/2 to n) log₃(i) ≥ (n/2) · log₃(n/2) ∈ Ω(n lg n)
```

Therefore: **T(n) ∈ Θ(n lg n)**

---

## Problem 2

### (a) Insertion Sort on Linked Lists

**Yes**, insertion sort can be implemented on linked lists with the same O(n²) time complexity.

**Reasoning:**

In the array version, insertion sort does two things for each element:
1. **Search** for the correct position — scan left through the sorted portion: O(j) comparisons
2. **Insert** — shift elements to make room: O(j) shifts

In a linked list version:
1. **Search** for the correct position — traverse the sorted portion from the head: O(j) comparisons
2. **Insert** — redirect pointers: O(1)

The search step dominates in both cases. Total comparisons in worst case:

```
Σ (j=1 to n-1) j = n(n-1)/2 ∈ O(n²)
```

**Key differences:**
- Linked list insertion is O(1) vs. array's O(j) shifts — but this doesn't change the asymptotic complexity since both are dominated by the O(j) search step
- Linked lists **cannot** use binary search to find the insertion point (no random access), but the standard insertion sort doesn't use binary search anyway
- The constant factors may differ slightly, but the asymptotic complexity remains **O(n²)**

**Pseudocode for linked list version:**

```
INSERTION-SORT-LINKED-LIST(head):
    if head is null: return head
    sorted = null

    current = head
    while current is not null:
        next = current.next

        // Find insertion point in sorted list
        if sorted is null or sorted.data >= current.data:
            current.next = sorted
            sorted = current
        else:
            scan = sorted
            while scan.next is not null and scan.next.data < current.data:
                scan = scan.next
            current.next = scan.next
            scan.next = current

        current = next

    return sorted
```

---

### (b) Chess Tournament Ordering

**Problem:** Given n players and all match results, order them so no player is listed immediately before a player they lost to.

**Algorithm: Use Insertion Sort with match results as the comparison function.**

**Idea:** Start with an empty ordering. Insert players one at a time. When inserting player P, place them at the end, and then "bubble" them backwards past any adjacent player they beat (or drew with). Stop when P is not immediately before someone they lost to.

**Why it works:** After insertion sort completes, for every adjacent pair (Player[k], Player[k+1]) in the final ordering, Player[k] did NOT lose to Player[k+1]. This is because insertion sort ensures that whenever we see a loss relationship between adjacent players, we swap to fix it.

**Pseudocode:**

```
TOURNAMENT-ORDER(players[], results[][]):
    // results[i][j] = 'W' if player i beat player j
    //               = 'L' if player i lost to player j
    //               = 'D' if draw

    order = [players[0]]    // start with first player

    for k = 1 to n-1:
        // Insert players[k] into the ordered list
        order.append(players[k])
        pos = length(order) - 1

        // Bubble backwards: swap if current player beat the one before them
        // (equivalently, swap if the one before lost to the current player)
        while pos > 0 and results[order[pos-1]][order[pos]] == 'L':
            swap order[pos-1] and order[pos]
            pos = pos - 1

    return order
```

**Time complexity analysis:**

- Outer loop: n-1 iterations
- Inner while loop: at most k comparisons/swaps for iteration k
- Worst case: Σ (k=1 to n-1) k = n(n-1)/2

**T(n) ∈ O(n²)**

Each comparison (looking up match result) is O(1) if stored in a matrix.

---

## Problem 3: Proofs

### Prove 4^n ∉ O(2^n)

**Proof by contradiction using the definition of Big-O:**

Suppose, for contradiction, that 4^n ∈ O(2^n).

Then by definition, there exist constants c > 0 and n₀ ≥ 1 such that:

```
4^n ≤ c · 2^n    for all n ≥ n₀
```

Rewrite 4^n = (2²)^n = 2^(2n):

```
2^(2n) ≤ c · 2^n    for all n ≥ n₀
```

Divide both sides by 2^n (which is always positive):

```
2^(2n) / 2^n ≤ c
2^(2n - n) ≤ c
2^n ≤ c    for all n ≥ n₀
```

But 2^n grows without bound as n → ∞. No constant c can satisfy 2^n ≤ c for all n ≥ n₀.

This is a **contradiction**.

Therefore, **4^n ∉ O(2^n)**. ∎

---

### Prove a^(log_b(x)) = x^(log_b(a))

**Proof using logarithm properties:**

Let y = a^(log_b(x)). Take log base b of both sides:

```
log_b(y) = log_b(a^(log_b(x)))
         = log_b(x) · log_b(a)      [property: log(a^k) = k·log(a)]
```

Now let z = x^(log_b(a)). Take log base b:

```
log_b(z) = log_b(x^(log_b(a)))
         = log_b(a) · log_b(x)      [same property]
```

Since log_b(y) = log_b(x) · log_b(a) = log_b(a) · log_b(x) = log_b(z), and log is a one-to-one function:

**y = z**, i.e., **a^(log_b(x)) = x^(log_b(a))** ∎

---

### Prove lg(n!) ∈ Θ(n lg n)

We need to show two things: lg(n!) = O(n lg n) **and** lg(n!) = Ω(n lg n).

**Part 1: Upper bound — lg(n!) ∈ O(n lg n)**

```
n! = 1 · 2 · 3 · ... · n ≤ n · n · n · ... · n = n^n
```

Take lg of both sides:

```
lg(n!) ≤ lg(n^n) = n lg n
```

So lg(n!) ≤ 1 · (n lg n) for all n ≥ 1.

By definition, **lg(n!) ∈ O(n lg n)** with c = 1, n₀ = 1. ✓

**Part 2: Lower bound — lg(n!) ∈ Ω(n lg n)**

Consider only the top half of the product:

```
n! = 1 · 2 · ... · (n/2) · (n/2 + 1) · ... · n
   ≥ (n/2 + 1) · (n/2 + 2) · ... · n     [drop the first half]
   ≥ (n/2)^(n/2)                           [each of the n/2 terms ≥ n/2]
```

Take lg:

```
lg(n!) ≥ lg((n/2)^(n/2))
       = (n/2) · lg(n/2)
       = (n/2) · (lg n - 1)
       = (n/2) · lg n - n/2
       ≥ (1/4) · n lg n          for n ≥ 4 (since lg n ≥ 2)
```

So lg(n!) ≥ (1/4) · n lg n for all n ≥ 4.

By definition, **lg(n!) ∈ Ω(n lg n)** with c = 1/4, n₀ = 4. ✓

**Combining both:** Since lg(n!) ∈ O(n lg n) and lg(n!) ∈ Ω(n lg n):

**lg(n!) ∈ Θ(n lg n)** ∎

---

## Problem 4: Ranking Functions by Growth Rate

### The 15 functions:

```
n,   100,   2^(lg n),   n²,   n!,   (lg n)!,
ln ln n,   n^100,   n lg n,   lg lg n,   ln n,   1,
2^(lg n),   (lg n)^(lg n),   4^(lg n),   (n+1)!,   √(lg n)
```

### Step 1: Simplify each function

| Original | Simplified | Reasoning |
|---|---|---|
| n | n | — |
| 100 | 1 | Constant |
| 2^(lg n) | n | Since 2^(lg₂ n) = n |
| n² | n² | — |
| n! | n! | — |
| (lg n)! | (lg n)! | — |
| ln ln n | ln ln n | Same growth as lg lg n (constant factor) |
| n^100 | n^100 | Polynomial |
| n lg n | n lg n | — |
| lg lg n | lg lg n | Same growth as ln ln n |
| ln n | ln n | Same growth as lg n (constant factor) |
| 1 | 1 | Constant |
| (lg n)^(lg n) | n^(lg lg n) | Using a^(log_b x) = x^(log_b a): (lg n)^(lg n) = n^(lg lg n) |
| 4^(lg n) | n² | Since 4^(lg n) = (2²)^(lg n) = 2^(2 lg n) = (2^(lg n))² = n² |
| (n+1)! | (n+1)! | — |
| √(lg n) | (lg n)^(1/2) | — |

### Step 2: Group duplicates

- **100 and 1** → both constant: Θ(1)
- **2^(lg n) and n** → both Θ(n)
- **4^(lg n) and n²** → both Θ(n²)
- **ln ln n and lg lg n** → both Θ(lg lg n)
- **ln n** → Θ(lg n)

### Step 3: Final ranking (fastest to slowest growing)

| Rank | Function(s) | Growth |
|------|-------------|--------|
| g₁₅, g₁₄ | **1, 100** | Θ(1) |
| g₁₃, g₁₂ | **lg lg n, ln ln n** | Θ(lg lg n) |
| g₁₁ | **√(lg n)** | Θ((lg n)^(1/2)) |
| g₁₀ | **ln n** | Θ(lg n) |
| g₉, g₈ | **n, 2^(lg n)** | Θ(n) |
| g₇ | **n lg n** | Θ(n lg n) |
| g₆, g₅ | **n², 4^(lg n)** | Θ(n²) |
| g₄ | **(lg n)^(lg n)** | Θ(n^(lg lg n)) — super-polynomial, sub-exponential |
| g₃ | **n^100** | Θ(n^100) — polynomial but very large degree |
| g₂ | **(lg n)!** | super-polynomial (by Stirling: lg n · lg lg n in the exponent) |
| g₁ | **n!** | Θ(n!) |
| (fastest) | **(n+1)!** | Θ((n+1)!) = Θ(n · n!) |

**Note on ordering (lg n)^(lg n) vs n^100:**

(lg n)^(lg n) = n^(lg lg n). For large n, lg lg n grows without bound and eventually exceeds 100. But for any **fixed** n, n^100 is a polynomial of degree 100. Since lg lg n → ∞, eventually n^(lg lg n) > n^100. However, this happens for extremely large n (when lg lg n > 100, i.e., n > 2^(2^100)).

So: **(lg n)^(lg n) grows slower than n^100** for practical n, but **asymptotically (lg n)^(lg n) grows faster**.

Wait — let's be more careful. n^(lg lg n) vs n^100:
- When lg lg n < 100: n^(lg lg n) < n^100
- When lg lg n > 100: n^(lg lg n) > n^100
- Since lg lg n → ∞, **asymptotically n^(lg lg n) ∈ ω(n^100)**, meaning **(lg n)^(lg n) grows faster than n^100**.

But actually: for the ranking, we need Ω ordering (fastest growing first). So:

### Final Answer (from fastest to slowest growing):

```
(n+1)!  ≥  n!  ≥  n^100  ≥  (lg n)^(lg n)  ≥  n²  =  4^(lg n)  ≥  n lg n  
≥  n  =  2^(lg n)  ≥  ln n  ≥  √(lg n)  ≥  ln ln n  =  lg lg n  ≥  1  =  100
```

**g₁ = (n+1)!, g₂ = n!, g₃ = n^100, g₄ = (lg n)^(lg n), g₅ = n² = 4^(lg n), g₆ = n lg n, g₇ = n = 2^(lg n), g₈ = ln n, g₉ = √(lg n), g₁₀ = ln ln n = lg lg n, g₁₁ = 1 = 100**

(Functions with = grow at the same rate — they can be placed in either order within their tier.)

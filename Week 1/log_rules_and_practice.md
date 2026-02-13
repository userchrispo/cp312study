# Log Rules & Asymptotic Proofs — Practice Set

---

## Logarithms from Scratch — The Intuition

### What IS a logarithm?

A logarithm answers one question: **"How many times do I multiply?"**

```
2 × 2 × 2 = 8         →    lg(8) = 3     "I multiplied 2 three times to get 8"
2 × 2 × 2 × 2 = 16    →    lg(16) = 4    "I multiplied 2 four times to get 16"
2 × 2 × 2 × 2 × 2 = 32→    lg(32) = 5    "I multiplied 2 five times to get 32"
```

**In general:** lg(n) = "the number of times you multiply 2 to reach n"

Or equivalently: **2^(lg n) = n**

### The three players

Every log equation has three parts. They're all saying the same thing:

```
    EXPONENTIAL FORM          LOG FORM
    ────────────────          ────────
    2³ = 8            ↔      lg(8) = 3
    ↑ ↑   ↑                    ↑      ↑
  base exp result           result   exp
```

- **Base** = what you're multiplying (in CS, usually 2)
- **Exponent** = how many times
- **Result** = what you end up with

The **log** just extracts the exponent: "What power do I raise the base to?"

### Different bases

| Notation | Base | Name | Common in |
|---|---|---|---|
| **lg n** | 2 | binary logarithm | CS / this course |
| **ln n** | e ≈ 2.718 | natural logarithm | Math / calculus |
| **log₁₀ n** | 10 | common logarithm | Engineering |
| **log_b n** | b | log base b | General |

**In CP312, lg = log₂ always.**

**Critical fact:** All log bases differ by just a constant multiplier:

```
ln n = lg n / lg e ≈ lg n / 1.443
log₁₀ n = lg n / lg 10 ≈ lg n / 3.322
```

So ln n = Θ(lg n) = Θ(log₁₀ n). **In asymptotic analysis, the base doesn't matter!**

### Why do logs appear everywhere in CS?

**Because halving and doubling are everywhere:**

| Scenario | Why it's lg n |
|---|---|
| **Binary search** | You cut the array in half each step. How many halves until 1 element? lg n |
| **Balanced binary tree height** | Each level doubles the nodes. To hold n nodes: lg n levels |
| **Bits to represent n** | Each bit doubles the range. To represent n values: lg n bits |
| **"How many times can I divide n by 2?"** | n → n/2 → n/4 → ... → 1. That's lg n steps |

**The core pattern:** Anything that **doubles/halves** repeatedly involves lg n.

### Building intuition with numbers

| n | lg n | Think of it as... |
|---|---|---|
| 1 | 0 | 2⁰ = 1 |
| 2 | 1 | 2¹ = 2 |
| 4 | 2 | 2² = 4 |
| 8 | 3 | 2³ = 8 |
| 16 | 4 | 2⁴ = 16 |
| 32 | 5 | 2⁵ = 32 |
| 64 | 6 | 2⁶ = 64 |
| 128 | 7 | 2⁷ = 128 |
| 256 | 8 | 2⁸ = 256 |
| 1024 | 10 | 2¹⁰ = 1024 ≈ 1K |
| 1,000,000 | ~20 | 2²⁰ = 1,048,576 ≈ 1M |
| 1,000,000,000 | ~30 | 2³⁰ ≈ 1B |

**Key takeaway:** lg n grows INCREDIBLY slowly. A billion takes only ~30 steps.

---

## Understanding Each Rule (with intuition)

### Rule 1: lg(a · b) = lg a + lg b

**Intuition:** Multiplying the results = adding the exponents.

```
2³ × 2⁴ = 2³⁺⁴ = 2⁷

So: lg(8 × 16) = lg(8) + lg(16) = 3 + 4 = 7
Check: 8 × 16 = 128 = 2⁷ ✅
```

**When you'll use it:** Breaking apart lg(n · m) or lg(2ⁿ · n) into separate terms.

### Rule 2: lg(a / b) = lg a - lg b

**Intuition:** Dividing the results = subtracting the exponents.

```
2⁵ / 2² = 2⁵⁻² = 2³

So: lg(32 / 4) = lg(32) - lg(4) = 5 - 2 = 3
Check: 32 / 4 = 8 = 2³ ✅
```

**When you'll use it:** Simplifying lg(n/2) = lg n - lg 2 = lg n - 1.

### Rule 3: lg(aᵏ) = k · lg a

**Intuition:** Raising to a power = multiplying the exponent.

```
(2³)⁴ = 2³ˣ⁴ = 2¹²

So: lg(8⁴) = 4 · lg(8) = 4 · 3 = 12
Check: 8⁴ = 4096 = 2¹² ✅
```

**This is the most-used rule.** Examples:
```
lg(n²) = 2 lg n
lg(n³) = 3 lg n
lg(√n) = lg(n^(1/2)) = (1/2) lg n
```

### Rule 4: 2^(lg n) = n

**Intuition:** "Raise 2 to the power that gives n" → you get n. It's circular by definition.

```
lg(8) = 3, so 2^(lg 8) = 2³ = 8. You get back to 8.
```

**When you'll use it:** Simplifying expressions like 2^(lg n) that appear in Problem 4.

### Rule 5: log_a(b) = lg b / lg a  (Change of Base)

**Intuition:** To convert between bases, just divide by the log of the new base.

```
log₃(8) = lg 8 / lg 3 = 3 / 1.585 ≈ 1.89

Check: 3^1.89 ≈ 8 ✅
```

**When you'll use it:**
- Showing log₆ n = Θ(lg n) (they differ by constant lg 6)
- Converting between ln and lg

### Rule 6: a^(log_b c) = c^(log_b a)  (The Exponent Swap)

**Intuition:** You can swap what's in the base and what's in the exponent (of the log).

**Step by step — why this works:**

```
Start with: 3^(lg n)

Step 1: Let's say lg n = k, so n = 2ᵏ

Step 2: 3^(lg n) = 3ᵏ

Step 3: But we want to rewrite 3 using base 2: 3 = 2^(lg 3)

Step 4: So 3ᵏ = (2^(lg 3))ᵏ = 2^(k · lg 3)

Step 5: And n^(lg 3) = (2ᵏ)^(lg 3) = 2^(k · lg 3)

Step 6: Same thing! So 3^(lg n) = n^(lg 3)
```

**When you'll use it:** Problem 4! Converting weird-looking functions into polynomial form:
```
3^(lg n) = n^(lg 3) ≈ n^1.585     ← now you can compare to n², n, etc.
(lg n)^(lg n) = n^(lg lg n)        ← now it's a power of n
```

---

## The Only Log Rules You Need for CP312

### The Big 6 (memorize these)

| # | Rule | Example |
|---|------|---------|
| 1 | **lg(a · b) = lg a + lg b** | lg(8 · 4) = lg 8 + lg 4 = 3 + 2 = 5 |
| 2 | **lg(a / b) = lg a - lg b** | lg(32/4) = lg 32 - lg 4 = 5 - 2 = 3 |
| 3 | **lg(aᵏ) = k · lg a** | lg(2⁵) = 5 · lg 2 = 5 |
| 4 | **2^(lg n) = n** | 2^(lg 8) = 8 |
| 5 | **log_a(b) = lg b / lg a** | log₃(8) = lg 8 / lg 3 |
| 6 | **a^(log_b c) = c^(log_b a)** | 3^(lg n) = n^(lg 3) |

### 2 Bonus Identities

| # | Rule | Why it works |
|---|------|-------------|
| 7 | **lg(1) = 0** | 2⁰ = 1 |
| 8 | **lg(2ⁿ) = n** | Direct from Rule 3: n · lg 2 = n · 1 = n |

### How Rule 6 Works (the one everyone forgets)

Start with: a^(log_b c)

Take log base b: log_b(a^(log_b c)) = log_b(c) · log_b(a)    [by Rule 3]

Now take log base b of c^(log_b a): log_b(c^(log_b a)) = log_b(a) · log_b(c)    [by Rule 3]

Same result → same value. **That's it.**

### Quick Simplification Drills

Try these in your head before looking at answers:

| Expression | Your answer | Solution |
|---|---|---|
| lg(64) | | 6 (since 2⁶ = 64) |
| lg(n²) | | 2 lg n |
| lg(n/2) | | lg n - 1 |
| 2^(3 lg n) | | 2^(lg n³) = n³ |
| 4^(lg n) | | (2²)^(lg n) = 2^(2 lg n) = n² |
| 8^(lg n) | | (2³)^(lg n) = 2^(3 lg n) = n³ |
| lg(2ⁿ · n) | | n + lg n |
| log₄(n) | | lg n / lg 4 = lg n / 2 |

---

## Practice Problems: Asymptotic Proofs (Problem 3 style)

### Warm-Up: Using Definitions

**Recall the definitions:**
- **f(n) ∈ O(g(n)):** ∃ c > 0, n₀ ≥ 1 such that f(n) ≤ c · g(n) for all n ≥ n₀
- **f(n) ∈ Ω(g(n)):** ∃ c > 0, n₀ ≥ 1 such that f(n) ≥ c · g(n) for all n ≥ n₀
- **f(n) ∈ Θ(g(n)):** f(n) ∈ O(g(n)) AND f(n) ∈ Ω(g(n))

---

**P1 (Easy):** Prove that 3n + 5 ∈ O(n).

**P2 (Easy):** Prove that n² + 100n ∈ Θ(n²).

**P3 (Medium):** Prove that 3ⁿ ∉ O(2ⁿ). *(Same pattern as A1's 4ⁿ proof)*

**P4 (Medium):** Prove that n³ ∉ O(n²).

**P5 (Medium):** Prove that lg(n²) ∈ Θ(lg n).

**P6 (Hard):** Prove that 2^(n+1) ∈ O(2ⁿ). *(Careful — this one is true!)*

**P7 (Hard):** Prove that (n+1)! ∉ O(n!). *(Hint: what's (n+1)!/n! ?)*

---

## Practice Problems: Growth Rate Ranking (Problem 4 style)

**P8:** Rank these from slowest to fastest growing:
```
n²,   lg n,   n lg n,   1,   n³,   2ⁿ,   n
```

**P9 (Medium):** Rank these (simplify first!):
```
4^(lg n),   2^(lg n),   8^(lg n),   n lg n,   lg(n!)
```

**P10 (Hard):** For each pair, state which grows faster (or if they're the same):
- (a) n^(lg 3) vs 3^(lg n)
- (b) lg(n²) vs (lg n)²
- (c) n! vs nⁿ
- (d) 2^n vs 2^(n+1)
- (e) n^(1/2) vs (lg n)^10

---

## Full Solutions

### P1: Prove 3n + 5 ∈ O(n)

Need to find c > 0 and n₀ such that 3n + 5 ≤ c · n for all n ≥ n₀.

```
3n + 5 ≤ 3n + 5n = 8n     for n ≥ 1
```

Choose **c = 8, n₀ = 1**. Then 3n + 5 ≤ 8n for all n ≥ 1. ✅

*(Alternative: c = 4, n₀ = 5, since 3n + 5 ≤ 4n when n ≥ 5)*

---

### P2: Prove n² + 100n ∈ Θ(n²)

**O direction:** n² + 100n ≤ n² + 100n² = 101n² for n ≥ 1. So c = 101, n₀ = 1. ✅

**Ω direction:** n² + 100n ≥ n² for all n ≥ 1. So c = 1, n₀ = 1. ✅

Combined: **Θ(n²)** ✅

---

### P3: Prove 3ⁿ ∉ O(2ⁿ)

Assume for contradiction: 3ⁿ ≤ c · 2ⁿ for all n ≥ n₀.

```
3ⁿ / 2ⁿ ≤ c
(3/2)ⁿ ≤ c
```

But (3/2)ⁿ → ∞ as n → ∞ (since 3/2 > 1). No constant c works. **Contradiction.** ✅

---

### P4: Prove n³ ∉ O(n²)

Assume: n³ ≤ c · n² for all n ≥ n₀.

```
n³ / n² ≤ c
n ≤ c
```

But n → ∞. No constant c works. **Contradiction.** ✅

---

### P5: Prove lg(n²) ∈ Θ(lg n)

By Rule 3: lg(n²) = 2 lg n.

**O:** 2 lg n ≤ 2 · lg n. c = 2, n₀ = 1. ✅

**Ω:** 2 lg n ≥ 1 · lg n. c = 1, n₀ = 1. ✅

**Θ(lg n)** ✅

---

### P6: Prove 2^(n+1) ∈ O(2ⁿ)

```
2^(n+1) = 2 · 2ⁿ ≤ 2 · 2ⁿ
```

Choose c = 2, n₀ = 1. Then 2^(n+1) ≤ 2 · 2ⁿ for all n ≥ 1. ✅

**Key lesson:** 2^(n+1) is just TWICE 2ⁿ — a constant factor. So they have the **same** asymptotic growth!

---

### P7: Prove (n+1)! ∉ O(n!)

Assume: (n+1)! ≤ c · n! for all n ≥ n₀.

```
(n+1)! / n! ≤ c
(n+1) ≤ c
```

But (n+1) → ∞. No constant c works. **Contradiction.** ✅

**Key insight:** (n+1)! = (n+1) · n!, so dividing gives n+1, which is not a constant.

---

### P8: Rank (slow → fast)

```
1  <  lg n  <  n  <  n lg n  <  n²  <  n³  <  2ⁿ
```

---

### P9: Simplify and rank

| Original | Simplified |
|---|---|
| 4^(lg n) | n² |
| 2^(lg n) | n |
| 8^(lg n) | n³ |
| n lg n | n lg n |
| lg(n!) | n lg n (by Stirling) |

Ranking:
```
n  <  n lg n = lg(n!)  <  n²  <  n³
2^(lg n) < n lg n = lg(n!) < 4^(lg n) < 8^(lg n)
```

---

### P10: Pairwise comparisons

**(a) n^(lg 3) vs 3^(lg n)**

By Rule 6: 3^(lg n) = n^(lg 3). **They're the same!** ✅

**(b) lg(n²) vs (lg n)²**

- lg(n²) = 2 lg n → grows linearly in lg n
- (lg n)² → grows quadratically in lg n

**(lg n)² grows faster.** For large n: (lg n)² >> 2 lg n.

**(c) n! vs nⁿ**

nⁿ = n · n · n · ... · n (n times)
n! = 1 · 2 · 3 · ... · n (n times)

Every factor of n! is ≤ n, and most are much smaller. **nⁿ grows faster.**

(More precisely: n!/nⁿ → 0 as n → ∞, by Stirling's approximation.)

**(d) 2ⁿ vs 2^(n+1)**

2^(n+1) = 2 · 2ⁿ. Same growth rate — differ by constant factor 2. **Θ of each other.** ✅

**(e) n^(1/2) vs (lg n)^10**

Any polynomial (even n^0.0001) eventually beats any power of lg n. **n^(1/2) grows faster.**

This is because: lim (n→∞) (lg n)^k / n^ε = 0 for any constants k and ε > 0.

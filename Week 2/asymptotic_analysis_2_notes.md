# Asymptotic Analysis 2 — Deep Dive

## Overview

This picks up where Asymptotic Analysis 1 left off. Now that you understand T(n) and growth rates, we formalize everything with **five notations** and learn **properties** that let you simplify without re-proving from scratch every time.

---

## The Five Asymptotic Notations

### The Big Three

| Notation | Read as | Meaning | Analogy |
|----------|---------|---------|---------|
| **O(g(n))** | "Big-O of g" | f(n) grows **at most** as fast as g(n) | **≤** |
| **Ω(g(n))** | "Big-Omega of g" | f(n) grows **at least** as fast as g(n) | **≥** |
| **Θ(g(n))** | "Big-Theta of g" | f(n) grows **at exactly** the same rate as g(n) | **=** |

### The Little Two (new this week!)

| Notation | Read as | Meaning | Analogy |
|----------|---------|---------|---------|
| **o(g(n))** | "little-o of g" | f(n) grows **strictly slower** than g(n) | **<** |
| **ω(g(n))** | "little-omega of g" | f(n) grows **strictly faster** than g(n) | **>** |

---

## Formal Definitions (all five)

### Big-O: f(n) ∈ O(g(n)) — "at most" (≤)

> There exist **some** c > 0 and n₀ > 0 such that:
> **f(n) ≤ c · g(n)** for all n ≥ n₀

*"I can find ONE constant c that puts c·g(n) above f(n) forever."*

### Big-Ω: f(n) ∈ Ω(g(n)) — "at least" (≥)

> There exist **some** c > 0 and n₀ > 0 such that:
> **f(n) ≥ c · g(n)** for all n ≥ n₀

*"I can find ONE constant c that puts c·g(n) below f(n) forever."*

### Big-Θ: f(n) ∈ Θ(g(n)) — "exactly" (=)

> There exist c₁ > 0, c₂ > 0, and n₀ > 0 such that:
> **c₁ · g(n) ≤ f(n) ≤ c₂ · g(n)** for all n ≥ n₀

*"f(n) is sandwiched between two multiples of g(n)."*

Equivalently: **f(n) ∈ O(g(n)) AND f(n) ∈ Ω(g(n))**

### Little-o: f(n) ∈ o(g(n)) — "strictly less than" (<)

> For **ANY** constant c > 0, there exists n₀ > 0 such that:
> **f(n) < c · g(n)** for all n ≥ n₀

*"No matter how SMALL I make c, eventually c·g(n) still beats f(n)."*

**Equivalent limit form:** lim(n→∞) f(n)/g(n) = **0**

### Little-ω: f(n) ∈ ω(g(n)) — "strictly greater than" (>)

> For **ANY** constant c > 0, there exists n₀ > 0 such that:
> **f(n) > c · g(n)** for all n ≥ n₀

*"No matter how LARGE I make c, eventually f(n) beats c·g(n)."*

**Equivalent limit form:** lim(n→∞) f(n)/g(n) = **∞**

---

## Big vs Little — The Key Difference

| | Big (O, Ω) | Little (o, ω) |
|---|---|---|
| **Quantifier** | ∃ c (there EXISTS some c) | ∀ c (for ALL c) |
| **Strictness** | Includes same growth rate | Excludes same growth rate |
| **Analogy** | ≤ or ≥ | < or > |

**Examples that show the difference:**

```
2n² = O(n²)     ✅  (same growth rate is OK for Big-O)
2n² = o(n²)     ❌  (same growth rate is NOT OK for little-o)

2n² = O(n³)     ✅  (n² grows slower than n³, so ≤ holds)
2n² = o(n³)     ✅  (n² grows STRICTLY slower than n³, so < holds)
```

```
2n² = Ω(n²)     ✅  (same growth rate, ≥ holds)
2n² = ω(n²)     ❌  (NOT strictly faster)

2n² = Ω(n)      ✅  (n² is at least as fast as n)
2n² = ω(n)      ✅  (n² is STRICTLY faster than n)
```

---

## The Limit Method (shortcut for comparing growth rates)

Instead of finding c and n₀, compute:

```
L = lim(n→∞) f(n) / g(n)
```

| L equals | Conclusion |
|----------|-----------|
| **0** | f(n) ∈ o(g(n)) — f grows strictly slower |
| **constant (0 < L < ∞)** | f(n) ∈ Θ(g(n)) — same growth rate |
| **∞** | f(n) ∈ ω(g(n)) — f grows strictly faster |

**Example:** Compare n² vs n³

```
lim(n→∞) n² / n³ = lim(n→∞) 1/n = 0
```

L = 0 → n² ∈ o(n³) → n² grows strictly slower ✅

**Example:** Compare 3n² + 5n vs n²

```
lim(n→∞) (3n² + 5n) / n² = lim(n→∞) (3 + 5/n) = 3
```

L = 3 (a constant) → 3n² + 5n ∈ Θ(n²) → same growth rate ✅

---

## Properties (shortcuts so you don't re-prove everything)

### 1. Constant Multiplication Rule

> If f(n) ∈ O(g(n)), then **k · f(n) ∈ O(g(n))** for any constant k > 0.

*Constants don't change the growth rate.*

```
5n² ∈ O(n²)     ← just drop the 5
1000 lg n ∈ O(lg n)   ← just drop the 1000
```

### 2. Addition Rule (Max Rule) ⭐

> If f₁(n) ∈ O(g₁(n)) and f₂(n) ∈ O(g₂(n)), then:
> **f₁(n) + f₂(n) ∈ O(max(g₁(n), g₂(n)))**

*When adding two functions, the bigger one wins.*

```
n² + n lg n ∈ O(max(n², n lg n)) = O(n²)
n³ + 2ⁿ ∈ O(max(n³, 2ⁿ)) = O(2ⁿ)
```

**This is why we drop lower-order terms!** In T(n) = 3n² + 7n + 5:
- 3n² is O(n²)
- 7n is O(n)
- 5 is O(1)
- Sum = O(max(n², n, 1)) = **O(n²)**

### 3. Multiplication Rule

> If f₁(n) ∈ O(g₁(n)) and f₂(n) ∈ O(g₂(n)), then:
> **f₁(n) · f₂(n) ∈ O(g₁(n) · g₂(n))**

*When multiplying, multiply the bounds.*

```
This is why nested loops multiply:
- Outer loop: O(n)
- Inner loop: O(n)
- Together: O(n) · O(n) = O(n²)
```

### 4. Polynomial Rule

> If T(n) = aₖnᵏ + aₖ₋₁nᵏ⁻¹ + ... + a₁n + a₀, then **T(n) ∈ O(nᵏ)**

*For any polynomial, only the highest-degree term matters.*

```
5n³ + 100n² + 999n + 42 ∈ O(n³)
```

---

## Relationship Properties (analogous to real numbers)

### Transitivity (if a ≤ b and b ≤ c, then a ≤ c)

```
If f(n) ∈ O(g(n)) and g(n) ∈ O(h(n)), then f(n) ∈ O(h(n))
```
Same holds for Ω, Θ, o, ω.

### Reflexivity (a = a)

```
f(n) ∈ O(f(n))    ✅  (any function is at most itself)
f(n) ∈ Θ(f(n))    ✅  (any function equals itself)
f(n) ∈ o(f(n))    ❌  (a function is NOT strictly less than itself)
```

### Symmetry (a = b → b = a)

Only Θ is symmetric:
```
f(n) ∈ Θ(g(n))  ↔  g(n) ∈ Θ(f(n))    ✅
f(n) ∈ O(g(n))  ↔  g(n) ∈ O(f(n))    ❌ (not necessarily)
```

### Transpose Symmetry

```
f(n) ∈ O(g(n))  ↔  g(n) ∈ Ω(f(n))     (≤ flips to ≥)
f(n) ∈ o(g(n))  ↔  g(n) ∈ ω(f(n))     (< flips to >)
```

---

## Summation Rules

These come up when analyzing loops:

### Arithmetic Series
```
Σ(i=1 to n) i = n(n+1)/2 ∈ Θ(n²)
```

### Sum of Squares
```
Σ(i=1 to n) i² = n(n+1)(2n+1)/6 ∈ Θ(n³)
```

### Geometric Series
```
Σ(i=0 to n) rⁱ = (rⁿ⁺¹ - 1)/(r - 1)

If r < 1: sum ∈ Θ(1)        (converges)
If r = 1: sum = n + 1 ∈ Θ(n)
If r > 1: sum ∈ Θ(rⁿ)       (dominated by last term)
```

### Constant Factor
```
Σ(i=1 to n) c = cn ∈ Θ(n)
```

### Splitting Sums
```
Σ(i=1 to n) (f(i) + g(i)) = Σf(i) + Σg(i)
```

---

## Comparing Functions — Summary Table

| f(n) vs g(n) | Notation | Limit test | Meaning |
|---|---|---|---|
| f grows **strictly slower** | f ∈ o(g) | lim f/g = 0 | f is insignificant next to g |
| f grows **at most as fast** | f ∈ O(g) | lim f/g < ∞ | f is bounded above by g |
| f grows **at the same rate** | f ∈ Θ(g) | lim f/g = constant | f and g are equal growth |
| f grows **at least as fast** | f ∈ Ω(g) | lim f/g > 0 | f is bounded below by g |
| f grows **strictly faster** | f ∈ ω(g) | lim f/g = ∞ | g is insignificant next to f |

---

## Practice Questions

**Q1:** Classify each statement as True or False:
- (a) n² ∈ o(n³)
- (b) n² ∈ o(n²)
- (c) 5n ∈ Θ(n)
- (d) 2ⁿ ∈ O(3ⁿ)
- (e) n! ∈ ω(2ⁿ)

**Q2:** Use the limit method to compare 3n² + n vs n² lg n. Which grows faster?

**Q3:** Simplify using the Max Rule: O(n² + n lg n + lg n + 100)

**Q4:** If an algorithm has an outer loop running n times and an inner loop running lg n times, what's the overall complexity? Which rule did you use?

---

## Answers

**Q1:**
- (a) **True** — n² grows strictly slower than n³ (lim n²/n³ = lim 1/n = 0) ✅
- (b) **False** — n² does NOT grow strictly slower than n² (lim n²/n² = 1, not 0) ❌
- (c) **True** — 5n and n differ by constant factor 5, same growth rate ✅
- (d) **True** — 2ⁿ/3ⁿ = (2/3)ⁿ → 0, so 2ⁿ grows slower → O(3ⁿ) ✅
- (e) **True** — n!/2ⁿ → ∞, so n! grows strictly faster than 2ⁿ ✅

**Q2:** Compute lim(n→∞) (3n² + n) / (n² lg n):

```
(3n² + n) / (n² lg n) ≈ 3n² / (n² lg n) = 3 / lg n → 0
```

L = 0, so 3n² + n ∈ o(n² lg n). **n² lg n grows faster.** ✅

**Q3:**
```
O(n² + n lg n + lg n + 100)
= O(max(n², n lg n, lg n, 100))
= O(n²)
```
The n² term dominates everything else. ✅

**Q4:**
```
Outer: O(n) × Inner: O(lg n) = O(n lg n)
```
Used the **Multiplication Rule**. ✅

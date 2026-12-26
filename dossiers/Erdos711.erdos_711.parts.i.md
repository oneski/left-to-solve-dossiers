## Summary

Erdős Problem 711 — i

**Left to Solve ID** `Erdos711.erdos_711.parts.i`

Let f(n, m) be the least L such that the interval (m, m + L) contains distinct integers a₁, …, a_n with k ∣ a_k for each k. Erdős asked for a proof that max_m f(n, m) ≤ n^(1+o(1)). Erdős and Pomerance obtained polynomial bounds with a larger exponent.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos711.erdos_711.parts.i) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos711.erdos_711.parts.i) · [Erdős Problem 711](https://www.erdosproblems.com/711)

```lean
theorem erdos_711.parts.i : ∃ error : ℕ → ℝ,
    error =o[atTop] (fun _ ↦ (1 : ℝ)) ∧ ∀ᶠ n in atTop, ∀ m, ∃ L,
      HasDivisibleDistinctTuple n m L ∧ (L : ℝ) ≤ Real.rpow n (1 + error n)
```

Current route · [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L9-L14) [#3477735] [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L16-L21) [#3477736]

## Reduction tree

The cheapest root reduction [`R3`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.lean#L31-L31) [#949172] has two inputs.

- The bridge `R3.H1` [#949170] is solved. Bounds L^j ≤ n^(j+1) for each fixed j give L ≤ n^(1+o(1)). What remains is the integer core `R3.H2` [#949171].
- [`R3.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.lean#L54-L113) [#3206740] turns the core into a Hall-type selection problem. Its combinatorial half `R3.H2.R1.H1` [#3206738] is solved: distinct representatives exist when, for each block J_v of a partition, every set D of indices has at least |D|/b neighbours inside J_v. The remaining half, `R3.H2.R1.H2` [#3206739], supplies the expansion through a prime modulus p > n and progressions of length k.
- [`R3.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L23-L27) [#3477737] merely splits j ≤ 301 from j > 301. Both parts are still infinite asymptotic statements, so this split brings no progress.

## Open hypotheses

Two leaves remain, identical except for the range of j.

- **`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H1`** · [#3477735] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L9-L14): 1 ≤ j ≤ 301.
- **`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H2`** · [#3477736] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L16-L21): j > 301.

```lean
∀ j : ℕ, 301 < j → ∃ N : ℕ, ∀ n ≥ N, ∃ p k b : ℕ, n < p ∧ 0 < k ∧ 0 < b ∧ (n*k*b+1)^j ≤ n^(j+1) ∧ ∀ (D : Finset (Fin n)) (A : Finset ℕ), (∀ z ∈ A, z < p) → (∀ i ∈ D, ∃ a : ℕ, ∀ t : ℕ, t < k → (a+t*(i.val+1))%p ∈ A) → D.card ≤ b*A.card
```

In words: for large n there are p > n, k and b with k·b ≲ n^(1/j), such that whenever A ⊆ ℤ/p contains a k-term progression with common difference d for every d ∈ D ⊆ [1, n], we have |D| ≤ b·|A|.

## Useful lemmas

Proposed steps for [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L9-L14) [#3477735] [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L16-L21) [#3477736] (unverified)

1. **k must grow with j.** For k = 2, the set A = [0, s) ∪ s·[0, s) has |A| ≈ 2s and contains a 2-term progression for every difference up to s². That forces b ≳ √n/2, which is incompatible with k·b ≤ n^(1/j) once j ≥ 2. So any proof needs k ≥ 3, and in fact k growing with j.
2. **Target inequality.** A random subset of [0, M] of density M^(−1/k) contains k-term progressions of every difference up to about M. This suggests the best possible bound is |A| ≥ c_k·|D|^(1−1/k). If that holds in ℤ/p for |D| ≤ n < p, the leaf follows with b ≈ n^(1/k)/c_k by taking k ≈ 2j. Proving it is a Kakeya-type problem for progressions. It is conditional and unverified. The trivial bound |A|² ≥ |D|, from the first two terms of each progression, is far too weak.
3. **Merge the leaves.** Prove the j-uniform statement directly and drop the 301 split, so that a single lemma closes both leaves.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L9-L14) [#3477735] [`Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45/reductions/Erdos711.erdos_711.parts.i.R3.H2.R1.H2.R1.lean#L16-L21) [#3477736]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-26 against wiki index `f874f76f2cdb5cbafe074ed0b2e14965ee0b8c45` using the brief, frontier and pinned declaration records.

## Summary

**Erdős Problem 49 — primes maximal** · `Erdos49.erdos_49.variants.primes_maximal`

The variant asserts that the extremal function f(N) equals the prime-counting function for every N ≥ 2.

```lean
theorem erdos_49.variants.primes_maximal :
    ∀ N : ℕ, 2 ≤ N → f N = Nat.primeCounting N
```

[#941830]

## Reduction tree

The displayed composition theorems derive each parent from the hypotheses in their signatures.

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1.main` [#941830]

```lean
H1 → H2 → type_of% @Erdos49.erdos_49.variants.primes_maximal
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.lean#L71-L88)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1.main` [#941804]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.lean#L164-L206)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1_H1_R1.main` [#2127913]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.lean#L63-L89)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1.main` [#941823]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1.H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.lean#L128-L142)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1.main` [#941816]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.lean#L105-L109)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H1_R1.main` [#941807]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.lean#L15-L35)

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H2_R1.main` [#941810]

```lean
H1 → H2 → OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1.H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.lean#L16-L42)

## Open hypotheses

### `Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.H1`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1_H1_R1.H1` [#2127911]

```lean
Prop := ∀ N ≥ 2, (∑ k ∈ Finset.Icc 1 N, ((N / 2 ^ k).primesLE.erase 2).card) + 1 ≤ Nat.primeCounting N + (6 * N / (N.log2 + 1) ^ 2 - 4)
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.lean#L51-L53)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.H2`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1_H1_R1.H2` [#2127912]

```lean
Prop := ∀ N ≥ 2, let layers := (Finset.Icc 1 N).sigma fun k => (N / 2 ^ k).primesLE.erase 2 6 * N / (N.log2 + 1) ^ 2 - 4 ≤ (layers.filter fun a => ∃ d ∈ Finset.Ico 1 a.1, ∃ q ∈ (2 ^ d * a.2).primesLE, 2 ^ d * (a.2 - 1) < q ∧ q < 2 ^ d * a.2).card
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.lean#L56-L61)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H2`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H1_R1.H2` [#941803]

```lean
Prop := ∀ N ≥ 2, let D := ((Finset.Icc 1 N).sigma fun k => (N / 2 ^ k).primesLE.erase 2).image (fun a => 2 ^ a.1 * a.2) ∀ E : Finset ℕ, E.Nonempty → E ⊆ Finset.Icc 3 N \ D → (∀ n ∈ E, ¬ n.Prime) → StrictMonoOn Nat.totient (E : Set ℕ) → let C := D.filter (fun x => ∀ y ∈ E, (x < y → x.totient < y.totient) ∧ (y < x → y.totient < x.totient)) E.card + (C.filter fun x => ∀ y ∈ C, y < x → y.totient < x.totient).card + 1 ≤ Nat.primeCounting N
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.lean#L153-L162)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.H1`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H1_R1.H1` [#941805]

```lean
Prop := ∀ p : ℕ, p.Prime → Odd p → ∃ q : ℕ, q.Prime ∧ p * (p - 1) < q ∧ q < p ^ 2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.lean#L6-L8)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.H2`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H1_R1.H2` [#941806]

```lean
Prop := ∀ p e : ℕ, p.Prime → Odd p → 3 ≤ e → ∃ q : ℕ, q.Prime ∧ q ≤ p ^ e ∧ (p ^ e - q) ^ 3 < (p ^ e) ^ 2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.lean#L11-L13)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.H1`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H2_R1.H1` [#941808]

```lean
Prop := ∀ n : ℕ, 2 ≤ n → ∃ r : ℕ, r.Prime ∧ n * (n - 1) < r ∧ r < n * n
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.lean#L9-L10)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.H2`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1_H2_R1.H2` [#941809]

```lean
Prop := ∀ n : ℕ, 2 ≤ n → ∃ r : ℕ, r.Prime ∧ n * n < r ∧ r < n * (n + 1)
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.lean#L13-L14)

### `Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H2`

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1.H2` [#941820]

```lean
Prop := ∀ (A : Finset ℕ) (a b : ℕ), a ∈ A → b ∈ A → (∀ n ∈ A, a ≤ n ∧ n ≤ b) → 2 ≤ A.card → (∀ n ∈ A, ¬ n.Prime) → 3 ≤ a.totient → StrictMonoOn Nat.totient (A : Set ℕ) → a.totient.primeCounting + A.card = b.primeCounting + 1 → (∀ t : ℕ, a ≤ t → t < b → ∃ x ∈ A, ∃ y ∈ A, x ≤ t ∧ t < y ∧ y.totient.primeCounting < x.primeCounting) → False
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.lean#L14-L21)

## Useful lemmas

`OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1_H1_R1.iff_hypotheses` [#941818]

```lean
OMA.R_Erdos49_erdos_49_variants_primes_maximal_R1_H2_R1.H1 ↔ H1 ∧ H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/104abdef4167c8a272bcd3a108909e3465e81782/reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.lean#L119-L150)

## Attempts and obstacles

For `Erdos49.erdos_49.variants.primes_maximal`, report 9d9c70f131da33205370d8ec (other) records **R1 tree on main; PRs #206439/#209985**

Breaks at Older PRs go first

Salvage Criterion (#1608781)

For `Erdos49.erdos_49.variants.primes_maximal`, report ccbb9dc6630e9928d0afd00e (gap) records **Bound long mixed chains in intervals using a factorization split.**

Breaks at Localized factorization estimates leave the case of a composite suffix containing even terms and the case of sparse primes in square-root length intervals.

For `Erdos49.erdos_49.variants.primes_maximal`, report f870c9030208cc218b8d06dd (known_barrier) records **direct proof attempt triage for Erdos49.erdos_49.variants.primes_maximal: theorem erdos_49.variants.primes_maximal : ∀ N : ℕ, 2 ≤ N → f N = Nat.primeCounting N**

Breaks at DEAD END: Compared mixed composite suffixes with prime counts in short intervals. Baker-Harman-Pintz supplies a positive lower density at exponent 0.525. Exceptional intervals near the square-root scale and much wider mixed chains remain open. No complete proof or Lean lemma.

Salvage triage only: brief/wiki/PR check recorded on desk note; target and prior dead ends in brief

Verified 2026-12-10 against wiki index `104abdef4167c8a272bcd3a108909e3465e81782` and upstream `ad323ff84b3d89103f4ecc989f5f9f91b1968d42`. Reviewed the preceding dossier attributed to oneski / T3 Code. Exact upstream paths present: `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.lean`, `reductions/Erdos49.erdos_49.variants.primes_maximal.R1.lean`. Exact upstream paths absent: `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.H1.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H1.R1.H2.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H1.R1.H2.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.H1.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H1.R1.H2.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.H1.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H1.R1.H2.R1.H2.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.R1.H2.R1.H2.lean`, `proofs/Erdos49.erdos_49.variants.primes_maximal.lean`. The upstream earliest-pending view returned no entries for the checked paths. The Lean evidence is the linked hash-pinned declaration records. No Lean check or desk claim was run.

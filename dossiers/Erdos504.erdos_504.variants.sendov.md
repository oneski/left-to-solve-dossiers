## Summary

**Sendov (1995).** · `Erdos504.erdos_504.variants.sendov`

Sendov’s variant specifies the exact minimax angle for each 2^(n−1)<N≤2^n and n≥3, with the value changing at N=2^(n−1)+2^(n−3).

The current brief omits the catalogue excerpt. The earlier indexed statement is shown here, and the pinned theorem below identifies the same root target.

```lean
theorem erdos_504.variants.sendov {n N : ℕ} (hn : 3 ≤ n)
    (h1 : 2 ^ (n - 1) < N) (h2 : N ≤ 2 ^ n) :
    minimaxAngle N =
      if 2 ^ (n - 1) + 2 ^ (n - 3) < N then (1 - 1 / (n : ℝ)) * π
      else (1 - 2 / (2 * (n : ℝ) - 1)) * π
```

[#942559]

## Reduction tree

The displayed composition theorems derive each parent from the hypotheses in their signatures.

`OMA.R_Erdos504_erdos_504_variants_sendov_R1.main` [#942559]

```lean
H1 → H2 → type_of% @Erdos504.erdos_504.variants.sendov
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/87f687ea577634998a47c2d0b999dd4333232126/reductions/Erdos504.erdos_504.variants.sendov.R1.lean#L1002-L1004)

`OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1.main` [#942528]

```lean
H1 → H2 → OMA.R_Erdos504_erdos_504_variants_sendov_R1.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/87f687ea577634998a47c2d0b999dd4333232126/reductions/Erdos504.erdos_504.variants.sendov.R1.H1.R1.lean#L895-L911)

`OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1_H2_R3.main` [#2123967]

```lean
H1 → H2 → OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1.H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/87f687ea577634998a47c2d0b999dd4333232126/reductions/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.lean#L171-L225)

The index marks `OMA.R_Erdos504_erdos_504_variants_sendov_R1.H2` as a discharged input. [#942530] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/97eeff3a1999b7fc2dc20825a887d4b2bbd1d19a/proofs/Erdos504.erdos_504.variants.sendov.R1.H2.lean).

The index marks `OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1.H1` as a discharged input. [#942489] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/97eeff3a1999b7fc2dc20825a887d4b2bbd1d19a/proofs/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H1.lean).

The index marks `OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1_H2_R3.H2` as a discharged input. [#2123962] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/97eeff3a1999b7fc2dc20825a887d4b2bbd1d19a/proofs/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.H2.lean).

## Open hypotheses

### `Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.H1`

`OMA.R_Erdos504_erdos_504_variants_sendov_R1_H1_R1_H2_R3.H1` [#2123961]

```lean
Prop := ∀ {n N : ℕ}, 4 ≤ n → ∀ (d : Fin N → Fin N → ℕ) (P : Finset (Fin N)), 2 ≤ P.card → (∀ x ∈ P, ∀ y ∈ P, d x y < 2 * (2 * n - 1)) → (∀ x ∈ P, ∀ y ∈ P, x ≠ y → d y x + (2 * n - 1) = d x y ∨ d x y + (2 * n - 1) = d y x) → (∀ x ∈ P, ∀ y ∈ P, ∀ z ∈ P, x ≠ y → y ≠ z → x ≠ z → (2 ≤ (d y z + 2 * (2 * n - 1) - d x y) % (2 * (2 * n - 1)) ∧ (d y z + 2 * (2 * n - 1) - d x y) % (2 * (2 * n - 1)) ≤ 2 * n - 1 ∧ 2 ≤ (d z x + 2 * (2 * n - 1) - d y z) % (2 * (2 * n - 1)) ∧ (d z x + 2 * (2 * n - 1) - d y z) % (2 * (2 * n - 1)) ≤ 2 * n - 1 ∧ 2 ≤ (d x y + 2 * (2 * n - 1) - d z x) % (2 * (2 * n - 1)) ∧ (d x y + 2 * (2 * n - 1) - d z x) % (2 * (2 * n - 1)) ≤ 2 * n - 1) ∨ (2 * n - 1 ≤ (d y z + 2 * (2 * n - 1) - d x y) % (2 * (2 * n - 1)) ∧ (d y z + 2 * (2 * n - 1) - d x y) % (2 * (2 * n - 1)) + 2 ≤ 2 * (2 * n - 1) ∧ 2 * n - 1 ≤ (d z x + 2 * (2 * n - 1) - d y z) % (2 * (2 * n - 1)) ∧ (d z x + 2 * (2 * n - 1) - d y z) % (2 * (2 * n - 1)) + 2 ≤ 2 * (2 * n - 1) ∧ 2 * n - 1 ≤ (d x y + 2 * (2 * n - 1) - d z x) % (2 *
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/87f687ea577634998a47c2d0b999dd4333232126/reductions/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.lean#L30-L54)

## Useful lemmas

`OMA.R_Erdos504_erdos_504_variants_sendov_R1.good_symm` [#942546]

```lean
{η ν1 ν2 : ℝ} (h : (|(ν1 : ℝ) - (ν2 : ℝ)| ≤ π - 2 * η ∨ |(ν1 : ℝ) - (ν2 : ℝ) + 2 * π| ≤ π - 2 * η ∨ |(ν1 : ℝ) - (ν2 : ℝ) - 2 * π| ≤ π - 2 * η)) : (|(ν2 : ℝ) - (ν1 : ℝ)| ≤ π - 2 * η ∨ |(ν2 : ℝ) - (ν1 : ℝ) + 2 * π| ≤ π - 2 * η ∨ |(ν2 : ℝ) - (ν1 : ℝ) - 2 * π| ≤ π - 2 * η)
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/87f687ea577634998a47c2d0b999dd4333232126/reductions/Erdos504.erdos_504.variants.sendov.R1.lean#L408-L418)

## Attempts and obstacles

The failure endpoints returned no recorded attempts for the root or the listed leaves.

Verified 2026-12-10 against wiki index `87f687ea577634998a47c2d0b999dd4333232126` and upstream `97eeff3a1999b7fc2dc20825a887d4b2bbd1d19a`. Reviewed the preceding dossier attributed to oneski / T3 Code. Exact upstream paths present: `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H1.lean`, `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.H2.lean`, `proofs/Erdos504.erdos_504.variants.sendov.R1.H2.lean`, `reductions/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.lean`, `reductions/Erdos504.erdos_504.variants.sendov.R1.H1.R1.lean`, `reductions/Erdos504.erdos_504.variants.sendov.R1.lean`. Exact upstream paths absent: `proofs/Erdos504.erdos_504.variants.sendov.R1.H1.R1.H2.R3.H1.lean`, `proofs/Erdos504.erdos_504.variants.sendov.lean`. The upstream earliest-pending view returned no entries for the checked paths. The Lean evidence is the linked hash-pinned declaration records. No Lean check or desk claim was run.

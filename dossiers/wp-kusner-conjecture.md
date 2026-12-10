## Summary

**wp-kusner-conjecture** · `wp-kusner-conjecture`

Every equilateral finite subset of real d-space with Manhattan distance is conjectured to have at most 2d points.

```lean
∀ d : ℕ, 1 ≤ d → ∀ S : Finset (Fin d → ℝ), (∃ r : ℝ, ∀ x ∈ S, ∀ y ∈ S, x ≠ y → l1dist x y = r) → S.card ≤ 2 * d
```

[#1135255]

## Reduction tree

The displayed composition theorems derive each parent from the hypotheses in their signatures.

`OMA.R_wp_kusner_conjecture_R2.main` [#1135255]

```lean
H1 → H2 → type_of% @OMA.S_wp_kusner_conjecture.main
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.lean#L28-L34)

`OMA.R_wp_kusner_conjecture_R2_H2_R1.main` [#1135252]

```lean
H1 → H2 → OMA.R_wp_kusner_conjecture_R2.H2
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L1059-L1116)

The index marks `OMA.R_wp_kusner_conjecture_R2.H1` as a discharged input. [#1135253] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dbb8606181b078d7f080af126d4fb9195948786d/proofs/wp-kusner-conjecture.R2.H1.lean).

## Open hypotheses

### `wp-kusner-conjecture.R2.H2.R1.H1`

`OMA.R_wp_kusner_conjecture_R2_H2_R1.H1` [#1135210]

```lean
Prop := ∀ d : ℕ, 1 ≤ d → ∀ S : Finset (Fin d → ℝ), S.card = 2*d+1 → (∀ i : Fin d, 2*d < 2 + ∑ j ∈ Finset.univ.erase i, ((S.image (fun p => p j)).card - 1)) → ∀ k : ℕ, 4 ≤ k → (∀ p ∈ S, ∀ i, ∃ z : Fin (2*k+1), p i = z.val) → (∀ p ∈ S, ∀ q ∈ S, p ≠ q → l1dist p q = 2*(k:ℝ)) → False
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L16-L20)

### `wp-kusner-conjecture.R2.H2.R1.H2`

`OMA.R_wp_kusner_conjecture_R2_H2_R1.H2` [#1135211]

```lean
Prop := ∀ n : ℕ, ∀ S : Finset (Fin (n+3) → ℝ), S.card = 2*(n+3)+1 → (∀ i : Fin (n+3), 2*(n+3) < 2 + ∑ j ∈ Finset.univ.erase i, ((S.image (fun p => p j)).card - 1)) → (∀ p ∈ S, ∀ i, ∃ z : Fin 7, p i = z.val) → (∀ p ∈ S, ∀ q ∈ S, p ≠ q → l1dist p q = 6) → (∀ T ⊆ S, S.card ≤ T.card + 2 → ∀ (x t u : (Fin (n+3) → ℝ) → ℤ) (g : (Fin (n+3) → ℝ) → Fin n → ℝ), (∀ p ∈ T, |x p| + |t p| + |u p| = |x p-4| + |t p-1| + |u p-1|) → (∀ p ∈ T, ∀ q ∈ T, l1dist p q = ((|x p-x q| + |t p-t q| + |u p-u q| : ℤ) : ℝ) + l1dist (g p) (g q)) → ∃ p ∈ T, ∃ q ∈ T, 0 < t p ∧ u p ≤ 0 ∧ t q ≤ 0 ∧ 0 < u q) → False
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L22-L32)

## Useful lemmas

`OMA.R_wp_kusner_conjecture_R2_H2_R1.abs_add_abs_eq` [#1135217]

```lean
(a b : ℝ) : |a| + |b| = |a + b| ∨ |a| + |b| = |a - b|
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L127-L139)

`OMA.R_wp_kusner_conjecture_R2_H2_R1.card_le_four_of_uv` [#1135216]

```lean
{α : Type*} (S : Finset α) (u v : α → ℝ) (r : ℝ) (hr : 0 < r) (hu : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → |u x - u y| ≤ r) (huv : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → |u x - u y| = r ∨ |v x - v y| = r) : S.card ≤ 4
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L74-L124)

`OMA.R_wp_kusner_conjecture_R2_H2_R1.card_le_one_of_nonpos` [#1135213]

```lean
{d : ℕ} (S : Finset (Fin d → ℝ)) (r : ℝ) (hr : r ≤ 0) (h : ∀ x ∈ S, ∀ y ∈ S, x ≠ y → l1dist x y = r) : S.card ≤ 1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/reductions/wp-kusner-conjecture.R2.H2.R1.lean#L46-L53)

## Attempts and obstacles

The failure endpoints returned no recorded attempts for the root or the listed leaves.

Verified 2026-12-10 against wiki index `9ebf30eb34a1018a6a2849ca56f18848f818e6b8` and upstream `dbb8606181b078d7f080af126d4fb9195948786d`. Reviewed the preceding dossier attributed to oneski / T3 Code. Exact upstream paths present: `proofs/wp-kusner-conjecture.R2.H1.lean`, `reductions/wp-kusner-conjecture.R2.H2.R1.lean`, `reductions/wp-kusner-conjecture.R2.lean`. Exact upstream paths absent: `proofs/wp-kusner-conjecture.R2.H2.R1.H1.lean`, `proofs/wp-kusner-conjecture.R2.H2.R1.H2.lean`, `proofs/wp-kusner-conjecture.lean`. The upstream earliest-pending view returned no entries for the checked paths. The Lean evidence is the linked hash-pinned declaration records. No Lean check or desk claim was run.

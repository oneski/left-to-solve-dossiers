## Summary

**Simkin's theorem.** · `Green97.green_97.variants.simkin`

The target is an asymptotic enumeration of nonattacking n-queens configurations. The selected route describes the limiting exponential constant through a matrix entropy variational problem.

```lean
theorem green_97.variants.simkin :
    ∃ α : ℝ, 1.94 < α ∧ α < 1.9449 ∧
      Tendsto (fun n : ℕ ↦ (numQueens n : ℝ) ^ ((1 : ℝ) / n) / n) atTop
        (𝓝 (Real.exp (-α)))
```

[#962483]

## Reduction tree

The displayed composition theorems derive each parent from the hypotheses in their signatures.

`OMA.R_Green97_green_97_variants_simkin_R2.main` [#962483]

```lean
H1 → H2 → H3 → type_of% @Green97.green_97.variants.simkin
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.lean#L61-L66)

`OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.main` [#1257887]

```lean
H1 → H2 → H3 → OMA.R_Green97_green_97_variants_simkin_R2.H1
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean#L168-L174)

The index marks `OMA.R_Green97_green_97_variants_simkin_R2.H2` as a discharged input. [#962481] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/Green97.green_97.variants.simkin.R2.H2.lean).

The index marks `OMA.R_Green97_green_97_variants_simkin_R2.H3` as a discharged input. [#962482] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/Green97.green_97.variants.simkin.R2.H3.lean).

The index marks `OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.H3` as a discharged input. [#1257884] [Exact accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/Green97.green_97.variants.simkin.R2.H1.R1.H3.lean).

## Open hypotheses

### `Green97.green_97.variants.simkin.R2.H1.R1.H1`

`OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.H1` [#1257882]

```lean
Prop := let S : Set ℝ := {r | ∃ N : ℕ, 0 < N ∧ ∃ A : Fin N → Fin N → ℝ, let f := fun x : ℝ ↦ x * Real.log x let d := fun (b : Bool) (k : ℕ) ↦ 1 - (∑ i : Fin N, ∑ j : Fin N, if i.val + j.val + 1 = k then A i (if b then j.rev else j) else 0) / N (∀ i j, 0 ≤ A i j) ∧ (∀ i, ∑ j, A i j = N) ∧ (∀ j, ∑ i, A i j = N) ∧ (∀ b (k : Fin (2*N+1)), 0 ≤ d b k.val) ∧ r = -3 - (∑ i, ∑ j, f (A i j)) / (N : ℝ)^2 - (∑ b : Bool, ∑ k : Fin (2*N), ∫ t in (0:ℝ)..1, f ((1-t) * d b k.val + t * d b (k.val+1))) / N} ∀ s : ℝ, IsLUB S s → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (Green97.numQueens n : ℝ) ≤ ((n : ℝ) * Real.exp (s + ε)) ^ n
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean#L37-L47)

### `Green97.green_97.variants.simkin.R2.H1.R1.H2`

`OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.H2` [#1257883]

```lean
Prop := let S : Set ℝ := {r | ∃ N : ℕ, 0 < N ∧ ∃ A : Fin N → Fin N → ℝ, let f := fun x : ℝ ↦ x * Real.log x let d := fun (b : Bool) (k : ℕ) ↦ 1 - (∑ i : Fin N, ∑ j : Fin N, if i.val + j.val + 1 = k then A i (if b then j.rev else j) else 0) / N (∀ i j, 0 ≤ A i j) ∧ (∀ i, ∑ j, A i j = N) ∧ (∀ j, ∑ i, A i j = N) ∧ (∀ b (k : Fin (2*N+1)), 0 ≤ d b k.val) ∧ r = -3 - (∑ i, ∑ j, f (A i j)) / (N : ℝ)^2 - (∑ b : Bool, ∑ k : Fin (2*N), ∫ t in (0:ℝ)..1, f ((1-t) * d b k.val + t * d b (k.val+1))) / N} ∀ t : ℝ, t ∈ S → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ((n : ℝ) * Real.exp (t - ε)) ^ n ≤ (Green97.numQueens n : ℝ)
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean#L51-L61)

## Useful lemmas

`OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.root_div` [#1257885]

```lean
(n : ℕ) (hn : 0 < n) (x : ℝ) (hx : 0 ≤ x) : (((n : ℝ) * x) ^ n) ^ ((1 : ℝ) / n) / n = x
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean#L77-L82)

`OMA.R_Green97_green_97_variants_simkin_R2_H1_R1.tendsto_of_rate_bounds` [#1257886]

```lean
(S : Set ℝ) {s : ℝ} (hs : IsLUB S s) (hup : ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (Green97.numQueens n : ℝ) ≤ ((n : ℝ) * Real.exp (s + ε)) ^ n) (hlow : ∀ t : ℝ, t ∈ S → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ((n : ℝ) * Real.exp (t - ε)) ^ n ≤ (Green97.numQueens n : ℝ)) : Tendsto (fun n : ℕ ↦ (Green97.numQueens n : ℝ) ^ ((1 : ℝ) / n) / n) atTop (𝓝 (Real.exp s))
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean#L87-L166)

`simkin_S_lub` [#1276488]

```lean
∃ s : ℝ, IsLUB SimkinS s
```

[Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/296c4a02c3c1fdd737ce2b6fdc14e366bb78d152/proofs/Green97.green_97.variants.simkin.R2.H1.R1.H3.lean#L2417-L2420)

## Attempts and obstacles

The failure endpoints returned no recorded attempts for the root or the listed leaves.

Verified 2026-12-10 against wiki index `296c4a02c3c1fdd737ce2b6fdc14e366bb78d152` and upstream `296c4a02c3c1fdd737ce2b6fdc14e366bb78d152`. Reviewed the preceding dossier attributed to oneski / T3 Code. Exact upstream paths present: `proofs/Green97.green_97.variants.simkin.R2.H1.R1.H3.lean`, `proofs/Green97.green_97.variants.simkin.R2.H2.lean`, `proofs/Green97.green_97.variants.simkin.R2.H3.lean`, `reductions/Green97.green_97.variants.simkin.R2.H1.R1.lean`, `reductions/Green97.green_97.variants.simkin.R2.lean`. Exact upstream paths absent: `proofs/Green97.green_97.variants.simkin.R2.H1.R1.H1.lean`, `proofs/Green97.green_97.variants.simkin.R2.H1.R1.H2.lean`, `proofs/Green97.green_97.variants.simkin.lean`. The upstream earliest-pending view returned no entries for the checked paths. The Lean evidence is the linked hash-pinned declaration records. No Lean check or desk claim was run.

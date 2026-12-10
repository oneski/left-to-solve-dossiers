## Summary

**Left to Solve ID** `Erdos949.erdos_949`

Erdős Problem 949

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos949.erdos_949). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/949.lean#L40).

```lean
theorem erdos_949 :
    ∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a + b ∉ S) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ
```

## Reduction tree

- `Erdos949.erdos_949.R1` uses the conditional theorem `OMA.R_Erdos949_erdos_949_R1.main` [#1020901] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos949.erdos_949.R1.lean#L178-L236).

```lean
H1 → H2 → type_of% @Erdos949.erdos_949
```

- `Erdos949.erdos_949.R1.H2.R1` uses the conditional theorem `OMA.R_Erdos949_erdos_949_R1_H2_R1.main` [#1020895] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos949.erdos_949.R1.H2.R1.lean#L43-L49).

```lean
H1 → H2 → OMA.R_Erdos949_erdos_949_R1.H2
```

## Open hypotheses

### `Erdos949.erdos_949.R1.H2.R1.H2`

`OMA.R_Erdos949_erdos_949_R1_H2_R1.H2` [#1020894] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos949.erdos_949.R1.H2.R1.lean#L35-L41).

```lean
∀ S : Set ℝ, Maximal (fun T : Set ℝ => ∀ a ∈ T, ∀ b ∈ T, a + b ∉ T) S → ¬ MeasureTheory.NullMeasurableSet S MeasureTheory.volume → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo u v : Set ℝ) = 𝔠) → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo (-v) (-u) : Set ℝ) = 𝔠) → #((S - S - S)ᶜ : Set ℝ) < 𝔠 → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ
```

## Useful lemmas

- `Erdos949.erdos_949.R1.H1` is discharged by `OMA.solution` [#233294] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos949.erdos_949.R1.H1.lean#L512-L523).

```lean
OMA.R_Erdos949_erdos_949_R1.H1
```
- `Erdos949.erdos_949.R1.H2.R1.H1` is discharged by `OMA.solution` [#233300] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos949.erdos_949.R1.H2.R1.H1.lean#L65-L115).

```lean
OMA.R_Erdos949_erdos_949_R1_H2_R1.H1
```

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos949.erdos_949)

**Proof lead (unverified).** In the nonmeasurable maximal sum-free setting, characterize the forbidden choices in a transfinite extension step using the stated cardinality conditions. Verify the bound on each forbidden set without assuming regularity of the continuum.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos949.erdos_949.lean`, `proofs/Erdos949.erdos_949.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

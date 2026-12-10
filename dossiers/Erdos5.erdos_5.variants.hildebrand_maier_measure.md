## Summary

**Left to Solve ID** `Erdos5.erdos_5.variants.hildebrand_maier_measure`

Erdős Problem 5 — hildebrand maier measure

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos5.erdos_5.variants.hildebrand_maier_measure). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/5.lean#L133).

```lean
theorem erdos_5.variants.hildebrand_maier_measure : ∃ c > (0 : ℝ), ∀ᶠ T : ℝ in atTop,
    ENNReal.ofReal (c * T) ≤ volume (limitPointSet ∩ Icc 0 T)
```

## Reduction tree

- `Erdos5.erdos_5.variants.hildebrand_maier_measure.R1` uses the conditional theorem `OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1.main` [#1006017] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.lean#L115-L135).

```lean
H1 → H2 → type_of% @Erdos5.erdos_5.variants.hildebrand_maier_measure
```

- `Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1` uses the conditional theorem `OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1_H1_R1.main` [#1006011] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.lean#L371-L382).

```lean
H1 → H2 → OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1.H1
```

## Open hypotheses

### `Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.H1`

`OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1_H1_R1.H1` [#1006003] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.lean#L41-L52).

```lean
∃ ε₀ : ℝ, 0 < ε₀ ∧ ε₀ ≤ 1 / 100 ∧ ∃ k : ℕ, 2 ≤ k ∧ ∀ᶠ X : ℕ in Filter.atTop, ∃ p₀ : ℕ, ∀ (W b : ℕ) (h : Fin k → ℕ), 1 ≤ W → Squarefree W → (W : ℝ) ≤ (X : ℝ) ^ ε₀ → (∀ p : ℕ, p.Prime → p ∣ W → (p : ℝ) ≤ Real.log (X : ℝ) ^ 2) → (p₀.Prime → ¬ p₀ ∣ W) → StrictMono h → (∀ i, (h i : ℝ) ≤ Real.log (X : ℝ) ^ 2) → (∀ p : ℕ, p.Prime → ∃ r : ℕ, ∀ i : Fin k, h i % p ≠ r % p) → (∀ i : Fin k, Nat.Coprime (b + h i) W) → ∃ n : ℕ, X ≤ n ∧ n ≤ 2 * X ∧ n % W = b % W ∧ 2 ≤ (Finset.univ.filter (fun i : Fin k => (n + h i).Prime)).card
```

## Useful lemmas

- `Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H2` is discharged by `OMA.solution` [#191135] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H2.lean#L141-L143).

```lean
OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1.H2
```
- The index marks `OMA.R_Erdos5_erdos_5_variants_hildebrand_maier_measure_R1_H1_R1.H2` [#1006004] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.lean#L57-L70) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.H2.lean).

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos5.erdos_5.variants.hildebrand_maier_measure)

**Proof lead (unverified).** Package admissibility and the coprimality of the form values with W as local nonvanishing conditions. The required two-prime theorem must be uniform over the allowed `W ≤ X^ε₀` and respect the exceptional-prime exclusion.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos5.erdos_5.variants.hildebrand_maier_measure.lean`, `proofs/Erdos5.erdos_5.variants.hildebrand_maier_measure.R1.H1.R1.H1.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

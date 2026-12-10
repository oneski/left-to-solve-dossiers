## Summary

**Left to Solve ID** `Erdos912.erdos_912`

Erdős Problem 912

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos912.erdos_912). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/912.lean#L50).

```lean
theorem erdos_912 : ∃ c > 0,
    (fun n => (h n : ℝ)) ~[atTop] (fun n => c * (n / Real.log n) ^ (1 / 2 : ℝ))
```

## Reduction tree

- `Erdos912.erdos_912.R1` uses the conditional theorem `OMA.R_Erdos912_erdos_912_R1.main` [#1019830] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos912.erdos_912.R1.lean#L33-L50).

```lean
H1 → H2 → type_of% @Erdos912.erdos_912
```

- `Erdos912.erdos_912.R1.H2.R1` uses the conditional theorem `OMA.R_Erdos912_erdos_912_R1_H2_R1.main` [#1019826] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos912.erdos_912.R1.H2.R1.lean#L35-L36).

```lean
H1 → H2 → OMA.R_Erdos912_erdos_912_R1.H2
```

## Open hypotheses

### `Erdos912.erdos_912.R1.H2.R1.H2`

`OMA.R_Erdos912_erdos_912_R1_H2_R1.H2` [#1019825] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos912.erdos_912.R1.H2.R1.lean#L29-L33).

```lean
∀ m : ℕ, 1 ≤ m → ∃ N : ℕ, 2 ≤ N ∧ ∀ j k : ℕ, N ≤ j → j ≤ k → (m : ℝ) * |(Erdos912.h j : ℝ) * ((k : ℝ) / Real.log k) ^ (1 / 2 : ℝ) - (Erdos912.h k : ℝ) * ((j : ℝ) / Real.log j) ^ (1 / 2 : ℝ)| ≤ ((j : ℝ) / Real.log j) ^ (1 / 2 : ℝ) * ((k : ℝ) / Real.log k) ^ (1 / 2 : ℝ)
```

## Useful lemmas

- `Erdos912.erdos_912.R1.H1` is discharged by `OMA.solution` [#229069] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos912.erdos_912.R1.H1.lean#L4040-L4060).

```lean
OMA.R_Erdos912_erdos_912_R1.H1
```
- `Erdos912.erdos_912.R1.H2.R1.H1` is discharged by `OMA.solution` [#229070] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos912.erdos_912.R1.H2.R1.H1.lean#L5-L46).

```lean
OMA.R_Erdos912_erdos_912_R1_H2_R1.H1
```

## Attempts and obstacles

- `Erdos912.erdos_912` (known_barrier). Erdos912 open Break point reported as Reduction chain.
- `Erdos912.erdos_912` (known_barrier). h(n) asymptotic c sqrt(n/log n) Break point reported as Erdos 912 open; HL-strength.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos912.erdos_912)

**Proof lead (unverified).** For j,k≥2, divide out the positive factors `(j/log j)^(1/2)` and `(k/log k)^(1/2)`. This reduces the exact inequality to a uniform Cauchy estimate for the normalized h sequence.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos912.erdos_912.lean`, `proofs/Erdos912.erdos_912.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

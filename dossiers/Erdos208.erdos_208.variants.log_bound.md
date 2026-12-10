## Summary

**Left to Solve ID** `Erdos208.erdos_208.variants.log_bound`

Erdős Problem 208 — log bound

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos208.erdos_208.variants.log_bound). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/208.lean#L59).

```lean
theorem erdos_208.variants.log_bound :
    (fun n ↦ (s (n + 1) - s n : ℝ)) =O[atTop] fun n ↦ log (s n)
```

## Reduction tree

- `Erdos208.erdos_208.variants.log_bound.R1` uses the conditional theorem `OMA.R_Erdos208_erdos_208_variants_log_bound_R1.main` [#989170] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos208.erdos_208.variants.log_bound.R1.lean#L56-L82).

```lean
H1 → H2 → type_of% @Erdos208.erdos_208.variants.log_bound
```

- `Erdos208.erdos_208.variants.log_bound.R1.H2.R1` uses the conditional theorem `OMA.R_Erdos208_erdos_208_variants_log_bound_R1_H2_R1.main` [#989165] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos208.erdos_208.variants.log_bound.R1.H2.R1.lean#L37-L38).

```lean
H1 → H2 → OMA.R_Erdos208_erdos_208_variants_log_bound_R1.H2
```

## Open hypotheses

### `Erdos208.erdos_208.variants.log_bound.R1.H2.R1.H2`

`OMA.R_Erdos208_erdos_208_variants_log_bound_R1_H2_R1.H2` [#989164] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos208.erdos_208.variants.log_bound.R1.H2.R1.lean#L31-L35).

```lean
∃ m X : ℕ, 1 ≤ m ∧ ∀ x : ℕ, X ≤ x → let L := Nat.ceil (Real.log (x : ℝ) / (m : ℝ)) ((Finset.Ioc x (x + 8 * L)).filter (fun y => ∃ p ∈ Finset.Ioc L (Nat.sqrt (x + 8 * L)), p.Prime ∧ p * p ∣ y)).card < L
```

## Useful lemmas

- `Erdos208.erdos_208.variants.log_bound.R1.H1` is discharged by `OMA.solution` [#165847] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos208.erdos_208.variants.log_bound.R1.H1.lean#L67-L141).

```lean
OMA.R_Erdos208_erdos_208_variants_log_bound_R1.H1
```
- `Erdos208.erdos_208.variants.log_bound.R1.H2.R1.H1` is discharged by `OMA.solution` [#165848] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos208.erdos_208.variants.log_bound.R1.H2.R1.H1.lean#L10-L18).

```lean
OMA.R_Erdos208_erdos_208_variants_log_bound_R1_H2_R1.H1
```

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos208.erdos_208.variants.log_bound)

**Proof lead (unverified).** Count integers in `(x,x+8*L]` with a prime-square divisor whose prime exceeds L. Split the primes into a bounded range near L and the tail nearer √x, and track the ceiling in L when making the total strictly less than L.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos208.erdos_208.variants.log_bound.lean`, `proofs/Erdos208.erdos_208.variants.log_bound.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

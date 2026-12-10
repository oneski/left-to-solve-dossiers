## Summary

**Left to Solve ID** `Erdos402.erdos_402`

Erdős Problem 402

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos402.erdos_402). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/402.lean#L38).

```lean
theorem erdos_402 (A : Finset ℕ) (h₁ : 0 ∉ A) (h₂ : A.Nonempty) : ∃ᵉ (a ∈ A) (b ∈ A),
    a.gcd b ≤ (a / A.card : ℚ)
```

## Reduction tree

- `Erdos402.erdos_402.R2` uses the conditional theorem `OMA.R_Erdos402_erdos_402_R2.main` [#1001010] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.lean#L537-L572).

```lean
H1 → H2 → type_of% @Erdos402.erdos_402
```

- `Erdos402.erdos_402.R2.H2.R1` uses the conditional theorem `OMA.R_Erdos402_erdos_402_R2_H2_R1.main` [#1000990] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.H2.R1.lean#L62-L71).

```lean
H1 → H2 → H3 → OMA.R_Erdos402_erdos_402_R2.H2
```

- `Erdos402.erdos_402.R2.H2.R1.H1.R1` uses the conditional theorem `OMA.R_Erdos402_erdos_402_R2_H2_R1_H1_R1.main` [#1000985] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.H2.R1.H1.R1.lean#L22-L27).

```lean
H1 → H2 → OMA.R_Erdos402_erdos_402_R2_H2_R1.H1
```

## Open hypotheses

### `Erdos402.erdos_402.R2.H2.R1.H1.R1.H2`

`OMA.R_Erdos402_erdos_402_R2_H2_R1_H1_R1.H2` [#1000984] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.H2.R1.H1.R1.lean#L16-L20).

```lean
∀ N : ℕ, 1000000 < N → N ≤ 2220000000000 → ¬ N.Prime → ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ N < p ∧ p < 2 * N ∧ 3 * N ≤ 2 * p ∧ 3 < p - N ∧ q ∈ Finset.Icc (p - N) N ∧ (2 * N - p) ^ 2 < p - N
```

### `Erdos402.erdos_402.R2.H2.R1.H3`

`OMA.R_Erdos402_erdos_402_R2_H2_R1.H3` [#1000989] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.H2.R1.lean#L54-L60).

```lean
∀ A : Finset ℕ, 0 ∉ A → A.gcd id = 1 → 2220000000000 < A.card → ¬A.card.Prime → (¬ ∀ a ∈ A, Squarefree a) → (∀ a ∈ A, a ∣ (Finset.Ico 1 A.card).lcm id) → (∀ a ∈ A, ∀ p : ℕ, p.Prime → p ∣ a → 2 * p < A.card) → ∃ a ∈ A, ∃ b ∈ A, A.card * a.gcd b ≤ a
```

## Useful lemmas

- The index marks `OMA.R_Erdos402_erdos_402_R2.H1` [#1001008] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos402.erdos_402.R2.lean#L523-L528) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Erdos402.erdos_402.R2.H1.lean).
- `Erdos402.erdos_402.R2.H2.R1.H2` is discharged by `OMA.solution` [#183169] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos402.erdos_402.R2.H2.R1.H2.lean#L473-L480).

```lean
OMA.R_Erdos402_erdos_402_R2_H2_R1.H2
```
- `Erdos402.erdos_402.R2.H2.R1.H1.R1.H1` is discharged by `OMA.solution` [#183157] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos402.erdos_402.R2.H2.R1.H1.R1.H1.lean#L175-L181).

```lean
OMA.R_Erdos402_erdos_402_R2_H2_R1_H1_R1.H1
```

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos402.erdos_402)

**Proof lead (unverified).** For the finite N leaf, derive the exact admissible p interval from `(2*N-p)^2 < p-N` and then test whether a certified interval cover can meet the additional bounds on q. The lcm-supported tail instead needs a structural gcd-ratio argument.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos402.erdos_402.lean`, `proofs/Erdos402.erdos_402.R2.H2.R1.H1.R1.H2.lean`, `proofs/Erdos402.erdos_402.R2.H2.R1.H3.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

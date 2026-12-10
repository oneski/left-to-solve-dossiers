## Summary

**Left to Solve ID** `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two`

Non-Power-of-2 Almost Perfect Numbers Conjecture.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/AlmostPerfectNumbers.lean#L48).

```lean
theorem exists_almost_perfect_not_power_of_two :
    ∃ n : ℕ, AlmostPerfect n ∧ ¬ ∃ k : ℕ, n = 2^k
```

## Reduction tree

- `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1` uses the conditional theorem `OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1.main` [#888272] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.lean#L81-L112).

```lean
H1 → H2 → type_of% @AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two
```

- `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2` uses the conditional theorem `OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1_H1_R2.main` [#888249] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.lean#L88-L107).

```lean
H1 → H2 → H3 → H4 → OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1.H1
```

## Open hypotheses

### `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H4`

`OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1_H1_R2.H4` [#888246] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.lean#L57-L60).

```lean
∀ a s q : ℕ, 1 ≤ a → Odd s → 1 < s → ¬ s.Prime → ¬ 3 ∣ s → 2 ≤ q → q + 1 = 2 ^ (a + 1) → 2 ^ (a + 1) < s → q * (σ 1 (s ^ 2) - s ^ 2) ≠ s ^ 2 - 1
```

### `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H2`

`OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1.H2` [#888271] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.lean#L78-L79).

```lean
∃ n : ℕ, AlmostPerfectNumbers.AlmostPerfect n ∧ Odd n ∧ 1 < n
```

## Useful lemmas

- `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H1` is discharged by `OMA.solution` [#668] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H1.lean#L51-L53).

```lean
OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1_H1_R2.H1
```
- `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H2` is discharged by `OMA.solution` [#671] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H2.lean#L136-L138).

```lean
OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1_H1_R2.H2
```
- `AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H3` is discharged by `OMA.solution` [#673] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H3.lean#L88-L90).

```lean
OMA.R_AlmostPerfectNumbers_exists_almost_perfect_not_power_of_two_R1_H1_R2.H3
```

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two)

**Proof lead (unverified).** For the odd composite s inequality, factor the divisor sum of `s^2` into prime-power sums and use `q+1=2^(a+1)` before handling natural subtraction. The separate existence leaf requires an odd almost-perfect n greater than 1.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.lean`, `proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H1.R2.H4.lean`, `proofs/AlmostPerfectNumbers.exists_almost_perfect_not_power_of_two.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

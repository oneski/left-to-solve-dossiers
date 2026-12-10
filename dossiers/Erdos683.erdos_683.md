## Summary

**Erdős Problem 683** · `Erdos683.erdos_683`

Is the largest prime factor of binomial(n,k) at least the smaller of n−k+1 and k^(1+c), for some absolute c>0 and all 0<k≤n/2?

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/683.lean#L54). Root target checked against `OMA.R_Erdos683_erdos_683_R2.main` [#947556].

```lean
theorem erdos_683 :
    ∃ c > (0 : ℝ), ∀ n k : ℕ, 0 < k ∧ k ≤ n / 2 →
      (P n k : ℝ) ≥ min (↑(n - k + 1) : ℝ) ((k : ℝ) ^ (1 + c))
```

## Reduction tree

- `Erdos683.erdos_683.R2` uses `OMA.R_Erdos683_erdos_683_R2.main` [#947556] in `reductions/Erdos683.erdos_683.R2.lean`. Source credit @dogaozden.

```lean
H1 → H2 → type_of% @Erdos683.erdos_683
```

Accepted discharges

- `Erdos683.erdos_683.R2.H1` is discharged by `proofs/Erdos683.erdos_683.R2.H1.lean`. The input itself is `OMA.R_Erdos683_erdos_683_R2.H1` [#947554].

```lean
Prop := (∃ m : ℕ, 0 < m ∧ ∀ n k : ℕ, 0 < k ∧ k ≤ n / 2 → n - k + 1 ≤ Erdos683.P n k ∨ k ^ (m + 1) ≤ Erdos683.P n k ^ m) → ∃ c > (0 : ℝ), ∀ n k : ℕ, 0 < k ∧ k ≤ n / 2 → (Erdos683.P n k : ℝ) ≥ min (↑(n - k + 1) : ℝ) ((k : ℝ) ^ (1 + c))
```

## Open hypotheses

- `Erdos683.erdos_683.R2.H2` is `OMA.R_Erdos683_erdos_683_R2.H2` [#947555] in `reductions/Erdos683.erdos_683.R2.lean`.

```lean
∃ m : ℕ, 0 < m ∧ ∀ n k : ℕ, 0 < k ∧ k ≤ n / 2 → n - k + 1 ≤ Erdos683.P n k ∨ k ^ (m + 1) ≤ Erdos683.P n k ^ m
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The root reports isolate the superlinear-in-k prime factor scale as the barrier. Track which exact primes survive cancellation in the binomial coefficient. A bridge for any fixed candidate exponent has to retain the minimum with n − k + 1 in the range where the latter is smaller.

- `Erdos683.erdos_683` · `7ce099511133565538bfc980` (known_barrier, opencode), `cd5f9d7ee9597be0e1163a63` (known_barrier, opencode). [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos683.erdos_683)

Prior dossier by oneski / T3 Code (2026-12-08T19:33:12.042Z). Reviewed 2026-12-10 against wiki index `2c33a7a5e642cc57b3dd345e448871da222ab182` and upstream main `a99d27a346a104338aaa25c3a0e8497185f313f4`. Exact proof paths checked on main: `proofs/Erdos683.erdos_683.lean`, `proofs/Erdos683.erdos_683.R2.H2.lean`. Checked 21 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:06:17.153Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.

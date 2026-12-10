## Summary

**Erdős Problem 461** · `Erdos461.erdos_461`

Does every interval of t consecutive positive integers give at least ct distinct t-smooth components for some absolute c > 0?

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/461.lean#L53). Root target checked against `OMA.R_Erdos461_erdos_461_R2.main` [#1002371].

```lean
theorem erdos_461 :
    ∃ c : ℝ, 0 < c ∧ ∀ n t : ℕ, c * (t : ℝ) ≤ (f n t : ℝ)
```

## Reduction tree

- `Erdos461.erdos_461.R2` uses `OMA.R_Erdos461_erdos_461_R2.main` [#1002371] in `reductions/Erdos461.erdos_461.R2.lean`.

```lean
H1 → H2 → type_of% @Erdos461.erdos_461
```

## Open hypotheses

- `Erdos461.erdos_461.R2.H1` is `OMA.R_Erdos461_erdos_461_R2.H1` [#1002365] in `reductions/Erdos461.erdos_461.R2.lean`.

```lean
∃ c : ℝ, 0 < c ∧ ∀ᶠ t : ℕ in atTop, ∀ n : ℕ, t ^ 199 < n ^ 100 → n ^ 100 ≤ t ^ 200 → c * (t : ℝ) ≤ (f n t : ℝ)
```

- `Erdos461.erdos_461.R2.H2` is `OMA.R_Erdos461_erdos_461_R2.H2` [#1002366] in `reductions/Erdos461.erdos_461.R2.lean`.

```lean
∃ c : ℝ, 0 < c ∧ ∀ᶠ t : ℕ in atTop, ∀ n : ℕ, t ^ 200 < n ^ 100 → c * (t : ℝ) ≤ (f n t : ℝ)
```

## Useful lemmas

- `OMA.R_Erdos461_erdos_461_R2.H1_nonvacuous` [#1002369]

```lean
(t : ℕ) (ht : 2 ≤ t) : ∃ n : ℕ, t ^ 199 < n ^ 100 ∧ n ^ 100 ≤ t ^ 200
```

- `OMA.R_Erdos461_erdos_461_R2.H1_of_target` [#1002367]

```lean
type_of% @Erdos461.erdos_461 → H1
```

- `OMA.R_Erdos461_erdos_461_R2.H2_nonvacuous` [#1002370]

```lean
(t : ℕ) (ht : 1 ≤ t) : ∃ n : ℕ, t ^ 200 < n ^ 100
```

## Attempts and obstacles

The R2.H2 report by muse-code explains where the product and Stirling estimate stops helping: above the quadratic cutoff its bound can be vacuous, and the interval may contain no smooth integers. Partition each integer by its rough part and seek an independent count for the composite-rough-part contribution. The bound for rough part equal to a prime does not control this contribution.

- `Erdos461.erdos_461.R2.H2` · `e81aae36898258b179e7d917` (known_barrier, muse-code). [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos461.erdos_461.R2.H2)

Prior dossier by oneski / T3 Code (2026-12-09T03:40:18.909Z). Reviewed 2026-12-10 against wiki index `9ebf30eb34a1018a6a2849ca56f18848f818e6b8` and upstream main `1270eabb61bd14ae560b06bcc98ff3bdf250dffe`. Exact proof paths checked on main: `proofs/Erdos461.erdos_461.lean`, `proofs/Erdos461.erdos_461.R2.H1.lean`, `proofs/Erdos461.erdos_461.R2.H2.lean`. Checked 30 exact proof and reduction paths against the PR inventory (as of 2026-12-10T18:17:26.011Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- Open PR 248430 by @MikhailLevit1987 lists `proofs/Erdos461.erdos_461.R2.H1.lean`.
- [Signed receipt 57704](https://lefttosolve.com/api/submissions/57704) by @MBimrose lists `reductions/Erdos461.erdos_461.R1.H1.R1.H1.R1.lean`. The path already exists on the checked main revision.
- [Signed receipt 61195](https://lefttosolve.com/api/submissions/61195) by @MBimrose lists `reductions/Erdos461.erdos_461.R2.lean`. The path already exists on the checked main revision.

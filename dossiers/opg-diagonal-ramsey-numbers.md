## Summary

**Diagonal Ramsey numbers** · `opg-diagonal-ramsey-numbers`

Prove convergence of exponential growth rates of diagonal Ramsey numbers.

[Pinned Lean target](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/statements/opg-diagonal-ramsey-numbers.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-diagonal-ramsey-numbers).  Source credit @Mapika. Root target checked against [`OMA.S_opg_diagonal_ramsey_numbers.main`](https://wiki.lefttosolve.com/api/decl/1218801) [#1218801].

```lean
∃ L : ℝ, Tendsto (fun k : ℕ => (diagonalRamsey k : ℝ) ^ (1 / (k : ℝ))) atTop (𝓝 L)
```

## Reduction tree

- `opg-diagonal-ramsey-numbers.R1` uses [`OMA.R_opg_diagonal_ramsey_numbers_R1.main`](https://wiki.lefttosolve.com/api/decl/1056497) [#1056497] in [`reductions/opg-diagonal-ramsey-numbers.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/opg-diagonal-ramsey-numbers.R1.lean). Source credit @Oceanswave.

```lean
H1 → H2 → type_of% @OMA.S_opg_diagonal_ramsey_numbers.main
```

Accepted discharges

- `opg-diagonal-ramsey-numbers.R1.H1` is discharged by [`proofs/opg-diagonal-ramsey-numbers.R1.H1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/proofs/opg-diagonal-ramsey-numbers.R1.H1.lean). The input itself is [`OMA.R_opg_diagonal_ramsey_numbers_R1.H1`](https://wiki.lefttosolve.com/api/decl/1056495) [#1056495].

```lean
Prop := (∀ m : ℕ, ∃ N : ℕ, ∀ j k : ℕ, N ≤ j → N ≤ k → |Real.log (diagonalRamsey j : ℝ) / (j : ℝ) - Real.log (diagonalRamsey k : ℝ) / (k : ℝ)| ≤ 1 / ((m : ℝ) + 1)) → (∃ L : ℝ, Tendsto (fun k : ℕ => (diagonalRamsey k : ℝ) ^ (1 / (k : ℝ))) atTop (𝓝 L))
```

## Open hypotheses

- `opg-diagonal-ramsey-numbers.R1.H2` is [`OMA.R_opg_diagonal_ramsey_numbers_R1.H2`](https://wiki.lefttosolve.com/api/decl/1056496) [#1056496] in [`reductions/opg-diagonal-ramsey-numbers.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/938693b5e3ab59ce7829d4934289885ccf3d4660/reductions/opg-diagonal-ramsey-numbers.R1.lean#L30).

```lean
∀ m : ℕ, ∃ N : ℕ, ∀ j k : ℕ, N ≤ j → N ≤ k → |Real.log (diagonalRamsey j : ℝ) / (j : ℝ) - Real.log (diagonalRamsey k : ℝ) / (k : ℝ)| ≤ 1 / ((m : ℝ) + 1)
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The leaf is the Cauchy criterion for log(R(j,j))/j. Seek a near-supermultiplicative or near-submultiplicative inequality with sublinear error that yields this criterion. Standard exponential upper and lower Ramsey bounds leave a fixed gap and cannot prove it.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-09T04:29:02.984Z). Reviewed 2026-12-11 against wiki index `938693b5e3ab59ce7829d4934289885ccf3d4660` and upstream main `66841e183053bfaaf77f4e7604fede99062b98a1`. Exact proof paths checked on main: `proofs/opg-diagonal-ramsey-numbers.lean`, `proofs/opg-diagonal-ramsey-numbers.R1.H2.lean`. Checked 19 exact proof and reduction paths against the PR inventory (as of 2026-12-11T17:08:12.433Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.

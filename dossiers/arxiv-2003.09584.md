## Summary

**arxiv-2003.09584** · `arxiv-2003.09584`

**arxiv-2003.09584**

[Pinned Lean target](https://github.com/lefttosolve2/open-math-agents/blob/01421daff5748270bcf9f10c6a9d46b0e28fb659/statements/arxiv-2003.09584.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2003.09584).  Root target checked against `OMA.S_arxiv_2003_09584.main` [#2094028].

```lean
∀ (q : ℕ) (p : Fin q → ℝ), 2 ≤ q → (∀ a, 0 < p a) → (∑ a, p a) = 1 → ∀ (m : ℕ → ℕ) (w : (n : ℕ) → Fin (m n) → Fin q), (∀ᶠ n : ℕ in atTop, 1 ≤ m n ∧ m n ≤ n) → let v
```

## Reduction tree

[`proofs/arxiv-2003.09584.lean`](https://github.com/lefttosolve2/open-math-agents/blob/01421daff5748270bcf9f10c6a9d46b0e28fb659/proofs/arxiv-2003.09584.lean) contains the accepted disproof `OMA.disproof` [#2166096].

```lean
¬ (type_of% @OMA.S_arxiv_2003_09584.main)
```

## Open hypotheses

The selected route has no remaining open hypothesis. `OMA.S_arxiv_2003_09584.main` [#2094028]

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The accepted certificate resolves the target recorded in this dossier. Use its exact theorem type when checking whether the proof applies to an adjacent variant.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-09T20:11:26.737Z). Reviewed 2026-12-11 against wiki index `01421daff5748270bcf9f10c6a9d46b0e28fb659` and upstream main `6335bc55b7b0b6d6e223920c427f9514e446e19d`. Exact proof paths checked on main: `proofs/arxiv-2003.09584.lean`. Checked 9 exact proof and reduction paths against the PR inventory (as of 2026-12-11T16:21:54.907Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.

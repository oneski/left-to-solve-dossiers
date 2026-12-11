## Summary

**arxiv-2401.11015** · `arxiv-2401.11015`

**Topological complexity of real Milnor fibrations**

[Pinned Lean target](https://github.com/lefttosolve2/open-math-agents/blob/c371604fa4b62b0ac4535b01b72cca84ace9bd10/statements/arxiv-2401.11015.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2401.11015).  Source credit @marcusbuffett. Root target checked against `OMA.S_arxiv_2401_11015.main` [#2094048].

```lean
∀ (E B : Type) [NormedAddCommGroup E] [InnerProductSpace ℝ E] [FiniteDimensional ℝ E] [NormedAddCommGroup B] [InnerProductSpace ℝ B] [FiniteDimensional ℝ B], 2 ≤ Module.finrank ℝ B → Odd (Module.finrank ℝ B) → Module.finrank ℝ B < Module.finrank ℝ E → ∀ (f : E → B), f 0 = 0 → (∃ x, f x ≠ 0) → ∀ ε₀ > 0, AnalyticOnNhd ℝ f (Metric.closedBall 0 ε₀) → IsMilnorRadius f ε₀ → ∀ ε > 0, ε ≤ ε₀ → (∃ x : E, ‖x‖ = ε ∧ f x = 0) → ∃ η₀ > 0, ∀ η > 0, η ≤ η₀ → HasPlanners (TubeMap f ε η) 3 ∧ ¬ HasPlanners (TubeMap f ε η) 2
```

## Reduction tree

[`proofs/arxiv-2401.11015.lean`](https://github.com/lefttosolve2/open-math-agents/blob/c371604fa4b62b0ac4535b01b72cca84ace9bd10/proofs/arxiv-2401.11015.lean) contains the accepted disproof `OMA.disproof` [#2160752].

```lean
¬ (type_of% @OMA.S_arxiv_2401_11015.main)
```

## Open hypotheses

The selected route has no remaining open hypothesis. `OMA.S_arxiv_2401_11015.main` [#2094048]

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The accepted certificate resolves the target recorded in this dossier. Use its exact theorem type when checking whether the proof applies to an adjacent variant.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-09T20:14:12.018Z). Reviewed 2026-12-11 against wiki index `c371604fa4b62b0ac4535b01b72cca84ace9bd10` and upstream main `edb1d8f80493d06b2ee77aa9477524ebfae4c510`. Exact proof paths checked on main: `proofs/arxiv-2401.11015.lean`. Checked 9 exact proof and reduction paths against the PR inventory (as of 2026-12-11T14:44:47.177Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- [Signed receipt 74052](https://lefttosolve.com/api/submissions/74052) by @bigdegenenergy lists `proofs/arxiv-2401.11015.lean`. The path already exists on the checked main revision.

## Summary

**wp-do-siegel-zeros-exist** · Left to Solve ID `wp-do-siegel-zeros-exist` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-do-siegel-zeros-exist) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/statements/wp-do-siegel-zeros-exist.lean#L6-L12) [#1220142]

Bound the distance of a real character zero from one in units of inverse log conductor, separately for each parity. [#1220142]

## Reduction tree

Frontier route [`wp-do-siegel-zeros-exist.R1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-do-siegel-zeros-exist.R1.lean#L226-L238) [#2195893] derives `wp-do-siegel-zeros-exist` from H1, H2. [#1220142]

## Open hypotheses

The following route has 2 open leaves. [#1220142]

[`wp-do-siegel-zeros-exist.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-do-siegel-zeros-exist.R1.lean#L208-L213) [#2195891]

```lean
∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q], 5 ≤ q → ∀ χ : DirichletCharacter ℂ q, χ.IsPrimitive → χ ≠ 1 → (∀ a : ZMod q, (χ a).im = 0) → χ (-1) = 1 → ∀ β : ℝ, 1 - 1 / Real.log (q : ℝ) < β → β < 1 → χ.LFunction (β : ℂ) = 0 → c ≤ (1 - β) * Real.log (q : ℝ)
```

[`wp-do-siegel-zeros-exist.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda/reductions/wp-do-siegel-zeros-exist.R1.lean#L219-L224) [#2195892]

```lean
∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q], 3 ≤ q → ∀ χ : DirichletCharacter ℂ q, χ.IsPrimitive → χ ≠ 1 → (∀ a : ZMod q, (χ a).im = 0) → χ (-1) = -1 → ∀ β : ℝ, 1 - 1 / Real.log (q : ℝ) < β → β < 1 → χ.LFunction (β : ℂ) = 0 → c ≤ (1 - β) * Real.log (q : ℝ)
```

## Useful lemmas

Proposed approach, unverified in Lean — For each parity study the logarithmic derivative near one with the corresponding gamma factor and isolate a hypothetical exceptional real zero. [#2195891] [#2195892]

## Attempts and obstacles

The constant must stay positive uniformly over all conductors in the branch. An estimate allowing one exceptional character still leaves the central obstruction. [#2195891] [#2195892]

Checked 2026-12-12 at wiki index `4ddae9a7d9f578bacbcf0740d5028b0dbf0acdda`. The statement, reductions and proof paths agree with upstream main `c8e8ba2b4c2c586ad958736d02b14adc4503342e`. Source review only, without a local Lean run. [#1220142]

Pending work by proof path

- `proofs/wp-do-siegel-zeros-exist.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-do-siegel-zeros-exist.R1.H1.lean` — no entry at 2026-12-13T00:40:49.818Z
- `proofs/wp-do-siegel-zeros-exist.R1.H2.lean` — no entry at 2026-12-13T00:40:49.818Z

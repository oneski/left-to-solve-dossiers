## Summary

**GNRS conjecture** · Left to Solve ID `wp-gnrs-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-gnrs-conjecture) · [`Lean statement`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/statements/wp-gnrs-conjecture.lean#L47-L57) [#1220413]

Connected graphs excluding a fixed complete minor need weighted cuts that dominate distances with uniformly bounded cost on edges. [#1220413]

## Reduction tree

Frontier route [`wp-gnrs-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/reductions/wp-gnrs-conjecture.R1.lean#L72-L112) [#1059828] derives `wp-gnrs-conjecture` from H1, H2. [#1220413]
Frontier route [`wp-gnrs-conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/reductions/wp-gnrs-conjecture.R1.H1.R1.lean#L94-L113) [#2094518] derives `wp-gnrs-conjecture.R1.H1` from H1, H2. [#1059823]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/proofs/wp-gnrs-conjecture.R1.H2.lean#L3) establishes [`wp-gnrs-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/reductions/wp-gnrs-conjecture.R1.lean#L22-L26) [#1059824]. Its target is `∀ (n : ℕ) (S : Finset ℕ) (cut : ℕ → Fin n → Bool) (a : ℕ → ℝ), (∀ i ∈ S, 0 ≤ a i) → ∃ f : Fin n → lp (fun _ : ℕ => ℝ) 1, ∀ u v, ‖f u - f v‖ = ∑ i ∈ S, if cut i u = cut i v then 0 else a i`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/proofs/wp-gnrs-conjecture.R1.H1.R1.H2.lean#L445) establishes [`wp-gnrs-conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/reductions/wp-gnrs-conjecture.R1.H1.R1.lean#L24-L30) [#2094512].

## Open hypotheses

The following route has 1 open leaf. [#1220413]

[`wp-gnrs-conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e0dfb0cc794637d33127087327143083939f1fb4/reductions/wp-gnrs-conjecture.R1.H1.R1.lean#L12-L18) [#2094511]

```lean
∀ t : ℕ, 4 ≤ t → ∃ c : ℝ, 1 ≤ c ∧ ∀ (m : ℕ) (Q : SimpleGraph (Fin m)), ¬ IsMinor (⊤ : SimpleGraph (Fin t)) Q → Q.Connected → ∃ (S : Finset ℕ) (cut : ℕ → Fin m → Bool) (a : ℕ → ℝ), (∀ i ∈ S, 0 ≤ a i) ∧ (∀ u v, (Q.dist u v : ℝ) ≤ ∑ i ∈ S, if cut i u = cut i v then 0 else a i) ∧ (∀ u v, Q.Adj u v → (∑ i ∈ S, if cut i u = cut i v then 0 else a i) ≤ c)
```

## Useful lemmas

Proposed approach, unverified in Lean — Index each bipartition by a subset of Fin m and formulate a finite linear feasibility problem in the cut weights. Derive the dual obstruction as demands and edge capacities, then try to bound it using the excluded minor. [#2094511]

## Attempts and obstacles

The edge upper bound extends to paths by the cut triangle inequality. The lower bound is required for every pair and cannot be checked on edges alone. [#2094511]

Checked 2026-12-13 UTC at wiki index `e0dfb0cc794637d33127087327143083939f1fb4`. The statement, reductions and proof paths agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#1220413]

Pending work by proof path

- `proofs/wp-gnrs-conjecture.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/wp-gnrs-conjecture.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/wp-gnrs-conjecture.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/wp-gnrs-conjecture.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/wp-gnrs-conjecture.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z

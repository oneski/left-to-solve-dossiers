## Summary

The unsolved branch asks for the two-thirds comparison of minimum eigenvalues under the displayed restrictions on the second partition. [#1074405]

## Reduction tree

The solved H1 supplies a two-sided estimate through the intermediate quantity D in the exceptional thin case. H2 retains the remaining shapes and arbitrary positive upper-triangle integer weights. [#2302292] [#2302290]

## Open hypotheses

**arxiv-2610.22151.R1.H2** [#2302291]

```lean
∀ (n : ℕ) (σ τ : Rows n), isPartition σ → isPartition τ → (∃ i : Fin n, 0 < i.val ∧ 0 < σ i) → dominates σ τ → (∀ r : Fin n, τ r = 2 → ∃ k ≠ r, 2 ≤ τ k) → ∀ a : Fin n → Fin n → ℕ, (∀ i j, i < j → 0 < a i j) → (2/3 : ℝ) * minEigenvalue σ (fun i j => (a i j : ℝ)) ≤ minEigenvalue τ (fun i j => (a i j : ℝ))
```

## Useful lemmas

Accepted proof files for [arxiv-2610.22151.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/arxiv-2610.22151.R1.H1.lean). [#2302290]

## Attempts and obstacles

The recorded finite searches found no violation but do not establish the bound. Try a quadratic-form comparison compatible with a dominance step, checking that the factor two thirds is paid only once rather than at every step. [#2302291]

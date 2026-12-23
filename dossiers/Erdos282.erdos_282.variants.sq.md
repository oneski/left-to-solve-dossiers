## Summary

The remaining square-denominator greedy expansion problem excludes a family already handled by a chain criterion. [#2748270]

## Reduction tree

The accepted h1_proved treats sums of reciprocal squares where every successive root is at least the square of its predecessor. H2 concerns the specified rational intervals without any such representation. [#2748270] [#2748262]

## Open hypotheses

**Erdos282.erdos_282.variants.sq.R1.H2** [#2748263]

```lean
∀ x : ℚ, (x : ℝ) ∈ Set.Ico 0 (π ^ 2 / 6 - 1) ∪ Set.Ico 1 (π ^ 2 / 6) → (¬ ∃ L : List ℕ, (∀ n ∈ L, 2 ≤ n) ∧ L.IsChain (fun a b => a ^ 2 ≤ b) ∧ x = (L.map (fun n : ℕ => 1 / (n : ℚ) ^ 2)).sum) → greedyUnitFractionRem {n | IsSquare n} x =ᶠ[atTop] 0
```

## Useful lemmas

Accepted proof files for [Erdos282.erdos_282.variants.sq.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/Erdos282.erdos_282.variants.sq.R1.H1.lean). [#2748262]

## Attempts and obstacles

The failure records constrain fixed rational-function block models and warn that a failed terminal-step inequality can hold at the next step. A proposed induction should track the set of used roots as well as the current remainder. [#2748263]

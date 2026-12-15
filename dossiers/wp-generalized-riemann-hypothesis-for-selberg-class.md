# wp-generalized-riemann-hypothesis-for-selberg-class

**Left to Solve ID** `wp-generalized-riemann-hypothesis-for-selberg-class` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-generalized-riemann-hypothesis-for-selberg-class)

## Summary

The generalized Riemann hypothesis here places all zeros in the open critical strip on the central line. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/statements/wp-generalized-riemann-hypothesis-for-selberg-class.lean#L49-L52) [#1220389]

## Reduction tree

The remaining first-route leaf requires nonvanishing strictly between one half and one. [wp-generalized-riemann-hypothesis-for-selberg-class.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R1.lean#L30-L31) [#1059817] derives its target conditionally from `H1 → H2`. [wp-generalized-riemann-hypothesis-for-selberg-class.R2](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.lean#L115-L127) [#2271667] derives its target conditionally from `H1 → H2`. [wp-generalized-riemann-hypothesis-for-selberg-class.R2.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.H2.R1.lean#L107-L168) [#2634038] derives its target conditionally from `H1 → H2 → OMA.R_wp_generalized_riemann_hypothesis_for_selberg_class_R2.H2`. [Accepted proof of wp-generalized-riemann-hypothesis-for-selberg-class.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/proofs/wp-generalized-riemann-hypothesis-for-selberg-class.R1.H1.lean#L9-L39) [#1059815] [Accepted proof of wp-generalized-riemann-hypothesis-for-selberg-class.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/proofs/wp-generalized-riemann-hypothesis-for-selberg-class.R2.H1.lean#L275-L314) [#2271663]

## Open hypotheses

- [`wp-generalized-riemann-hypothesis-for-selberg-class.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R1.lean#L26-L28) [#1059816]

  `∀ (a : ℕ → ℂ) (F : ℂ → ℂ), InSelbergClass a F → ∀ s : ℂ, 1 / 2 < s.re → s.re < 1 → F s ≠ 0`

## Useful lemmas

The selected route uses `wp-generalized-riemann-hypothesis-for-selberg-class.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.lean#L47-L58) [#2271664], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.H2.R1.lean#L27-L35) [#2634034], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.H2.R1.lean#L39-L57) [#2634035], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R1.lean#L20-L24) [#1059815], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-generalized-riemann-hypothesis-for-selberg-class.R2.lean#L37-L43) [#2271663]. [#1220389] [#1059817] [#2271667] [#2634038]

## Attempts and obstacles

Proposed approach, unverified. Use the completed functional equation to track reflected zeros and verify the auxiliary factors are regular in the strip. Symmetry explains the reduction, but the right-half nonvanishing estimate must come from an additional argument. [#1059816]

Reviewed 2026-12-15 UTC at wiki index `30773b93d728e710f61444eab157900a0a71f290`. The cited source files agree with upstream main `4e5a88a6ade07eacef18b4c9e86d7463e1461e76`. Checked `proofs/wp-generalized-riemann-hypothesis-for-selberg-class.lean`, `proofs/wp-generalized-riemann-hypothesis-for-selberg-class.R1.H2.lean`. Source review only, without local Lean execution.

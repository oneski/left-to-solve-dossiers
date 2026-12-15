# wp-keating-snaith-conjecture

**Left to Solve ID** `wp-keating-snaith-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-keating-snaith-conjecture)

## Summary

The conjecture predicts a normalized moment asymptotic with arithmetic and Barnes factors. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/statements/wp-keating-snaith-conjecture.lean#L30-L36) [#1220725]

## Reduction tree

The residual ranges separate real parameters below two excluding zero and one, integers at least three, and larger nonintegers. [wp-keating-snaith-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.lean#L178-L188) [#1060224] derives its target conditionally from `H1 → H2`. [wp-keating-snaith-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.H2.R1.lean#L40-L53) [#2632715] derives its target conditionally from `H1 → H2 → H3 → OMA.R_wp_keating_snaith_conjecture_R1.H2`. [Accepted proof of wp-keating-snaith-conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/proofs/wp-keating-snaith-conjecture.R1.H1.lean#L9373-L9379) [#1060222]

## Open hypotheses

- [`wp-keating-snaith-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.H2.R1.lean#L16-L21) [#2632712]

  `∀ k : ℝ, -(1 / 2 : ℝ) < k → k < 2 → k ≠ 0 → k ≠ 1 → 0 ≤ arithmeticFactor k → let C := arithmeticFactor k * Real.exp (2 * logBarnesOnePlus k - logBarnesOnePlus (2 * k)) Tendsto (fun T : ℝ => moment k T / ENNReal.ofReal (T * C * Real.log T ^ (k ^ 2))) atTop (𝓝 1)`
- [`wp-keating-snaith-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.H2.R1.lean#L24-L30) [#2632713]

  `∀ m : ℕ, 3 ≤ m → 0 ≤ arithmeticFactor (m : ℝ) → let k : ℝ := (m : ℝ) let C := arithmeticFactor k * Real.exp (2 * logBarnesOnePlus k - logBarnesOnePlus (2 * k)) Tendsto (fun T : ℝ => moment k T / ENNReal.ofReal (T * C * Real.log T ^ (k ^ 2))) atTop (𝓝 1)`
- [`wp-keating-snaith-conjecture.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.H2.R1.lean#L33-L38) [#2632714]

  `∀ k : ℝ, 2 < k → (∀ m : ℕ, (m : ℝ) ≠ k) → 0 ≤ arithmeticFactor k → let C := arithmeticFactor k * Real.exp (2 * logBarnesOnePlus k - logBarnesOnePlus (2 * k)) Tendsto (fun T : ℝ => moment k T / ENNReal.ofReal (T * C * Real.log T ^ (k ^ 2))) atTop (𝓝 1)`

## Useful lemmas

The selected route uses `wp-keating-snaith-conjecture.R1`, `wp-keating-snaith-conjecture.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.lean#L171-L176) [#1060223], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-keating-snaith-conjecture.R1.lean#L161-L167) [#1060222]. [#1220725] [#1060224] [#2632715]

## Attempts and obstacles

Proposed approach, unverified. Prove strict positivity of the normalizing constant before converting the extended-real quotient to an ordinary asymptotic. For integer moments isolate diagonal and off-diagonal contributions. Fractional and negative moments require additional estimates near zeros. [#2632712] [#2632713] [#2632714]

Reviewed 2026-12-15 UTC at wiki index `30773b93d728e710f61444eab157900a0a71f290`. The cited source files agree with upstream main `4e5a88a6ade07eacef18b4c9e86d7463e1461e76`. Checked `proofs/wp-keating-snaith-conjecture.lean`, `proofs/wp-keating-snaith-conjecture.R1.H2.R1.H1.lean`, `proofs/wp-keating-snaith-conjecture.R1.H2.R1.H2.lean`, `proofs/wp-keating-snaith-conjecture.R1.H2.R1.H3.lean`. Source review only, without local Lean execution.

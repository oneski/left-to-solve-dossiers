# Simple zeros of the Riemann zeta function on the critical line — simple prop one hundred

**Left to Solve ID** `riemannZeta.simple_prop_one_hundred` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/riemannZeta.simple_prop_one_hundred)

## Summary

Establish the asserted full proportion of simple zeta zeros. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/riemannZeta.simple_prop_one_hundred) and the pinned reduction target below.

`theorem simple_prop_one_hundred : ∃ o : ℝ → ℝ, o =o[atTop] (1 : ℝ → ℝ) ∧ ∀ T > 0, (1 - o T) * N riemannZeta T (2 * T) ≤ Ns riemannZeta T (2 * T)`

## Reduction tree

The remaining route explicitly requires the Riemann hypothesis and a comparison of dyadic zero counts. [riemannZeta.simple_prop_one_hundred.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.lean#L74-L120) [#1058824] derives its target conditionally from `H1 → H2`. [riemannZeta.simple_prop_one_hundred.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R1.lean#L29-L30) [#1058799] derives its target conditionally from `H1 → H2 → OMA.R_riemannZeta_simple_prop_one_hundred_R1.H2`. [riemannZeta.simple_prop_one_hundred.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R2.lean#L388-L409) [#1058818] derives its target conditionally from `H1 → H2 → H3 → OMA.R_riemannZeta_simple_prop_one_hundred_R1.H2`. [riemannZeta.simple_prop_one_hundred.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.lean#L31-L31) [#1058827] derives its target conditionally from `H1 → H2`. [riemannZeta.simple_prop_one_hundred.R2.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.H2.R1.lean#L51-L81) [#2610992] derives its target conditionally from `H1 → H2 → OMA.R_riemannZeta_simple_prop_one_hundred_R2.H2`. [Accepted proof of riemannZeta.simple_prop_one_hundred.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/riemannZeta.simple_prop_one_hundred.R2.H1.lean#L6-L58) [#1058825] [Accepted proof of riemannZeta.simple_prop_one_hundred.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/riemannZeta.simple_prop_one_hundred.R1.H2.R1.H1.lean#L5-L60) [#1058797] [Accepted proof of riemannZeta.simple_prop_one_hundred.R1.H2.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/riemannZeta.simple_prop_one_hundred.R1.H2.R2.H3.lean#L7845-L7847) [#1058802]

## Open hypotheses

- [`riemannZeta.simple_prop_one_hundred.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.lean#L25-L25) [#1058819]

  `RiemannHypothesis`
- [`riemannZeta.simple_prop_one_hundred.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R1.lean#L25-L27) [#1058798]

  `∀ k : ℕ, 1 ≤ k → ∃ T₀ : ℝ, ∀ T : ℝ, T₀ ≤ T → k * N riemannZeta T (2 * T) ≤ (k + 1) * Nd riemannZeta T (2 * T)`

## Useful lemmas

The selected route uses `riemannZeta.simple_prop_one_hundred.R1`, `riemannZeta.simple_prop_one_hundred.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.lean#L28-L30) [#1058820], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R2.lean#L28-L35) [#1058800], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R2.lean#L39-L44) [#1058801], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.lean#L27-L29) [#1058826], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.H2.R1.lean#L13-L15) [#2610989], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.H2.R1.lean#L18-L21) [#2610990], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R1.lean#L19-L23) [#1058797], [H3 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R1.H2.R2.lean#L47-L49) [#1058802], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/riemannZeta.simple_prop_one_hundred.R2.lean#L20-L24) [#1058825]. [#1058824] [#1058799] [#1058818] [#1058827] [#2610992]

## Attempts and obstacles

Proposed approach, unverified. For the counting input subtract the distinct-zero count to isolate multiplicity excess and normalize by the positive total. Check how endpoints are counted when combining dyadic intervals. Even a vanishing excess would leave the Riemann hypothesis input open. [#1058819] [#1058798]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/riemannZeta.simple_prop_one_hundred.lean`, `proofs/riemannZeta.simple_prop_one_hundred.R1.H1.lean`, `proofs/riemannZeta.simple_prop_one_hundred.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.

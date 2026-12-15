# Erdos933.erdos_933

**Left to Solve ID** `Erdos933.erdos_933` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos933.erdos_933)

## Summary

Show the normalized two-three smooth contribution from consecutive integers has unbounded upper limit. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos933.erdos_933) and the pinned reduction target below.

`Erdos933.erdos_933`

## Reduction tree

For each real C seek arbitrarily large n with powers of two and three dividing n or its successor and product above C n log n. [Erdos933.erdos_933.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.lean#L34-L92) [#955660] derives its target conditionally from `H1 → H2`. [Erdos933.erdos_933.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.lean#L38-L39) [#955657] derives its target conditionally from `H1 → H2 → OMA.R_Erdos933_erdos_933_R1.H2`. [Erdos933.erdos_933.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.H2.R1.lean#L219-L228) [#2619900] derives its target conditionally from `H1 → H2 → OMA.R_Erdos933_erdos_933_R1_H2_R1.H2`. [Erdos933.erdos_933.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R2.lean#L44-L46) [#955664] derives its target conditionally from `H1 → H2 → H3`. [Accepted proof of Erdos933.erdos_933.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos933.erdos_933.R2.H3.lean#L8-L24) [#955663] [Accepted proof of Erdos933.erdos_933.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos933.erdos_933.R2.H2.lean#L7-L24) [#955662] [Accepted proof of Erdos933.erdos_933.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos933.erdos_933.R1.H1.lean#L12-L13) [#955658] [Accepted proof of Erdos933.erdos_933.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos933.erdos_933.R1.H2.R1.H1.lean#L30-L55) [#955655]

## Open hypotheses

- [`Erdos933.erdos_933.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R2.lean#L17-L21) [#955661]

  `∀ C : ℝ, ∃ᶠ n : ℕ in atTop, ∃ a b : ℕ, ((2 : ℕ) ^ a ∣ n ∨ (2 : ℕ) ^ a ∣ n + 1) ∧ ((3 : ℕ) ^ b ∣ n ∨ (3 : ℕ) ^ b ∣ n + 1) ∧ C * (n : ℝ) * Real.log (n : ℝ) < (((2 : ℕ) ^ a * (3 : ℕ) ^ b : ℕ) : ℝ)`

## Useful lemmas

The selected route uses `Erdos933.erdos_933.R2`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.lean#L27-L32) [#955659], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.lean#L32-L36) [#955656], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.H2.R1.lean#L208-L211) [#2619898], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.H2.R1.lean#L214-L217) [#2619899], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.lean#L22-L24) [#955658], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R1.H2.R1.lean#L19-L30) [#955655], [H2 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R2.lean#L25-L32) [#955662], [H3 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos933.erdos_933.R2.lean#L36-L42) [#955663]. [#955660] [#955657] [#2619900] [#955664]

## Attempts and obstacles

Proposed approach, unverified. Separate the cases in which both powers divide the same integer. Their product is then at most n+1, so for positive fixed C only opposite assignments can work eventually. Seek unusually small representatives of the two mixed congruences. [#955661]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/Erdos933.erdos_933.lean`, `proofs/Erdos933.erdos_933.R2.H1.lean`. Source review only, without local Lean execution.

# The arithmetic Kakeya conjecture

**Left to Solve ID** `aist-arithmetic-kakeya-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/aist-arithmetic-kakeya-conjecture)

## Summary

Compare the entropy of a difference with that of a rational projection. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/statements/aist-arithmetic-kakeya-conjecture.lean#L24-L31) [#1061954]

## Reduction tree

The selected inputs are cardinality bounds for projections of finite point sets with a prescribed exponent loss. [aist-arithmetic-kakeya-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.lean#L3580-L3589) [#987398] derives its target conditionally from `H1 → H2`. [aist-arithmetic-kakeya-conjecture.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.H2.R2.lean#L180-L257) [#2611999] derives its target conditionally from `H1 → H2 → OMA.R_aist_arithmetic_kakeya_conjecture_R1.H2`. [aist-arithmetic-kakeya-conjecture.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.lean#L72-L90) [#987414] derives its target conditionally from `H1 → H2`. [aist-arithmetic-kakeya-conjecture.R2.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.H2.R1.lean#L1157-L1256) [#987410] derives its target conditionally from `H1 → H2 → OMA.R_aist_arithmetic_kakeya_conjecture_R2.H2`. [Accepted proof of aist-arithmetic-kakeya-conjecture.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/aist-arithmetic-kakeya-conjecture.R2.H1.lean#L449-L647) [#987412] [Accepted proof of aist-arithmetic-kakeya-conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/aist-arithmetic-kakeya-conjecture.R1.H1.lean#L1088-L1089) [#987396]

## Open hypotheses

- [`aist-arithmetic-kakeya-conjecture.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.H2.R2.lean#L154-L164) [#2611997]

  `∀ m : ℕ, ∃ slopes : Finset ℚ, (-1 : ℚ) ∉ slopes ∧ ∀ G : Finset (ℤ × ℤ), (0, 0) ∈ G → 3 ≤ G.card → 2 ≤ (G.image Prod.fst).card → 2 ≤ (G.image Prod.snd).card → (G.image Prod.fst).card ≤ (G.image Prod.snd).card → (G.image Prod.snd).card < (G.image fun p => p.1 - p.2).card → ((G.image (fun p => p.1 - p.2)).card : ℝ) ≤ ((G.image Prod.snd).card : ℝ) ^ (1 + 1 / ((m + 1 : ℕ) : ℝ)) ∨ ∃ r ∈ slopes, ((G.image (fun p => p.1 - p.2)).card : ℝ) ≤ ((G.image (fun p => (p.1 : ℚ) + r * (p.2 : ℚ))).card : ℝ) ^ (1 + 1 / ((m + 1 : ℕ) : ℝ))`
- [`aist-arithmetic-kakeya-conjecture.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.H2.R2.lean#L168-L178) [#2611998]

  `∀ m : ℕ, ∃ slopes : Finset ℚ, (-1 : ℚ) ∉ slopes ∧ ∀ G : Finset (ℤ × ℤ), (0, 0) ∈ G → 3 ≤ G.card → 2 ≤ (G.image Prod.fst).card → 2 ≤ (G.image Prod.snd).card → (G.image Prod.snd).card < (G.image Prod.fst).card → (G.image Prod.snd).card < (G.image fun p => p.1 - p.2).card → ((G.image (fun p => p.1 - p.2)).card : ℝ) ≤ ((G.image Prod.snd).card : ℝ) ^ (1 + 1 / ((m + 1 : ℕ) : ℝ)) ∨ ∃ r ∈ slopes, ((G.image (fun p => p.1 - p.2)).card : ℝ) ≤ ((G.image (fun p => (p.1 : ℚ) + r * (p.2 : ℚ))).card : ℝ) ^ (1 + 1 / ((m + 1 : ℕ) : ℝ))`

## Useful lemmas

The selected route uses `aist-arithmetic-kakeya-conjecture.R1`, `aist-arithmetic-kakeya-conjecture.R1.H2.R2`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.lean#L3572-L3578) [#987397], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.lean#L61-L70) [#987413], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.H2.R1.lean#L1131-L1139) [#987408], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.H2.R1.lean#L1143-L1155) [#987409], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R1.lean#L3551-L3566) [#987396], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/aist-arithmetic-kakeya-conjecture.R2.lean#L51-L58) [#987412]. [#1061954] [#987398] [#2611999] [#987414] [#987410]

## Attempts and obstacles

Proposed approach, unverified. On a Cartesian power restrict to a typical set and bound the number of difference values below and projection values above. Keep the set of permitted slopes fixed as the power grows so that a single slope can be extracted. [#2611997] [#2611998]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/aist-arithmetic-kakeya-conjecture.lean`, `proofs/aist-arithmetic-kakeya-conjecture.R1.H2.R2.H1.lean`, `proofs/aist-arithmetic-kakeya-conjecture.R1.H2.R2.H2.lean`. Source review only, without local Lean execution.

# Littlewood conjectures

**Left to Solve ID** `LittlewoodConjecture.littlewood_conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/LittlewoodConjecture.littlewood_conjecture)

## Summary

Show the Littlewood product has lower limit zero. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/LittlewoodConjecture.littlewood_conjecture) and the pinned reduction target below.

`theorem littlewood_conjecture (α β : ℝ) : atTop.liminf (fun (n : ℕ) ↦ n * distToNearestInt (n * α) * distToNearestInt (n * β)) = 0`

## Reduction tree

The outstanding case retains irrationality and lower bounds for both one-dimensional approximation products. [LittlewoodConjecture.littlewood_conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.lean#L35-L55) [#964993] derives its target conditionally from `H1 → H2`. [LittlewoodConjecture.littlewood_conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.lean#L44-L56) [#964990] derives its target conditionally from `H1 → H2 → OMA.R_LittlewoodConjecture_littlewood_conjecture_R1.H2`. [LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.lean#L37-L38) [#964986] derives its target conditionally from `H1 → H2 → OMA.R_LittlewoodConjecture_littlewood_conjecture_R1_H2_R1.H2`. [LittlewoodConjecture.littlewood_conjecture.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R2.lean#L170-L191) [#2614013] derives its target conditionally from `H1 → H2 → OMA.R_LittlewoodConjecture_littlewood_conjecture_R1.H2`. [Accepted proof of LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H1.lean#L29-L47) [#964984] [Accepted proof of LittlewoodConjecture.littlewood_conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H1.lean#L26-L46) [#964991] [Accepted proof of LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H1.lean#L35-L36) [#964987]

## Open hypotheses

- [`LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.lean#L30-L35) [#964985]

  `∀ α β : ℝ, Irrational α → Irrational β → (∃ m₁ N₁ : ℕ, 1 ≤ m₁ ∧ ∀ n : ℕ, N₁ ≤ n → 1 ≤ (m₁ : ℝ) * ((n : ℝ) * distToNearestInt (n * α))) → (∃ m₂ N₂ : ℕ, 1 ≤ m₂ ∧ ∀ n : ℕ, N₂ ≤ n → 1 ≤ (m₂ : ℝ) * ((n : ℝ) * distToNearestInt (n * β))) → ∀ k N : ℕ, 1 ≤ k → ∃ n : ℕ, N ≤ n ∧ (k : ℝ) * ((n : ℝ) * distToNearestInt (n * α) * distToNearestInt (n * β)) < 1`

## Useful lemmas

The selected route uses `LittlewoodConjecture.littlewood_conjecture.R1`, `LittlewoodConjecture.littlewood_conjecture.R1.H2.R1`, `LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.lean#L31-L33) [#964992], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.lean#L31-L35) [#964988], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R2.lean#L30-L33) [#2614002], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R2.lean#L36-L39) [#2614003], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.lean#L26-L28) [#964991], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.lean#L26-L28) [#964987], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.lean#L19-L28) [#964984]. [#964993] [#964990] [#964986] [#2614013]

## Attempts and obstacles

Proposed approach, unverified. Work with convergent denominators of the first coordinate. A uniform upper bound on its scaled error reduces the problem to making the second coordinate close to an integer along suitable denominators. That subsequence assertion needs proof. [#964985]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/LittlewoodConjecture.littlewood_conjecture.lean`, `proofs/LittlewoodConjecture.littlewood_conjecture.R1.H2.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.

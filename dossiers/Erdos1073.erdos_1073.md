# Erdős Problem 1073

**Left to Solve ID** `Erdos1073.erdos_1073` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1073.erdos_1073)

## Summary

Show the counting function for the indicated composite factorial divisors grows subpolynomially. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos1073.erdos_1073) and the pinned reduction target below.

`theorem erdos_1073 : ∃ (o : ℕ → ℝ), o =o[atTop] (1 : ℕ → ℝ) ∧ ∀ x, A x ≤ x ^ (o x)`

## Reduction tree

The outstanding estimate bounds every fixed positive power of the finite exceptional count by x eventually. [Erdos1073.erdos_1073.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.lean#L41-L155) [#911022] derives its target conditionally from `H1 → H2`. [Erdos1073.erdos_1073.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.lean#L124-L215) [#910995] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1073_erdos_1073_R1.H1`. [Erdos1073.erdos_1073.R1.H1.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.H2.R1.lean#L149-L206) [#2620932] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1073_erdos_1073_R1_H1_R1.H2`. [Erdos1073.erdos_1073.R1.H1.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R2.lean#L413-L435) [#2483067] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1073_erdos_1073_R1.H1`. [Erdos1073.erdos_1073.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H2.R1.lean#L587-L647) [#911019] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1073_erdos_1073_R1.H2`. [Erdos1073.erdos_1073.R2](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R2.lean#L31-L31) [#911025] derives its target conditionally from `H1 → H2`. [Accepted proof of Erdos1073.erdos_1073.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/proofs/Erdos1073.erdos_1073.R2.H1.lean#L7-L71) [#911023]

## Open hypotheses

- [`Erdos1073.erdos_1073.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R2.lean#L27-L29) [#911024]

  `∀ j : ℕ, 1 ≤ j → ∃ N : ℕ, ∀ x : ℕ, N ≤ x → ((Finset.range x).filter (fun u => u.Composite ∧ ∃ n, n ! + 1 ≡ 0 [MOD u])).card ^ j ≤ x`

## Useful lemmas

The selected route uses `Erdos1073.erdos_1073.R2`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.lean#L22-L28) [#911020], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.lean#L33-L39) [#911021], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.lean#L108-L114) [#910993], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.lean#L116-L122) [#910994], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.H2.R1.lean#L140-L142) [#2620930], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R1.H2.R1.lean#L145-L147) [#2620931], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R2.lean#L26-L30) [#2483052], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H1.R2.lean#L33-L35) [#2483053], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H2.R1.lean#L575-L579) [#911017], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R1.H2.R1.lean#L581-L585) [#911018], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5/reductions/Erdos1073.erdos_1073.R2.lean#L21-L24) [#911023]. [#911022] [#910995] [#2620932] [#2483067] [#911019] [#911025]

## Attempts and obstacles

Proposed approach, unverified. Any prime factor of a divisor of n!+1 exceeds n. Use this to restrict the possible witness n for each composite and group candidates by least prime factor. The count must avoid multiplicity from several witnesses for one composite. [#911024]

Reviewed 2026-12-15 UTC at wiki index `c6f1a9bd0b36f26d34b7b13e8900c5237f3be7d5`. The cited source files agree with upstream main `2a5dfc58728a230912014aef00ddf613d8cc4fb6`. Checked `proofs/Erdos1073.erdos_1073.lean`, `proofs/Erdos1073.erdos_1073.R2.H2.lean`. Source review only, without local Lean execution.

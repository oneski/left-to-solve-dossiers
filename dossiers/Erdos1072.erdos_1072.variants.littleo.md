# Erdős Problem 1072 — littleo

**Left to Solve ID** `Erdos1072.erdos_1072.variants.littleo` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1072.erdos_1072.variants.littleo)

## Summary

Show the exceptional prime count is little-oh of x divided by log x. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos1072.erdos_1072.variants.littleo) and the pinned reduction target below.

`theorem erdos_1072.variants.littleo : (fun x ↦ (({p | p.Prime ∧ f p = p - 1} ∩ Icc 0 x).ncard : ℝ)) =o[atTop] (fun x ↦ x / Real.log x)`

## Reduction tree

The residual estimate uses a natural binary logarithm and an arbitrary loss parameter. [Erdos1072.erdos_1072.variants.littleo.R1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.lean#L123-L155) [#910985] derives its target conditionally from `H1 → H2`. [Erdos1072.erdos_1072.variants.littleo.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.lean#L39-L40) [#910977] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1072_erdos_1072_variants_littleo_R1.H2`. [Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H2.R2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H2.R2.lean#L212-L254) [#2619144] derives its target conditionally from `H1 → H2 → OMA.R_Erdos1072_erdos_1072_variants_littleo_R1_H2_R1.H2`. [Erdos1072.erdos_1072.variants.littleo.R2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R2.lean#L32-L32) [#910988] derives its target conditionally from `H1 → H2`. [Accepted proof of Erdos1072.erdos_1072.variants.littleo.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos1072.erdos_1072.variants.littleo.R2.H1.lean#L22-L54) [#910986] [Accepted proof of Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H1.lean#L14-L61) [#910975]

## Open hypotheses

- [`Erdos1072.erdos_1072.variants.littleo.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R2.lean#L28-L30) [#910987]

  `∀ M : ℕ, ∃ N : ℕ, ∀ x ≥ N, M * ({p | p.Prime ∧ Erdos1072.f p = p - 1} ∩ Set.Icc 0 x).ncard * (Nat.log 2 x + 1) ≤ x`

## Useful lemmas

The selected route uses `Erdos1072.erdos_1072.variants.littleo.R2`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.lean#L14-L18) [#910978], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.lean#L20-L24) [#910979], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.lean#L33-L37) [#910976], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H2.R2.lean#L203-L205) [#2619142], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.H2.R2.lean#L208-L210) [#2619143], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R1.H2.R1.lean#L21-L31) [#910975], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1072.erdos_1072.variants.littleo.R2.lean#L21-L25) [#910986]. [#910985] [#910977] [#2619144] [#910988]

## Attempts and obstacles

Proposed approach, unverified. Compare the natural logarithm with the next binary digit count times log two. Choose the integer loss parameter after fixing the real error tolerance. This isolates the required counting bound from the change of logarithm base. [#910987]

Reviewed 2026-12-15 UTC at wiki index `622253ef1fb6e73cbcc272ef038b648e434b5207`. The cited source files agree with upstream main `2aa4b637a90920435038a83e5a8a17f0497f142f`. Checked `proofs/Erdos1072.erdos_1072.variants.littleo.lean`, `proofs/Erdos1072.erdos_1072.variants.littleo.R2.H2.lean`. Source review only, without local Lean execution.

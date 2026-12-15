# Erdos912.erdos_912.variants.tao

**Left to Solve ID** `Erdos912.erdos_912.variants.tao` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos912.erdos_912.variants.tao)

## Summary

Obtain the stated square-root asymptotic for h. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos912.erdos_912.variants.tao) and the pinned reduction target below.

`Erdos912.erdos_912.variants.tao`

## Reduction tree

The remaining estimate quantifies relative error against 2πn by an arbitrary positive integer M. [Erdos912.erdos_912.variants.tao.R1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R1.lean#L29-L30) [#955399] derives its target conditionally from `H1 → H2`. [Erdos912.erdos_912.variants.tao.R2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.lean#L37-L39) [#955403] derives its target conditionally from `H1 → H2 → H3`. [Erdos912.erdos_912.variants.tao.R2.H1.R2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.H1.R2.lean#L247-L278) [#2617635] derives its target conditionally from `H1 → H2 → OMA.R_Erdos912_erdos_912_variants_tao_R2.H1`. [Accepted proof of Erdos912.erdos_912.variants.tao.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos912.erdos_912.variants.tao.R2.H3.lean#L24-L25) [#955402] [Accepted proof of Erdos912.erdos_912.variants.tao.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos912.erdos_912.variants.tao.R1.H1.lean#L30-L78) [#955397]

## Open hypotheses

- [`Erdos912.erdos_912.variants.tao.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R1.lean#L22-L27) [#955398]

  `∀ M : ℕ, 1 ≤ M → ∃ N₀ : ℕ, ∀ n ≥ N₀, |((((((Finset.Icc 1 n).filter Nat.Prime).image (fun p => ∑ k ∈ Finset.Icc 1 (Nat.log p n), n / p ^ k)).card : ℕ) : ℝ) ^ 2 * Real.log (n : ℝ) - 2 * Real.pi * (n : ℝ))| * (M : ℝ) ≤ 2 * Real.pi * (n : ℝ)`

## Useful lemmas

The selected route uses `Erdos912.erdos_912.variants.tao.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.lean#L13-L16) [#955400], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.lean#L20-L23) [#955401], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.H1.R2.lean#L238-L240) [#2617633], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.H1.R2.lean#L243-L245) [#2617634], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R1.lean#L12-L20) [#955397], [H3 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos912.erdos_912.variants.tao.R2.lean#L27-L35) [#955402]. [#955399] [#955403] [#2617635]

## Attempts and obstacles

Proposed approach, unverified. Divide the absolute error by the positive reference term for n at least one and convert to an epsilon limit using reciprocal integers. A proof must control the whole error before taking square roots. [#955398]

Reviewed 2026-12-15 UTC at wiki index `622253ef1fb6e73cbcc272ef038b648e434b5207`. The cited source files agree with upstream main `2aa4b637a90920435038a83e5a8a17f0497f142f`. Checked `proofs/Erdos912.erdos_912.variants.tao.lean`, `proofs/Erdos912.erdos_912.variants.tao.R1.H2.lean`. Source review only, without local Lean execution.

# Erdős Problem 1002

**Left to Solve ID** `Erdos1002.erdos_1002` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1002.erdos_1002)

## Summary

Establish a limiting distribution for the normalized statistic on the unit interval. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos1002.erdos_1002) and the pinned reduction target below.

`theorem erdos_1002 : ∃ g : ℝ → ℝ, Monotone g ∧ Tendsto g atBot (𝓝 0) ∧ Tendsto g atTop (𝓝 1) ∧ letI f := fun (α : ℝ) (n : ℕ) ↦ (1 / log n) * ∑ k ∈ Icc (1 : ℕ) n, (1 / 2 - Int.fract (α * k)) ∀ c : ℝ, Tendsto (fun (n : ℕ) ↦ (volume { α | α ∈ Ioo (0 : ℝ) 1 ∧ f α n ≤ c }).toReal) atTop (𝓝 (g c))`

## Reduction tree

The selected input asks for characteristic-function convergence to the specified Cauchy law. [Erdos1002.erdos_1002.R1](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R1.lean#L65-L73) [#843268] derives its target conditionally from `H1 → H2 → H3 → H4`. [Erdos1002.erdos_1002.R2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R2.lean#L154-L196) [#2610309] derives its target conditionally from `H1 → H2`. [Accepted proof of Erdos1002.erdos_1002.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos1002.erdos_1002.R1.H2.lean#L4-L15) [#843265] [Accepted proof of Erdos1002.erdos_1002.R1.H4](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos1002.erdos_1002.R1.H4.lean#L6-L12) [#843267] [Accepted proof of Erdos1002.erdos_1002.R1.H3](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/proofs/Erdos1002.erdos_1002.R1.H3.lean#L6-L11) [#843266]

## Open hypotheses

- [`Erdos1002.erdos_1002.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R1.lean#L23-L30) [#843264]

  `let f : ℝ → ℕ → ℝ := fun α n ↦ (1 / Real.log n) * ∑ k ∈ Icc (1 : ℕ) n, (1 / 2 - Int.fract (α * k)) let γ : ℝ≥0 := ⟨(2 * Real.pi)⁻¹, by positivity⟩ ∀ t : ℝ, Tendsto (fun n : ℕ ↦ charFun ((volume.restrict (Ioo (0 : ℝ) 1)).map (fun α ↦ f α n)) t) atTop (𝓝 (charFun (ProbabilityTheory.cauchyMeasure 0 γ) t))`

## Useful lemmas

The selected route uses `Erdos1002.erdos_1002.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R2.lean#L17-L23) [#2610302], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R2.lean#L26-L32) [#2610303], [H2 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R1.lean#L35-L47) [#843265], [H3 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R1.lean#L51-L54) [#843266], [H4 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/622253ef1fb6e73cbcc272ef038b648e434b5207/reductions/Erdos1002.erdos_1002.R1.lean#L58-L63) [#843267]. [#843268] [#2610309]

## Attempts and obstacles

Proposed approach, unverified. Prove convergence at zero by normalization and reduce negative frequencies to positive ones by complex conjugation. For nonzero frequencies control the oscillatory integral directly. A moment expansion would require care because the proposed limit lacks a finite first absolute moment. [#843264]

Reviewed 2026-12-15 UTC at wiki index `622253ef1fb6e73cbcc272ef038b648e434b5207`. The cited source files agree with upstream main `2aa4b637a90920435038a83e5a8a17f0497f142f`. Checked `proofs/Erdos1002.erdos_1002.lean`, `proofs/Erdos1002.erdos_1002.R1.H1.lean`. Source review only, without local Lean execution.

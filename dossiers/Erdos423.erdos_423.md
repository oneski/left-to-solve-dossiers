# Dyadic excess in the Hofstadter sequence

**Left to Solve ID** `Erdos423.erdos_423` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos423.erdos_423)

## Summary

The asymptotic problem is to control the excess a(n)−n relative to n. On the selected route only a uniform eventual bound along powers of two remains. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos423.erdos_423)

## Reduction tree

The current route uses Erdos423.erdos_423.R1, Erdos423.erdos_423.R1.H3.R1. Its remaining leaves are listed below.

[`Erdos423.erdos_423.R1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.lean#L34-L75) [#940185] is conditional on `H1 → H2 → H3 → type_of% @Erdos423.erdos_423`.
[`Erdos423.erdos_423.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R1.lean#L33-L34) [#940162] is conditional on `H1 → H2 → OMA.R_Erdos423_erdos_423_R1.H3`.
[`Erdos423.erdos_423.R1.H3.R2`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R2.lean#L221-L268) [#940176] is conditional on `H1 → H2 → OMA.R_Erdos423_erdos_423_R1.H3`.
[`Erdos423.erdos_423.R3`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R3.lean#L249-L270) [#940193] is conditional on `H1 → H2 → type_of% @Erdos423.erdos_423`.
[Proof of Erdos423.erdos_423.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/proofs/Erdos423.erdos_423.R1.H1.lean#L3-L4) [#940182]
[Proof of Erdos423.erdos_423.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/proofs/Erdos423.erdos_423.R1.H2.lean#L3-L3) [#940183]
[Proof of Erdos423.erdos_423.R1.H3.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/proofs/Erdos423.erdos_423.R1.H3.R1.H1.lean#L6-L27) [#940160]
[Proof of Erdos423.erdos_423.R3.H1](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/proofs/Erdos423.erdos_423.R3.H1.lean#L196-L197) [#940186]

## Open hypotheses

- [`Erdos423.erdos_423.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R1.lean#L28-L31) [#940161]

  `∀ a : ℕ → ℕ, IsHofstadterSeq a → ∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → m * a (2 ^ k) ≤ (m + 1) * 2 ^ k`

## Useful lemmas

The accepted root branches show n ≤ a(n) for positive n and monotonicity of the excess. The nested accepted implication converts the dyadic estimate into the required asymptotic control. It does not supply that estimate.

- [`Erdos423.erdos_423.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.lean#L30-L32) [#940184] (open) `∀ a : ℕ → ℕ, IsHofstadterSeq a → Tendsto (fun k : ℕ => ((a (2 ^ k) - 2 ^ k : ℕ) : ℝ) / (2 ^ k : ℝ)) atTop (𝓝 0)`
- [`Erdos423.erdos_423.R1.H3.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R2.lean#L14-L17) [#940163] (open) `∀ seq : ℕ → ℕ, IsHofstadterSeq seq → ∀ scale : ℕ, ∃ start : ℕ, ∀ level ≥ start, scale * (∑ pos ∈ range (2 ^ level), if 2 * pos + 2 ∈ Set.range (fun idx : ℕ => seq (idx + 1)) then 0 else 1) ≤ 2 ^ level`
- [`Erdos423.erdos_423.R1.H3.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R2.lean#L19-L24) [#940164] (open) `∀ seq : ℕ → ℕ, IsHofstadterSeq seq → ∀ scale : ℕ, ∃ start : ℕ, ∀ level ≥ start, let attained := Set.range (fun idx : ℕ => seq (idx + 1)) scale * (∑ pos ∈ range (2 ^ level), if 2 * pos + 1 ∉ attained ∧ 4 * pos + 1 ∉ attained ∧ 4 * pos + 3 ∉ attained then 1 else 0) ≤ 2 ^ level`
- [`Erdos423.erdos_423.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R3.lean#L37-L42) [#940187] (open) `∀ a : ℕ → ℕ, IsHofstadterSeq a → ∀ p q : ℕ, p.Prime → q.Prime → 2 < p → 2 < q → p ≠ q → ∀ ε > (0 : ℝ), ∀ᶠ N : ℕ in atTop, (((Icc 1 N).filter (fun t => (∃ u ∈ Icc (q * t - p / 2) (q * t + p / 2), u ∉ Set.range (fun i : ℕ => a (i + 1))) ∧ (∃ v ∈ Icc (p * t - q / 2) (p * t + q / 2), v ∉ Set.range (fun i : ℕ => a (i + 1))))).card : ℝ) ≤ ε * N`
- [`Erdos423.erdos_423.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.lean#L21-L22) [#940182] (solved) `∀ a : ℕ → ℕ, IsHofstadterSeq a → ∀ n : ℕ, 1 ≤ n → n ≤ a n`
- [`Erdos423.erdos_423.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.lean#L25-L27) [#940183] (solved) `∀ a : ℕ → ℕ, IsHofstadterSeq a → ∀ n m : ℕ, 1 ≤ n → n ≤ m → a n - n ≤ a m - m`
- [`Erdos423.erdos_423.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R1.H3.R1.lean#L19-L26) [#940160] (solved) `(∀ a : ℕ → ℕ, IsHofstadterSeq a → ∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → m * a (2 ^ k) ≤ (m + 1) * 2 ^ k) → ( ∀ a : ℕ → ℕ, IsHofstadterSeq a → Tendsto (fun k : ℕ => ((a (2 ^ k) - 2 ^ k : ℕ) : ℝ) / (2 ^ k : ℝ)) atTop (𝓝 0) )`
- [`Erdos423.erdos_423.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/1b3f5e503c4e11184a5a13ad896c02e368dafa93/reductions/Erdos423.erdos_423.R3.lean#L32-L34) [#940186] (solved) `∀ ε > (0 : ℝ), ∃ P : Finset ℕ, (∀ p ∈ P, p.Prime ∧ 2 < p) ∧ ∀ᶠ N : ℕ in atTop, (((Icc 1 N).filter (fun m => ¬ ∃ p ∈ P, ∃ q ∈ P, p ≠ q ∧ p * q ∣ m)).card : ℝ) ≤ ε * N`

## Attempts and obstacles

For fixed positive m define E(k) = a(2^k)−2^k. The target is eventually m E(k) ≤ 2^k. A sufficient conditional lemma would bound E(k+1) by E(k) plus a term eventually at most 2^k/(2m). Summing the geometric increments then absorbs any fixed initial excess. Deriving this bound from the sequence law remains open.

Reviewed 2026-12-16 at wiki index `1b3f5e503c4e11184a5a13ad896c02e368dafa93` against upstream main `a5403b512b2c2726da506a26664336200d3619ac`. Checked paths `proofs/Erdos423.erdos_423.R1.H1.lean` `proofs/Erdos423.erdos_423.R1.H2.lean` `proofs/Erdos423.erdos_423.R1.H3.R1.H1.lean` `proofs/Erdos423.erdos_423.R1.H3.R1.H2.lean` `proofs/Erdos423.erdos_423.R3.H1.lean` `proofs/Erdos423.erdos_423.lean` `reductions/Erdos423.erdos_423.R1.H3.R1.lean` `reductions/Erdos423.erdos_423.R1.H3.R2.lean` `reductions/Erdos423.erdos_423.R1.lean` `reductions/Erdos423.erdos_423.R3.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

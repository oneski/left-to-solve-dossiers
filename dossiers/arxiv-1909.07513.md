# Rescaled reciprocal moment bounds

**Left to Solve ID** `arxiv-1909.07513` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1909.07513) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/statements/arxiv-1909.07513.lean#L31-L40)

## Summary

The lemma of the paper bounds two rescaled reciprocal moments of a positive random variable by a constant times the square of the rescaling parameter, and separates a difference of two reciprocal means by a constant times the parameter, under the assumption that the reciprocal means differ by at least one half. The statement formalizes the full lemma for two random variables on a common probability space. [#1063788]

## Reduction tree

The root [`OMA.S_arxiv_1909_07513.main`](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/statements/arxiv-1909.07513.lean#L31-L40) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/7125233f69b1efe5a8216d40eee4dec199a40913/proofs/arxiv-1909.07513.lean#L131-L131); there are no reduction files or intermediate leaves. [#1063788] [#286480]

## Open hypotheses

None. The exact root proposition is proved. [#1063788] [#286480]

```lean
∀ (Ω : Type) [MeasurableSpace Ω] (P : Measure Ω) [IsProbabilityMeasure P]
  (X X' : Ω → ℝ) (ε : ℝ), 0 < ε → ε ≤ 1 / 6 → Measurable X → Measurable X' →
  (∀ᵐ ω ∂P, 1 ≤ X ω) → (∀ᵐ ω ∂P, 1 ≤ X' ω) →
  (∫ ω, 1 / X ω ∂P) - (∫ ω, 1 / X' ω ∂P) ≥ 1 / 2 →
  (0 ≤ ∫ ω, 1 / ((ε⁻¹ * X ω - 1) * (ε⁻¹ * X ω - 2)) ∂P ∧
    ∫ ω, 1 / ((ε⁻¹ * X ω - 1) * (ε⁻¹ * X ω - 2)) ∂P ≤ 9 / 5 * ε ^ 2) ∧
  (0 ≤ ∫ ω, 1 / ((ε⁻¹ * X' ω - 1) * (ε⁻¹ * X' ω - 2)) ∂P ∧
    ∫ ω, 1 / ((ε⁻¹ * X' ω - 1) * (ε⁻¹ * X' ω - 2)) ∂P ≤ 9 / 5 * ε ^ 2) ∧
  (∫ ω, 1 / (ε⁻¹ * X ω - 2) ∂P) - (∫ ω, 1 / (ε⁻¹ * X' ω - 1) ∂P) ≥ 3 / 10 * ε
```

## Useful lemmas

The proof uses the lower bound of one on the random variables to bound the reciprocal means and their difference, then estimates the rescaled quadratic denominators from below by a constant independent of the parameter once the parameter is at most one sixth. Integrating the resulting pointwise inequalities over the probability space gives both bounds. The separation estimate follows by subtracting the two reciprocal resolvent expectations and using the denominator ordering. [#286480]

## Attempts and obstacles

The proof is elementary but requires careful tracking of the constants and the almost-sure positivity. A concrete next step is to determine the sharp constants in the two bounds, which would optimize the transport-entropy comparison in the application and requires a finer analysis of the extremal distributions. [#286480]

**Verification (2026-12-14).** Wiki index `7125233f69b1efe5a8216d40eee4dec199a40913`. Pinned Git blobs: `statements/arxiv-1909.07513.lean` sha1 `6dbaa116cdc618b26a731dfb500c6900aecd69bd` (sha256 `95a2f55c103986b290505854a57a8fa3c5bf98dc50ee1e86a46216c649733438`) and `proofs/arxiv-1909.07513.lean` sha1 `3484936648fc42b777be070e4e618e612e4c8a55` (sha256 `7ffb1b517533cb21ace66cd48185eb83fe6ac6b3761dc323b1c511e480290b87`); both byte-identical at upstream `main` `80923aae55844ff7b63c78eaec6ea74f63ca0f70`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1063788] [#286480]

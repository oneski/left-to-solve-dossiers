# Montgomery's GUE pair correlation conjecture for zeta zeros

**Left to Solve ID** `MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture`

Prove the GUE pair-correlation limits for normalized zeta-zero gaps, assuming the Riemann hypothesis. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean#L114) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture)

## Reduction and accepted work

The accepted nested H1 gives a pair-count monotonicity inequality and integral subtraction and interval bounds. It does not prove either remaining asymptotic. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.lean) → [R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H1.R1.lean).

Accepted inputs: [MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/proofs/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H1.R1.H1.lean).

## Remaining Lean goal

- `MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H1.R1.H2` · [pinned declaration 933981](https://wiki.lefttosolve.com/api/decl/933981).

```lean
RiemannHypothesis → ∀ q : ℚ, 0 < q → q < 1 → Filter.Tendsto (fun T : ℝ ↦ (MontgomeryPairCorrelationConjecture.zetaPairCorrelationCount T (q : ℝ) 1 : ℝ) / ((T / (2 * Real.pi)) * Real.log T)) Filter.atTop (nhds (∫ u in (q : ℝ)..(1 : ℝ), MontgomeryPairCorrelationConjecture.guePairKernel u))
```
- `MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H2` · [pinned declaration 933997](https://wiki.lefttosolve.com/api/decl/933997).

```lean
RiemannHypothesis → ∀ (q₁ q₂ : ℚ), 1 ≤ q₁ → q₁ < q₂ → Filter.Tendsto (fun T : ℝ ↦ (MontgomeryPairCorrelationConjecture.zetaPairCorrelationCount T (q₁ : ℝ) (q₂ : ℝ) : ℝ) / ((T / (2 * Real.pi)) * Real.log T)) Filter.atTop (nhds (∫ u in (q₁ : ℝ)..(q₂ : ℝ), MontgomeryPairCorrelationConjecture.guePairKernel u))
```

## Proof lead

Develop rational-interval pair-count asymptotics for the exact zetaPairCorrelationCount. H1.H2 reaches intervals ending at 1; H2 handles rational endpoints at least 1. A Fourier-support restricted correlation theorem needs an additional bridge before it gives these sharp interval counts. This is an unverified research lead; no new computation or Lean check was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier and an open problem. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.lean`, `proofs/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H1.R1.H2.lean`, `proofs/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.R1.H2.lean`. The complete upstream proof-tree listing was checked for those exact paths; leaf statements use the pinned wiki declaration records rather than downloaded full sources. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture)

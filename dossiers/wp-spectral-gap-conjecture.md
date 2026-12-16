# wp-spectral-gap-conjecture

**Left to Solve ID** `wp-spectral-gap-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-spectral-gap-conjecture)

## Summary

The target is almost-sure spectral gap for Haar-random tuples in SU(2) of every length at least two. [`OMA.S_wp_spectral_gap_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/statements/wp-spectral-gap-conjecture.lean#L23-L27) [#1221168]

## Reduction tree

The current route uses wp-spectral-gap-conjecture.R1, wp-spectral-gap-conjecture.R1.H1.R1. Its remaining leaves are listed below.

[`wp-spectral-gap-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.lean#L132-L141) [#1060740] is conditional on `H1 → H2 → type_of% @OMA.S_wp_spectral_gap_conjecture.main`.
[`wp-spectral-gap-conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L35-L39) [#2573324] is conditional on `H1 → H2 → OMA.R_wp_spectral_gap_conjecture_R1.H1`.
[`wp-spectral-gap-conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R2.lean#L138-L175) [#2606780] is conditional on `H1 → H2 → type_of% @OMA.S_wp_spectral_gap_conjecture.main`.
[Proof of wp-spectral-gap-conjecture.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/wp-spectral-gap-conjecture.R1.H1.R1.H1.lean#L95-L127) [#2573322]
[Proof of wp-spectral-gap-conjecture.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/proofs/wp-spectral-gap-conjecture.R1.H2.lean#L3117-L3118) [#1060739]

## Open hypotheses

- [`wp-spectral-gap-conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L27-L33) [#2573323]

  `∀ (U₀ : Fin 2 → SU2), U₀ 0 * U₀ 1 ≠ U₀ 1 * U₀ 0 → (U₀ 0 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (1 + 2 * Complex.I) / Real.sqrt 5 → (U₀ 1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 2 / Real.sqrt 5 → ∀ (μ : Measure SU2), μ.IsHaarMeasure → IsProbabilityMeasure μ → ∃ (O : Set (Fin 2 → SU2)), IsOpen O ∧ U₀ ∈ O ∧ O ⊆ {U | HasSpectralGap μ U}`

## Useful lemmas

The accepted first subleaf supplies an explicit pair satisfying the algebraic requirements. The remaining leaf needs a whole open neighborhood of that pair with spectral gap. The separate R1.H2 supplies the implication to the almost-sure conclusion.

- [`wp-spectral-gap-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.lean#L122-L124) [#1060738] (open) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → 0 < (Measure.pi (fun _ : Fin 2 => μ)) {U | HasSpectralGap μ U}`
- [`wp-spectral-gap-conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R2.lean#L126-L127) [#2606778] (open) `CompactSpace SU2 ∧ ∃ μ : Measure SU2, μ.IsHaarMeasure ∧ IsProbabilityMeasure μ`
- [`wp-spectral-gap-conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R2.lean#L131-L136) [#2606779] (open) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → ∀ n : ℕ, 2 ≤ n → ∀ᵐ U ∂(Measure.pi (fun _ : Fin n => μ)), ∃ c : ℝ, 0 < c ∧ ∀ A : Set SU2, IsOpen A → c * (μ.prod μ).real {p | ¬ (p.1 ∈ A ↔ p.2 ∈ A)} ≤ ∑ j, μ.real {x | ¬ (U j * x ∈ A ↔ x ∈ A)}`
- [`wp-spectral-gap-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.lean#L127-L130) [#1060739] (solved) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → (∀ᵐ U ∂(Measure.pi (fun _ : Fin 2 => μ)), HasSpectralGap μ U) ∨ (∀ᵐ U ∂(Measure.pi (fun _ : Fin 2 => μ)), ¬ HasSpectralGap μ U)`
- [`wp-spectral-gap-conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/f899ff2a2c713496237db1a25b6eb33d7c0c75c1/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L16-L23) [#2573322] (solved) `∃ U₀ : Fin 2 → SU2, U₀ 0 * U₀ 1 ≠ U₀ 1 * U₀ 0 ∧ (U₀ 0 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (1 + 2 * Complex.I) / Real.sqrt 5 ∧ (U₀ 1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 2 / Real.sqrt 5 ∧ ∀ (μ : Measure SU2), μ.IsHaarMeasure → IsProbabilityMeasure μ → ∀ (O : Set (Fin 2 → SU2)), IsOpen O → U₀ ∈ O → 0 < (Measure.pi (fun _ : Fin 2 => μ)) O`

## Attempts and obstacles

On each fixed finite-dimensional representation, continuity can preserve a strict norm bound locally. To get one neighborhood for the full operator one must control high representations uniformly. Intersecting infinitely many representation-specific open neighborhoods need not give an open set.

Reviewed 2026-12-16 at wiki index `f899ff2a2c713496237db1a25b6eb33d7c0c75c1` against upstream main `1ed7fe81e58fe080957f165af5f471a8c97beefb`. Checked paths `proofs/wp-spectral-gap-conjecture.R1.H1.R1.H1.lean` `proofs/wp-spectral-gap-conjecture.R1.H1.R1.H2.lean` `proofs/wp-spectral-gap-conjecture.R1.H2.lean` `proofs/wp-spectral-gap-conjecture.lean` `reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean` `reductions/wp-spectral-gap-conjecture.R1.lean` `reductions/wp-spectral-gap-conjecture.R2.lean` `statements/wp-spectral-gap-conjecture.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

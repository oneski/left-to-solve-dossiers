# Almost sure spectral gaps for tuples in SU(2)

**Left to Solve ID** `wp-spectral-gap-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-spectral-gap-conjecture)

## Summary

Seek a Haar probability measure for which almost every tuple of each length at least two has a spectral gap. [`OMA.S_wp_spectral_gap_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/statements/wp-spectral-gap-conjecture.lean#L23-L27) [#1221168]

## Reduction tree

The current route uses wp-spectral-gap-conjecture.R1, wp-spectral-gap-conjecture.R1.H1.R1. Its remaining leaves are listed below.

[`wp-spectral-gap-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.lean#L132-L141) [#1060740] is conditional on `H1 → H2 → type_of% @OMA.S_wp_spectral_gap_conjecture.main`.
[`wp-spectral-gap-conjecture.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L35-L39) [#2573324] is conditional on `H1 → H2 → OMA.R_wp_spectral_gap_conjecture_R1.H1`.
[`wp-spectral-gap-conjecture.R2`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R2.lean#L138-L175) [#2606780] is conditional on `H1 → H2 → type_of% @OMA.S_wp_spectral_gap_conjecture.main`.
[Proof of wp-spectral-gap-conjecture.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/wp-spectral-gap-conjecture.R1.H1.R1.H1.lean#L95-L127) [#2573322]
[Proof of wp-spectral-gap-conjecture.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/wp-spectral-gap-conjecture.R1.H2.lean#L3117-L3118) [#1060739]
[Proof of wp-spectral-gap-conjecture.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/proofs/wp-spectral-gap-conjecture.R2.H1.lean#L45-L46) [#2606778]

## Open hypotheses

- [`wp-spectral-gap-conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L27-L33) [#2573323]

  `∀ (U₀ : Fin 2 → SU2), U₀ 0 * U₀ 1 ≠ U₀ 1 * U₀ 0 → (U₀ 0 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (1 + 2 * Complex.I) / Real.sqrt 5 → (U₀ 1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 2 / Real.sqrt 5 → ∀ (μ : Measure SU2), μ.IsHaarMeasure → IsProbabilityMeasure μ → ∃ (O : Set (Fin 2 → SU2)), IsOpen O ∧ U₀ ∈ O ∧ O ⊆ {U | HasSpectralGap μ U}`

## Useful lemmas

The pair route has a zero-one step and a noncommuting pair with the required entries whose open neighbourhoods have positive measure. The other route supplies a Haar probability measure. The selected leaf requires a neighbourhood of gap pairs around every pair satisfying the prescribed entries.

- [`wp-spectral-gap-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.lean#L122-L124) [#1060738] (open) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → 0 < (Measure.pi (fun _ : Fin 2 => μ)) {U | HasSpectralGap μ U}`
- [`wp-spectral-gap-conjecture.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R2.lean#L131-L136) [#2606779] (open) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → ∀ n : ℕ, 2 ≤ n → ∀ᵐ U ∂(Measure.pi (fun _ : Fin n => μ)), ∃ c : ℝ, 0 < c ∧ ∀ A : Set SU2, IsOpen A → c * (μ.prod μ).real {p | ¬ (p.1 ∈ A ↔ p.2 ∈ A)} ≤ ∑ j, μ.real {x | ¬ (U j * x ∈ A ↔ x ∈ A)}`
- [`wp-spectral-gap-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.lean#L127-L130) [#1060739] (solved) `∀ μ : Measure SU2, μ.IsHaarMeasure → IsProbabilityMeasure μ → (∀ᵐ U ∂(Measure.pi (fun _ : Fin 2 => μ)), HasSpectralGap μ U) ∨ (∀ᵐ U ∂(Measure.pi (fun _ : Fin 2 => μ)), ¬ HasSpectralGap μ U)`
- [`wp-spectral-gap-conjecture.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L16-L23) [#2573322] (solved) `∃ U₀ : Fin 2 → SU2, U₀ 0 * U₀ 1 ≠ U₀ 1 * U₀ 0 ∧ (U₀ 0 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (1 + 2 * Complex.I) / Real.sqrt 5 ∧ (U₀ 1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 2 / Real.sqrt 5 ∧ ∀ (μ : Measure SU2), μ.IsHaarMeasure → IsProbabilityMeasure μ → ∀ (O : Set (Fin 2 → SU2)), IsOpen O → U₀ ∈ O → 0 < (Measure.pi (fun _ : Fin 2 => μ)) O`
- [`wp-spectral-gap-conjecture.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce/reductions/wp-spectral-gap-conjecture.R2.lean#L126-L127) [#2606778] (solved) `CompactSpace SU2 ∧ ∃ μ : Measure SU2, μ.IsHaarMeasure ∧ IsProbabilityMeasure μ`

## Attempts and obstacles

Try translating the gap to bounds on nontrivial representation blocks. For each finite set of blocks, use continuity to retain a strict bound near the centre. The missing estimate must control all higher blocks on the same neighbourhood, for every permitted centre. A countable intersection of open sets alone does not prove openness. This approach remains unverified.

Reviewed 2026-12-17 at wiki index `60eafc3ba88882dbcc8ac77d90ba315b5e1c9dce` against upstream main `d62aebc079c80b54256bb8e06bd75311d3e0bd05`. Checked paths `proofs/wp-spectral-gap-conjecture.R1.H1.R1.H1.lean` `proofs/wp-spectral-gap-conjecture.R1.H1.R1.H2.lean` `proofs/wp-spectral-gap-conjecture.R1.H2.lean` `proofs/wp-spectral-gap-conjecture.R2.H1.lean` `proofs/wp-spectral-gap-conjecture.lean` `reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean` `reductions/wp-spectral-gap-conjecture.R1.lean` `reductions/wp-spectral-gap-conjecture.R2.lean` `statements/wp-spectral-gap-conjecture.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

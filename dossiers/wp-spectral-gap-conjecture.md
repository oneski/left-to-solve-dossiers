# wp-spectral-gap-conjecture

**Left to Solve ID** `wp-spectral-gap-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-spectral-gap-conjecture)

## Summary

Prove almost-sure spectral gap for tuples of at least two special unitary matrices. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/statements/wp-spectral-gap-conjecture.lean#L23-L27) [#1221168]

## Reduction tree

The accepted witness has positive measure in every open neighborhood, and the dichotomy upgrades positive measure for pairs. The open step asks for a whole neighborhood of pairs with gap. [wp-spectral-gap-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.lean#L132-L141) [#1060740] derives its target conditionally from `H1 → H2`. [wp-spectral-gap-conjecture.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L35-L39) [#2573324] derives its target conditionally from `H1 → H2 → OMA.R_wp_spectral_gap_conjecture_R1.H1`. [Accepted proof of wp-spectral-gap-conjecture.R1.H1.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/proofs/wp-spectral-gap-conjecture.R1.H1.R1.H1.lean#L95-L127) [#2573322] [Accepted proof of wp-spectral-gap-conjecture.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/proofs/wp-spectral-gap-conjecture.R1.H2.lean#L3117-L3118) [#1060739]

## Open hypotheses

- [`wp-spectral-gap-conjecture.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L27-L33) [#2573323]

  `∀ (U₀ : Fin 2 → SU2), U₀ 0 * U₀ 1 ≠ U₀ 1 * U₀ 0 → (U₀ 0 : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = (1 + 2 * Complex.I) / Real.sqrt 5 → (U₀ 1 : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 2 / Real.sqrt 5 → ∀ (μ : Measure SU2), μ.IsHaarMeasure → IsProbabilityMeasure μ → ∃ (O : Set (Fin 2 → SU2)), IsOpen O ∧ U₀ ∈ O ∧ O ⊆ {U | HasSpectralGap μ U}`

## Useful lemmas

The selected route uses `wp-spectral-gap-conjecture.R1`, `wp-spectral-gap-conjecture.R1.H1.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.lean#L122-L124) [#1060738], [H2 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.lean#L127-L130) [#1060739], [H1 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/85ad5ef064f680d956f8441ec44650301c93ee15/reductions/wp-spectral-gap-conjecture.R1.H1.R1.lean#L16-L23) [#2573322]. [#1221168] [#1060740] [#2573324]

## Attempts and obstacles

Proposed approach, unverified. Start with the averaging operator on a finite collection of nontrivial representation blocks. Matrix continuity preserves a strict bound on those finitely many blocks on a common neighborhood. To pass to the full action one still needs control of every higher block there. An infinite intersection of open neighborhoods need not be open. [#2573323]

Reviewed 2026-12-15 UTC at wiki index `85ad5ef064f680d956f8441ec44650301c93ee15`. The source inventory and Git blobs agree with upstream main `3b90b9da04dbceff6bc48a8ff40c2a37b89b77c8`. Checked `proofs/wp-spectral-gap-conjecture.lean`, `proofs/wp-spectral-gap-conjecture.R1.H1.R1.H2.lean`. No pending match for these paths at 2026-12-15T04:35:57.747Z. Source review only, without local Lean execution.

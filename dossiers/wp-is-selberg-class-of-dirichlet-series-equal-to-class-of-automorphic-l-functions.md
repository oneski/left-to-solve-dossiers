# Is the Selberg class equal to the class of automorphic L-functions?

**Left to Solve ID** `wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions)

## Summary

The question compares Selberg class coefficients with automorphic Euler factors away from finitely many places. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/statements/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.lean#L338-L351) [#1220682]

## Reduction tree

The reduction separates reconstruction from a Selberg sequence and the converse construction, splitting off the single-factor case. [wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.lean#L152-L164) [#1060140] derives its target conditionally from `H1 → H2`. [wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.lean#L26-L32) [#2630750] derives its target conditionally from `H1 → H2 → OMA.R_wp_is_selberg_class_of_dirichlet_series_equal_to_class_of_automorphic_l_functions_R1.H2`.

## Open hypotheses

- [`wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.lean#L134-L141) [#1060138]

  `∀ a : ℕ → ℂ, IsSelbergClass a → (∃ n : ℕ, 2 ≤ n ∧ a n ≠ 0) → ∃ (m : ℕ) (n : Fin m → ℕ) (φ : (i : Fin m) → GLA ℚ (n i) → ℂ) (ω : Fin m → (Adeles ℚ)ˣ → ℂ) (S : Finset (HeightOneSpectrum (𝓞 ℚ))) (c : Fin m → HeightOneSpectrum (𝓞 ℚ) → ℕ → ℂ), (∀ i, IsAutomorphicFactor (n i) (φ i) (ω i)) ∧ (∀ i v, v ∉ S → IsSphericalHeckeEigenformAt (φ i) v (c i v)) ∧ EulerFactorsAgree a n c S`
- [`wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.lean#L10-L15) [#2630748]

  `∀ (n : Fin 1 → ℕ) (φ : (i : Fin 1) → GLA ℚ (n i) → ℂ) (ω : Fin 1 → (Adeles ℚ)ˣ → ℂ), (∀ i, IsAutomorphicFactor (n i) (φ i) (ω i)) → ∀ (S : Finset (HeightOneSpectrum (𝓞 ℚ))) (c : Fin 1 → HeightOneSpectrum (𝓞 ℚ) → ℕ → ℂ), (∀ i v, v ∉ S → IsSphericalHeckeEigenformAt (φ i) v (c i v)) → ∃ a : ℕ → ℂ, IsSelbergClass a ∧ EulerFactorsAgree a n c S`
- [`wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.lean#L19-L24) [#2630749]

  `∀ (m : ℕ), 2 ≤ m → ∀ (n : Fin m → ℕ) (φ : (i : Fin m) → GLA ℚ (n i) → ℂ) (ω : Fin m → (Adeles ℚ)ˣ → ℂ), (∀ i, IsAutomorphicFactor (n i) (φ i) (ω i)) → ∀ (S : Finset (HeightOneSpectrum (𝓞 ℚ))) (c : Fin m → HeightOneSpectrum (𝓞 ℚ) → ℕ → ℂ), (∀ i v, v ∉ S → IsSphericalHeckeEigenformAt (φ i) v (c i v)) → ∃ a : ℕ → ℂ, IsSelbergClass a ∧ EulerFactorsAgree a n c S`

## Useful lemmas

The selected route uses `wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1`, `wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/30773b93d728e710f61444eab157900a0a71f290/reductions/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.lean#L145-L150) [#1060139]. [#1220682] [#1060140] [#2630750]

## Attempts and obstacles

Proposed approach, unverified. For the converse start with the local coefficient convolution of two factors and prove equality outside the union of exceptional sets. Closure of the analytic axioms and the reverse reconstruction require independent arguments. [#1060138] [#2630748] [#2630749]

Reviewed 2026-12-15 UTC at wiki index `30773b93d728e710f61444eab157900a0a71f290`. The cited source files agree with upstream main `4e5a88a6ade07eacef18b4c9e86d7463e1461e76`. Checked `proofs/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.lean`, `proofs/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H1.lean`, `proofs/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.H1.lean`, `proofs/wp-is-selberg-class-of-dirichlet-series-equal-to-class-of-automorphic-l-functions.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.

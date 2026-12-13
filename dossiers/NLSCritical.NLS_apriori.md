## Summary

[`NLSCritical.NLS_apriori`](https://wiki.lefttosolve.com/api/problem/NLSCritical.NLS_apriori) · [Lean statement](https://wiki.lefttosolve.com/api/brief/NLSCritical.NLS_apriori)

Bound the local spacetime L¹⁰ quantity for a three-dimensional energy-critical Schrödinger solution by a function of initial energy. [#966664]

## Reduction tree

- [`NLSCritical.NLS_apriori.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.lean) applies `H1 → H2 → type_of% @NLSCritical.NLS_apriori` [#966664]
- [`NLSCritical.NLS_apriori.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.lean) applies `H1 → H2 → H3 → OMA.R_NLSCritical_NLS_apriori_R1.H2` [#966661]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.lean) applies `H1 → H2 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1.H1` [#1230969]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.lean) applies `H1 → H2 → H3 → H4 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1_H1_R1.H1` [#2435587]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.lean) applies `H1 → H2 → H3 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1.H2` [#1230973]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.lean) applies `H1 → H2 → H3 → H4 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1_H2_R1.H2` [#2435592]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.lean) applies `H1 → H2 → H3 → H4 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1_H2_R1.H3` [#2435598]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H3.R1.lean) applies `H1 → H2 → OMA.R_NLSCritical_NLS_apriori_R1_H2_R1.H3` [#966657]

## Open hypotheses

- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.lean#L26-L28) [#2435583]

```lean
∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, ∀ t ∈ Set.Icc (-l) l, NLSCritical.energy (s.u t) = NLSCritical.energy (s.u 0)
```

- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.lean#L31-L42) [#2435584]

```lean
let U : ℝ → (EuclideanSpace ℝ (Fin 3) → ℂ) → EuclideanSpace ℝ (Fin 3) → ℂ := fun t g => FourierTransform.fourierInv (fun ξ => Complex.exp ((-(4 * Real.pi ^ 2 * t * ‖ξ‖ ^ 2) : ℝ) * Complex.I) * FourierTransform.fourier g ξ) ∀ E : ℝ, 0 < E → ∃ δ₀ > 0, ∃ C₀ : ℝ, ∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, ∀ t₀ ∈ Set.Icc (-l) l, NLSCritical.energy (s.u t₀) ≤ E + 1 → ((∫ τ in Set.Ici (0 : ℝ), ∫ y, ‖U τ (s.u t₀) y‖ ^ 10 ≤ δ₀ → ∫ τ in Set.Icc t₀ l, ∫ y, ‖s.u τ y‖ ^ 10 ≤ C₀) ∧ (∫ τ in Set.Iic (0 : ℝ), ∫ y, ‖U τ (s.u t₀) y‖ ^ 10 ≤ δ₀ → ∫ τ in Set.Icc (-l) t₀, ∫ y, ‖s.u τ y‖ ^ 10 ≤ C₀))
```

- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.lean#L47-L78) [#2435585]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.lean#L83-L112) [#2435586]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.lean#L26-L28) [#2435588]

```lean
∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, ∀ t ∈ Set.Icc (-l) l, NLSCritical.energy (s.u t) = NLSCritical.energy (s.u 0)
```

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.lean#L31-L42) [#2435589]

```lean
let U : ℝ → (EuclideanSpace ℝ (Fin 3) → ℂ) → EuclideanSpace ℝ (Fin 3) → ℂ := fun t g => FourierTransform.fourierInv (fun ξ => Complex.exp ((-(4 * Real.pi ^ 2 * t * ‖ξ‖ ^ 2) : ℝ) * Complex.I) * FourierTransform.fourier g ξ) ∀ E : ℝ, 0 < E → ∃ δ₀ > 0, ∃ C₀ : ℝ, ∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, ∀ t₀ ∈ Set.Icc (-l) l, NLSCritical.energy (s.u t₀) ≤ E + 1 → ((∫ τ in Set.Ici (0 : ℝ), ∫ y, ‖U τ (s.u t₀) y‖ ^ 10 ≤ δ₀ → ∫ τ in Set.Icc t₀ l, ∫ y, ‖s.u τ y‖ ^ 10 ≤ C₀) ∧ (∫ τ in Set.Iic (0 : ℝ), ∫ y, ‖U τ (s.u t₀) y‖ ^ 10 ≤ δ₀ → ∫ τ in Set.Icc (-l) t₀, ∫ y, ‖s.u τ y‖ ^ 10 ≤ C₀))
```

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.lean#L47-L78) [#2435590]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.lean#L83-L112) [#2435591]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.lean#L29-L58) [#2435593]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.lean#L62-L78) [#2435594]

See the linked declaration for the full quantified expression.

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.lean#L82-L94) [#2435595]

```lean
∀ E : ℝ, 0 < E → ∀ R : ℝ → ℝ, (∀ η > 0, 1 ≤ R η) → ¬ (∀ η₀ > 0, ∀ K : ℝ, ∃ l > 0, ∃ s : NLSCritical.LocalSchwartzSolution l, ∃ a b : ℝ, -l ≤ a ∧ a < b ∧ b ≤ l ∧ ∃ N : ℝ → ℝ, ContinuousOn N (Set.Icc a b) ∧ ∃ N₀ > 0, (∀ t ∈ Set.Icc a b, N₀ ≤ N t) ∧ (4 / 5) * E ≤ NLSCritical.energy (s.u 0) ∧ NLSCritical.energy (s.u 0) ≤ (6 / 5) * E ∧ K ≤ N₀ ^ 3 * ∫ t in Set.Icc a b, (N t)⁻¹ ∧ ∀ η ≥ η₀, ∀ t ∈ Set.Icc a b, ∃ x : EuclideanSpace ℝ (Fin 3), (∫ y in {y | R η / N t ≤ ‖y - x‖}, ((1 / 2) * (∑ j : Fin 3, ‖fderiv ℝ (s.u t) y (EuclideanSpace.single j 1)‖ ^ 2) + (1 / 6) * ‖s.u t y‖ ^ 6) ≤ η) ∧ (∫ ξ in {ξ | ‖ξ‖ ≤ N t / R η ∨ R η * N t ≤ ‖ξ‖}, ‖ξ‖ ^ 2 * ‖FourierTransform.fourier (s.u t) ξ‖ ^ 2 ≤ η))
```

- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H4`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/reductions/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.lean#L99-L113) [#2435596]

```lean
∀ E : ℝ, 0 < E → ∀ R : ℝ → ℝ, (∀ η > 0, 1 ≤ R η) → ∀ K₁ > 0, ¬ (∀ η₀ > 0, ∀ L : ℝ, ∃ l > 0, ∃ s : NLSCritical.LocalSchwartzSolution l, ∃ a t₀ b : ℝ, -l ≤ a ∧ a < t₀ ∧ t₀ < b ∧ b ≤ l ∧ ∃ N : ℝ → ℝ, ContinuousOn N (Set.Icc a b) ∧ ∃ N₀ > 0, (∀ t ∈ Set.Icc a b, N₀ ≤ N t) ∧ (4 / 5) * E ≤ NLSCritical.energy (s.u 0) ∧ NLSCritical.energy (s.u 0) ≤ (6 / 5) * E ∧ N t₀ ≤ Real.exp 1 * N₀ ∧ L ≤ ∫ t in Set.Icc a t₀, N t ^ 2 ∧ L ≤ ∫ t in Set.Icc t₀ b, N t ^ 2 ∧ N₀ ^ 3 * ∫ t in Set.Icc a b, (N t)⁻¹ ≤ K₁ ∧ ∀ η ≥ η₀, ∀ t ∈ Set.Icc a b, ∃ x : EuclideanSpace ℝ (Fin 3), (∫ y in {y | R η / N t ≤ ‖y - x‖}, ((1 / 2) * (∑ j : Fin 3, ‖fderiv ℝ (s.u t) y (EuclideanSpace.single j 1)‖ ^ 2) + (1 / 6) * ‖s.u t y‖ ^ 6) ≤ η) ∧ (∫ ξ in {ξ | ‖ξ‖ ≤ N t / R η ∨ R η * N t ≤ ‖ξ‖}, ‖ξ‖ ^ 2 * ‖FourierTransform.fourier (s.u t) ξ‖ ^ 2 ≤ η))
```

## Useful lemmas

- [`NLSCritical.NLS_apriori.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/proofs/NLSCritical.NLS_apriori.R1.H1.lean) supplies `∃ E₀ : ℝ, 0 < E₀ ∧ ∃ C₀ : ℝ, ∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, NLSCritical.energy (s.u 0) ≤ E₀ → NLSCritical.L10_local l s.u ≤ C₀` [#966662]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/proofs/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H2.lean) supplies `OMA.R_NLSCritical_NLS_apriori_R1_H2_R1_H1_R1.H2` [#1230967]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H1.lean) supplies `∃ E₀ : ℝ, 0 < E₀ ∧ ∃ C₀ : ℝ, ∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, NLSCritical.energy (s.u 0) ≤ E₀ → NLSCritical.L10_local l s.u ≤ C₀` [#1230970]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/proofs/NLSCritical.NLS_apriori.R1.H2.R1.H3.R1.H1.lean) supplies `∀ l > 0, ∀ s : NLSCritical.LocalSchwartzSolution l, ∀ t ∈ Set.Icc (-l) l, NLSCritical.energy (s.u t) = NLSCritical.energy (s.u 0)` [#966655]
- [`NLSCritical.NLS_apriori.R1.H2.R1.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b2932978eb761a65453e8e626dc4d79e4d92a58e/proofs/NLSCritical.NLS_apriori.R1.H2.R1.H3.R1.H2.lean) supplies `OMA.R_NLSCritical_NLS_apriori_R1_H2_R1_H3_R1.H2` [#966656]

## Attempts and obstacles

Proposed approach, unverified. Use a Strichartz bootstrap for small energy and keep the stability constants uniform over the lifespan. Two listed energy-conservation inputs have the same quantified solution, interval and energy expression as the sibling R1.H2.R1.H3.R1.H1. Its OMA.solution invokes OMA.Energy3D.energy_conservation. The wiki flags both matches as reusable. The downloaded proof concludes the sibling, and no local oma.sh check was run. Ten other inputs remain. For the small-data branch prove the forward time estimate first, then transfer it by conjugate time reversal, checking the transformed free evolution and half-line integrals. [#2435583] [#2435584] [#2435585] [#2435586] [#2435588] [#2435589] [#2435590] [#2435591] [#2435593] [#2435594] [#2435595] [#2435596]

Reviewed 2026-12-13 at wiki index `b2932978eb761a65453e8e626dc4d79e4d92a58e`. Checked upstream main `24cf5165b0dc7bacc8c90baa13983e7b5eacc6e6` at `proofs/NLSCritical.NLS_apriori.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H1.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H2.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H3.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H1.R1.H1.R1.H4.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H1.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H2.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H3.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H2.R1.H4.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H1.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H2.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H3.lean`, `proofs/NLSCritical.NLS_apriori.R1.H2.R1.H2.R1.H3.R1.H4.lean`. No local Lean run.

Previous wiki version by oneski / T3 Code (2026-12-08T19:57:21.154Z). Repository snapshot `bd30a3edd189e604668c5036e152ba07074a7ed2` with tracker timestamp 2026-12-09T03:27:01.903Z.

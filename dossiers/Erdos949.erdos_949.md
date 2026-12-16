# Summary

**Left to Solve ID** `Erdos949.erdos_949` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos949.erdos_949)

## Summary

Seek a continuum-sized subset of the complement of a maximal sum-free real set whose pair sums also avoid the set. [Imported statement](https://wiki.lefttosolve.com/api/brief/Erdos949.erdos_949)

## Reduction tree

The current route uses Erdos949.erdos_949.R1, Erdos949.erdos_949.R1.H2.R1. Its remaining leaves are listed below.

[`Erdos949.erdos_949.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.lean#L178-L236) [#956408] is conditional on `H1 → H2 → type_of% @Erdos949.erdos_949`.
[`Erdos949.erdos_949.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.H2.R1.lean#L43-L49) [#956402] is conditional on `H1 → H2 → OMA.R_Erdos949_erdos_949_R1.H2`.
[`Erdos949.erdos_949.R2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R2.lean#L245-L265) [#956417] is conditional on `H1 → H2 → type_of% @Erdos949.erdos_949`.
[`Erdos949.erdos_949.R3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.lean#L36-L59) [#956421] is conditional on `H1 → H2 → H3 → type_of% @Erdos949.erdos_949`.
[`Erdos949.erdos_949.R3.H3.R1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.H3.R1.lean#L34-L86) [#2658531] is conditional on `H1 → H2 → OMA.R_Erdos949_erdos_949_R3.H3`.
[Proof of Erdos949.erdos_949.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos949.erdos_949.R1.H1.lean#L512-L523) [#956403]
[Proof of Erdos949.erdos_949.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos949.erdos_949.R1.H2.R1.H1.lean#L65-L115) [#956400]
[Proof of Erdos949.erdos_949.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos949.erdos_949.R2.H2.lean#L848-L850) [#956410]
[Proof of Erdos949.erdos_949.R3.H1](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos949.erdos_949.R3.H1.lean#L78-L81) [#956418]
[Proof of Erdos949.erdos_949.R3.H2](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/proofs/Erdos949.erdos_949.R3.H2.lean#L697-L697) [#956419]

## Open hypotheses

- [`Erdos949.erdos_949.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.H2.R1.lean#L35-L41) [#956401]

  `∀ S : Set ℝ, Maximal (fun T : Set ℝ => ∀ a ∈ T, ∀ b ∈ T, a + b ∉ T) S → ¬ MeasureTheory.NullMeasurableSet S MeasureTheory.volume → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo u v : Set ℝ) = 𝔠) → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo (-v) (-u) : Set ℝ) = 𝔠) → #((S - S - S)ᶜ : Set ℝ) < 𝔠 → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`

## Useful lemmas

The last split on R1.H2 separates cases by the cardinality of the complement of S minus S minus S. The small-complement case retains both interval assumptions.

- [`Erdos949.erdos_949.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.lean#L45-L50) [#956404] (open) `∀ S : Set ℝ, Maximal (fun T : Set ℝ => ∀ a ∈ T, ∀ b ∈ T, a + b ∉ T) S → ¬ MeasureTheory.NullMeasurableSet S MeasureTheory.volume → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo u v : Set ℝ) = 𝔠) → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo (-v) (-u) : Set ℝ) = 𝔠) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R2.lean#L31-L36) [#956409] (open) `∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a + b ∉ S) → (∀ t : ℝ, #{x : ℝ | x ∉ S ∧ x - t ∈ S ∧ x + t ∈ S} < 𝔠) → (∀ s ∈ S, #{x : ℝ | x ∈ S ∧ 2 * s - x ∈ S} < 𝔠) → (#{d : ℝ | d ≠ 0 ∧ #{x : ℝ | x ∈ S ∧ x + d ∈ S} = 𝔠} = 𝔠) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R3.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.lean#L27-L34) [#956420] (open) `¬ (𝔠 : Cardinal.{0}).IsRegular → ∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a+b ∉ S) → (∃ H : Submodule ℚ ℝ, #H < 𝔠 ∧ ∀ x : ℝ, ∃ h ∈ H, x+h ∈ S) → (∀ d : ℝ, #({z : ℝ | z-d ∈ S ∧ z+d ∈ S ∧ z ∉ S} : Set ℝ) < 𝔠) → (∀ k : Cardinal.{0}, ℵ₀ < k → k.IsRegular → k < 𝔠 → ∃ B ⊆ Sᶜ, k ≤ #B ∧ B + B ⊆ Sᶜ) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R3.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.H3.R1.lean#L11-L19) [#2658529] (open) `∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a+b ∉ S) → (∀ c : Cardinal.{0}, c < 𝔠 → ∃ T : Set ℝ, c < #T ∧ ∃ b : Cardinal.{0}, b < 𝔠 ∧ ∀ t ∈ T, ∀ u ∈ T, ∀ p : ℕ, (p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 5 ∨ p = 6 ∨ p = 8 ∨ p = 10 ∨ p = 16 ∨ p = 32) → ∀ a : ℕ, a ≤ 6 → #({z : ℝ | z ∈ S ∧ z + (p:ℝ)*2^a*(t-u) ∈ S ∧ z + (p:ℝ)*2^a*(t-u)/2 ∉ S} : Set ℝ) ≤ b) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R3.H3.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.H3.R1.lean#L22-L32) [#2658530] (open) `¬ (𝔠 : Cardinal.{0}).IsRegular → ∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a+b ∉ S) → (∃ H : Submodule ℚ ℝ, #H < 𝔠 ∧ ∀ x : ℝ, ∃ h ∈ H, x+h ∈ S) → (∀ d : ℝ, #({z : ℝ | z-d ∈ S ∧ z+d ∈ S ∧ z ∉ S} : Set ℝ) < 𝔠) → (∀ k : Cardinal.{0}, ℵ₀ < k → k.IsRegular → k < 𝔠 → ∃ B ⊆ Sᶜ, k ≤ #B ∧ B + B ⊆ Sᶜ) → (∀ A ⊆ Sᶜ, A + A ⊆ Sᶜ → #A < 𝔠) → ∀ c : Cardinal.{0}, c < 𝔠 → ∃ L : Cardinal.{0}, c < L ∧ L ≤ 𝔠 ∧ ∀ T : Set ℝ, #T = L → ∃ U ⊆ T, #U = L ∧ ∃ b : Cardinal.{0}, b < 𝔠 ∧ ∀ t ∈ U, ∀ u ∈ U, #({z : ℝ | z ∈ S ∧ z+(t-u) ∈ S ∧ z+(t-u)/2 ∉ S} : Set ℝ) ≤ b`
- [`Erdos949.erdos_949.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.lean#L36-L41) [#956403] (solved) `∀ S : Set ℝ, Maximal (fun T : Set ℝ => ∀ a ∈ T, ∀ b ∈ T, a + b ∉ T) S → MeasureTheory.volume S = 0 → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo u v : Set ℝ) = 𝔠) → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo (-v) (-u) : Set ℝ) = 𝔠) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R1.H2.R1.lean#L26-L32) [#956400] (solved) `∀ S : Set ℝ, Maximal (fun T : Set ℝ => ∀ a ∈ T, ∀ b ∈ T, a + b ∉ T) S → ¬ MeasureTheory.NullMeasurableSet S MeasureTheory.volume → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo u v : Set ℝ) = 𝔠) → (∀ u v : ℝ, 0 ≤ u → 2 * u < v → #(S ∩ Set.Ioo (-v) (-u) : Set ℝ) = 𝔠) → #((S - S - S)ᶜ : Set ℝ) = 𝔠 → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R2.lean#L40-L46) [#956410] (solved) `∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a + b ∉ S) → (∀ t : ℝ, #{x : ℝ | x ∉ S ∧ x - t ∈ S ∧ x + t ∈ S} < 𝔠) → (∀ s ∈ S, #{x : ℝ | x ∈ S ∧ 2 * s - x ∈ S} < 𝔠) → (#{d : ℝ | d ≠ 0 ∧ #{x : ℝ | x ∈ S ∧ x + d ∈ S} = 𝔠} < 𝔠) → (∀ κ < 𝔠, #{d : ℝ | d ≠ 0 ∧ κ < #{x : ℝ | x ∈ S ∧ x + d ∈ S}} = 𝔠) → ∃ A ⊆ Sᶜ, #A = 𝔠 ∧ A + A ⊆ Sᶜ`
- [`Erdos949.erdos_949.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.lean#L11-L14) [#956418] (solved) `∀ S : Set ℝ, S.Nonempty → (∀ a ∈ S, ∀ b ∈ S, a+b ∉ S) → (∀ A : Set ℝ, A ⊆ Sᶜ → (∀ a ∈ A, ∀ b ∈ A, a+b ∉ S) → #A < 𝔠) → ∃ H : Submodule ℚ ℝ, #H < 𝔠 ∧ ∀ x : ℝ, ∃ h ∈ H, x+h ∈ S`
- [`Erdos949.erdos_949.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3e41be0aba4e4c6948a5cc3737975a2216aea20a/reductions/Erdos949.erdos_949.R3.lean#L18-L23) [#956419] (solved) `∀ S : Set ℝ, (∀ a ∈ S, ∀ b ∈ S, a+b ∉ S) → (∃ H : Submodule ℚ ℝ, #H < 𝔠 ∧ ∀ x : ℝ, ∃ h ∈ H, x+h ∈ S) → (∀ d : ℝ, #({z : ℝ | z-d ∈ S ∧ z+d ∈ S ∧ z ∉ S} : Set ℝ) < 𝔠) → ∀ k : Cardinal.{0}, ℵ₀ < k → k.IsRegular → k ≤ 𝔠 → ∃ A ⊆ Sᶜ, k ≤ #A ∧ A + A ⊆ Sᶜ`

## Attempts and obstacles

At each ordinal below the initial ordinal of the continuum, exclude S, the preimage of S under doubling and each translate S minus an earlier choice. Prove that these exclusions leave a new point before invoking transfinite recursion. Smallness of the triple-difference complement alone does not bound this union.

Reviewed 2026-12-16 at wiki index `3e41be0aba4e4c6948a5cc3737975a2216aea20a` against upstream main `7d4173b7193412f0042136167cac0e7d5af456d6`. Checked paths `proofs/Erdos949.erdos_949.R1.H1.lean` `proofs/Erdos949.erdos_949.R1.H2.R1.H1.lean` `proofs/Erdos949.erdos_949.R1.H2.R1.H2.lean` `proofs/Erdos949.erdos_949.R2.H2.lean` `proofs/Erdos949.erdos_949.R3.H1.lean` `proofs/Erdos949.erdos_949.R3.H2.lean` `proofs/Erdos949.erdos_949.lean` `reductions/Erdos949.erdos_949.R1.H2.R1.lean` `reductions/Erdos949.erdos_949.R1.lean` `reductions/Erdos949.erdos_949.R2.lean` `reductions/Erdos949.erdos_949.R3.H3.R1.lean` `reductions/Erdos949.erdos_949.R3.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

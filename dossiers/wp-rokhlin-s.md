# Rokhlin's multiple mixing problem

**Left to Solve ID** `wp-rokhlin-s`

## Summary

Show that two-fold mixing implies three-fold mixing in the stated measure-preserving setting.

Formal target `OMA.S_wp_rokhlin_s.main`. [#1306581] [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/statements/wp-rokhlin-s.lean#L27-L35) [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-rokhlin-s)

## Reduction tree

- `wp-rokhlin-s.R1` gives the conditional theorem `OMA.R_wp_rokhlin_s_R1.main`. [#1135654] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/wp-rokhlin-s.R1.lean#L78-L83)

  - The accepted solution supplies the input `wp-rokhlin-s.R1.H1`. [#883039] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H1.lean#L18-L54)

  - The selected route reduces `wp-rokhlin-s.R1.H2` further. [#1135650]

- `wp-rokhlin-s.R1.H2.R1` gives the conditional theorem `OMA.R_wp_rokhlin_s_R1_H2_R1.main`. [#1135648] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/wp-rokhlin-s.R1.H2.R1.lean#L504-L506)

  - The accepted solution supplies the input `wp-rokhlin-s.R1.H2.R1.H1`. [#883057] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H1.lean#L282-L286)

  - The accepted solution supplies the input `wp-rokhlin-s.R1.H2.R1.H2`. [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H2.lean#L1359)

  - The selected route reduces `wp-rokhlin-s.R1.H2.R1.H3` further. [#1135629]

- `wp-rokhlin-s.R1.H2.R1.H3.R1` gives the conditional theorem `OMA.R_wp_rokhlin_s_R1_H2_R1_H3_R1.main`. [#1135626] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/wp-rokhlin-s.R1.H2.R1.H3.R1.lean#L41-L107)

  - The selected route reduces `wp-rokhlin-s.R1.H2.R1.H3.R1.H1` further. [#1135624]

  - The accepted solution supplies the input `wp-rokhlin-s.R1.H2.R1.H3.R1.H2`. [#883103] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H3.R1.H2.lean#L4-L41)

- `wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1` gives the conditional theorem `OMA.R_wp_rokhlin_s_R1_H2_R1_H3_R1_H1_R1.main`. [#1135623] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.lean#L73-L98)

  - The accepted solution supplies the input `wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H1`. [#883102] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H1.lean#L426-L447)

  - Input `wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H2` stays open on this route. [#1135621]

## Open hypotheses

- `wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H2` requests `OMA.R_wp_rokhlin_s_R1_H2_R1_H3_R1_H1_R1.H2`. [#1135621] [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/reductions/wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.lean#L33-L54)

```lean
∀ (X I : Type) [TopologicalSpace X] [T2Space X] [MetrizableSpace X] [CompactSpace X] [MeasurableSpace X] [BorelSpace X] [Fintype I] [DecidableEq I] (μ : Measure X) [IsProbabilityMeasure μ] (S : X ≃ₜ X), MeasurePreserving S μ μ → (∀ s t : Set X, MeasurableSet s → MeasurableSet t → Tendsto (fun n : ℕ => μ (s ∩ (S^[n]) ⁻¹' t)) atTop (𝓝 (μ s * μ t))) → 3 ≤ Fintype.card I → ∀ (B : Type) [Fintype B] [MeasurableSpace B] [MeasurableSingletonClass B] (α : X → B), Measurable α → ∀ v : B → ℝ, (∫ x, v (α x) ∂μ) = 0 → Tendsto (fun n : ℕ => (∑ w : Fin n → B, let p := μ.real {x | (fun i : Fin n => α ((S^[i.val]) x)) = w}; -p * Real.log p) / n) atTop (𝓝 0) → let plane := fun n (k : Fin (n+1)) (i : I) (y : (Fin (n+1) → I) → X) (v : Fin n → I) => y (k.insertNth i v) ∀ L : (n : ℕ) → ProbabilityMeasure ((Fin n → I) → X), (L 0).toMeasure.map (fun y => y Fin.elim0) = μ ∧ (∀ n, MeasurePreserving (fun y v => S (y v)) (L n).toMeasure (L n).toMeasure) ∧ (∀ n k i, (L (n+1)).toMeasure.map (plane n k i) = (L n).
```

## Useful lemmas

- The exact discharge of `wp-rokhlin-s.R1.H1` fixes one input of the conditional chain. [#883039] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H1.lean#L18-L54)

- The exact discharge of `wp-rokhlin-s.R1.H2.R1.H1` fixes one input of the conditional chain. [#883057] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H1.lean#L282-L286)

- The exact discharge of `wp-rokhlin-s.R1.H2.R1.H2` fixes one input of the conditional chain. [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H2.lean#L1359)

- The exact discharge of `wp-rokhlin-s.R1.H2.R1.H3.R1.H2` fixes one input of the conditional chain. [#883103] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H3.R1.H2.lean#L4-L41)

- The exact discharge of `wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H1` fixes one input of the conditional chain. [#883102] [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/c3af89f11f062f6a645ce4b08a52d443f2152a0e/proofs/wp-rokhlin-s.R1.H2.R1.H3.R1.H1.R1.H1.lean#L426-L447)

### Proof lead

Unverified. Work with the remaining multiple-correlation limit over the product filter and keep the two gaps independently large. A diagonal limit along a chosen sequence would need a separate uniformity argument to imply the product-filter statement.

## Attempts and obstacles

The indexed failure queries returned no reports for the root or selected leaves.

### Verification

Checked 2026-12-10 against wiki index `c3af89f11f062f6a645ce4b08a52d443f2152a0e` and upstream main `ca3e2b6abc740cdcd591064dace6b33e4c102ae2`. The tree comparison included the exact root and selected leaf proof paths. The linked Lean declarations are pinned.

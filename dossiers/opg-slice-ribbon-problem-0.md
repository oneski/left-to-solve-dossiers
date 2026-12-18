# Putting a slice disk in ribbon position

**Left to Solve ID** `opg-slice-ribbon-problem-0` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-slice-ribbon-problem-0)

## Summary

Every boundary realized by a slice disk should have a slice disk in ribbon position with exactly that boundary image. [`OMA.S_opg_slice_ribbon_problem_0.main`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/statements/opg-slice-ribbon-problem-0.lean#L40-L46) [#1219449]

## Reduction tree

The current route uses opg-slice-ribbon-problem-0.R1, opg-slice-ribbon-problem-0.R1.H2.R2. Its remaining leaves are listed below.

[`opg-slice-ribbon-problem-0.R1`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.lean#L119-L124) [#1057821] is conditional on `H1 → H2 → type_of% @OMA.S_opg_slice_ribbon_problem_0.main`.
[`opg-slice-ribbon-problem-0.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R1.lean#L410-L444) [#2584702] is conditional on `H1 → H2 → OMA.R_opg_slice_ribbon_problem_0_R1.H2`.
[`opg-slice-ribbon-problem-0.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R2.lean#L132-L201) [#2651936] is conditional on `H1 → H2 → OMA.R_opg_slice_ribbon_problem_0_R1.H2`.
[Proof of opg-slice-ribbon-problem-0.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/proofs/opg-slice-ribbon-problem-0.R1.H1.lean#L448-L451) [#1057819]
[Proof of opg-slice-ribbon-problem-0.R1.H2.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/proofs/opg-slice-ribbon-problem-0.R1.H2.R2.H2.lean#L856-L913) [#2651935]

## Open hypotheses

- [`opg-slice-ribbon-problem-0.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R2.lean#L95-L112) [#2651934]

  The complete quantified statement is in the linked declaration.

## Useful lemmas

R1.H1 supplies nondegenerate critical points away from the linear-circle exception. A deeper proof builds an auxiliary map from compact and arc data. Producing suitable data from the disk is a separate hypothesis.

- [`opg-slice-ribbon-problem-0.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.lean#L110-L117) [#1057820] (open) `∀ K : Set (Euclidean 4), (¬ ∃ ι : Euclidean 2 →ₗᵢ[ℝ] Euclidean 4, (fun x => ι x) '' BoundaryCircle = K) → (∃ f₀ : Euclidean 2 → Euclidean 4, IsSliceDisk f₀ ∧ f₀ '' BoundaryCircle = K ∧ ∀ x ∈ Metric.ball (0 : Euclidean 2) 1, fderiv ℝ (radialHeight f₀) x = 0 → Function.Injective (fderiv ℝ (fderiv ℝ (radialHeight f₀)) x)) → ∃ g : Euclidean 2 → Euclidean 4, IsSliceDisk g ∧ g '' BoundaryCircle = K ∧ IsRibbonPosition g`
- [`opg-slice-ribbon-problem-0.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R1.lean#L371-L387) [#2584700] (open) The complete quantified statement is in the linked declaration.
- [`opg-slice-ribbon-problem-0.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R1.lean#L392-L408) [#2584701] (open) The complete quantified statement is in the linked declaration.
- [`opg-slice-ribbon-problem-0.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.lean#L100-L106) [#1057819] (solved) `∀ K : Set (Euclidean 4), (∃ f : Euclidean 2 → Euclidean 4, IsSliceDisk f ∧ f '' BoundaryCircle = K) → (¬ ∃ ι : Euclidean 2 →ₗᵢ[ℝ] Euclidean 4, (fun x => ι x) '' BoundaryCircle = K) → ∃ f₀ : Euclidean 2 → Euclidean 4, IsSliceDisk f₀ ∧ f₀ '' BoundaryCircle = K ∧ ∀ x ∈ Metric.ball (0 : Euclidean 2) 1, fderiv ℝ (radialHeight f₀) x = 0 → Function.Injective (fderiv ℝ (fderiv ℝ (radialHeight f₀)) x)`
- [`opg-slice-ribbon-problem-0.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/07f4408a21be50645065814848ac86cd5e6a5f21/reductions/opg-slice-ribbon-problem-0.R1.H2.R2.lean#L116-L130) [#2651935] (solved) `∀ (A : Set (Euclidean 2)) (n : ℕ) (a : Fin n → ℝ → Euclidean 2), let B := ⋃ i, a i '' Icc 0 1 IsCompact A → A ⊆ ball 0 1 → Disjoint A B → (∀ i, ContDiff ℝ ∞ (a i) ∧ InjOn (a i) (Icc 0 1) ∧ a i 0 ∈ BoundaryCircle ∧ a i 1 ∈ BoundaryCircle ∧ MapsTo (a i) (Ioo 0 1) (ball 0 1)) → Pairwise (fun i j => Disjoint (a i '' Icc 0 1) (a j '' Icc 0 1)) → ∃ v : Euclidean 2 → Euclidean 2, let q := fun x => ‖v x‖ ^ 2 ContDiff ℝ ∞ v ∧ (∀ U ⊆ ball (0 : Euclidean 2) 1, IsOpen U → IsOpen (v '' U)) ∧ (∀ x ∈ BoundaryCircle, q x = 1 ∧ fderiv ℝ q x ≠ 0) ∧ (∀ x ∈ ball (0 : Euclidean 2) 1, fderiv ℝ q x = 0 → Injective (fderiv ℝ (fderiv ℝ q) x)) ∧ ∀ x ∈ A, ∀ y ∈ B, q x < q y`

## Attempts and obstacles

Proposed local step. For a proposed sphere-valued map, separate double points by assigning the two preimages to the ordered compact and arc sets required by the reduction. Verify separation first on disjoint coordinate neighborhoods. Extending the assignment globally while preserving the boundary and the prescribed arc conditions is unresolved.

Reviewed 2026-12-18 at wiki index `07f4408a21be50645065814848ac86cd5e6a5f21` against upstream main `07f4408a21be50645065814848ac86cd5e6a5f21`. Checked paths `proofs/opg-slice-ribbon-problem-0.R1.H1.lean` `proofs/opg-slice-ribbon-problem-0.R1.H2.R2.H1.lean` `proofs/opg-slice-ribbon-problem-0.R1.H2.R2.H2.lean` `proofs/opg-slice-ribbon-problem-0.lean` `reductions/opg-slice-ribbon-problem-0.R1.H2.R1.lean` `reductions/opg-slice-ribbon-problem-0.R1.H2.R2.lean` `reductions/opg-slice-ribbon-problem-0.R1.lean` `statements/opg-slice-ribbon-problem-0.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

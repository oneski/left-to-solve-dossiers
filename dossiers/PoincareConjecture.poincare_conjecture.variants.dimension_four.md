# PoincareConjecture.poincare_conjecture.variants.dimension_four

**Left to Solve ID** `PoincareConjecture.poincare_conjecture.variants.dimension_four`

The four-dimensional Poincaré problem asks for the sphere characterization in dimension four. The selected route uses contractibility and engulfing compact sets by Euclidean charts. [Catalog statement from previous dossier](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/Poincare.lean#L73) [#978211] · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PoincareConjecture.poincare_conjecture.variants.dimension_four)

## Reduction and accepted work

- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1` applies [`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.lean#L54-L62) [#978211] with dependencies `H1 → H2 → H3 → H4 → type_of% @PoincareConjecture.poincare_conjecture.variants.dimension_four`.
- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1` applies [`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.lean#L105-L110) [#978204] with dependencies `H1 → H2 → H3 → OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.H4`.
- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1` applies [`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L52-L56) [#978198] with dependencies `H1 → H2 → H3 → OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.H3`.
- [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H1.lean#L5657-L5676) [#257084] discharges `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H1` [#978207] — `∀ (M : Type) [TopologicalSpace M] [T2Space M] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) M], M ≃ₕ Metric.sphere (0 : EuclideanSpace ℝ (Fin 5)) 1 → CompactSpace M`.
- [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H2.lean#L179-L180) [#4201405] discharges `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H2` [#978208] — `SimplyConnectedSpace (Metric.sphere (0 : EuclideanSpace ℝ (Fin 5)) 1)`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H3.lean) for solved input `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H3` [#978209] — `IsZero (((singularHomologyFunctor AddCommGrpCat 2).obj (AddCommGrpCat.of ℤ)).obj (TopCat.of (Metric.sphere (0 : EuclideanSpace ℝ (Fin 5)) 1)))`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H1.lean) for solved input `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H1` [#978201] — `∀ (M : Type) [TopologicalSpace M] [T2Space M] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) M] [SimplyConnectedSpace M] (p : M), SimplyConnectedSpace (↥(({p} : Set M)ᶜ))`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H2.lean) for solved input `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H2` [#978202] — `∀ (M : Type) [TopologicalSpace M] [T2Space M] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) M] (p : M), IsZero (((singularHomologyFunctor AddCommGrpCat 2).obj (AddCommGrpCat.of ℤ)).obj (TopCat.of M)) → IsZero (((singularHomologyFunctor AddCommGrpCat 2).obj (AddCommGrpCat.of ℤ)).obj (TopCat.of (↥(({p} : Set M)ᶜ))))`.
- [Proof file](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H3.lean) for solved input `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H3` [#978197] — `∀ (n : ℕ) (X : Type) [TopologicalSpace X] [T2Space X] [LocallyCompactSpace X] [SecondCountableTopology X], (∀ K : Set X, IsCompact K → ∃ f : EuclideanSpace ℝ (Fin n) → X, IsOpenEmbedding f ∧ K ⊆ range f) → Nonempty (X ≃ₜ EuclideanSpace ℝ (Fin n))`.

## Remaining Lean goal

`PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H1` · [`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L23-L31) [#978195]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) X] [SecondCountableTopology X] [SimplyConnectedSpace X], IsZero (((singularHomologyFunctor AddCommGrpCat 2).obj (AddCommGrpCat.of ℤ)).obj (TopCat.of X)) → (∀ K : Set X, IsCompact K → ∃ g : ↥(({0} : Set (EuclideanSpace ℝ (Fin 4)))ᶜ) → X, IsOpenEmbedding g ∧ Disjoint K (range g) ∧ IsCompact (range g)ᶜ) → ContractibleSpace X
```

`PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H2` · [`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3301b4aad2e73f38eda1e35db40dc238aaca991f/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L34-L41) [#978196]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) X] [SecondCountableTopology X] [ContractibleSpace X], (∀ K : Set X, IsCompact K → ∃ g : ↥(({0} : Set (EuclideanSpace ℝ (Fin 4)))ᶜ) → X, IsOpenEmbedding g ∧ Disjoint K (range g) ∧ IsCompact (range g)ᶜ) → ∀ K : Set X, IsCompact K → ∃ f : EuclideanSpace ℝ (Fin 4) → X, IsOpenEmbedding f ∧ K ⊆ range f
```

## Proof lead

Exhaust the punctured manifold by compact sets. Use a chart at the missing point to identify a standard end, then isolate the step turning end control into a contraction. Conversely seek a nested family of open four-cells containing successively larger compact sets. Individual coordinate charts need not contain a prescribed compactum. [#978195] [#978196]

## Verification

2026-12-31 · Wiki index `3301b4aad2e73f38eda1e35db40dc238aaca991f`. The [frontier](https://wiki.lefttosolve.com/api/frontier/PoincareConjecture.poincare_conjecture.variants.dimension_four) selects 2 open input(s). Only the declarations on this route were checked. The linked indexed declarations and brief supply the statements and statuses. No independent Lean replay or upstream main check. The proposed argument remains unverified. [#978211]

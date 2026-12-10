## Summary

**Left to Solve ID** `PoincareConjecture.poincare_conjecture.variants.dimension_four`

PoincareConjecture — dimension four

[Wiki problem](https://wiki.lefttosolve.com/api/problem/PoincareConjecture.poincare_conjecture.variants.dimension_four). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Millennium/Poincare.lean#L73).

```lean
theorem poincare_conjecture.variants.dimension_four : ConjectureFor 4
```

## Reduction tree

- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1` uses the conditional theorem `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.main` [#1043472] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.lean#L54-L62).

```lean
H1 → H2 → H3 → H4 → type_of% @PoincareConjecture.poincare_conjecture.variants.dimension_four
```

- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1` uses the conditional theorem `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.main` [#1043465] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.lean#L105-L110).

```lean
H1 → H2 → H3 → OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.H4
```

- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1` uses the conditional theorem `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.main` [#1043459] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L52-L56).

```lean
H1 → H2 → H3 → OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.H3
```

## Open hypotheses

### `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H1`

`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.H1` [#1043456] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L23-L31).

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) X] [SecondCountableTopology X] [SimplyConnectedSpace X], IsZero (((singularHomologyFunctor AddCommGrpCat 2).obj (AddCommGrpCat.of ℤ)).obj (TopCat.of X)) → (∀ K : Set X, IsCompact K → ∃ g : ↥(({0} : Set (EuclideanSpace ℝ (Fin 4)))ᶜ) → X, IsOpenEmbedding g ∧ Disjoint K (range g) ∧ IsCompact (range g)ᶜ) → ContractibleSpace X
```

### `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H2`

`OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.H2` [#1043457] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.lean#L34-L41).

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ChartedSpace (EuclideanSpace ℝ (Fin 4)) X] [SecondCountableTopology X] [ContractibleSpace X], (∀ K : Set X, IsCompact K → ∃ g : ↥(({0} : Set (EuclideanSpace ℝ (Fin 4)))ᶜ) → X, IsOpenEmbedding g ∧ Disjoint K (range g) ∧ IsCompact (range g)ᶜ) → ∀ K : Set X, IsCompact K → ∃ f : EuclideanSpace ℝ (Fin 4) → X, IsOpenEmbedding f ∧ K ⊆ range f
```

## Useful lemmas

- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H1` is discharged by `OMA.solution` [#277521] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H1.lean#L5657-L5676).

```lean
OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.H1
```
- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H2` is discharged by `OMA.solution` [#277537] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H2.lean#L198-L199).

```lean
OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.H2
```
- The index marks `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1.H3` [#1043470] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.lean#L45-L46) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H3.lean).
- The index marks `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.H1` [#1043462] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.lean#L78-L80) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H1.lean).
- The index marks `OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1.H2` [#1043463] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.lean#L84-L89) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H2.lean).
- `PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H3` is discharged by `OMA.solution` [#277693] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H3.lean#L713-L716).

```lean
OMA.R_PoincareConjecture_poincare_conjecture_variants_dimension_four_R1_H4_R1_H3_R1.H3
```

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=PoincareConjecture.poincare_conjecture.variants.dimension_four)

**Proof lead (unverified).** For the singular-homology leaf, extract the exact excision and collar maps needed to carry higher-homology vanishing from the end. The compact-set engulfing statement for the contractible case is a separate geometric input and must preserve all four-dimensional chart assumptions.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.lean`, `proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H1.lean`, `proofs/PoincareConjecture.poincare_conjecture.variants.dimension_four.R1.H4.R1.H3.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

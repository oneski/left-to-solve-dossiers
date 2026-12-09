# Pardon's theorem

**Left to Solve ID** `Hilbert5.hilbert_smith_conjecture.variants.dimension_three`

## Summary

**Pardon's theorem** (2013): the Hilbert–Smith conjecture holds for connected 3-manifolds, see [Pardon 2013].

Root statement:

```lean
theorem hilbert_smith_conjecture.variants.dimension_three {X : Type*}
    [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X]
    [IsTopologicalGroup G] [LocallyCompactSpace G]
    [MulAction G X] [ContinuousSMul G X] [FaithfulSMul G X] :
    AdmitsLieGroupStructure G
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Hilbert5.hilbert_smith_conjecture.variants.dimension_three)
Frontier: openNeeded=5, ready=0, reduced=True, settled=False, progress={'open': 9, 'solved': 0, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.main` status `proved` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean`. Signature: `H1 → H2 → H3 → type_of% @Hilbert5.hilbert_smith_conjecture.variants.dimension_three`. [#964258]
- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.main` status `proved` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H2`. [#964225]
- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.main` status `proved` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`. Signature: `H1 → H2 → OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H3`. [#964232]

## Open hypotheses

Open leaves on the cheapest frontier path (5). `ready` is the wiki reuse flag, not a checked proof.

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H1` · [#964255] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean#L312-L319)
  File `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=1, claim=None.

```lean
∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [T2Space G], ¬ AdmitsLieGroupStructure G → (∀ V : Set G, IsOpen V → (1 : G) ∈ V → ∃ F : Subgroup G, F ≠ ⊥ ∧ Finite F ∧ (F : Set G) ⊆ V) ∨ (∃ (p : ℕ) (_ : Fact p.Prime) (f : ℤ_[p] → G), (∀ a b, f (a + b) = f a * f b) ∧ Continuous f ∧ Function.Injective f)
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.H1` · [#964223] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean#L49-L58)
  File `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ (X : Type) [TopologicalSpace X] [T2Space X] (e : OpenPartialHomeomorph X (EuclideanSpace ℝ (Fin 3))) (a : EuclideanSpace ℝ (Fin 3)) (r : ℝ), 0 < r → closedBall a (2*r) ⊆ e.target → ∀ (p : ℕ) (g : Equiv.Perm X), p.Prime → g^p = 1 → (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X…`

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.H2` · [#964224] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean#L61-L66)
  File `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) (g : Equiv.Perm X), p.Prime → g^p = 1 → (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X → X)) → (∃ V : Set X, IsOpen V ∧ V.Nonempty ∧ ∀ y ∈ V, g y = y) → g = 1
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.H1` · [#964230] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean#L141-L146)
  File `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] X] [ContinuousVAdd ℤ_[p] X], (∀ x : X, ∃ V ∈ 𝓝 x, ∃ k : ℕ, ∀ y ∈ V, (p:ℤ_[p])^k +ᵥ y = y) → ∃ m : ℕ, ∀ y : X, (p:ℤ_[p])^m +ᵥ y = y
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2` · `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.H2` · [#964231] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean#L151-L158)
  File `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ (Y : Type) [TopologicalSpace Y] [T2Space Y] [ConnectedSpace Y] (e : Y → EuclideanSpace ℝ (Fin 3)), IsOpenEmbedding e → ∀ (y₀ : Y) (r : ℝ), 0 < r → Metric.ball (e y₀) r ⊆ range e → range e ⊆ Metric.ball (e y₀) (r+r/1024) → ∀ (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] Y] [Continuou…`

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.firstCountable_of_chartedSpace` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean` status `proved`. `{n : ℕ} {X : Type*} [TopologicalSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin n)) X] : FirstCountableTopology X` [#964247]
- `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.small_closure_of_firstCountable_t2` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean` status `proved`. `{X : Type*} [TopologicalSpace X] [T2Space X] [FirstCountableTopology X] {S : Set X} [Small.{0} S] : Small.{0} (closure S)` [#964248]
- `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.small_of_connected_t2_manifold` in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean` status `proved`. `{n : ℕ} {X : Type*} [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin n)) X] : Small.{0} X` [#964249]

## Attempts and obstacles

The failure index for target `Hilbert5.hilbert_smith_conjecture.variants.dimension_three` returned no reports.
`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1` has ready=false. No reuse proof was compared.
`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2` has ready=false. No reuse proof was compared.
`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1` has ready=false. No reuse proof was compared.
`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1`, `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1`, `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2`, `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1`, `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.lean` is not in the indexed file list. Leaf proof paths checked: proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.lean, proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1.lean, proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2.lean, proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1.lean, proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.

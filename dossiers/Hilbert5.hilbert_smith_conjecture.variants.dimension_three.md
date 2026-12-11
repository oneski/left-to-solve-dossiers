## Summary

**Pardon's theorem** · `Hilbert5.hilbert_smith_conjecture.variants.dimension_three`

A locally compact topological group acting continuously and faithfully on a connected 3-manifold should admit a Lie group structure. The catalog identifies this case with Pardon’s theorem.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/HilbertProblems/5.lean#L119). Root target checked against `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.main` [#963316].

```lean
theorem hilbert_smith_conjecture.variants.dimension_three {X : Type*}
    [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X]
    [IsTopologicalGroup G] [LocallyCompactSpace G]
    [MulAction G X] [ContinuousSMul G X] [FaithfulSMul G X] :
    AdmitsLieGroupStructure G
```

## Reduction tree

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1` uses `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.main` [#963316] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean`.

```lean
H1 → H2 → H3 → type_of% @Hilbert5.hilbert_smith_conjecture.variants.dimension_three
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1` uses `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H1_R1.main` [#2106512] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.lean`. Source credit @Toniii5422.

```lean
H1 → H2 → OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H1
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1` uses `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.main` [#963283] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`. Source credit @chenran818.

```lean
H1 → H2 → OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H2
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1` uses `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.main` [#963290] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`.

```lean
H1 → H2 → OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1.H3
```

## Open hypotheses

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.H1` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H1_R1.H1` [#2106509] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.lean`.

```lean
∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [T2Space G], (∃ U ∈ 𝓝 (1 : G), ∀ K : Subgroup G, (K : Set G) ⊆ U → K = ⊥) → AdmitsLieGroupStructure G
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.H2` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H1_R1.H2` [#2106510] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.lean`.

```lean
∀ (A : Type) [Group A] [TopologicalSpace A] [IsTopologicalGroup A] [CompactSpace A] [T2Space A] (g : A), Dense (Subgroup.zpowers g : Set A) → orderOf g = 0 → (∃ F : Subgroup A, F ≠ ⊥ ∧ Finite F) ∨ (∃ (p : ℕ) (_ : Fact p.Prime) (f : ℤ_[p] → A), (∀ a b, f (a + b) = f a * f b) ∧ Continuous f ∧ Function.Injective f)
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.H1` [#963281] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`.

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] (e : OpenPartialHomeomorph X (EuclideanSpace ℝ (Fin 3))) (a : EuclideanSpace ℝ (Fin 3)) (r : ℝ), 0 < r → closedBall a (2*r) ⊆ e.target → ∀ (p : ℕ) (g : Equiv.Perm X), p.Prime → g^p = 1 → (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X → X)) → (∀ i < p, ∀ y ∈ e.symm '' closedBall a (2*r), (g^i) y ∈ e.source ∧ dist (e ((g^i) y)) (e y) < r/4) → ∀ y ∈ e.source ∩ e ⁻¹' ball a r, g y = y
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H2_R1.H2` [#963282] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean`.

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) (g : Equiv.Perm X), p.Prime → g^p = 1 → (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X → X)) → (∃ V : Set X, IsOpen V ∧ V.Nonempty ∧ ∀ y ∈ V, g y = y) → g = 1
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.H1` [#963288] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`.

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] X] [ContinuousVAdd ℤ_[p] X], (∀ x : X, ∃ V ∈ 𝓝 x, ∃ k : ℕ, ∀ y ∈ V, (p:ℤ_[p])^k +ᵥ y = y) → ∃ m : ℕ, ∀ y : X, (p:ℤ_[p])^m +ᵥ y = y
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2` is `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H3_R1.H2` [#963289] in `reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean`.

```lean
∀ (Y : Type) [TopologicalSpace Y] [T2Space Y] [ConnectedSpace Y] (e : Y → EuclideanSpace ℝ (Fin 3)), IsOpenEmbedding e → ∀ (y₀ : Y) (r : ℝ), 0 < r → Metric.ball (e y₀) r ⊆ range e → range e ⊆ Metric.ball (e y₀) (r+r/1024) → ∀ (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] Y] [ContinuousVAdd ℤ_[p] Y], (∀ (z : ℤ_[p]) (y : Y), dist (e (z +ᵥ y)) (e y) ≤ r/1024) → FaithfulVAdd ℤ_[p] Y → ∃ W : Set Y, IsOpen W ∧ y₀ ∈ W ∧ ∃ m : ℕ, ∀ y ∈ W, (p:ℤ_[p])^m +ᵥ y=y
```

## Useful lemmas

- `OMA.R_Hilbert5_hilbert_smith_conjecture_variants_dimension_three_R1_H1_R1.dense_zpowers_in_closure` [#2106511]

```lean
{G : Type} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] (g : G) : Dense (Subgroup.zpowers (⟨g, (Subgroup.zpowers g).le_topologicalClosure (Subgroup.mem_zpowers g)⟩ : (Subgroup.zpowers g).topologicalClosure) : Set (Subgroup.zpowers g).topologicalClosure)
```

## Attempts and obstacles

The frontier separates the no-small-subgroups recognition theorem, the compact monothetic subgroup dichotomy, and local and global action obstructions. For the p-adic action branch, formalize the passage from neighborhood-wise stabilizer powers to a uniform power before using it in the global argument.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-09T22:20:53.728Z). Reviewed 2026-12-11 against wiki index `e064b7bd2606381de9aef72aa9f5a3fa2e8f5ab2` and upstream main `9ad03f900f93d53d9749405729f462892a265495`. Exact proof paths checked on main: `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2.lean`. Checked 90 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:54:26.925Z) and the signed submission queue. No new Lean proof was run.

Neither feed returned a pending match for the checked paths.

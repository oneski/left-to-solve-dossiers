# Pardon's theorem

**Left to Solve ID** `Hilbert5.hilbert_smith_conjecture.variants.dimension_three`

## Summary

A locally compact topological group acting continuously and faithfully on a connected 3-manifold should admit a Lie group structure. The catalog identifies this case with Pardon’s theorem.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/HilbertProblems/5.lean#L119) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Hilbert5.hilbert_smith_conjecture.variants.dimension_three)

```lean
theorem hilbert_smith_conjecture.variants.dimension_three {X : Type*}
    [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X]
    [IsTopologicalGroup G] [LocallyCompactSpace G]
    [MulAction G X] [ContinuousSMul G X] [FaithfulSMul G X] :
    AdmitsLieGroupStructure G
```

## Reduction tree

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean#L341-L453) [#964258] `Hilbert5.hilbert_smith_conjecture.variants.dimension_three` from `H1`, `H2`, `H3`.
  - `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean#L68-L114) [#964225] `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2` from `H1`, `H2`.
  - `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean#L160-L199) [#964232] `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3` from `H1`, `H2`.

## Open hypotheses

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.lean#L312-L319) [#964255]

```lean
∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [LocallyCompactSpace G] [T2Space G],
    ¬ AdmitsLieGroupStructure G →
      (∀ V : Set G, IsOpen V → (1 : G) ∈ V →
        ∃ F : Subgroup G, F ≠ ⊥ ∧ Finite F ∧ (F : Set G) ⊆ V) ∨
      (∃ (p : ℕ) (_ : Fact p.Prime) (f : ℤ_[p] → G),
        (∀ a b, f (a + b) = f a * f b) ∧ Continuous f ∧ Function.Injective f)
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean#L49-L58) [#964223]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X]
    (e : OpenPartialHomeomorph X (EuclideanSpace ℝ (Fin 3)))
    (a : EuclideanSpace ℝ (Fin 3)) (r : ℝ),
    0 < r → closedBall a (2*r) ⊆ e.target →
    ∀ (p : ℕ) (g : Equiv.Perm X), p.Prime → g^p = 1 →
      (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X → X)) →
      (∀ i < p, ∀ y ∈ e.symm '' closedBall a (2*r),
        (g^i) y ∈ e.source ∧ dist (e ((g^i) y)) (e y) < r/4) →
      ∀ y ∈ e.source ∩ e ⁻¹' ball a r, g y = y
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.lean#L61-L66) [#964224]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) (g : Equiv.Perm X),
    p.Prime → g^p = 1 →
    (∀ i < p, Continuous ((g^i : Equiv.Perm X) : X → X)) →
    (∃ V : Set X, IsOpen V ∧ V.Nonempty ∧ ∀ y ∈ V, g y = y) → g = 1
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean#L141-L146) [#964230]

```lean
∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin 3)) X] (p : ℕ) [Fact p.Prime]
    [AddAction ℤ_[p] X] [ContinuousVAdd ℤ_[p] X],
    (∀ x : X, ∃ V ∈ 𝓝 x, ∃ k : ℕ, ∀ y ∈ V, (p:ℤ_[p])^k +ᵥ y = y) →
    ∃ m : ℕ, ∀ y : X, (p:ℤ_[p])^m +ᵥ y = y
```

- `Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.lean#L151-L158) [#964231]

```lean
∀ (Y : Type) [TopologicalSpace Y] [T2Space Y] [ConnectedSpace Y]
    (e : Y → EuclideanSpace ℝ (Fin 3)), IsOpenEmbedding e → ∀ (y₀ : Y) (r : ℝ), 0 < r →
    Metric.ball (e y₀) r ⊆ range e → range e ⊆ Metric.ball (e y₀) (r+r/1024) →
    ∀ (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] Y] [ContinuousVAdd ℤ_[p] Y],
      (∀ (z : ℤ_[p]) (y : Y), dist (e (z +ᵥ y)) (e y) ≤ r/1024) →
      FaithfulVAdd ℤ_[p] Y →
      ∃ W : Set Y, IsOpen W ∧ y₀ ∈ W ∧ ∃ m : ℕ, ∀ y ∈ W, (p:ℤ_[p])^m +ᵥ y=y
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2`. Derive continuity of the inverse from the finite-order relation g^p=1 and continuity of the listed powers. Then identify the prime-order homeomorphism rigidity theorem needed to extend identity from the specified nonempty open set.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/4b4de7e6afec319712ba4bed61a3e44c16606002/proofs), revision `4b4de7e6afec319712ba4bed61a3e44c16606002`. Exact proof paths checked: `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H2.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.R1.H3.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.variants.dimension_three.lean`.

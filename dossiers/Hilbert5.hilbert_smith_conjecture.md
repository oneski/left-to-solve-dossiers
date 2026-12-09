# Hilbert–Smith conjecture

**Left to Solve ID** `Hilbert5.hilbert_smith_conjecture`

## Summary

**Hilbert–Smith conjecture**: every locally compact topological group acting continuously
and faithfully on a connected finite-dimensional topological manifold is a Lie group.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/HilbertProblems/5.lean#L89) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Hilbert5.hilbert_smith_conjecture)

```lean
theorem hilbert_smith_conjecture {X : Type*}
    [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
    [ChartedSpace (EuclideanSpace ℝ (Fin n)) X]
    [IsTopologicalGroup G] [LocallyCompactSpace G]
    [MulAction G X] [ContinuousSMul G X] [FaithfulSMul G X] :
    AdmitsLieGroupStructure G
```

## Reduction tree

- `Hilbert5.hilbert_smith_conjecture.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.R1.lean#L1450-L1571) [#964220] `Hilbert5.hilbert_smith_conjecture` from `H1`, `H2`, `H3`.

## Open hypotheses

- `Hilbert5.hilbert_smith_conjecture.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.R1.lean#L1419-L1426) [#964217]

```lean
∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [LocallyCompactSpace G] [T2Space G],
    ¬ AdmitsLieGroupStructure G →
      (∀ V : Set G, IsOpen V → (1 : G) ∈ V →
        ∃ F : Subgroup G, F ≠ ⊥ ∧ Finite F ∧ (F : Set G) ⊆ V) ∨
      (∃ (p : ℕ) (_ : Fact p.Prime) (f : ℤ_[p] → G),
        (∀ a b, f (a + b) = f a * f b) ∧ Continuous f ∧ Function.Injective f)
```

- `Hilbert5.hilbert_smith_conjecture.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.R1.lean#L1432-L1438) [#964218]

```lean
∀ (n : ℕ), 2 ≤ n →
    ∀ (X : Type) [TopologicalSpace X] [T2Space X] [ConnectedSpace X]
      [ChartedSpace (EuclideanSpace ℝ (Fin n)) X],
      ∃ U : Set C(X, X), IsOpen U ∧ ContinuousMap.id X ∈ U ∧
        ∀ F : Subgroup (Equiv.Perm X), Finite F →
          (∀ e ∈ F, ∃ c : C(X, X), (c : X → X) = e ∧ c ∈ U) → F = ⊥
```

- `Hilbert5.hilbert_smith_conjecture.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Hilbert5.hilbert_smith_conjecture.R1.lean#L1443-L1448) [#964219]

```lean
∀ (n : ℕ), 2 ≤ n →
    ∀ {Y : Type} [TopologicalSpace Y] [T2Space Y] [ConnectedSpace Y] [SecondCountableTopology Y]
      [ChartedSpace (EuclideanSpace ℝ (Fin n)) Y]
      (p : ℕ) [Fact p.Prime] [AddAction ℤ_[p] Y] [ContinuousVAdd ℤ_[p] Y],
      ¬ FaithfulVAdd ℤ_[p] Y
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Hilbert5.hilbert_smith_conjecture.R1.H2`. Show the map from homeomorphisms of X to C(X,X) respects the compact-open neighborhood used for finite subgroups. Match a no-small-periodic-motions statement to the manifold hypotheses and conclude F=⊥ for the particular U.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/4b4de7e6afec319712ba4bed61a3e44c16606002/proofs), revision `4b4de7e6afec319712ba4bed61a3e44c16606002`. Exact proof paths checked: `proofs/Hilbert5.hilbert_smith_conjecture.R1.H1.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.R1.H2.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.R1.H3.lean`, `proofs/Hilbert5.hilbert_smith_conjecture.lean`.

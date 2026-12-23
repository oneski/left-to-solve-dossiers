## Summary

The goal is a disjoint out-branching and in-branching in sufficiently arc-strong digraphs of the stated layered width. [#1055739] [#1218517]

## Reduction tree

The first reduction splits equal and distinct roots. The second handles the distinct-root problem through reachability in the complement of an out-branching and a layer with a small exceptional set. [#1055736] [#1055740] [#2674691] [#1055736] [#1055740] [#2674691]

## Open hypotheses

**opg-arc-disjoint-out-branching-and-in-branching.R1.H1** [#1055738]

```lean
∃ k : ℕ, ∀ (V : Type) [Fintype V] (D : Digraph V) (w : ℕ), k ≤ w → IsArcStrong D w → LayeredWidth D w → ∀ u : V, ∃ B C : Set (V × V), IsOutBranching D u B ∧ IsInBranching D u C ∧ Disjoint B C
```

**opg-arc-disjoint-out-branching-and-in-branching.R1.H2.R1.H1** [#2674689]

```lean
∃ k : ℕ, ∀ (V : Type) [Fintype V] (D : Digraph V) (w m : ℕ) (label : V → ZMod m), k ≤ w → 4 ≤ m → w ≤ m → Even m → (∀ x y, D.Adj x y → label y = label x + 1) → (∀ x, w ≤ {y | D.Adj x y}.ncard ∧ {y | D.Adj x y}.ncard ≤ w + 1) → (∀ x, w ≤ {y | D.Adj y x}.ncard ∧ {y | D.Adj y x}.ncard ≤ w + 1) → (∀ x, {y | D.Adj x y}.ncard + {y | D.Adj y x}.ncard ≤ 2 * w + 1) → IsArcStrong D w → (∀ x, ∃ B C, IsOutBranching D x B ∧ IsInBranching D x C ∧ Disjoint B C) → ∀ u v, u ≠ v → ∃ B C, IsOutBranching D u B ∧ IsInBranching D u C ∧ Disjoint B C ∧ let R (x : V) := Relation.ReflTransGen (fun a b => D.Adj a b ∧ (a,b) ∉ B) u x R v ∨ ∃ j : ZMod m, {x | label x = j ∧ ¬ R x}.ncard ≤ w - 1
```

**opg-arc-disjoint-out-branching-and-in-branching.R1.H2.R1.H2** [#2674690]

```lean
∃ k : ℕ, ∀ (V : Type) [Fintype V] (D : Digraph V) (w m : ℕ) (label : V → ZMod m), k ≤ w → 4 ≤ m → w ≤ m → Even m → (∀ x y, D.Adj x y → label y = label x + 1) → (∀ x, w ≤ {y | D.Adj x y}.ncard ∧ {y | D.Adj x y}.ncard ≤ w + 1) → (∀ x, w ≤ {y | D.Adj y x}.ncard ∧ {y | D.Adj y x}.ncard ≤ w + 1) → (∀ x, {y | D.Adj x y}.ncard + {y | D.Adj y x}.ncard ≤ 2 * w + 1) → IsArcStrong D w → (∀ x, ∃ B C, IsOutBranching D x B ∧ IsInBranching D x C ∧ Disjoint B C) → ∀ u v, u ≠ v → ∀ B C, IsOutBranching D u B → IsInBranching D u C → Disjoint B C → let R (x : V) := Relation.ReflTransGen (fun a b => D.Adj a b ∧ (a,b) ∉ B) u x ¬ R v → (∃ j : ZMod m, {x | label x = j ∧ ¬ R x}.ncard = w - 1 ∧ ∀ y, label y = j + 1 → ¬ R y → {x | D.Adj x y ∧ (x,y) ∉ B} = {x | label x = j ∧ ¬ R x} ∧ ∃! a, R a ∧ D.Adj a y) → ∃ A, IsOutBranching D u A ∧ ∀ x, Relation.ReflTransGen (fun a b => D.Adj a b ∧ (a,b) ∉ A) x v
```

## Useful lemmas

Use the reduction as a conditional implication. [#1055736] [#1055740] [#2674691]

## Attempts and obstacles

The public failure list was empty at review. For a fixed out-branching try choosing one outgoing arc at each nonterminal vertex along a shortest remaining path to the target. Strictly decreasing path length would exclude cycles. The open difficulty is choosing the out-branching so those paths exist. [#1055738] [#2674689] [#2674690]

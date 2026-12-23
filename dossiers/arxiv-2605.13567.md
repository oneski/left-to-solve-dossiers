## Summary

The reduction leaves a finite configuration problem and two quantitative density gains for three-uniform hypergraphs. [#2284629] [#1072892]

## Reduction tree

The nested H2 uses two_colour to convert the absence of the specified odd return into a coloring. The configuration producing that relation is still needed. The outer density clauses separate the endpoint two ninths from the interval up to four ninths. [#2284676] [#2436159] [#2436158]

## Open hypotheses

**arxiv-2605.13567.R1.H2** [#2284630]

```lean
∃ c : ℝ, c > 0 ∧ ∀ ε : ℝ, ε > 0 → ∀ m : ℕ, 1 ≤ m → ∃ n0 : ℕ, ∀ n : ℕ, n0 ≤ n → ∀ E : Finset (Finset (Fin n)), (∀ e ∈ E, e.card = 3) → (E.card : ℝ) ≥ (2 / 9 + ε) * (n.choose 3 : ℝ) → ∃ S : Finset (Fin n), S.card = 3 * m ∧ ((E.filter (fun e => e ⊆ S)).card : ℝ) ≥ (2 / 9 + c) * ((3 * m).choose 3 : ℝ)
```

**arxiv-2605.13567.R1.H3** [#2284631]

```lean
∀ α : ℝ, 2 / 9 < α → α < 4 / 9 → ∃ c : ℝ, c > 0 ∧ ∀ ε : ℝ, ε > 0 → ∀ m : ℕ, 1 ≤ m → ∃ n0 : ℕ, ∀ n : ℕ, n0 ≤ n → ∀ E : Finset (Finset (Fin n)), (∀ e ∈ E, e.card = 3) → (E.card : ℝ) ≥ (α + ε) * (n.choose 3 : ℝ) → ∃ S : Finset (Fin n), S.card = 3 * m ∧ ((E.filter (fun e => e ⊆ S)).card : ℝ) ≥ (α + c) * ((3 * m).choose 3 : ℝ)
```

**arxiv-2605.13567.R1.H1.R1.H1** [#2436157]

```lean
∀ g : ℕ, 3 ≤ g → ∃ t : ℕ, 5 ≤ t ∧ ∃ D : Finset (Finset (Fin t)), (∀ e ∈ D, e.card = 3) ∧ (∀ u v : Fin t, u ≠ v → (D.filter (fun e => u ∈ e ∧ v ∈ e)).card = 2) ∧ (∀ W : Finset (Fin t), W.card ≤ g → (D.filter (fun e => e ⊆ W)).card ≤ W.card - 2) ∧ let R := fun e f : Finset (Fin t) => e ≠ f ∧ ∃ u v : Fin t, u ≠ v ∧ e ∈ D ∧ u ∈ e ∧ v ∈ e ∧ f ∈ D ∧ u ∈ f ∧ v ∈ f ∀ e, ¬ Relation.ReflTransGen (fun x y : Finset (Fin t) × Bool => R x.1 y.1 ∧ x.2 ≠ y.2) (e, false) (e, true)
```

## Useful lemmas

Accepted proof files for [arxiv-2605.13567.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/arxiv-2605.13567.R1.H1.R1.H2.lean). [#2436158]

## Attempts and obstacles

The public failure list was empty at review. First prove the configuration bounds independently of the coloring lemma. For the density clauses choose the positive gain before epsilon and the requested size. A gain tending to zero with either parameter would not establish the displayed quantifiers. [#2284630] [#2284631] [#2436157]

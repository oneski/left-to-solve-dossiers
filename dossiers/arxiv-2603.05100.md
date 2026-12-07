# Minimal toughness above one in noncomplete chordal graphs

**Left to Solve ID** `arxiv-2603.05100`

A noncomplete chordal graph is conjectured unable to be minimally tough above one. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/arxiv-2603.05100.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2603.05100)

## Reduction and accepted work

The indexed reduction [arxiv-2603.05100.R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/arxiv-2603.05100.R1.lean#L46-L49) derives its target from its named input hypotheses. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2603.05100.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-2603.05100.R1.H1` · [Lean declaration 957350](https://wiki.lefttosolve.com/api/decl/957350).

```lean
∀ (n : ℕ) (G : SimpleGraph (Fin n)) (t : ℚ), Chordal G → 1 < t → MinimallyTough G t → (∃ (m : ℕ) (bag : Fin (m+2) → Finset (Fin n)), (∀ i, G.IsClique (bag i : Set (Fin n))) ∧ (∀ x y, G.Adj x y → ∃ i, x ∈ bag i ∧ y ∈ bag i) ∧ (∀ x, ∃ i, x ∈ bag i) ∧ (∀ i j, i ≠ j → ¬bag i ⊆ bag j) ∧ (∀ i, 0 < i.val → ∃ j, j < i ∧ ∀ k, k < i → bag i ∩ bag k ⊆ bag j)) → (∃ x d : Fin 3 → Fin n, Pairwise (fun i j => G.Adj (x i) (x j)) ∧ Pairwise (fun i j => ¬ G.Adj (d i) (d j)) ∧ ∀ i j, G.Adj (x i) (d j) ↔ i = j) ∧ (∃ (z : Fin n) (d : Fin 3 ↪ Fin n), (∀ i, G.Adj z (d i)) ∧ Pairwise (fun i j => ¬ G.Adj (d i) (d j)))
```
- `arxiv-2603.05100.R1.H2` · [Lean declaration 957351](https://wiki.lefttosolve.com/api/decl/957351).

```lean
∀ (n : ℕ) (G : SimpleGraph (Fin n)), G ≠ ⊤ → Chordal G → ∃ (m : ℕ) (bag : Fin (m+2) → Finset (Fin n)), (∀ i, G.IsClique (bag i : Set (Fin n))) ∧ (∀ x y, G.Adj x y → ∃ i, x ∈ bag i ∧ y ∈ bag i) ∧ (∀ x, ∃ i, x ∈ bag i) ∧ (∀ i j, i ≠ j → ¬bag i ⊆ bag j) ∧ (∀ i, 0 < i.val → ∃ j, j < i ∧ ∀ k, k < i → bag i ∩ bag k ⊆ bag j)
```
- `arxiv-2603.05100.R1.H3` · [Lean declaration 957352](https://wiki.lefttosolve.com/api/decl/957352).

```lean
∀ (n : ℕ) (G : SimpleGraph (Fin n)) (t : ℚ), G ≠ ⊤ → Chordal G → 1 < t → ((∃ x d : Fin 3 → Fin n, Pairwise (fun i j => G.Adj (x i) (x j)) ∧ Pairwise (fun i j => ¬ G.Adj (d i) (d j)) ∧ ∀ i j, G.Adj (x i) (d j) ↔ i = j) ∧ (∃ (z : Fin n) (d : Fin 3 ↪ Fin n), (∀ i, G.Adj z (d i)) ∧ Pairwise (fun i j => ¬ G.Adj (d i) (d j)))) → ¬ MinimallyTough G t
```

## Proof lead

Construct a clique tree using a perfect elimination ordering and prove the running-intersection property for its bags. Then identify a minimal separator whose deletion or an incident edge deletion violates the required toughness minimality. Match the exact bag and forbidden-configuration conditions in the three leaves; a clique-tree existence theorem alone may only discharge the structural leaf. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/arxiv-2603.05100.lean`, `proofs/arxiv-2603.05100.R1.H1.lean`, `proofs/arxiv-2603.05100.R1.H2.lean`, `proofs/arxiv-2603.05100.R1.H3.lean`. The checks cover the indexed declarations and exact proof paths in the supplied upstream tree snapshot. Full Lean sources were not compiled; pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2603.05100)

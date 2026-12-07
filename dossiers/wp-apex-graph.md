# Apex graph

**Left to Solve ID** `wp-apex-graph`

A six-connected graph without a K6 minor should be an apex graph. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-apex-graph.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-apex-graph)

## Reduction and accepted work

The selected conditional route is [wp-apex-graph.R1](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/wp-apex-graph.R1.lean). Each reduction derives its parent only after its hypotheses are supplied.

No accepted proof file is listed on this selected route; the open inputs remain obligations.

## Remaining Lean goal

- **`wp-apex-graph.R1.H1`** — [declaration 1021753](https://wiki.lefttosolve.com/api/decl/1021753). Pinned context: [reductions/wp-apex-graph.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/wp-apex-graph.R1.lean).

```lean
∀ (V : Type) [Finite V] (G : SimpleGraph V), ¬ IsMinor (⊤ : SimpleGraph (Fin 5)) G → ¬ IsMinor (completeBipartiteGraph (Fin 3) (Fin 3)) G → IsPlanar G
```
- **`wp-apex-graph.R1.H2`** — [declaration 1021754](https://wiki.lefttosolve.com/api/decl/1021754). Pinned context: [reductions/wp-apex-graph.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/wp-apex-graph.R1.lean).

```lean
∃ N : ℕ, ∀ (V : Type) [Fintype V] (G : SimpleGraph V), N ≤ Fintype.card V → IsKVertexConnected G 6 → ¬ IsMinor (⊤ : SimpleGraph (Fin 6)) G → ∃ v : V, ¬ IsMinor (⊤ : SimpleGraph (Fin 5)) (G.induce ({v}ᶜ : Set V)) ∧ ¬ IsMinor (completeBipartiteGraph (Fin 3) (Fin 3)) (G.induce ({v}ᶜ : Set V))
```
- **`wp-apex-graph.R1.H3`** — [declaration 1021755](https://wiki.lefttosolve.com/api/decl/1021755). Pinned context: [reductions/wp-apex-graph.R1.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/reductions/wp-apex-graph.R1.lean).

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), (∀ (W : Type) [Fintype W] (G' : SimpleGraph W), Fintype.card V < Fintype.card W → IsKVertexConnected G' 6 → ¬ IsMinor (⊤ : SimpleGraph (Fin 6)) G' → ∃ w : W, ¬ IsMinor (⊤ : SimpleGraph (Fin 5)) (G'.induce ({w}ᶜ : Set W)) ∧ ¬ IsMinor (completeBipartiteGraph (Fin 3) (Fin 3)) (G'.induce ({w}ᶜ : Set W))) → IsKVertexConnected G 6 → ¬ IsMinor (⊤ : SimpleGraph (Fin 6)) G → ∃ v : V, ¬ IsMinor (⊤ : SimpleGraph (Fin 5)) (G.induce ({v}ᶜ : Set V)) ∧ ¬ IsMinor (completeBipartiteGraph (Fin 3) (Fin 3)) (G.induce ({v}ᶜ : Set V))
```

## Proof lead

H1 is the minor version of the planarity criterion and needs a bridge to the local IsPlanar definition. H3 asks for a size-enlargement construction preserving six-connectivity and K6 exclusion; combine it with H2 only after proving deletion witnesses descend to the original graph. This is an unverified research lead. No numerical range was tested or Lean checked for this dossier, and no reuse proof is proposed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were downloaded; the wiki reported no dossier and an open problem. The upstream `main` proof-tree snapshot at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/wp-apex-graph.lean`, `proofs/wp-apex-graph.R1.H1.lean`, `proofs/wp-apex-graph.R1.H2.lean`, `proofs/wp-apex-graph.R1.H3.lean`. Accepted paths above were checked against that snapshot. Evidence for declarations is the pinned wiki problem record and its declaration records; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked.

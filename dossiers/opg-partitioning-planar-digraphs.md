## Summary

**Left to Solve ID** `opg-partitioning-planar-digraphs`. The conjecture partitions a planar oriented graph into two induced acyclic subgraphs. [#1304817]

```lean
∀ (V : Type) [Fintype V] (G : Digraph V), IsOriented G → IsPlanar (SimpleGraph.fromRel G.Adj) → ∃ c : V → Fin 2, ∀ i, IsAcyclicOn G {v | c v = i}
```

## Reduction tree

- `opg-partitioning-planar-digraphs.R1` derives the root from `H1` [#1132213] and `H2` [#1132214] and `H3` [#1132215] and `H4` [#1132216]. [#1132217]
- `opg-partitioning-planar-digraphs.R1.H4.R1` derives `opg-partitioning-planar-digraphs.R1.H4` from `H1` [#1132210] and `H2` [#1132211]. [#1132212]
- The accepted `OMA.solution` for `opg-partitioning-planar-digraphs.R1.H1` discharges this input with type `OMA.R_opg_partitioning_planar_digraphs_R1.H1`. [#1132213] [#877429]
- The accepted `OMA.solution` for `opg-partitioning-planar-digraphs.R1.H2` discharges this input with type `OMA.R_opg_partitioning_planar_digraphs_R1.H2`. [#1132214] [#877433]
- The accepted `OMA.solution` for `opg-partitioning-planar-digraphs.R1.H3` discharges this input with type `OMA.R_opg_partitioning_planar_digraphs_R1.H3`. [#1132215] [#877436]

## Open hypotheses

- `opg-partitioning-planar-digraphs.R1.H4.R1.H1` [#1132210]

```lean
∀ (V : Type) [Fintype V] (G : Digraph V), 7 ≤ Fintype.card V → IsOriented G → IsPlanar (SimpleGraph.fromRel G.Adj) → (∀ u v, Relation.ReflTransGen G.Adj u v) → (∀ v, ∃ a b, a ≠ b ∧ G.Adj v a ∧ G.Adj v b) → (∀ v, ∃ a b, a ≠ b ∧ G.Adj a v ∧ G.Adj b v) → (¬ ∃ c : V → Fin 2, ∀ u v, G.Adj u v → c u ≠ c v) → (∀ u v w : V, ¬ (G.Adj u v ∧ G.Adj v w ∧ G.Adj w u)) → ∃ c : V → Fin 2, ∀ i, IsAcyclicOn G {x | c x = i}
```

- `opg-partitioning-planar-digraphs.R1.H4.R1.H2` [#1132211]

```lean
∀ (V : Type) [Fintype V] (G : Digraph V), 7 ≤ Fintype.card V → IsOriented G → IsPlanar (SimpleGraph.fromRel G.Adj) → (∀ u v, Relation.ReflTransGen G.Adj u v) → (∀ v, ∃ a b, a ≠ b ∧ G.Adj v a ∧ G.Adj v b) → (∀ v, ∃ a b, a ≠ b ∧ G.Adj a v ∧ G.Adj b v) → (¬ ∃ c : V → Fin 2, ∀ u v, G.Adj u v → c u ≠ c v) → (∃ u v w : V, G.Adj u v ∧ G.Adj v w ∧ G.Adj w u) → ∃ c : V → Fin 2, ∀ i, IsAcyclicOn G {x | c x = i}
```

## Useful lemmas

Use a minimal counterexample and seek an extension lemma for deleting a low-degree planar configuration and recoloring it with two acyclic classes. Analyze triangle-free graphs and graphs containing a directed triangle separately, preserving the exact degree, connectivity, and nonbipartite hypotheses. This is a proposed proof route. [#1132210] [#1132211]

## Attempts and obstacles

- Report `396663ebbbda98998eeb81e7` on `opg-partitioning-planar-digraphs`: The earlier check matched orientation, planarity and acyclicity to the exact root. It stopped at the open two-color assertion; the three-color bound does not yield either residual two-color branch. [#1132210] [#1132211]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-partitioning-planar-digraphs.lean`, `proofs/opg-partitioning-planar-digraphs.R1.H4.R1.H1.lean`, `proofs/opg-partitioning-planar-digraphs.R1.H4.R1.H2.lean`. No independent Lean build was run.

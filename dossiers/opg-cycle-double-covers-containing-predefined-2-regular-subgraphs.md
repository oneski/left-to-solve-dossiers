# Cycle double covers with prescribed cycles

**Left to Solve ID** `opg-cycle-double-covers-containing-predefined-2-regular-subgraphs` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs)

## Summary

In a finite two-connected cubic graph, include every cycle of a given two-regular subgraph in a cycle double cover when deleting its edges leaves a connected graph. [`OMA.S_opg_cycle_double_covers_containing_predefined_2_regular_subgraphs.main`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/statements/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.lean#L42-L48) [#1218753]

## Reduction tree

The current route uses opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1, opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3. Its remaining leaves are listed below.

[`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.lean#L340-L350) [#1056375] is conditional on `H1 → H2 → type_of% @OMA.S_opg_cycle_double_covers_containing_predefined_2_regular_subgraphs.main`.
[`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.lean#L356-L365) [#2612160] is conditional on `H1 → H2 → OMA.R_opg_cycle_double_covers_containing_predefined_2_regular_subgraphs_R1.H2`.
[Proof of opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/proofs/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H1.lean#L1659-L1664) [#1056373]

## Open hypotheses

- [`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.lean#L31-L44) [#2612142]

  `∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj], 6 ≤ Fintype.card V → Even (Fintype.card V) → IsKConnected G 2 → G.IsRegularOfDegree 3 → (¬ ∃ c : Sym2 V → Fin 3, ∀ u v w : V, G.Adj u v → G.Adj u w → v ≠ w → c s(u, v) ≠ c s(u, w)) → G.CliqueFree 3 → ∀ S : G.Subgraph, S.edgeSet.Nonempty → IsTwoRegular S → (G.deleteEdges S.edgeSet).Connected → ∃ 𝒞 : Set G.Subgraph, (∀ C ∈ 𝒞, IsCycleSubgraph C) ∧ (∀ e ∈ G.edgeSet, {C ∈ 𝒞 | e ∈ C.edgeSet}.ncard = 2) ∧ ∀ C : G.Subgraph, C ≤ S → IsCycleSubgraph C → C ∈ 𝒞`
- [`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.lean#L47-L60) [#2612143]

  `∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj], 6 ≤ Fintype.card V → Even (Fintype.card V) → IsKConnected G 2 → G.IsRegularOfDegree 3 → (¬ ∃ c : Sym2 V → Fin 3, ∀ u v w : V, G.Adj u v → G.Adj u w → v ≠ w → c s(u, v) ≠ c s(u, w)) → ¬ G.CliqueFree 3 → ∀ S : G.Subgraph, S.edgeSet.Nonempty → IsTwoRegular S → (G.deleteEdges S.edgeSet).Connected → ∃ 𝒞 : Set G.Subgraph, (∀ C ∈ 𝒞, IsCycleSubgraph C) ∧ (∀ e ∈ G.edgeSet, {C ∈ 𝒞 | e ∈ C.edgeSet}.ncard = 2) ∧ ∀ C : G.Subgraph, C ≤ S → IsCycleSubgraph C → C ∈ 𝒞`

## Useful lemmas

The accepted proof obtains an unrestricted cover from bridgelessness and transfers it to a set of subgraphs. For nonempty prescriptions R3 leaves non-three-edge-colourable graphs, split according to whether they contain a triangle.

- [`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.lean#L328-L338) [#1056374] (open) `∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj], 6 ≤ Fintype.card V → Even (Fintype.card V) → IsKConnected G 2 → G.IsRegularOfDegree 3 → ∀ S : G.Subgraph, S.edgeSet.Nonempty → IsTwoRegular S → (G.deleteEdges S.edgeSet).Connected → ∃ 𝒞 : Set G.Subgraph, (∀ C ∈ 𝒞, IsCycleSubgraph C) ∧ (∀ e ∈ G.edgeSet, {C ∈ 𝒞 | e ∈ C.edgeSet}.ncard = 2) ∧ ∀ C : G.Subgraph, C ≤ S → IsCycleSubgraph C → C ∈ 𝒞`
- [`opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5a4ca6e1ba8068a09823df4978631557f26039da/reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.lean#L316-L324) [#1056373] (solved) `∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj], 6 ≤ Fintype.card V → Even (Fintype.card V) → IsKConnected G 2 → G.IsRegularOfDegree 3 → ∃ 𝒞 : Set G.Subgraph, (∀ C ∈ 𝒞, IsCycleSubgraph C) ∧ (∀ e ∈ G.edgeSet, {C ∈ 𝒞 | e ∈ C.edgeSet}.ncard = 2)`

## Attempts and obstacles

In the triangle-free case reserve each prescribed component once, then seek a cycle decomposition with multiplicity one on its edges and two elsewhere. Prove distinctness before taking a set. In the triangle case try contracting a triangle and tabulate lifts by the intersection with the prescription. Handle coincident external neighbours and prove connectivity after deletion survives before invoking induction. Both constructions are unverified.

Reviewed 2026-12-17 at wiki index `5a4ca6e1ba8068a09823df4978631557f26039da` against upstream main `97a671119967f4f19f9842e729e0e1fc396321b9`. Checked paths `proofs/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H1.lean` `proofs/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.H1.lean` `proofs/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.H2.lean` `proofs/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.lean` `reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.H2.R3.lean` `reductions/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.R1.lean` `statements/opg-cycle-double-covers-containing-predefined-2-regular-subgraphs.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

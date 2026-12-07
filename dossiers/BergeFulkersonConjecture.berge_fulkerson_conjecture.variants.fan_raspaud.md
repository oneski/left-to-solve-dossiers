# The Fan–Raspaud conjecture (1994).

**Left to Solve ID** `BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud`

**The Fan–Raspaud conjecture (1994).**

Every bridgeless cubic graph has three perfect matchings with no edge common to all three.
This would follow from the Berge–Fulkerson conjecture.

*Reference:* [FR94].

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BergeFulkersonConjecture.lean#L95) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud) · [Problem record](https://wiki.lefttosolve.com/api/problem/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud)

## Reduction and accepted work

Selected frontier route: `BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3`. Reduction theorems derive their target conditionally; they do not prove the remaining leaf.

- [Pinned `BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.lean)

Supporting solved hypothesis [`OMA.R_BergeFulkersonConjecture_berge_fulkerson_conjecture_variants_fan_raspaud_R3.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.lean#L13-L18): A cubic graph is claw-free exactly when each vertex belongs to a triangle. For this class see Zerafa, https://arxiv.org/abs/2609.28118.

Accepted proof files on this route (their node names identify the discharged hypotheses):

- [`proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.H1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.H1.lean)

## Remaining Lean goal

Open leaf **`BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.H2`**: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.lean#L21-L26) · [declaration record](https://wiki.lefttosolve.com/api/decl/805588).

```lean
Prop := ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], IsCubic G → G.IsBridgeless → (∃ v : V, ∀ a b : V, G.Adj v a → G.Adj v b → ¬ G.Adj a b) → ∃ M : Fin 3 → G.Subgraph, (∀ i, (M i).IsPerfectMatching) ∧ ∀ e, ¬ (e ∈ (M 0).edgeSet ∧ e ∈ (M 1).edgeSet ∧ e ∈ (M 2).edgeSet)
```

The frontier marks no ready reuse proof for this leaf. No candidate `OMA.solution` was downloaded or checked with `oma.sh check`.

## Proof lead

Use a triangle-free neighborhood vertex to set up a local matching reduction. Construct three perfect matchings with no common edge and prove that the reduction lifts them without creating a triple-covered edge. This lead is proposed and unverified; no published theorem is asserted to match the exact goal.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built `2026-12-07T18:41:45.201Z`). The wiki dossier endpoint reported no dossier and the local destination was absent. The supplied upstream `main` snapshot is `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`; its proofs tree was checked for exact paths `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.lean`, `proofs/BergeFulkersonConjecture.berge_fulkerson_conjecture.variants.fan_raspaud.R3.H2.lean`, all absent. Leaf wording and solved statuses come from the problem declaration record; full Lean sources were not downloaded. Batch-20 supplies the selected frontier, so this is snapshot evidence rather than a fresh desk or pending-submission check. No claims, submissions, or Lean compilation were performed.

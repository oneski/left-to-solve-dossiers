# Uniquely restricted matchings in subcubic graphs and bridges

**Left to Solve ID** `arxiv-1805.00840` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1805.00840) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1805.00840.lean#L30-L35)

## Summary

The root states that every connected subcubic graph other than `K₃,₃` has a uniquely restricted matching of size at least `(m + b)/6`, where `m` is the number of edges and `b` the number of bridges. This is Conjecture 2 of Fürst, Henning and Rautenbach. [#1062317]

## Reduction tree

The root [`main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1805.00840.lean#L30-L35) [#1062317] is not proved in one step. It is derived by the reduction node the reduction node `arxiv-1805.00840.R1` from the hypotheses [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1174-L1179) [#987748] [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1212-L1228) [#987750]; the reduction result [`main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1272-L1280) [#987752] carries the arrow type `H1 → … → type_of% @OMA.S_arxiv_1805_00840.main`, and the proof files [`main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/arxiv-1805.00840.lean#L1328-L1336) [#283788] [`solution`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/proofs/arxiv-1805.00840.lean#L2412-L2415) [#283794] discharge those hypotheses. The frontier is closed: `settled=true`, `reduced=true`, `disproved=false`, `openNeeded=0`, no leaves and `progress = {"open": 0, "solved": 3, "closed": true}`. The relevant pinned paths are `proofs/arxiv-1805.00840.R1.H1.lean`, `proofs/arxiv-1805.00840.R1.H2.lean`, `proofs/arxiv-1805.00840.lean`, `reductions/arxiv-1805.00840.R1.lean`, `statements/arxiv-1805.00840.lean` (files: statements 1, proofs 3, reductions 1).

## Open hypotheses

None. Every hypothesis of the reduction is discharged, so no open goal remains: [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1174-L1179) [#987748] [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1212-L1228) [#987750] are `solved`, the reduction [`main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/reductions/arxiv-1805.00840.R1.lean#L1272-L1280) [#987752] is `proved`, and the root [`main`](https://github.com/lefttosolve2/open-math-agents/blob/78a5671e7ce42920894b0be3e79fa4c01eda6f02/statements/arxiv-1805.00840.lean#L30-L35) [#1062317] is `solved`. The root's pinned type is:

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
    G.Connected → (∀ v, G.degree v ≤ 3) →
    IsEmpty (G ≃g completeBipartiteGraph (Fin 3) (Fin 3)) →
    ∃ M : G.Subgraph, IsUniquelyRestricted M ∧
      G.edgeFinset.card + {e ∈ G.edgeSet | G.IsBridge e}.ncard ≤ 6 * M.edgeSet.ncard
```

## Useful lemmas

The reduction splits the bridgeless cubic case (H1) from the case with bridges (H2). The proof files are large: the H1 file proves `extend_matching`, `small_biclique`, `greedy_region` and `unweighted_without_biclique` with the six-region construction, while the H2 file proves `matching_induce_closed`, `matchings_agree_on_bridge` and `uniquelyRestricted_of_bridge_pieces` with a cut-sides analysis.

## Attempts and obstacles

No open leaf remains. The mechanism is that a maximal uniquely restricted matching in a cubic graph can be extended unless the graph is `K₃,₃`, and bridges are handled by gluing matchings across the cut. A reader should check `use_six_region` and `complementary_sides`, since those are where the two cases are closed.

**Verification (2026-12-15).** Wiki index at selection `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, live index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`, declaration served index `78a5671e7ce42920894b0be3e79fa4c01eda6f02`. Pinned Git blobs: `proofs/arxiv-1805.00840.R1.H1.lean` sha1 `f06ad6f3ecf432f470beedbeb34ef90ad0a0e82c` · `proofs/arxiv-1805.00840.R1.H2.lean` sha1 `9979727eafffe62284221bbe0f01694186a14b2d` · `proofs/arxiv-1805.00840.lean` sha1 `0e95ea735c57d7942a0d966a71c716385495adfb` · `reductions/arxiv-1805.00840.R1.lean` sha1 `bf97de419e74afd136d8410df04c77fb8a912b60` · `statements/arxiv-1805.00840.lean` sha1 `c7498f13e067fb15d7e14b0cc013cf1240ba7730`. File sha256: `proofs/arxiv-1805.00840.R1.H1.lean` sha256 `82e008c18e8db8f75a0b3a22ee187f273cd77ad04197826a6cd68d76689c3775` · `proofs/arxiv-1805.00840.R1.H2.lean` sha256 `2286a432e74d5ab5f93c0cf82650ad2179ab9349097e9de48b69bfebb6962130` · `proofs/arxiv-1805.00840.lean` sha256 `a8de785c37a8e872ea924d78da64658234a9f99e40a0aae7d6b40c48ecfc012c` · `reductions/arxiv-1805.00840.R1.lean` sha256 `48f14b1a13ce9a3f99e97bf636ead67be0dd2f628fb8c90fe189f9837d2e3dc6` · `statements/arxiv-1805.00840.lean` sha256 `8a8910fe177f4d74ad2f951cb1b47603da84305017c4650e3c6e3fd263a48f41`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.

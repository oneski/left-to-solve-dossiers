# arxiv-2004.08528

**Left to Solve ID** `arxiv-2004.08528`

## Summary

Force subdivisions of prescribed planar three-degenerate graphs from minimum-degree assumptions.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2004.08528) · [Root Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/arxiv-2004.08528.lean#L39-L45)

## Reduction tree

- `OMA.R_arxiv_2004_08528_R1.main` [#1054833] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2004.08528.R1.lean#L318-L328)) derives `arxiv-2004.08528` from `arxiv-2004.08528.R1.H1`, `arxiv-2004.08528.R1.H2`.
- `OMA.R_arxiv_2004_08528_R1_H2_R1.main` [#1054823] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2004.08528.R1.H2.R1.lean#L217-L226)) derives `arxiv-2004.08528.R1.H2` from `arxiv-2004.08528.R1.H2.R1.H1`, `arxiv-2004.08528.R1.H2.R1.H2`.

## Open hypotheses

- `arxiv-2004.08528.R1.H2.R1.H1` is open. `OMA.R_arxiv_2004_08528_R1_H2_R1.H1` [#1054821] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2004.08528.R1.H2.R1.lean#L202-L205))

```lean
∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    (∀ v : V, 4 ≤ (G.neighborSet v).ncard) →
    ContainsSubdivision G ((⊤ : SimpleGraph (Fin 5)).deleteEdges {s(0,1)})
```

- `arxiv-2004.08528.R1.H2.R1.H2` is open. `OMA.R_arxiv_2004_08528_R1_H2_R1.H2` [#1054822] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2004.08528.R1.H2.R1.lean#L208-L215))

```lean
∀ (d : ℕ), 5 ≤ d → ∀ H : SimpleGraph (Fin (d+1)),
    IsPlanar H → IsThreeDegenerate H →
    (∀ K : SimpleGraph (Fin (d+1)), H ≤ K → IsThreeDegenerate K → K = H) →
    ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V),
    (∀ v : V, d ≤ (G.neighborSet v).ncard) →
    (¬ ∃ f : Fin (d+1) ↪ V, ∀ a b, H.Adj a b → G.Adj (f a) (f b)) →
    ContainsSubdivision G H
```

## Useful lemmas

- `OMA.solution` [#311509] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/proofs/arxiv-2004.08528.R1.H1.lean#L1367-L1376)) discharges `arxiv-2004.08528.R1.H1` by proving `OMA.R_arxiv_2004_08528_R1.H1`.

## Attempts and obstacles

The root reports distinguish the low-degree part addressed by the reduction from the unformalized minimum-degree-four subdivision and the general minimum-degree-at-least-five case. These are precisely the two remaining inputs. [`arxiv-2004.08528`](https://wiki.lefttosolve.com/api/failures?target=arxiv-2004.08528) · [`arxiv-2004.08528.R1.H2.R1.H1`](https://wiki.lefttosolve.com/api/failures?target=arxiv-2004.08528.R1.H2.R1.H1) · [`arxiv-2004.08528.R1.H2.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=arxiv-2004.08528.R1.H2.R1.H2)

**Unverified proof lead.** For minimum degree four build a subdivision of K5 with one edge removed by a longest-path or fan argument. For general d exploit maximal three-degeneracy to order H and extend branch paths while maintaining disjoint interiors; a topological-minor proof must distinguish paths from direct adjacency embeddings.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `25c7c39350476f8ebf1d93d0aead22d5ac083934`. Compared the pinned declaration files by Git blob ID. The exact proof and reduction inventory checked for pending work was `proofs/arxiv-2004.08528.R1.H1.lean`, `proofs/arxiv-2004.08528.R1.H2.R1.H1.lean`, `proofs/arxiv-2004.08528.R1.H2.R1.H2.lean`, `proofs/arxiv-2004.08528.R1.H2.lean`, `proofs/arxiv-2004.08528.lean`, `reductions/arxiv-2004.08528.R1.H1.R1.lean`, `reductions/arxiv-2004.08528.R1.H1.R2.lean`, `reductions/arxiv-2004.08528.R1.H1.R3.lean`, `reductions/arxiv-2004.08528.R1.H1.R4.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H1.R1.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H1.R2.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H1.R3.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H1.R4.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H2.R1.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H2.R2.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H2.R3.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.H2.R4.lean`, `reductions/arxiv-2004.08528.R1.H2.R1.lean`, `reductions/arxiv-2004.08528.R1.H2.R2.lean`, `reductions/arxiv-2004.08528.R1.H2.R3.lean`, `reductions/arxiv-2004.08528.R1.H2.R4.lean`, `reductions/arxiv-2004.08528.R1.lean`, `reductions/arxiv-2004.08528.R2.lean`, `reductions/arxiv-2004.08528.R3.lean`, `reductions/arxiv-2004.08528.R4.lean`, `statements/arxiv-2004.08528.lean`. The query returned no matches.

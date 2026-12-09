# Multiset Dimensions of Trees

**Left to Solve ID** `arxiv-1908.05879`

## Summary

Let `G` be a connected graph and `W` a set of vertices of `G`. The representation multiset of
a vertex `v` with respect to `W` is the multiset `r_m(v|W)` of the distances between `v` and
the vertices of `W`. If `r_m(u|W) ≠ r_m(v|W)` for every pair of distinct vertices `u, v`, then
`W` is an m-resolving set of `G`. If `G` has an m-resolving set, the cardinality of a smallest
one is the multiset dimension `md(G)`; otherwise `md(G) = ∞`.

Conjecture 2 of the paper: let `T` be a tree on `n` vertices. If `md(T) < ∞`, then
`md(T) ≤ n - diam(T) + 1`, and the bound is sharp.

The formal target is the complete root below; the catalogue title can describe a broader question. [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1908.05879) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-1908.05879.lean#L46-L53).

## Reduction tree

`arxiv-1908.05879` → open root [#1065102] `OMA.S_arxiv_1908_05879.main`. The complete problem response contains only `statements/arxiv-1908.05879.lean`; it records no accepted reduction or proof. There is no reduced sibling hypothesis to substitute for this root.

## Open hypotheses

The only open leaf is the root node `arxiv-1908.05879`, [#1065102], with exact indexed signature:

```lean
(∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → (∃ W : Finset V, IsMResolving G W) → ∃ W : Finset V, IsMResolving G W ∧ W.card + G.diam ≤ Fintype.card V + 1) ∧ (∃ (n : ℕ) (G : SimpleGraph (Fin n)), G.IsTree ∧ (∃ W : Finset (Fin n), IsMResolving G W) ∧ ∀ W : Finset (Fin n), IsMResolving G W → n + 1 ≤ W.card + G.diam)
```

The statement uses the definitions and namespace in the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-1908.05879.lean#L46-L53); all quantifiers and side conditions above remain obligations.

## Useful lemmas

- [#1065101] `OMA.S_arxiv_1908_05879.IsMResolving` (definition): `W` is an m-resolving set of `G`: distinct vertices have distinct multisets of distances
to the vertices of `W`.. [Source](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-1908.05879.lean#L41-L42).

**Concrete proof lead (unverified).** Analyze how distance multisets distinguish leaves and branching vertices in a tree. Construct a resolving set meeting the diameter bound, then provide an explicit sharp family and prove a lower bound for every multiset-resolving set in it. This is a proposed route, not an accepted reduction or a Lean-checked proof.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this problem. This is an empty report list, not evidence that every proposed route works.

No candidate reuse proof was downloaded or checked, and no new computation or Lean compilation was performed for this dossier. Source comments describing computations are background claims rather than checks performed here.

### Verification

Checked 2026-12-08. Wiki declaration-source commit `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`. The complete root and declaration list were inspected, and the dossier endpoint reported no existing dossier. Local `statements/arxiv-1908.05879.lean` matches pinned Git blob `2ec6ed6d92a75ef9abc3f6428312089051f405c6` byte for byte. Upstream main snapshot `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6` has complete proof and reduction trees: exact root path `proofs/arxiv-1908.05879.lean` is absent, and no descendant proof path with prefix `proofs/arxiv-1908.05879.` appears. The root itself is the leaf, so these are also the leaf paths checked. [Pinned upstream root location](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-1908.05879.lean). Pending submissions and desk availability were not checked. No claim or submission was made.

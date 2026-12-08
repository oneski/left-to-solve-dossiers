# Hardness of hypergraph edge deletion

**Left to Solve ID** `arxiv-2502.06045`

## Summary

For each fixed uniform hypergraph F with two intersecting edges, we state NP-hardness
in the decision form of the deletion problem. An instance is a uniform hypergraph G
and a threshold t. Acceptance means that deleting at most t edges from G leaves no
copy of F. Copies are subgraphs, so extra edges between the selected vertices are allowed.

For fixed uniformity k, the input writes the order and edge count in unary, followed
by the k vertex indices of each edge in increasing order, each in unary. The final
threshold is written in binary. This encoding is polynomially related to an ordinary
explicit encoding that lists the vertices and edges. NP-hardness uses polynomial-time
many-one reductions on binary inputs.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2502.06045) · [Pinned complete Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2502.06045.lean). The formal target below controls the scope of this dossier.

## Reduction tree

The complete current problem response lists only `statements/arxiv-2502.06045.lean`, with one open root and no indexed reduction or accepted proof. The route is therefore the root `arxiv-2502.06045` itself: proving [OMA.S_arxiv_2502_06045.main](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L80-L81) [#1071915] would close this indexed goal. There is no accepted intermediate theorem on this route.

## Open hypotheses

The sole open leaf is `arxiv-2502.06045`: [OMA.S_arxiv_2502_06045.main](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L80-L81) [#1071915]. It is an unproved target, with its full current signature:

```lean
∀ k : ℕ, 3 ≤ k → ∀ F : Hypergraph k, ¬ IsMatching F → DeletionNPHard F
```

All quantifiers and assumptions in this signature remain obligations; the statement file's `sorry` is not a proof.

## Useful lemmas

- [OMA.S_arxiv_2502_06045.Hypergraph](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L24-L28) [#1071904] — definition: A simple k-uniform hypergraph on `Fin order`, presented by an edge list..
- [OMA.S_arxiv_2502_06045.IsMatching](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L31-L32) [#1071905] — definition: A matching is a vertex-disjoint family of edges..
- [OMA.S_arxiv_2502_06045.DeletionNPHard](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L74-L77) [#1071914] — definition: Every NP language has a polynomial-time reduction to the deletion decision problem for F..
- [OMA.S_arxiv_2502_06045.HasCopy](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L35-L36) [#1071906] — definition: The injective image of every edge of F is among the host edges..
- [OMA.S_arxiv_2502_06045.Instance](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L39-L39) [#1071907] — definition: Order, edges, and deletion threshold for an instance..
- [OMA.S_arxiv_2502_06045.CanDelete](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L42-L44) [#1071908] — definition: A yes instance admits a set of at most the specified number of edge deletions..
- [OMA.S_arxiv_2502_06045.unary](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L47-L48) [#1071909] — definition: Encode a natural number as a sequence of ones terminated by a zero..
- [OMA.S_arxiv_2502_06045.encodeInstance](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2502.06045.lean#L51-L56) [#1071910] — definition: Binary encoding of the host hypergraph and its deletion threshold..

Entries marked definition specify notation and are not proved facts. Only entries explicitly marked proved or solved may be used as established results. No root proof file or reduction is indexed for this problem; no external reuse proof was selected or checked.

Concrete proof lead (unverified): For each nonmatching forbidden hypergraph F, construct a reduction from a standard NP-hard problem to its deletion problem. Prove the gadget preserves yes and no instances and that its encoded size is polynomial; nonmatching must be used to identify an intersecting-edge gadget.

## Attempts and obstacles

The failed-attempt endpoint returned zero reports for this problem. This is evidence about the wiki record, not evidence that any proof strategy succeeds. No Lean proof attempt or numerical experiment was performed for this dossier.

The proposed lead has not passed Lean or the official proof checker. Definitions with names such as `a`, `f` or `S` must be interpreted in this file's namespace; no sibling goal or external solution is asserted to match.

### Verification

Checked 2026-12-08. Wiki index commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`; upstream main snapshot `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The local complete statement `statements/arxiv-2502.06045.lean` matches pinned upstream Git blob `c570acd22c37018c8ca0825329ccc559b003b797`. The nontruncated upstream proof tree contains no `proofs/arxiv-2502.06045.lean` and no descendant proof path for `arxiv-2502.06045`; its reduction tree contains no descendant reduction path. Thus root and leaf proof paths checked coincide at `proofs/arxiv-2502.06045.lean` (absent). [Pinned statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2502.06045.lean); [current declaration record](https://wiki.lefttosolve.com/api/decl/1071915).

The dossier endpoint reported no wiki dossier, and the local destination was absent before writing. Problem declarations and files were complete, and the failure response was not paginated. Pending submissions and desk availability were not checked. This is a local draft; no claim or wiki submission was made.

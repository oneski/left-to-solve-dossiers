# Integral transposition Cayley graphs (arXiv 2305.00279)

**Left to Solve ID** `arxiv-2305.00279`

## Summary

Characterize finite graphs whose transposition Cayley matrix has integral spectrum by the recursively defined generalized multipartite class. [Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2305.00279); [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2305.00279.lean#L45-L48).

Original source: [arXiv 2305.00279](https://arxiv.org/abs/2305.00279).

## Reduction tree

The checked wiki index contains only `statements/arxiv-2305.00279.lean` for this problem. The root `arxiv-2305.00279` is open [#1067268]; there is no indexed reduction or accepted proof on this route. The direct route therefore has one open leaf, the root itself. The upstream proof tree also contains neither its root proof nor descendants at the revision recorded below.

## Open hypotheses

Exact open node: `arxiv-2305.00279`, declaration `OMA.S_arxiv_2305_00279.main` [#1067268]. Its complete indexed signature is:

```lean
∀ n : ℕ, 0 < n → ∀ G : Graph n, IntegralCayley G ↔ ∃ depth : ℕ, GeneralizedAtMost depth Set.univ G
```

This is an obligation to prove, not an available theorem. [Declaration record](https://wiki.lefttosolve.com/api/decl/1067268).

## Useful lemmas

- `OMA.S_arxiv_2305_00279.VertexSet` [#1067260] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.Graph` [#1067261] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.IsCompleteMultipartite` [#1067262] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.DisjointUnionOf` [#1067263] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.WeakJoinOf` [#1067264] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.GeneralizedAtMost` [#1067265] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.cayleyMatrix` [#1067266] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.
- `OMA.S_arxiv_2305_00279.IntegralCayley` [#1067267] is a definition, not a proved lemma. Use its exact pinned source when translating the proof.

No accepted helper or reuse proof is established by this inspection. No candidate `OMA.solution` was compared or passed through the official Lean proof checker.

## Attempts and obstacles

The wiki failure lookup returned no reported attempts for `arxiv-2305.00279`. This is absence of indexed reports, not evidence that no one has tried the problem.

**Proposed proof lead (unverified).** Split the equivalence into spectral sufficiency and structural necessity. For sufficiency, first prove integrality for complete multipartite graphs, then establish preservation for the exact DisjointUnionOf and WeakJoinOf constructors and induct on depth. The matrix is indexed by all permutations, not by graph vertices. Necessity needs a separate structural theorem excluding every graph outside this recursive class; the induction alone does not provide it.

### Verification

Checked 2026-12-08. Wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (build `2026-12-08T21:02:27.338Z`). Read the problem, dossier and failures endpoints; no wiki dossier was present. The pinned declaration above supplies the statement evidence; no Lean compilation was performed. Upstream `main` revision `d4e54dc6f77719fb75241a85df0bf12a8d7d4e05`: checked the complete, non-truncated proof tree for `proofs/arxiv-2305.00279.lean` and `proofs/arxiv-2305.00279.*.lean`; neither root nor descendant proof was present. The statement path is `statements/arxiv-2305.00279.lean`. Desk availability and pending submissions were not checked. No claim or submission was made.

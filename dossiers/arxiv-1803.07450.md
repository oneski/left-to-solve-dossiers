# Equitable choosability of total graphs

**Left to Solve ID** `arxiv-1803.07450`

## Summary

A total graph that is k-list-colorable should admit an equitable coloring from every k-list assignment when k is at least the original graph's maximum degree plus two.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1803.07450) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L53-L56)

## Reduction tree

The current problem response contains only `statements/arxiv-1803.07450.lean`, with one open theorem and no solved declaration. The route is therefore the root `arxiv-1803.07450` itself [#1063598]; no accepted reduction or proof is indexed here. Proving this declaration would close the root directly.

## Open hypotheses

The only open node is `arxiv-1803.07450`, declaration `OMA.S_arxiv_1803_07450.main` [#1063598] ([declaration record](https://wiki.lefttosolve.com/api/decl/1063598)). Its complete indexed signature is:

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (k : ℕ),
    G.maxDegree + 2 ≤ k → IsChoosable (totalGraph G) k →
    IsEquitablyChoosable (totalGraph G) k
```

All assumptions and conclusions above belong to the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L53-L56); no sibling hypothesis is substituted for this target.

## Useful lemmas

The indexed context is definitional, not an accepted proof of the target. In particular:

- `OMA.S_arxiv_1803_07450.totalGraph` [#1063595] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L36-L37)): The total graph `T(G)`.
- `OMA.S_arxiv_1803_07450.IsChoosable` [#1063596] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L40-L42)): `H` is `k`-choosable.
- `OMA.S_arxiv_1803_07450.IsEquitablyChoosable` [#1063597] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L46-L49)): `H` is equitably `k`-choosable: every `k`-list assignment admits a proper list colouring using each colour on at most `⌈|W| / k⌉` vertices.
- `OMA.S_arxiv_1803_07450.totalRel` [#1063594] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1803.07450.lean#L29-L33)): The relation generating the total graph: vertex–vertex adjacency, vertex–edge incidence, and edges sharing an endpoint.

Use the definitions in this statement namespace when developing the lead; identically named functions in other problems are not automatically interchangeable.

Proposed lead (unverified): Try a recoloring lemma for a proper list coloring of the total graph that reduces the largest color class while preserving all lists. The missing invariant must force each class below the equitable ceiling under the degree-plus-two bound; ordinary choosability alone does not encode class sizes. This is a proposed route, not a Lean-checked argument or a submitted reuse proof.

## Attempts and obstacles

The [failure lookup](https://wiki.lefttosolve.com/api/failures?target=arxiv-1803.07450) returned an empty `items` list. This is evidence of no recorded report in that response, not evidence that the proposed approach has succeeded.

The specific unresolved bridge is the step identified in the proposed lead. No proof attempt, computational range, or official Lean proof-checker result is claimed in this dossier.

### Verification

Checked on 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (build `2026-12-08T22:05:03.816Z`). Upstream main snapshot: `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete local statement `statements/arxiv-1803.07450.lean` has Git blob `75c20e92e271693b61898e97dcd1edf8868c3d5e`, matching the pinned upstream statement tree, and its root signature matches the wiki declaration [#1063598]. [Upstream statement at the checked revision](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-1803.07450.lean).

The untruncated upstream proof tree has no `proofs/arxiv-1803.07450.lean`; root and leaf are the same node, so this is also the exact leaf proof path checked. The reduction tree has no `arxiv-1803.07450.R*` entry. The dossier endpoint reported no wiki dossier, and no local dossier existed when this file was created. Problem, dossier, and failures were read serially through the shared GET helper. Pending submissions and desk availability were not checked; absence of an indexed proof does not establish desk availability. No claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.

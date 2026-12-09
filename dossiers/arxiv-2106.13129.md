# arxiv-2106.13129

**Left to Solve ID** `arxiv-2106.13129`

## Summary



[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2106.13129) · [Pinned full Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2106.13129.lean). Source commentary is background; the exact open declaration below governs the task.

## Reduction tree

The current record contains one statement file and one open theorem, the root `arxiv-2106.13129`. There is no indexed reduction or accepted child proof in this record. The route is therefore the root itself; no conditional reduction has been treated as a proof. Open declaration [#1067254] is the complete remaining obligation.

## Open hypotheses

- Exact open node: `arxiv-2106.13129`; declaration [#1067254] `OMA.S_arxiv_2106_13129.main` ([indexed pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/00f0eea3091f06a08d1e755cf318cd79a1cdbd85/statements/arxiv-2106.13129.lean#L41-L44)). Its status is open.

```lean
Maximal (IsGap delta) (Set.Ioc 1 (Real.sqrt 5)) ∧ Maximal (IsGap gamma) (Set.Icc ((-1 + Real.sqrt 17) / 2) 3)
```

This is the complete root signature, with its quantifiers and boundary conditions preserved. Definitions and namespace context are in the full pinned source; similarly named sequences from other problems are not interchangeable.

## Useful lemmas

- Definition [#1067250] `OMA.S_arxiv_2106_13129.shiftedEdge`: (edges : List (ℕ × ℕ)) (start u v : ℕ) : Prop.

- Definition [#1067251] `OMA.S_arxiv_2106_13129.delta`: Figure 1. The two end blocks are copies of a subdivided K₄, joined
through a chain of k diamonds with an edge between consecutive blocks..

- Definition [#1067252] `OMA.S_arxiv_2106_13129.gamma`: Figures 3 and 4. Each middle block consists of K₄ and two terminals
attached to the two disjoint pairs in K₄. The D₁ caps and consecutive
middle blocks meet at their shared terminals..

- Definition [#1067253] `OMA.S_arxiv_2106_13129.IsGap`: {order : ℕ → ℕ} (G : (k : ℕ) → SimpleGraph (Fin (order k))) (interval : Set ℝ) : Prop.

Unverified proof lead: Separate the two maximal-gap assertions: exclude every spectral value inside each interval and construct values immediately beyond each endpoint. An interval free of values is not yet maximal, and the open/closed endpoint conventions differ between delta and gamma.

No accepted helper theorem or exact reuse proof is present in this problem record. No cross-problem candidate has been checked with the official Lean proof checker; the lead above is a proposed argument, not an established result.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this target. This is an absence of reports, not evidence that any strategy succeeds. No Lean compilation or numerical experiment was performed for this dossier.

The main obstacle for the proposed route is the missing lemma or construction identified above. The statement's `sorry` is not reusable evidence. Any computational remarks in the source remain source-reported, without a new tested range or kernel-checked certificate here.

### Verification

Checked 2026-12-08. Batch 14 source audit for `arxiv-2106.13129`. Wiki declaration source commit `00f0eea3091f06a08d1e755cf318cd79a1cdbd85`, taken from this problem record's pinned declaration URLs. Shared initial index snapshot: commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`, built `2026-12-08T22:05:03.816Z`. Serial cached GET records cover the problem, dossier absence, and reported failures. The record has 1 file and 5 declarations, with no omitted declaration page.

The complete local `statements/arxiv-2106.13129.lean` was Git-blob hash matched (`c08ea7845346fa91419935e738e5ff8f87a6ac91`) to the untruncated statements tree at upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. [Root and leaf source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2106.13129.lean) are the same file and node. The complete pinned proof tree has no `proofs/arxiv-2106.13129.lean`; the reduction tree has no root reduction for this ID. This is a pinned-tree check, not a claim about later submissions. The wiki dossier endpoint reports no dossier, and the shared local destination was absent before this atomic write. Pending submissions and desk availability were not checked. No claim or submission was made.

# arxiv-1912.06771

**Left to Solve ID** `arxiv-1912.06771`

## Summary

Prove the stated sharp mixing-time asymptotic for the interchange process on complete d-ary trees.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1912.06771) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L38-L43)

## Reduction tree

The current problem response contains only `statements/arxiv-1912.06771.lean`, with one open theorem and no solved declaration. The route is therefore the root `arxiv-1912.06771` itself [#1065470]; no accepted reduction or proof is indexed here. Proving this declaration would close the root directly.

## Open hypotheses

The only open node is `arxiv-1912.06771`, declaration `OMA.S_arxiv_1912_06771.main` [#1065470] ([declaration record](https://wiki.lefttosolve.com/api/decl/1065470)). Its complete indexed signature is:

```lean
∀ d : ℕ, 2 ≤ d → ∀ ε : ℝ, 0 < ε → ε < 1 →
      Tendsto (fun h : ℕ =>
        let n : ℝ := nodeCount d h
        (mixingTime d h ε : ℝ) / (n ^ 2 * Real.log n / ((d : ℝ) - 1))) atTop (𝓝 1)
```

All assumptions and conclusions above belong to the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L38-L43); no sibling hypothesis is substituted for this target.

## Useful lemmas

The indexed context is definitional, not an accepted proof of the target. In particular:

- `OMA.S_arxiv_1912_06771.nodeCount` [#1065465] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L8-L9)) — def used to fix the local meaning.
- `OMA.S_arxiv_1912_06771.mixingTime` [#1065469] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L32-L33)) — def used to fix the local meaning.
- `OMA.S_arxiv_1912_06771.parent` [#1065466] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L13-L15)): In breadth-first order, the edge indexed by a nonroot vertex has parent index `(v - 1) / d`.
- `OMA.S_arxiv_1912_06771.transition` [#1065467] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L19-L25)): The lazy interchange transition matrix. A state maps positions to cards. Each nonroot vertex indexes one uniformly sampled edge.
- `OMA.S_arxiv_1912_06771.totalVariation` [#1065468] ([pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1912.06771.lean#L28-L30)): Total variation distance from the identity start to the uniform distribution.

Use the definitions in this statement namespace when developing the lead; identically named functions in other problems are not automatically interchangeable.

Proposed lead (unverified): Relate the interchange-chain mixing time on the d-ary tree to a spectral or coupling estimate with leading constant one. Both upper and lower bounds must use nodeCount d h and the exact n^2*log n/(d-1) normalization for each fixed epsilon. This is a proposed route, not a Lean-checked argument or a submitted reuse proof.

## Attempts and obstacles

The [failure lookup](https://wiki.lefttosolve.com/api/failures?target=arxiv-1912.06771) returned an empty `items` list. This is evidence of no recorded report in that response, not evidence that the proposed approach has succeeded.

The specific unresolved bridge is the step identified in the proposed lead. No proof attempt, computational range, or official Lean proof-checker result is claimed in this dossier.

### Verification

Checked on 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (build `2026-12-08T22:05:03.816Z`). Upstream main snapshot: `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete local statement `statements/arxiv-1912.06771.lean` has Git blob `edfc4d157a7b66d38721acd1178ed094b5caa6e5`, matching the pinned upstream statement tree, and its root signature matches the wiki declaration [#1065470]. [Upstream statement at the checked revision](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-1912.06771.lean).

The untruncated upstream proof tree has no `proofs/arxiv-1912.06771.lean`; root and leaf are the same node, so this is also the exact leaf proof path checked. The reduction tree has no `arxiv-1912.06771.R*` entry. The dossier endpoint reported no wiki dossier, and no local dossier existed when this file was created. Problem, dossier, and failures were read serially through the shared GET helper. Pending submissions and desk availability were not checked; absence of an indexed proof does not establish desk availability. No claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.

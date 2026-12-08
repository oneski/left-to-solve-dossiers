# Strong chromatic index of K_k-minor-free multigraphs

**Left to Solve ID** `arxiv-1905.06031`

## Summary

Bound the strong edge chromatic number of a multigraph with no K_k minor by three halves of (k−2) times its maximum degree, using the integer palette inequality in the statement.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1905.06031) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1905.06031.lean#L38-L43).

## Reduction tree

The index contains only `statements/arxiv-1905.06031.lean`, with one open root `arxiv-1905.06031` [#1062728]. No reduction or accepted proof is indexed; this root itself remains to be proved.

## Open hypotheses

The sole open node is `arxiv-1905.06031`: `OMA.S_arxiv_1905_06031.main` [#1062728]. Its exact goal is:

```lean
∀ k : ℕ, 4 ≤ k → ∀ (n : ℕ) (m : Fin n → Fin n → ℕ),
    (∀ a b, m a b = m b a) → (∀ a, m a a = 0) → ¬ HasKMinor m k →
    ∀ Δ : ℕ, (∀ v, ∑ w, m v w ≤ Δ) →
    ∃ c : ℕ, 2 * c ≤ 3 * (k - 2) * Δ ∧
      ∃ f : MEdge m → Fin c, ∀ e e' : MEdge m, e ≠ e' → Conflict m e e' → f e ≠ f e'
```

This is an open obligation. Local names have the namespace shown in the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1905.06031.lean#L38-L43).

## Useful lemmas

- `OMA.S_arxiv_1905_06031.HasKMinor` [#1062725] is a local definition: The graph has a K_k minor: disjoint nonempty connected branch sets, pairwise adjacent.
- `OMA.S_arxiv_1905_06031.MEdge` [#1062726] is a local definition: Individual edges of the multigraph: a pair a < b with a parallel index.
- `OMA.S_arxiv_1905_06031.Conflict` [#1062727] is a local definition: Two edges conflict if they share an endpoint or have endpoints joined by an edge.
- `OMA.S_arxiv_1905_06031.adjG` [#1062724] is a local definition: Underlying simple adjacency of a multigraph given by multiplicities.

**Proposed proof lead (unverified).** Prove a structural decomposition for multigraphs excluding a K_k minor, then lift strong edge colorings through the decomposition while controlling conflicts. The required palette bound is 2*c≤3*(k-2)*Δ; an ordinary proper edge coloring does not handle edges at distance two.

No reuse proof was downloaded or checked. Proposed lemmas remain unproved.

## Attempts and obstacles

The [failure lookup](https://wiki.lefttosolve.com/api/failures?target=arxiv-1905.06031) returned no recorded attempts; this does not establish that any strategy succeeds.

The lead is unimplemented: no computational range was tested and no Lean check was run. Its missing step is a proposed obstacle, not a recorded failed experiment.

### Verification

Checked 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`). The problem, dossier and failure endpoints were read serially through the shared request limiter; the dossier endpoint reported no existing dossier.

Pinned upstream `main` revision: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The complete, nontruncated proof and reduction trees were checked for `proofs/arxiv-1905.06031.lean`, `reductions/arxiv-1905.06031.lean`, and descendant paths under this exact problem ID; none were present. The local bytes of `statements/arxiv-1905.06031.lean` matched pinned Git blob `84546d376cb91de3032e4adf9591f7569e4f7ed6`. [Statement at the checked revision](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-1905.06031.lean). The root signature was compared with those bytes and the current declaration [#1062728]. Desk availability and pending submissions were not checked.

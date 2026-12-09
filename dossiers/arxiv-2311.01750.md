# arxiv-2311.01750

**Left to Solve ID** `arxiv-2311.01750`

## Summary

This problem asks for the proposition below: arxiv-2311.01750.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2311.01750) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-2311.01750.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-2311.01750.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-2311.01750` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1068083]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-2311.01750`. Declaration: `OMA.S_arxiv_2311_01750.main` [#1068083] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2311.01750.lean#L59-L67)). The complete indexed signature is:

```lean
∀ t : ℕ, 6 ≤ t → Even t → ∃ (d c : ℝ), 0 < d ∧ 0 < c ∧ ∃ H : (n : ℕ) → Hypergraph n, (∀ᶠ n : ℕ in atTop, d * (n : ℝ) ^ 3 ≤ (H n).card) ∧ ∀ p : ℕ → ℝ, (∀ n, p n ∈ Set.Icc (0 : ℝ) 1) → (∀ᶠ n : ℕ in atTop, p n ≤ c * (n : ℝ) ^ (-1 / asymmetricDensity t)) → Tendsto (fun n => ramseyProbability (H n) t (p n)) atTop (nhds 0)
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_2311_01750.Pair` [#1068071] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.CliqueVertex` [#1068072] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.expandedEdge` [#1068073] is a definition, not a proved lemma. Replace each ordinary clique edge by a triple containing its two endpoints
and its own new vertex.
- `OMA.S_arxiv_2311_01750.expandedClique` [#1068074] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.supportCard` [#1068075] is a definition, not a proved lemma. Vertices incident to at least one edge of a subhypergraph. Isolated
vertices can be dropped when maximizing either density in the paper.
- `OMA.S_arxiv_2311_01750.threeDensity` [#1068076] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.maxThreeDensity` [#1068077] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.asymmetricDensity` [#1068078] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.Triple` [#1068079] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.Hypergraph` [#1068080] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.IsRamsey` [#1068081] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2311_01750.ramseyProbability` [#1068082] is a definition, not a proved lemma. Probability that the union is Ramsey, under independent inclusion
of each triple with probability `p`.

Proposed proof lead (unverified): Construct an explicit dense hypergraph sequence H(n), then prove a first-moment upper bound for the encoded asymmetric Ramsey event below c*n^(-1/asymmetricDensity t). The constants must be independent of the later choice of p, and density of H must hold eventually rather than only on a subsequence.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-2311.01750.lean` were Git-blob hash checked against `upstream-statements.json`: `f48382c0bbdc5350e5d1c49e302c0c2469625a6c`. The complete pinned proof and reduction trees have no files for this root or descendants; in particular there is no `proofs/arxiv-2311.01750.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

# arxiv-2110.10294

**Left to Solve ID** `arxiv-2110.10294`

## Summary

This problem asks for the proposition below: arxiv-2110.10294.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2110.10294) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-2110.10294.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-2110.10294.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-2110.10294` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1065521]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-2110.10294`. Declaration: `OMA.S_arxiv_2110_10294.main` [#1065521] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2110.10294.lean#L44-L47)). The complete indexed signature is:

```lean
∀ d : ℕ, 0 < d → ∃ μ ν : Measure (Heights d), IsInvariant μ ∧ IsInvariant ν ∧ μ ≠ ν
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_2110_10294.Site` [#1065510] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.Heights` [#1065511] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.Box` [#1065512] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.location` [#1065513] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.unitSite` [#1065514] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.deposit` [#1065515] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.pinned` [#1065516] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.agrees` [#1065517] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.sampleWord` [#1065518] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.finiteBoxProbability` [#1065519] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2110_10294.IsInvariant` [#1065520] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.

Proposed proof lead (unverified): Construct two invariant measures on Heights d and distinguish them by a measurable cylinder event. Verify invariance against the exact transformation in IsInvariant rather than assuming that distinct boundary conditions remain distinct in the limit.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-2110.10294.lean` were Git-blob hash checked against `upstream-statements.json`: `622abeb29aa7b7af61f72d068e40bcd9dd26c604`. The complete pinned proof-tree listing has no `proofs/arxiv-2110.10294.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

# The parabolic complex of an Artin group of FC type

**Left to Solve ID** `arxiv-1906.07058`

## Summary

Use the one-skeleton from Definition 4.1 and the unit-edge path distance.
Following the proof of Theorem 5.3, vertices in different components are
at infinite distance. Hyperbolicity is expressed by a uniform four-point
bound on the finite distances within each component.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1906.07058) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-1906.07058.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-1906.07058.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-1906.07058` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1062872]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-1906.07058`. Declaration: `OMA.S_arxiv_1906_07058.main` [#1062872] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.07058.lean#L72-L77)). The complete indexed signature is:

```lean
∀ (S : Type) [Finite S] [Nontrivial S] (M : CoxeterMatrix S), Irreducible M → IsFC M → (∀ N : ℕ, ∃ p q : Vertex M, (N : ℕ∞) < (parabolicGraph M).edist p q) ∧ FourPointHyperbolic (parabolicGraph M)
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_1906_07058.artinRelations` [#1062863] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.ArtinGroup` [#1062864] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.restrictMatrix` [#1062865] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.IsFC` [#1062866] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.Irreducible` [#1062867] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.standardParabolic` [#1062868] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.Vertex` [#1062869] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.parabolicGraph` [#1062870] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1906_07058.FourPointHyperbolic` [#1062871] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.

Proposed proof lead (unverified): Construct a distance comparison between the defined parabolic graph and a geometric model for FC Artin groups. Separate unbounded diameter from the uniform four-point constant; connectivity alone cannot supply either estimate.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-1906.07058.lean` were Git-blob hash checked against `upstream-statements.json`: `c44093a2121fd34286eb1cd157b357ec1021576a`. The complete pinned proof-tree listing has no `proofs/arxiv-1906.07058.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

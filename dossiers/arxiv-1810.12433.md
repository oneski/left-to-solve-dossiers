# arxiv-1810.12433

**Left to Solve ID** `arxiv-1810.12433`

## Summary

This problem asks for the proposition below: arxiv-1810.12433.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1810.12433) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-1810.12433.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-1810.12433.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-1810.12433` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1062136]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-1810.12433`. Declaration: `OMA.S_arxiv_1810_12433.main` [#1062136] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1810.12433.lean#L37-L42)). The complete indexed signature is:

```lean
∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ p : ℕ → ℝ, (∀ n, 0 ≤ p n ∧ p n ≤ 1) → (∀ᶠ n : ℕ in atTop, C * Real.log (n : ℝ) / (n : ℝ) ≤ p n) → Tendsto (fun n => resilienceProbability n (p n) ε) atTop (𝓝 1)
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_1810_12433.degree` [#1062132] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1810_12433.admissibleDeletion` [#1062133] is a definition, not a proved lemma. Definition 1.5 with both margins equal to ε. Degrees are listed in
nonincreasing order. The paper suppresses rounding of the shifted
one-based index, which here is rounded down.
- `OMA.S_arxiv_1810_12433.resilient` [#1062134] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_1810_12433.resilienceProbability` [#1062135] is a definition, not a proved lemma. The probability of resilience in the binomial random graph on n
labelled vertices, obtained by summing the probability of each good graph.

Proposed proof lead (unverified): Prove a random-graph expansion estimate uniform above the C*log(n)/n threshold and show it implies the resilience event defining resilienceProbability. Track the dependence of C on ε and verify that every adversarial deletion allowed by the event is covered.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-1810.12433.lean` were Git-blob hash checked against `upstream-statements.json`: `0c9285e8153d4cd23fd001cf8f31faa0cacfa3e0`. The complete pinned proof-tree listing has no `proofs/arxiv-1810.12433.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

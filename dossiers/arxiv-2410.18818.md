# Lower-tail large deviations for the log-Gamma polymer

**Left to Solve ID** `arxiv-2410.18818`

## Summary

Conjecture 1.1 with the model and rate function from (1.1) and (1.8)–(1.10).
Index the square from zero, so a parameter d represents a square of side
length n = d + 1. The cutoff is the infimum of the positive solutions of
(1.8), which is a singleton in the stated range by Proposition 3.4.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2410.18818) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-2410.18818.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-2410.18818.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-2410.18818` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1069339]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-2410.18818`. Declaration: `OMA.S_arxiv_2410_18818.main` [#1069339] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2410.18818.lean#L64-L70)). The complete indexed signature is:

```lean
∃ θ₀ : ℝ, 0 < θ₀ ∧ ∀ ε : ℝ, 0 < ε → ∀ δ : ℝ, 0 < δ → ∃ N : ℕ, ∀ d : ℕ, N ≤ d → ∀ θ s : ℝ, 0 < θ → θ < θ₀ → ε < s → s < typicalLevel θ →
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_2410_18818.Site` [#1069328] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.Path` [#1069329] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.IsUpRight` [#1069330] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.partitionFunction` [#1069331] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.weightLaw` [#1069332] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.normalizedLogTail` [#1069333] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.typicalLevel` [#1069334] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.digammaTerm` [#1069335] is a definition, not a proved lemma. The two digamma values in (1.8) are complex conjugates.
- `OMA.S_arxiv_2410_18818.cutoff` [#1069336] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.rateIntegrand` [#1069337] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.
- `OMA.S_arxiv_2410_18818.rateFunction` [#1069338] is a definition, not a proved lemma. Its exact body and namespace are in the pinned statement source.

Proposed proof lead (unverified): First establish weightLaw is a probability measure and partitionFunction is positive almost everywhere. Then formulate a uniform lower-tail estimate with the same small-θ cutoff and all ε<s<typicalLevel θ; pointwise convergence in s would not imply the quantified target.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-2410.18818.lean` were Git-blob hash checked against `upstream-statements.json`: `69297cc0d00d985323ecf5148d8590522ea01826`. The complete pinned proof-tree listing has no `proofs/arxiv-2410.18818.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

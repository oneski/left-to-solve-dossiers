# Judicious bipartitions of directed graphs (Lee, Loh, Sudakov)

**Left to Solve ID** `arxiv-1805.05506`

## Summary

From the abstract: Lee, Loh, and Sudakov conjectured that every directed graph D with m
arcs and minimum outdegree at least d >= 2 admits a bipartition V(D) = V_1 union V_2
such that
min{e(V_1, V_2), e(V_2, V_1)} >= ((d - 1) / (2 (2d - 1)) + o(1)) m,
where e(V_i, V_{3-i}) denotes the number of arcs in D from V_i to V_{3-i}.

Directed graphs are finite, without loops and without parallel arcs (two opposite arcs
between a pair of vertices are allowed), as in Lee, Loh and Sudakov. The o(1) term tends
to 0 as m tends to infinity for fixed d: for every eps > 0 the bound with
(d - 1) / (2 (2d - 1)) - eps holds for all such digraphs with sufficiently many arcs.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1805.05506) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/e60c9d82eabedc3729259f45cccb2a38a0ab94a3/statements/arxiv-1805.05506.lean).

## Reduction tree

The inspected wiki record is statement-only: its sole file is `statements/arxiv-1805.05506.lean`, and progress reports one open theorem, zero solved goals, and `closed: false`. The route is therefore the root `arxiv-1805.05506` itself, not a reduction with discharged hypotheses. No accepted proof or reduction is listed for this problem. The open root is [#1061638]. Its indexed copy count is 1; no proved duplicate is listed in this problem record.

## Open hypotheses

Exact open node: `arxiv-1805.05506`. Declaration: `OMA.S_arxiv_1805_05506.main` [#1061638] ([indexed source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1805.05506.lean#L29-L36)). The complete indexed signature is:

```lean
∀ d : ℕ, 2 ≤ d → ∀ ε : ℝ, 0 < ε → ∃ M : ℕ, ∀ (n : ℕ) (D : Fin n → Fin n → Prop), (∀ v, ¬ D v v) → (∀ v, d ≤ Set.ncard {w : Fin n | D v w}) → M ≤ arcsBetween D Set.univ Set.univ → ∃ S : Set (Fin n), (((d : ℝ) - 1) / (2 * (2 * (d : ℝ) - 1)) - ε) * (arcsBetween D Set.univ Set.univ : ℝ) ≤ min (arcsBetween D S Sᶜ : ℝ) (arcsBetween D Sᶜ S : ℝ)
```

Names in this signature must be resolved in the statement's namespace and imports, including its local definitions; similarly named sequences in another statement are not interchangeable. The pinned file gives the full elaboration context. This is an open proposition, not an available theorem.

## Useful lemmas

- `OMA.S_arxiv_1805_05506.arcsBetween` [#1061637] is a definition, not a proved lemma. The number of arcs of `D` from `S` to `T`.

Proposed proof lead (unverified): Split vertices by degree and use a probabilistic bipartition for the low-degree part, controlling both directed crossing counts. Formalize an error estimate uniform in the digraph before choosing M from epsilon.

No reusable OMA.solution is proposed or claimed checked here. The statement-only record supplies no accepted solution to compare against this exact root. No Lean proof or numerical experiment was run for this dossier.

## Attempts and obstacles

The read-only failure endpoint returned an empty items list. No recorded failed attempt was available; this is not evidence that the problem is easy or that no attempt has occurred.

The proposed route above remains a mathematical/formalization task; it has not been compiled or validated by the official Lean proof checker. The open statement itself cannot be used to fill its missing steps.

### Verification

Checked 2026-12-08. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (index build `2026-12-08T22:05:03.816Z`). Pinned upstream main revision: `e60c9d82eabedc3729259f45cccb2a38a0ab94a3`. The local bytes of `statements/arxiv-1805.05506.lean` were Git-blob hash checked against `upstream-statements.json`: `a119e4aa24b36378ab47e13b082105e53b5fb7fe`. The complete pinned proof-tree listing has no `proofs/arxiv-1805.05506.lean`; root and leaf are the same path for this direct target. The problem endpoint lists no additional problem files. The dossier endpoint returned “no dossier for this problem yet”, and the local destination was absent before writing. These checks establish absence in those inspected sources, not a global search of pending work. Pending submissions, desk availability, and alternative proofs were not checked. Only read-only problem, dossier, and failure lookups were used; no wiki submission was made.

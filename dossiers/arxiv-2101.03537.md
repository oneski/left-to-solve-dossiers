# arxiv-2101.03537

**Left to Solve ID** `arxiv-2101.03537`

## Summary

The exact formal assertion is reproduced below. It remains an open root statement in the checked wiki snapshot.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2101.03537) · [Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2101.03537.lean).
The source description above is context from the statement, not a proof or an independently verified literature claim.

## Reduction tree

The checked problem response has one indexed file, `statements/arxiv-2101.03537.lean`, and one public open theorem. The route is the root `arxiv-2101.03537` itself; there is no indexed reduction or accepted proof in that response. No intermediate hypothesis is being silently assumed proved.

## Open hypotheses

The sole open node is `arxiv-2101.03537`, declaration `OMA.S_arxiv_2101_03537.main` [#1066709] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2101.03537.lean#L25-L33)). Its complete declaration header is:

```lean
theorem main :
    ∀ (a b : ℕ) (H : Bigraph a b), (underlyingGraph H).IsAcyclic →
      ∃ ε : ℝ, 0 < ε ∧
        ∀ (m n N : ℕ) (G : Bigraph m n),
          N ≤ m → N ≤ n → ¬ Contains G H → ¬ Contains G (bicomplement H) →
          ∃ (S : Finset (Fin m)) (T : Finset (Fin n)) (c : Bool),
            ε * (N : ℝ) ≤ (S.card : ℝ) ∧ ε * (N : ℝ) ≤ (T.card : ℝ) ∧
            ∀ i ∈ S, ∀ j ∈ T, G i j = c
```

The names in this header are resolved in its pinned source context; the statement remains open. Any helper predicates below must retain that namespace and those definitions.

## Useful lemmas

- `OMA.S_arxiv_2101_03537.Bigraph` [#1066705] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2101.03537.lean#L5-L5)): `(a b : ℕ)`.
- `OMA.S_arxiv_2101_03537.underlyingGraph` [#1066706] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2101.03537.lean#L8-L12)): `{a b : ℕ} (H : Bigraph a b) : SimpleGraph (Fin a ⊕ Fin b)`.
- `OMA.S_arxiv_2101_03537.bicomplement` [#1066707] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2101.03537.lean#L14-L15)): `{a b : ℕ} (H : Bigraph a b) : Bigraph a b`.
- `OMA.S_arxiv_2101_03537.Contains` [#1066708] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2101.03537.lean#L18-L20)): `{a b m n : ℕ} (G : Bigraph m n) (H : Bigraph a b) : Prop`.

These entries describe definitions, not accepted lemmas. No reuse proof was selected, downloaded, or checked; a matching name in another namespace would not establish this goal.

**Unverified proof lead.** Induct on a leaf of the forbidden forest bigraph and prove a density-or-homogeneous-pair lemma stable under bipartite complementation. Track a positive ε depending only on H, since the goal requires linear size in both vertex classes.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this problem. This is absence of indexed reports, not evidence that no prior work exists.

The proof lead is proposed mathematical work. No Lean proof, computation, or compilation was performed for this dossier, and source-comment numerical checks are not treated as kernel-checked certificates.

### Verification

Checked on 2026-12-08 against wiki index commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94` (built 2026-12-08T22:05:03.816Z). Upstream snapshot: `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete local `statements/arxiv-2101.03537.lean` was checked against its upstream Git blob hash `1f93658d86fa6c70107e063cd9e81688b2c48781`. The statement context and exact open declaration were inspected. The upstream proof-tree snapshot has no root `proofs/arxiv-2101.03537.lean`; no descendant reduction route was present in the checked reduction-tree snapshot. The wiki dossier lookup reported no existing dossier. Problem, dossier, and failure data were obtained through the shared serial GET helper. Desk availability, pending submissions, and competing pull requests were not checked. No claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.

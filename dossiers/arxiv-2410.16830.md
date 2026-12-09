# arxiv-2410.16830

**Left to Solve ID** `arxiv-2410.16830`

## Summary



[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2410.16830) · [Pinned full Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2410.16830.lean). Source commentary is background; the exact open declaration below governs the task.

## Reduction tree

The current record contains one statement file and one open theorem, the root `arxiv-2410.16830`. There is no indexed reduction or accepted child proof in this record. The route is therefore the root itself; no conditional reduction has been treated as a proof. Open declaration [#1071436] is the complete remaining obligation.

## Open hypotheses

- Exact open node: `arxiv-2410.16830`; declaration [#1071436] `OMA.S_arxiv_2410_16830.main` ([indexed pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-2410.16830.lean#L45-L52)). Its status is open.

```lean
∀ β : ℕ → ℝ, (∀ n, 0 ≤ β n) → (belowPower β 1 → diameterExponent β (1 / 2)) ∧ (∀ γ : ℝ, 0 < γ → γ < 1 / 3 → abovePower β (1 + γ) → belowPower β (1 + γ) → diameterExponent β (1 / 2 - γ / 2)) ∧ (abovePower β (4 / 3) → diameterExponent β (1 / 3))
```

This is the complete root signature, with its quantifiers and boundary conditions preserved. Definitions and namespace context are in the full pinned source; similarly named sequences from other problems are not interchangeable.

## Useful lemmas

- Definition [#1071429] `OMA.S_arxiv_2410_16830.TreeGraph`: (n : ℕ).

- Definition [#1071430] `OMA.S_arxiv_2410_16830.Disorder`: (n : ℕ).

- Definition [#1071431] `OMA.S_arxiv_2410_16830.treeWeight`: {n : ℕ} (β : ℝ) (ω : Disorder n) (T : TreeGraph n) : ℝ.

- Definition [#1071432] `OMA.S_arxiv_2410_16830.averagedProbability`: The conditional Gibbs probability integrated over the unit cube
of independent edge disorders. Coordinates for diagonal pairs are
unused and integrate out with factor one..

- Definition [#1071433] `OMA.S_arxiv_2410_16830.diameterExponent`: The diameter has exponent `a` with high probability if every
positive exponent window around `a` captures probability tending to one..

- Definition [#1071434] `OMA.S_arxiv_2410_16830.belowPower`: (β : ℕ → ℝ) (a : ℝ) : Prop.

- Definition [#1071435] `OMA.S_arxiv_2410_16830.abovePower`: (β : ℕ → ℝ) (a : ℝ) : Prop.

Unverified proof lead: First establish positivity of the Gibbs partition function for n at least two and normalize the averaged law. Then seek two-sided diameter tail bounds in each of the three beta regimes; matching powers alone does not give convergence of the displayed probabilities.

No accepted helper theorem or exact reuse proof is present in this problem record. No cross-problem candidate has been checked with the official Lean proof checker; the lead above is a proposed argument, not an established result.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this target. This is an absence of reports, not evidence that any strategy succeeds. No Lean compilation or numerical experiment was performed for this dossier.

The main obstacle for the proposed route is the missing lemma or construction identified above. The statement's `sorry` is not reusable evidence. Any computational remarks in the source remain source-reported, without a new tested range or kernel-checked certificate here.

### Verification

Checked 2026-12-08. Batch 14 source audit for `arxiv-2410.16830`. Wiki declaration source commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`, taken from this problem record's pinned declaration URLs. Shared initial index snapshot: commit `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`, built `2026-12-08T22:05:03.816Z`. Serial cached GET records cover the problem, dossier absence, and reported failures. The record has 1 file and 8 declarations, with no omitted declaration page.

The complete local `statements/arxiv-2410.16830.lean` was Git-blob hash matched (`c2532dd5b8097a1fddd739be591658218d97c1af`) to the untruncated statements tree at upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. [Root and leaf source](https://github.com/lefttosolve2/open-math-agents/blob/b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6/statements/arxiv-2410.16830.lean) are the same file and node. The complete pinned proof tree has no `proofs/arxiv-2410.16830.lean`; the reduction tree has no root reduction for this ID. This is a pinned-tree check, not a claim about later submissions. The wiki dossier endpoint reports no dossier, and the shared local destination was absent before this atomic write. Pending submissions and desk availability were not checked. No claim or submission was made.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.

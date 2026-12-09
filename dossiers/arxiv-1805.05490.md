# The bipyramid-volume and Mahler-measure conjecture

**Left to Solve ID** `arxiv-1805.05490`

## Summary

The target bounds the total bipyramid volume of a valid periodic torus map by 2π times its dimer determinant integral.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1805.05490) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3/statements/arxiv-1805.05490.lean) · [Indexed source](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-1805.05490.lean#L96-L98) · [Declaration](https://wiki.lefttosolve.com/api/decl/1061636).

## Reduction tree

The current wiki record has one statement file and one public open theorem, with no indexed reduction or accepted proof. The route is the root `arxiv-1805.05490` itself: proving [#1061636] would close this statement. There are no accepted intermediate hypotheses to treat as established facts.

## Open hypotheses

The exact open node is `arxiv-1805.05490`, declaration `OMA.S_arxiv_1805_05490.main` [#1061636]. Its complete indexed signature is:

```lean
∀ (V E F : Type) [Fintype V] [Fintype E] [Fintype F] [DecidableEq E], ∀ (G : PeriodicMap V E F) (row : E ≃ V ⊕ F), G.Valid → G.totalVolume ≤ 2 * Real.pi * G.dimerMeasure row
```

The identifiers are scoped to this statement's namespace; any candidate reuse proof must match these definitions and the full quantifiers. The theorem is open, not a reusable lemma.

## Useful lemmas

- `OMA.S_arxiv_1805_05490.Period` [#1061623] is a definition: .
- `OMA.S_arxiv_1805_05490.PeriodicMap` [#1061626] is a definition: (V E F : Type).
- `OMA.S_arxiv_1805_05490.PeriodicMap.Valid` [#1061629] is a definition: {V E F : Type} [Fintype V] [Fintype E] [Fintype F] (G : PeriodicMap V E F) : Prop.
- `OMA.S_arxiv_1805_05490.PeriodicMap.dimerMeasure` [#1061632] is a definition: {V E F : Type} [Fintype E] [DecidableEq E] (G : PeriodicMap V E F) (row : E ≃ V ⊕ F) : ℝ.
- `OMA.S_arxiv_1805_05490.PeriodicMap.totalVolume` [#1061635] is a definition: {V E F : Type} [Fintype V] [Fintype E] [Fintype F] (G : PeriodicMap V E F) : ℝ.
- `OMA.S_arxiv_1805_05490.Dart` [#1061624] is a definition: (E : Type).
- `OMA.S_arxiv_1805_05490.flip` [#1061625] is a definition: {E : Type} (d : Dart E) : Dart E.

The record contains 13 definitions in total; inspect the linked statement for the remaining local definitions.

Prove invariance of the determinant integral under changing the row equivalence and periodic gauge, then formulate a local entropy or determinant lower bound charging each vertex and face its bipyramid contribution. Integrability at determinant zeros must be proved before manipulating the logarithmic integral. This is an unverified proof lead; no Lean proof or computation was checked for this dossier.

## Attempts and obstacles

The read-only failure lookup returned no recorded attempts for this root. This is absence of reports, not evidence that the problem is easy or that a proposed method succeeds.

### Verification

Checked on 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb`. The problem, existing-dossier, and failures endpoints were read serially through the shared limiter. The exact open root was identified with the statement-only checks in `direct.py`; the full local statement bytes were matched by Git blob SHA-1 against the pinned upstream statement tree, and the complete indexed signature was compared with that source after whitespace normalization. The complete upstream proof tree at `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3` was checked for `proofs/arxiv-1805.05490.lean` and descendants `proofs/arxiv-1805.05490.*.lean`; none was present. The root source path is `statements/arxiv-1805.05490.lean`. No claim, desk availability, pending queue, or pull-request status was checked. No compilation or the official Lean proof checker was run; no reuse proof is asserted to match.

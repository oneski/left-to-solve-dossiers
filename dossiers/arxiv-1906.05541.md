# Failure of the weak Hausdorff-content estimate for the Riesz transform

**Left to Solve ID** `arxiv-1906.05541`

## Summary

Daniel Spector, *A Noninequality for the Fractional Gradient*,
arXiv:1906.05541v2, Open Problem 1.6.

We write the ambient Euclidean space as the orthogonal product of a line
and an (n)-dimensional Euclidean space. The Riesz kernel and ball radii use
the Euclidean norm on this product. We omit the positive dimension-dependent
normalizations in the kernel and in the ball costs, which leave both the
completion and the infinite weak quasi-norm unchanged.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1906.05541) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L58-L61).

## Reduction tree

The complete current problem response contains only `statements/arxiv-1906.05541.lean`: the root `arxiv-1906.05541` remains open, with no indexed reduction or accepted proof on this route. Closing the root declaration [#1064929] would settle this statement directly. No sibling hypothesis is substituted for it.

## Open hypotheses

The sole open node is `arxiv-1906.05541`, declaration `OMA.S_arxiv_1906_05541.main` [#1064929]. Its exact signature is:

```lean
∀ n : ℕ, 0 < n → ∀ β : ℝ, 0 < β → β < 1 → ∃ u : Ambient n → ℝ, InContentL1 (n + 1 - β) u ∧ (⨆ t : ℝ, ⨆ _ : 0 < t, ENNReal.ofReal t * content (n + 1 - β) {x | t < Real.sqrt (radiusSquared (riesz u x))}) = ⊤
```

The namespace and definitions are those of the [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L58-L61); the displayed proposition is a goal, not an available lemma.

## Useful lemmas

The indexed supporting declarations are definitions, not accepted proofs:

- [`OMA.S_arxiv_1906_05541.Transverse`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L21-L21) [#1064919]: `(n : ℕ)`.
- [`OMA.S_arxiv_1906_05541.Ambient`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L22-L22) [#1064920]: `(n : ℕ)`.
- [`OMA.S_arxiv_1906_05541.radiusSquared`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L24-L25) [#1064921]: `{n : ℕ} (x : Ambient n) : ℝ`.
- [`OMA.S_arxiv_1906_05541.ball`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L27-L28) [#1064922]: `{n : ℕ} (x : Ambient n) (r : ℝ) : Set (Ambient n)`.
- [`OMA.S_arxiv_1906_05541.content`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L30-L32) [#1064923]: `{n : ℕ} (s : ℝ) (A : Set (Ambient n)) : ℝ≥0∞`.
- [`OMA.S_arxiv_1906_05541.choquet`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L34-L35) [#1064924]: `{n : ℕ} (s : ℝ) (u : Ambient n → ℝ) : ℝ≥0∞`.
- [`OMA.S_arxiv_1906_05541.InContentL1`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L37-L39) [#1064925]: `{n : ℕ} (s : ℝ) (u : Ambient n → ℝ) : Prop`.
- [`OMA.S_arxiv_1906_05541.rieszFirstTruncation`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L41-L45) [#1064926]: `{n : ℕ} (u : Ambient n → ℝ) (x : Ambient n) (ε : ℝ) : ℝ`.
- [`OMA.S_arxiv_1906_05541.rieszRestTruncation`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L47-L51) [#1064927]: `{n : ℕ} (u : Ambient n → ℝ) (x : Ambient n) (ε : ℝ) : Transverse n`.
- [`OMA.S_arxiv_1906_05541.riesz`](https://github.com/lefttosolve2/open-math-agents/blob/305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94/statements/arxiv-1906.05541.lean#L55-L56) [#1064928]: `{n : ℕ} (u : Ambient n → ℝ) (x : Ambient n) : Ambient n` — The vector principal value, with truncation by squared Euclidean radius. The value away from points where the principal value exists may be extended arbitrarily..

**Unverified proof lead.** Construct a family of spatially separated test functions and estimate their content L¹ size and the Riesz-transform level sets. The divergent supremum must hold for one function u, not just a family with increasing constants. No candidate proof was imported, compiled, or checked with the official checker for this dossier.

## Attempts and obstacles

The failures endpoint returned no recorded attempts for this exact problem. This is absence of reported failure evidence, not evidence that the proposed route works. No new mathematical or Lean proof attempt was made here.

### Verification

Checked 2026-12-08 for `arxiv-1906.05541`. Wiki index commit: `305ce9bb707b48e7fa50bd6cc6c8a2fefbacba94`. The complete problem response supplies current declaration IDs and the pinned links above; the dossier endpoint reports no dossier. Local `statements/arxiv-1906.05541.lean` matches its Git blob hash in the complete statement tree at upstream revision `b8bfc3beea00b6fd911f5cd67e9dbd5714b860e6`. The complete proof tree at that revision has no `proofs/arxiv-1906.05541.lean`; root and leaf coincide, so that is the exact proof path checked for both. The source was read in full, including its namespace and definitions. No upstream-main freshness beyond that pinned revision, pending submission, or desk availability is asserted.

Declaration citations rechecked against wiki index `00f0eea3091f06a08d1e755cf318cd79a1cdbd85` after the index rebuild. Each citation retains the same declaration name, file, kind, signature and status.

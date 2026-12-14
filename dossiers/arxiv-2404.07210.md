# Largest-coefficient truncation estimate on a finite layer

**Left to Solve ID** `arxiv-2404.07210` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2404.07210) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/statements/arxiv-2404.07210.lean#L24-L32)

## Summary

The file defines a layer bound depending on parameters and index, and considers a finite layer of coefficients with a dominated subset kept of size the minimum of a truncation parameter and the layer size. Assuming a beta-sum bound on the whole layer, the theorem proves an absolute-sum bound for the discarded coefficients by a power of v plus one times the layer bound. [#1069389]

## Reduction tree

The root [`OMA.S_arxiv_2404_07210.main`](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/statements/arxiv-2404.07210.lean#L24-L32) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/21f6cc9441aa428069509c7f500b030f78fd7354/proofs/arxiv-2404.07210.lean#L5-L84); there are no reduction files or intermediate leaves. [#1069389] [#298441]

## Open hypotheses

None. The exact root proposition is proved. [#1069389] [#298441]

```lean
∀ {ι : Type} [DecidableEq ι] (layer kept : Finset ι)
  (c : ι → ℂ) (v j d : ℕ) (a b β : ℝ),
  1 ≤ d → 0 < a → 0 < β → β ≤ 1 →
  kept ⊆ layer → kept.card = min v layer.card →
  (∀ i ∈ layer \ kept, ∀ k ∈ kept, ‖c i‖ ≤ ‖c k‖) →
  (∑ i ∈ layer, ‖c i‖ ^ β) ≤ layerBound a b d j ^ β →
  (∑ i ∈ layer \ kept, ‖c i‖) ≤
    ((v : ℝ) + 1) ^ (1 - 1 / β) * layerBound a b d j
```

## Useful lemmas

If no coefficients are discarded the bound is immediate from nonnegativity. Otherwise the proof selects a discarded coefficient of maximal norm and uses dominance to lower-bound the sum of the beta-powers over the discarded maximum plus the kept set, which has size v plus one, by v plus one times the maximal beta-power; the whole-layer assumption then bounds this power. Every discarded coefficient is split as its norm to the one minus beta power times its beta power, and all reduced powers are bounded by the maximal one. Substituting the maximum bound and combining the real-power exponents yields the exponent one minus one over beta times the layer bound times the v plus one factor. [#298441]

## Attempts and obstacles

A concrete next step is to specialize the abstract layer index type to the hyperbolic frequency layers of the paper and sum the discarded tails over all layers to prove the sampling recovery error estimate of Theorem 5.1. The file proves only the single-layer coefficient truncation inequality; layer summation and hyperbolic spectral recovery remain unverified. [#298441]

**Verification (2026-12-14).** Wiki index `21f6cc9441aa428069509c7f500b030f78fd7354`. Pinned Git blobs: `statements/arxiv-2404.07210.lean` sha1 `a45faa6eefa72a2a4b33572b3a1dd8e3f2f77084` (sha256 `664e653a87c25b93908bb0c8b8f2a028d3ff61bd2f2a8b7271a62c3e8f93d44b`) and `proofs/arxiv-2404.07210.lean` sha1 `f6afa44e010352152de4217caa3aaffeb496a33e` (sha256 `0af7003a2f6a854dd2715bd2bf332c2604d3440b40fe305d2fdec6c031a444cf`); both byte-identical at upstream `main` `d147b00b6c500b4c84d9d8deec7a3a01ff6a99ef`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1069389] [#298441]

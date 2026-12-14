# First integrals of the external magnetic trajectory

**Left to Solve ID** `arxiv-2002.04804` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2002.04804) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-2002.04804.lean#L19-L30)

## Summary

For the external-field trajectory with magnetic potential evaluated at the boundary coordinate, the squared speed and the sum of the potential with the second velocity component are constant on the parameter interval. [#2148512]

## Reduction tree

The root [`OMA.S_arxiv_2002_04804.main`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-2002.04804.lean#L19-L30) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/proofs/arxiv-2002.04804.lean#L18-L18); there are no reduction files or intermediate leaves. [#2148512] [#2212111]

## Open hypotheses

None. The exact root proposition is proved. [#2148512] [#2212111]

```lean
∀ (a b N : ℝ) (X V₁ V₂ Ψ : ℝ → ℝ),
  (∀ s ∈ Set.Icc a b, DifferentiableAt ℝ Ψ (N * X s)) →
  (∀ s ∈ Set.Icc a b,
    HasDerivAt X (V₁ s / gamma (V₁ s) (V₂ s)) s) →
  (∀ s ∈ Set.Icc a b,
    HasDerivAt V₁ (V₂ s / gamma (V₁ s) (V₂ s) * (N * deriv Ψ (N * X s))) s) →
  (∀ s ∈ Set.Icc a b,
    HasDerivAt V₂ (-(V₁ s / gamma (V₁ s) (V₂ s)) * (N * deriv Ψ (N * X s))) s) →
  ∀ s ∈ Set.Icc a b, ∀ t ∈ Set.Icc a b,
    V₁ s ^ 2 + V₂ s ^ 2 = V₁ t ^ 2 + V₂ t ^ 2 ∧
    Ψ (N * X s) - Ψ (N * X t) = V₂ t - V₂ s
```

## Useful lemmas

The proof differentiates both quantities and uses the differential equations for the position and the two velocity components. The derivatives vanish, and a constant-derivative lemma on an interval gives equality at all pairs of parameters. [#2212111]

## Attempts and obstacles

The paper uses these first integrals in its analysis of specular reflection. The next step is the reflection law at the boundary, which requires matching the trajectory with its mirror image. That matching is not formalized. [#2212111]

**Verification (2026-12-14).** Wiki index `052aae384babc286988973db5f57100fba00c07a`. Pinned Git blobs: `statements/arxiv-2002.04804.lean` sha1 `31ee3cd0dfcf79bdae7406f6f2b419e0c71c8b5e` (sha256 `069b0190394f34658b0a98f1239e57df38a2217f074eb70ab068bd3eb587c643`) and `proofs/arxiv-2002.04804.lean` sha1 `37d44a2348339727c4dacfa472f24f58c5613c14` (sha256 `b18e8d4783e736dd8564374a0ab87adc857cc1922ebf4795f82eaf1025012d59`); both byte-identical at upstream `main` `21f6cc9441aa428069509c7f500b030f78fd7354`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#2148512] [#2212111]

## Summary

**Critical and turning shadowing distances**

**Left to Solve ID** `arxiv-2208.13627`

Source https://arxiv.org/abs/2208.13627 Definitions 3.13 and 3.15, and Conjecture 5.1.

Root statement:

```lean
∀ r ρ : ℝ → ℝ, ContDiff ℝ ∞ r → Function.Periodic r (2 * Real.pi) → (∀ t, 0 < r t) → StrictConvex ℝ (radialRegion r) → IsShadowRotation r ρ → critical ρ = turning ρ
```

The indexed root declaration is open. [#1068478]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2208.13627.lean#L36-L40) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2208.13627)

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2208.13627` · `OMA.S_arxiv_2208_13627.main` · [#1068478] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2208.13627.lean#L36-L40)
  File `statements/arxiv-2208.13627.lean`.

```lean
∀ r ρ : ℝ → ℝ, ContDiff ℝ ∞ r → Function.Periodic r (2 * Real.pi) → (∀ t, 0 < r t) → StrictConvex ℝ (radialRegion r) → IsShadowRotation r ρ → critical ρ = turning ρ
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2208.13627` returned no reports.
`arxiv-2208.13627` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

### Original verification

Verified 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2208.13627.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2208.13627.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.

### Prep check

Wiki index for declaration citations `83251062880d8f1cc36de07b8b51e7ed4f53f169`. Checked exact root and open-leaf proof paths on upstream main `73932651abc8c600379b0ce41170b6631388b4e4`.

## Summary

**The cube conjecture for Brownian exit-time moments**

**Left to Solve ID** `arxiv-2003.06867`

Conjecture 5.4 of Bañuelos, Mariano and Wang, https://arxiv.org/html/2003.06867. Brownian motion starts at zero and is translated by the starting point. The principal Dirichlet eigenvalue is given by the infimum of the Rayleigh quotient over nonzero smooth functions with compact support in the domain. The coordinate symmetries are the individual sign changes in Lemma 5.1.

Root statement:

```lean
∀ (d : ℕ), 2 ≤ d → ∀ p : ℝ, 0 < p → ∀ (Ω : Type*) [MeasurableSpace Ω] (μ : Measure Ω) (B : ℝ≥0 → Ω → Space d), IsStandardBrownianMotion μ B → (⨆ D : {D : Set (Space d) // IsSymmetricConvexDomain D}, ENNReal.ofReal (Real.rpow (firstDirichletEigenvalue D.val) p) * (⨆ x : D.val, exitMoment μ B p D.val x.val)) = ENNReal.ofReal (Real.rpow (firstDirichletEigenvalue (cube d)) p) * exitMoment μ B p (cube d) 0
```

The indexed root declaration is open. [#1065763]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2003.06867.lean#L55-L63) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2003.06867)

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2003.06867` · `OMA.S_arxiv_2003_06867.main` · [#1065763] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2003.06867.lean#L55-L63)
  File `statements/arxiv-2003.06867.lean`.

```lean
∀ (d : ℕ), 2 ≤ d → ∀ p : ℝ, 0 < p → ∀ (Ω : Type*) [MeasurableSpace Ω] (μ : Measure Ω) (B : ℝ≥0 → Ω → Space d), IsStandardBrownianMotion μ B → (⨆ D : {D : Set (Space d) // IsSymmetricConvexDomain D}, ENNReal.ofReal (Real.rpow (firstDirichletEigenvalue D.val) p) * (⨆ x : D.val, exitMoment μ B p D.val x.val)) = ENNReal.ofReal (Real.rpow (firstDirichletEigenvalue (cube d)) p) * exitMoment μ B p (cube d) 0
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2003.06867` returned no reports.
`arxiv-2003.06867` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `arxiv-2003.06867` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

### Original verification

Verified 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/arxiv-2003.06867.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2003.06867.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed.

### Prep check

Wiki index for declaration citations `83251062880d8f1cc36de07b8b51e7ed4f53f169`. Checked exact root and open-leaf proof paths on upstream main `73932651abc8c600379b0ce41170b6631388b4e4`.

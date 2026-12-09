## Summary

**Optimal decay exponents for fractional Burgers rarefaction waves**

**Left to Solve ID** `arxiv-2610.42125`

Remark 1.2 asks whether the logarithmic factor in the upper bounds of Theorem 1.1, equation (1.5), is necessary.

Root statement:

```lean
∀ (α uMinus uPlus : ℝ), α ∈ Ioo (1 : ℝ) 2 → uMinus < uPlus → ∀ p : ℝ≥0∞, ENNReal.ofReal (1 / (α - 1)) < p → ∃ C : ℝ, 0 < C ∧ ∀ (u₀ : ℝ → ℝ) (u : ℝ → ℝ → ℝ), MemLp u₀ ⊤ volume → let v₀
```

The indexed root declaration is open. [#1299822]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2610.42125.lean#L62-L75) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2610.42125)

## Reduction tree

The frontier response lists no intermediate `via` nodes. The open leaves below are the recorded route.

## Open hypotheses

Open leaves on the cheapest frontier path (1). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2610.42125` · `OMA.S_arxiv_2610_42125.main` · [#1299822] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/arxiv-2610.42125.lean#L62-L75)
  File `statements/arxiv-2610.42125.lean`.

```lean
∀ (α uMinus uPlus : ℝ), α ∈ Ioo (1 : ℝ) 2 → uMinus < uPlus → ∀ p : ℝ≥0∞, ENNReal.ofReal (1 / (α - 1)) < p → ∃ C : ℝ, 0 < C ∧ ∀ (u₀ : ℝ → ℝ) (u : ℝ → ℝ → ℝ), MemLp u₀ ⊤ volume → let v₀
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file.

## Attempts and obstacles

The failure index for target `arxiv-2610.42125` returned no reports.
`arxiv-2610.42125` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

### Original verification

Verified 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2610.42125.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2610.42125.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.

### Prep check

Wiki index for declaration citations `83251062880d8f1cc36de07b8b51e7ed4f53f169`. Checked exact root and open-leaf proof paths on upstream main `73932651abc8c600379b0ce41170b6631388b4e4`.

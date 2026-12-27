# Maximum number of modes of a three-component bivariate Gaussian mixture

**Left to Solve ID** `three-component-bivariate-gaussian-mixture-modes`

The question tests whether three planar Gaussian components can yield eight local maxima. See the [wiki](https://wiki.lefttosolve.com/problem/three-component-bivariate-gaussian-mixture-modes) and the pinned statement [`OMA.S_three_component_bivariate_gaussian_mixture_modes.main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/three-component-bivariate-gaussian-mixture-modes.lean#L29-L33) [#3737157].

## Reduction and accepted work

The frontier starts at [`OMA.S_three_component_bivariate_gaussian_mixture_modes.main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/three-component-bivariate-gaussian-mixture-modes.lean#L29-L33) [#3737157] with no intervening reduction.

## Remaining Lean goal

`three-component-bivariate-gaussian-mixture-modes` · [`OMA.S_three_component_bivariate_gaussian_mixture_modes.main`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/three-component-bivariate-gaussian-mixture-modes.lean#L29-L33) [#3737157]

```lean
∃ (w : Fin 3 → ℝ) (μ : Fin 3 → EuclideanSpace ℝ (Fin 2)) (Cov : Fin 3 → Matrix (Fin 2) (Fin 2) ℝ), (∀ i, 0 < w i) ∧ (∑ i, w i = 1) ∧ (∀ i, (Cov i).PosDef) ∧ 8 ≤ {x : EuclideanSpace ℝ (Fin 2) | IsLocalMax (mixtureDensity w μ Cov) x}.ncard
```

## Proof lead

Proposed step (unverified) — Use disjoint compact balls with a strict center-to-boundary density gap to force distinct interior maxima. A finite-cardinality argument for the full local maximum set is also needed for ncard.

## Verification

2026-12-26 · Wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313`. Checked the brief and frontier against pinned declaration records. No full proof replay or Lean compilation.

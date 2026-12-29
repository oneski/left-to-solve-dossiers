# Does metric regularity force strong metric regularity at a local minimum?

**Left to Solve ID** `g-dmn-metric-regularity`

Deduce a localized single-valued inverse of the subgradient from metric regularity at a prox-regular local minimum. [Wiki](https://wiki.lefttosolve.com/problem/g-dmn-metric-regularity) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/statements/g-dmn-metric-regularity.lean#L58-L63) [#4037354]

## Reduction and accepted work

The frontier points directly to [`OMA.S_g_dmn_metric_regularity.main`](https://github.com/lefttosolve2/open-math-agents/blob/df73b7cde6c2fee80b690c672b847dfd7dc5db4b/statements/g-dmn-metric-regularity.lean#L58-L63) [#4037354]. No child reductions or accepted root proof appear in the brief.

## Remaining Lean goal

Open leaf `g-dmn-metric-regularity` is the root above. Indexed statement or extract [#4037354] 

```lean
∀ (n : ℕ) (f : Space n → WithTop ℝ) (x : Space n) (a : ℝ), LowerSemicontinuous f → f x = ↑a → IsLocalMin f x → Subgrad f x 0 → ProxRegular f x a → SubdiffContinuous f x a → MetricRegular (Subgrad f) x → InverseLocalization (Subgrad f) x
```

## Proof lead

Proposed approach (unverified) — Separate local existence from uniqueness. Apply regularity to nearby right-hand sides at x, then seek a uniform quadratic growth inequality for tilted objectives at each nearby stationary point. Adding the inequalities at two points for the same tilt forces equality.

## Verification

2026-12-28 · Wiki index `df73b7cde6c2fee80b690c672b847dfd7dc5db4b`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.

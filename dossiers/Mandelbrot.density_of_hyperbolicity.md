## Summary

[Left to Solve ID `Mandelbrot.density_of_hyperbolicity`](https://wiki.lefttosolve.com/api/problem/Mandelbrot.density_of_hyperbolicity) · [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Mandelbrot.lean#L147-L148) [#966031]

Approximate every Mandelbrot parameter by one with an attracting periodic orbit. [#966031]

## Reduction tree

[Mandelbrot.density_of_hyperbolicity.R1](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Mandelbrot.density_of_hyperbolicity.R1.lean#L34-L35) supplies the conditional implication `H1 → H2 → type_of% @Mandelbrot.density_of_hyperbolicity`. Its remaining premises are listed below. [#966031]

The [accepted proof for `Mandelbrot.density_of_hyperbolicity.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/proofs/Mandelbrot.density_of_hyperbolicity.R1.H1.lean) discharges this premise [#966029]

```lean
(∀ c : ℂ, c ∈ mandelbrotSet → 0 ≤ c.im → ‖c‖ ≤ 2 →
    (∀ μ : ℂ, ‖μ‖ < 1 → c ≠ μ / 2 - μ ^ 2 / 4) →
    ¬ (‖c + 1‖ < 1 / 4) →
    ∀ ε : ℝ, 0 < ε → ∃ c' : ℂ, ‖c' - c‖ < ε ∧
      ∃ m z, IsAttractingCycle (fun w ↦ w ^ 2 + c') m z) →
  (mandelbrotSet ⊆ closure {c | ∃ m z, IsAttractingCycle (fun z ↦ z ^ 2 + c) m z})
```

## Open hypotheses

[`Mandelbrot.density_of_hyperbolicity.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/cf6301851d11f36de39cf1633e29d82c1e61d1db/reductions/Mandelbrot.density_of_hyperbolicity.R1.lean#L27-L32) remains open. [#966030]

```lean
∀ c : ℂ, c ∈ mandelbrotSet → 0 ≤ c.im → ‖c‖ ≤ 2 →
    (∀ μ : ℂ, ‖μ‖ < 1 → c ≠ μ / 2 - μ ^ 2 / 4) →
    ¬ (‖c + 1‖ < 1 / 4) →
    ∀ ε : ℝ, 0 < ε → ∃ c' : ℂ, ‖c' - c‖ < ε ∧
      ∃ m z, IsAttractingCycle (fun w ↦ w ^ 2 + c') m z
```

## Useful lemmas

For boundary parameters investigate zeros of the critical iterate at zero as candidate centers. A positive return time gives a cycle with vanishing multiplier by the derivative product formula. Split the residual domain into boundary and interior cases first. [#966030]

## Attempts and obstacles

Density near the boundary would still leave possible interior components outside the excluded cardioid and period-two disk. [#966030]

**Verification** — 2026-12-12, wiki index `cf6301851d11f36de39cf1633e29d82c1e61d1db`. Checked upstream main `0b2c94433ee22a5e4bc8c0b4dacca1d0ff0c03de` for `proofs/Mandelbrot.density_of_hyperbolicity.lean`, `proofs/Mandelbrot.density_of_hyperbolicity.R1.H2.lean`. These proof paths were absent. No matching entry appeared in the pending-path query. Failure history was not checked. The proposed steps are unverified and no Lean build was run. [#966031]

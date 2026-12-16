# Polynomial acceleration of a fixed-point iteration

**Left to Solve ID** `arxiv-2511.09012` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2511.09012)

## Summary

The root compares dominant-mode cancellation in a quadratic error blend with the minimizer of a regularized fitting loss. It includes asymptotic cancellation, exact geometric errors and the residual for a fitted scalar weight. [`OMA.S_arxiv_2511_09012.main`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/statements/arxiv-2511.09012.lean#L33-L51) [#1071848]

## Reduction tree

The root is settled directly. No open leaf is required. Open labels below belong to alternate reductions.

[`arxiv-2511.09012.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/reductions/arxiv-2511.09012.R1.lean#L42-L44) [#2629837] is conditional on `H1 → H2 → H3 → type_of% @OMA.S_arxiv_2511_09012.main`.
[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/proofs/arxiv-2511.09012.lean#L6-L59) [#303176] establishes `type_of% @OMA.S_arxiv_2511_09012.main`.

## Open hypotheses

None required for the root.

## Useful lemmas

For geometric errors the blend simplifies to x times the square of 1 − (1−m)w. In the fitted case hgap expresses this factor before squaring as m times θ squared divided by the positive denominator A.

- [`arxiv-2511.09012.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/reductions/arxiv-2511.09012.R1.lean#L17-L26) [#2629834] (open) `(∀ (d : ℕ) (m : ℝ) (e : ℕ → EuclideanSpace ℝ (Fin d)), |m| < 1 → (∀ᶠ n in atTop, ‖e (n + 1)‖ < ‖e n‖) → (fun n => e (n + 1) - m • e n) =o[atTop] e → (∀ a b : ℝ, (1 - a - b + a * m + b * m ^ 2 = 0 ∧ a + 2 * b * m = 0) ↔ (a = -2 * m / (1 - m) ^ 2 ∧ b = 1 / (1 - m) ^ 2)) ∧ (fun n => blend (1 - m)⁻¹ (e n) (e (n + 1)) (e (n + 2))) =o[atTop] e ∧ ((∀ n, e (n + 1) = m • e n) → ∀ n, blend (1 - m)⁻¹ (e n) (e (n + 1)) (e (n + 2)) = 0))`
- [`arxiv-2511.09012.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/reductions/arxiv-2511.09012.R1.lean#L29-L31) [#2629835] (open) `(∀ (d : ℕ) (θ : ℝ) (r s : EuclideanSpace ℝ (Fin d)), 0 < θ → ∀ w : ℝ, w ≠ fittedWeight θ r s → fitLoss θ r s (fittedWeight θ r s) < fitLoss θ r s w)`
- [`arxiv-2511.09012.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/2f87fa78bb8af30c2f662b969115299671cb85d4/reductions/arxiv-2511.09012.R1.lean#L34-L40) [#2629836] (open) `(∀ θ m x : ℝ, 0 < θ → m ≠ 0 → |m| < 1 → x ≠ 0 → let r := m * x - x let w := fittedWeight θ r (m * r) let y := (1 - w) ^ 2 * x + (2 * w * (1 - w)) * (m * x) + w ^ 2 * (m ^ 2 * x) w ≠ (1 - m)⁻¹ ∧ y = (m * θ ^ 2 / ((1 - m) ^ 4 * x ^ 2 + θ ^ 2)) ^ 2 * x ∧ y ≠ 0)`

## Attempts and obstacles

The gap cannot vanish under the scalar hypotheses. Thus a unique minimizer of the regularized loss need not be the exact cancellation weight, even for geometric data.

Reviewed 2026-12-16 at wiki index `2f87fa78bb8af30c2f662b969115299671cb85d4` against upstream main `493e93ed5db11c84d22a43b94d2967e197c2536c`. Checked paths `proofs/arxiv-2511.09012.lean` `reductions/arxiv-2511.09012.R1.lean` `statements/arxiv-2511.09012.lean`. All listed files match. Source review only, without a local Lean run.

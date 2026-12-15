# wp-filling-area-conjecture

**Left to Solve ID** `wp-filling-area-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-filling-area-conjecture)

## Summary

Bound the area of an isometric filling below by the corresponding hemisphere area. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/statements/wp-filling-area-conjecture.lean#L109-L115) [#1220262]

## Reduction tree

Disk and nondisk fillings require separate arguments. [wp-filling-area-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R1.lean#L116-L130) [#1059691] derives its target conditionally from `H1 → H2`. [wp-filling-area-conjecture.R2](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R2.lean#L82-L98) [#2610593] derives its target conditionally from `H1 → H2`.

## Open hypotheses

- [`wp-filling-area-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R1.lean#L92-L101) [#1059689]

  `∀ (N : ℕ) (M : Set (EuclideanSpace ℝ (Fin N))), 2 ≤ N → M.Nonempty → boundary M ⊆ M → 0 < μH[1] (boundary M) → (∀ x ∈ boundary M, ∀ y ∈ boundary M, edist x y ≤ intrinsicDist M x y ∧ intrinsicDist M x y ≤ intrinsicDist (boundary M) x y) → IsCompact M → IsSurfaceWithBoundary M → IsOrientable M → IsConnected (boundary M) → IsIsometricFilling M → Nonempty (M ≃ₜ Metric.closedBall (0 : Plane) 1) → (μH[1] (boundary M)) ^ 2 ≤ ENNReal.ofReal (2 * Real.pi) * (ENNReal.ofReal (Real.pi / 4) * μH[2] M)`
- [`wp-filling-area-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R1.lean#L105-L114) [#1059690]

  `∀ (N : ℕ) (M : Set (EuclideanSpace ℝ (Fin N))), 2 ≤ N → M.Nonempty → boundary M ⊆ M → 0 < μH[1] (boundary M) → (∀ x ∈ boundary M, ∀ y ∈ boundary M, edist x y ≤ intrinsicDist M x y ∧ intrinsicDist M x y ≤ intrinsicDist (boundary M) x y) → IsCompact M → IsSurfaceWithBoundary M → IsOrientable M → IsConnected (boundary M) → IsIsometricFilling M → ¬ Nonempty (M ≃ₜ Metric.closedBall (0 : Plane) 1) → (μH[1] (boundary M)) ^ 2 ≤ ENNReal.ofReal (2 * Real.pi) * (ENNReal.ofReal (Real.pi / 4) * μH[2] M)`

## Useful lemmas

The selected route uses `wp-filling-area-conjecture.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R2.lean#L59-L67) [#2610591], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-filling-area-conjecture.R2.lean#L70-L80) [#2610592]. [#1220262] [#1059691] [#2610593]

## Attempts and obstacles

Proposed approach, unverified. In the disk case identify antipodal boundary points and compare lengths of noncontractible loops in the quotient with half the boundary length. Justify any smoothing near the seam without losing the systolic estimate. The nondisk case has additional loop classes. [#1059689] [#1059690]

Reviewed 2026-12-15 UTC at wiki index `43885c27ab565053f384acc175de5dd836a3c983`. The source inventory and Git blobs agree with upstream main `2c37cbee85446ef5222c6693b037c0a76794b07c`. Checked `proofs/wp-filling-area-conjecture.lean`, `proofs/wp-filling-area-conjecture.R1.H1.lean`, `proofs/wp-filling-area-conjecture.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:13:08.684Z. Source review only, without local Lean execution.

# De Giorgi's conjecture — DeGiorgi four

**Left to Solve ID** `DeGiorgi.DeGiorgi_four` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/DeGiorgi.DeGiorgi_four)

## Summary

The four-dimensional De Giorgi problem asks for flat level sets under the stated boundedness, equation and monotonicity conditions. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/DeGiorgi.DeGiorgi_four) and the pinned reduction target below.

`theorem DeGiorgi_four : (DeGiorgi_conclusion 4)`

## Reduction tree

R1 uses an end-state condition. The nested reduction separates stability of limiting profiles, their classification and exclusion of strict ordering for the relevant profiles. [DeGiorgi.DeGiorgi_four.R1](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.lean#L43-L48) [#841279] derives its target conditionally from `H1 → H2`. [DeGiorgi.DeGiorgi_four.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.H2.R1.lean#L58-L122) [#2608868] derives its target conditionally from `H1 → H2 → H3 → OMA.R_DeGiorgi_DeGiorgi_four_R1.H2`.

## Open hypotheses

- [`DeGiorgi.DeGiorgi_four.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.lean#L23-L31) [#841277]

  `∀ u : EuclideanSpace ℝ (Fin 4) → ℝ, ContDiff ℝ 2 u → (∃ C : ℝ, ∀ x, |u x| ≤ C) → (∀ x, Δ u x + u x - u x ^ 3 = 0) → (∀ x, 0 < lineDeriv ℝ u x (EuclideanSpace.single 0 1)) → (∀ x : EuclideanSpace ℝ (Fin 4), Tendsto (fun t : ℝ => u (x + t • EuclideanSpace.single 0 1)) atTop (𝓝 1) ∧ Tendsto (fun t : ℝ => u (x + t • EuclideanSpace.single 0 1)) atBot (𝓝 (-1))) → ∀ y ∈ Set.range u, ∃ S : AffineSubspace ℝ (EuclideanSpace ℝ (Fin 4)), u ⁻¹' {y} = S ∧ Module.finrank ℝ S.direction = 4 - 1`
- [`DeGiorgi.DeGiorgi_four.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.H2.R1.lean#L15-L22) [#2608864]

  `∀ u v : (EuclideanSpace ℝ (Fin 4)) → ℝ, (ContDiff ℝ 2 u ∧ (∃ C : ℝ, ∀ x, |u x| ≤ C) ∧ (∀ x, Δ u x + u x - u x ^ 3 = 0)) → (∀ x, 0 < lineDeriv ℝ u x (EuclideanSpace.single 0 1 : EuclideanSpace ℝ (Fin 4))) → ∀ a : ℕ → ℝ, (∀ x, Tendsto (fun n => u (x + a n • (EuclideanSpace.single 0 1 : EuclideanSpace ℝ (Fin 4)))) atTop (𝓝 (v x))) → (ContDiff ℝ 2 v ∧ (∃ C : ℝ, ∀ x, |v x| ≤ C) ∧ (∀ x, Δ v x + v x - v x ^ 3 = 0)) ∧ (∃ w : (EuclideanSpace ℝ (Fin 4)) → ℝ, ContDiff ℝ 2 w ∧ (∀ x, 0 < w x) ∧ ∀ x, Δ w x + (1 - 3 * v x ^ 2) * w x = 0)`
- [`DeGiorgi.DeGiorgi_four.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.H2.R1.lean#L25-L31) [#2608865]

  `∀ v : (EuclideanSpace ℝ (Fin 4)) → ℝ, (ContDiff ℝ 2 v ∧ (∃ C : ℝ, ∀ x, |v x| ≤ C) ∧ (∀ x, Δ v x + v x - v x ^ 3 = 0)) → (∃ w : (EuclideanSpace ℝ (Fin 4)) → ℝ, ContDiff ℝ 2 w ∧ (∀ x, 0 < w x) ∧ ∀ x, Δ w x + (1 - 3 * v x ^ 2) * w x = 0) → (∀ x (s : ℝ), v (x + s • (EuclideanSpace.single 0 1 : EuclideanSpace ℝ (Fin 4))) = v x) → (∀ x, v x = -1) ∨ (∀ x, v x = 1) ∨ (∃ f : ℝ → ℝ, StrictMono f ∧ ∃ a : (EuclideanSpace ℝ (Fin 4)) →ₗ[ℝ] ℝ, a ≠ 0 ∧ ∀ x, v x = f (a x))`
- [`DeGiorgi.DeGiorgi_four.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.H2.R1.lean#L34-L40) [#2608866]

  `∀ u v : (EuclideanSpace ℝ (Fin 4)) → ℝ, (ContDiff ℝ 2 u ∧ (∃ C : ℝ, ∀ x, |u x| ≤ C) ∧ (∀ x, Δ u x + u x - u x ^ 3 = 0)) → (∀ x, 0 < lineDeriv ℝ u x (EuclideanSpace.single 0 1 : EuclideanSpace ℝ (Fin 4))) → (ContDiff ℝ 2 v ∧ (∃ C : ℝ, ∀ x, |v x| ≤ C) ∧ (∀ x, Δ v x + v x - v x ^ 3 = 0)) → (∃ f : ℝ → ℝ, StrictMono f ∧ ∃ a : (EuclideanSpace ℝ (Fin 4)) →ₗ[ℝ] ℝ, a ≠ 0 ∧ ∀ x, v x = f (a x)) → (∀ x (s : ℝ), v (x + s • (EuclideanSpace.single 0 1 : EuclideanSpace ℝ (Fin 4))) = v x) → ¬ ((∀ x, u x < v x) ∨ (∀ x, v x < u x))`

## Useful lemmas

The selected route uses `DeGiorgi.DeGiorgi_four.R1`, `DeGiorgi.DeGiorgi_four.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/DeGiorgi.DeGiorgi_four.R1.lean#L35-L41) [#841278]. [#841279] [#2608868]

## Attempts and obstacles

Proposed approach, unverified. For the nested first input translate along the distinguished axis and normalize the positive derivative at a base point. A compactness and Harnack argument would have to retain strict positivity and identify the limiting linearized equation. Pointwise convergence alone is insufficient. [#841277] [#2608864] [#2608865] [#2608866]

Reviewed 2026-12-15 UTC at wiki index `dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966`. The cited source files agree with upstream main `605f92bf6dc965ed8a2f0fc4bd5198c080e74d6d`. Checked `proofs/DeGiorgi.DeGiorgi_four.lean`, `proofs/DeGiorgi.DeGiorgi_four.R1.H1.lean`, `proofs/DeGiorgi.DeGiorgi_four.R1.H2.R1.H1.lean`, `proofs/DeGiorgi.DeGiorgi_four.R1.H2.R1.H2.lean`, `proofs/DeGiorgi.DeGiorgi_four.R1.H2.R1.H3.lean`. Source review only, without local Lean execution.

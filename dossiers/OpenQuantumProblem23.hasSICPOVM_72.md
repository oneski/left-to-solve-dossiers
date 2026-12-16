# Summary

**Left to Solve ID** `OpenQuantumProblem23.hasSICPOVM_72` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/OpenQuantumProblem23.hasSICPOVM_72)

## Summary

The target is a symmetric informationally complete measurement in dimension 72. R1 reduces its construction to finite phase data and a conversion to a rank-one matrix. [Imported statement](https://wiki.lefttosolve.com/api/brief/OpenQuantumProblem23.hasSICPOVM_72)

## Reduction tree

The current route uses OpenQuantumProblem23.hasSICPOVM_72.R1. Its remaining leaves are listed below.

[`OpenQuantumProblem23.hasSICPOVM_72.R1`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/OpenQuantumProblem23.hasSICPOVM_72.R1.lean#L242-L247) [#976956] is conditional on `H1 → H2 → type_of% @OpenQuantumProblem23.hasSICPOVM_72`.
[Proof of OpenQuantumProblem23.hasSICPOVM_72.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/proofs/OpenQuantumProblem23.hasSICPOVM_72.R1.H2.lean#L1720-L1755) [#976952]

## Open hypotheses

- [`OpenQuantumProblem23.hasSICPOVM_72.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/OpenQuantumProblem23.hasSICPOVM_72.R1.lean#L147-L156) [#976951]

  `let e := fun (t : ZMod 72) => ZMod.stdAddChar t let q := fun (i j : ZMod 72) => e (i^2 - i*j + j^2) let u : ℝ := (71 + Real.sqrt 5037) / 2 ∃ (F : ZMod 72 → ZMod 72 → ℂ) (τ : ℂ →+* ℂ), F 0 0 = ((Real.sqrt u : ℂ) ^ 3) ∧ (∀ i j, (i, j) ≠ (0, 0) → F i j * F (-i) (-j) = (q i j)⁻¹) ∧ (∀ r s, (72 : ℂ)⁻¹ * ∑ i, ∑ j, F i j * F (r-i) (s-j) * q i j * e (-i*r+j*(r-s)) = (Real.sqrt 69 : ℂ) * F r s + if (r,s) = (0,0) then 72 else 0) ∧ (∀ i j, (i,j) ≠ (0,0) → ‖τ (F i j)‖ = 1)`

## Useful lemmas

The accepted H2 proof converts the supplied data into a Hermitian idempotent of trace one and uses fourier_diagonal to establish flatness away from zero. R1 then uses orbit_of_matrix. The existence of F and τ remains H1.

- [`OpenQuantumProblem23.hasSICPOVM_72.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e65e281a08172d8a31428bcd8764e2d6d08fb510/reductions/OpenQuantumProblem23.hasSICPOVM_72.R1.lean#L159-L171) [#976952] (solved) `let e := fun (t : ZMod 72) => ZMod.stdAddChar t let q := fun (i j : ZMod 72) => e (i^2 - i*j + j^2) let u : ℝ := (71 + Real.sqrt 5037) / 2 ∀ (F : ZMod 72 → ZMod 72 → ℂ) (τ : ℂ →+* ℂ), F 0 0 = ((Real.sqrt u : ℂ) ^ 3) → (∀ i j, (i, j) ≠ (0, 0) → F i j * F (-i) (-j) = (q i j)⁻¹) → (∀ r s, (72 : ℂ)⁻¹ * ∑ i, ∑ j, F i j * F (r-i) (s-j) * q i j * e (-i*r+j*(r-s)) = (Real.sqrt 69 : ℂ) * F r s + if (r,s) = (0,0) then 72 else 0) → (∀ i j, (i,j) ≠ (0,0) → ‖τ (F i j)‖ = 1) → ∃ A : Matrix (ZMod 72) (ZMod 72) ℂ, A.IsHermitian ∧ A * A = A ∧ A.trace = 1 ∧ ∀ a b : ZMod 72, (a,b) ≠ (0,0) → Complex.normSq (∑ t, A (t+a) t * e (b*t)) = (73 : ℝ)⁻¹`

## Attempts and obstacles

For H1, pair each nonzero index with its negative. The reflection equation forces nonvanishing and determines the partner. First isolate the three nonzero self-inverse pairs in ZMod 72 squared, where the constraint becomes a square equation. Any choices must still satisfy the twisted convolution and a single common ring homomorphism τ.

Reviewed 2026-12-16 at wiki index `e65e281a08172d8a31428bcd8764e2d6d08fb510` against upstream main `e65e281a08172d8a31428bcd8764e2d6d08fb510`. Checked paths `proofs/OpenQuantumProblem23.hasSICPOVM_72.R1.H1.lean` `proofs/OpenQuantumProblem23.hasSICPOVM_72.R1.H2.lean` `proofs/OpenQuantumProblem23.hasSICPOVM_72.lean` `reductions/OpenQuantumProblem23.hasSICPOVM_72.R1.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.

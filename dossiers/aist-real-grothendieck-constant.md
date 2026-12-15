# Value of the real Grothendieck constant

**Left to Solve ID** `aist-real-grothendieck-constant` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/aist-real-grothendieck-constant)

## Summary

Certify the stated lower and upper bounds on the real Grothendieck constant. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/statements/aist-real-grothendieck-constant.lean#L53-L56) [#1062031]

## Reduction tree

The upper certificate uses a finite expansion with controlled error. The lower input asks for witnesses against smaller constants. [aist-real-grothendieck-constant.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R1.lean#L664-L676) [#987544] derives its target conditionally from `H1 → H2`. [aist-real-grothendieck-constant.R2](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R2.lean#L2039-L2041) [#987570] derives its target conditionally from `H1 → H2`. [aist-real-grothendieck-constant.R3](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R3.lean#L321-L379) [#2615673] derives its target conditionally from `H1 → H2`.

## Open hypotheses

- [`aist-real-grothendieck-constant.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R1.lean#L637-L651) [#987542]

  `∃ (Φ : ℝ → ℝ) (N : ℕ) (b : Fin (N + 1) → ℝ) (α : ℝ) (e : ℕ → ℝ), (∑ r : Fin (N + 1), |b r| ≤ 1) ∧ 0 < α ∧ Summable (fun r => |e r|) ∧ (100000000 : ℝ) / 177987164 < α - ∑' r : ℕ, |e r| ∧ (∀ (m n d : ℕ) (X : Fin m → Fin d → ℝ) (Y : Fin n → Fin d → ℝ), (∀ i, ∑ k, X i k ^ 2 = 1) → (∀ j, ∑ k, Y j k ^ 2 = 1) → ∀ ε : ℝ, 0 < ε → ∃ (L : ℕ) (w : Fin L → ℝ) (u : Fin L → Fin m → ℝ) (v : Fin L → Fin n → ℝ), (∀ ℓ, 0 ≤ w ℓ) ∧ (∑ ℓ, w ℓ = 1) ∧ (∀ ℓ i, |u ℓ i| ≤ 1) ∧ (∀ ℓ j, |v ℓ j| ≤ 1) ∧ ∀ i j, |Φ (∑ k, X i k * Y j k) - ∑ ℓ, w ℓ * u ℓ i * v ℓ j| ≤ ε) ∧ (∀ t : ℝ, |t| ≤ 1 → Φ (∑ r : Fin (N + 1), b r * t ^ (r : ℕ)) = α * t + ∑' r : ℕ, e r * t ^ r)`
- [`aist-real-grothendieck-constant.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R1.lean#L653-L662) [#987543]

  `∀ K : ℝ, Real.sqrt 2 ≤ K → K < 1773 / 1000 → ∃ (m n d : ℕ) (a : Fin m → Fin n → ℝ) (x : Fin m → Fin d → ℝ) (y : Fin n → Fin d → ℝ), (∀ i, ∑ k, x i k ^ 2 ≤ 1) ∧ (∀ j, ∑ k, y j k ^ 2 ≤ 1) ∧ ∀ s : Fin m → ℝ, ∀ t : Fin n → ℝ, (∀ i, s i = 1 ∨ s i = -1) → (∀ j, t j = 1 ∨ t j = -1) → K * |∑ i, ∑ j, a i j * s i * t j| < |∑ i, ∑ j, a i j * ∑ k, x i k * y j k|`

## Useful lemmas

The selected route uses `aist-real-grothendieck-constant.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R2.lean#L9-L26) [#987545], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R2.lean#L28-L46) [#987546], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R3.lean#L300-L307) [#2615671], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/aist-real-grothendieck-constant.R3.lean#L311-L319) [#2615672]. [#1062031] [#987544] [#987570] [#2615673]

## Attempts and obstacles

Proposed approach, unverified. For a rational lower witness maximize over one sign vector by summing absolute column contributions after fixing the other. Certify the remaining finite maximum and compare it with a rigorous lower bound for the vector objective. [#987542] [#987543]

Reviewed 2026-12-15 UTC at wiki index `43885c27ab565053f384acc175de5dd836a3c983`. The source inventory and Git blobs agree with upstream main `2c37cbee85446ef5222c6693b037c0a76794b07c`. Checked `proofs/aist-real-grothendieck-constant.lean`, `proofs/aist-real-grothendieck-constant.R1.H1.lean`, `proofs/aist-real-grothendieck-constant.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:13:08.684Z. Source review only, without local Lean execution.

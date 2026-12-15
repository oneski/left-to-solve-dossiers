# wp-weight-monodromy-conjecture

**Left to Solve ID** `wp-weight-monodromy-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-weight-monodromy-conjecture)

## Summary

Prove geometric purity of monodromy for the indicated smooth proper schemes. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/statements/wp-weight-monodromy-conjecture.lean#L196-L199) [#1221412]

## Reduction tree

The selected inputs distinguish arithmetic cases and split off degrees at most two from degrees at least three. [wp-weight-monodromy-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.lean#L489-L497) [#1061103] derives its target conditionally from `H1 → H2`. [wp-weight-monodromy-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.H2.R1.lean#L31-L35) [#2626646] derives its target conditionally from `H1 → H2 → OMA.R_wp_weight_monodromy_conjecture_R1.H2`.

## Open hypotheses

- [`wp-weight-monodromy-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.lean#L464-L473) [#1061101]

  `∀ (K : Type) [NormedField K] [CompleteSpace K] (D : LocalData K), CharP K D.p → ‖(D.p : K)‖ < 1 → ‖((D.p ^ D.exponent : ℕ) : K)‖ < 1 → ∀ (X : Scheme.{0}) (f : X ⟶ FieldSpec K), Smooth f → IsProper f → ∀ (ℓ i : ℕ) [Fact ℓ.Prime], ℓ ≠ D.p → (∀ ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0), HasPureMonodromy D ℓ i 0 ρ) → HasGeometricPureMonodromy D f ℓ i`
- [`wp-weight-monodromy-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.H2.R1.lean#L8-L17) [#2626644]

  `∀ (K : Type) [NormedField K] [CompleteSpace K] (D : LocalData K), CharZero K → ‖(D.p : K)‖ < 1 → ‖((D.p ^ D.exponent : ℕ) : K)‖ < 1 → ∀ (X : Scheme.{0}) (f : X ⟶ FieldSpec K), Smooth f → IsProper f → ∀ (ℓ i : ℕ) [Fact ℓ.Prime], ℓ ≠ D.p → i ≤ 2 → (∀ ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0), HasPureMonodromy D ℓ i 0 ρ) → HasGeometricPureMonodromy D f ℓ i`
- [`wp-weight-monodromy-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.H2.R1.lean#L20-L29) [#2626645]

  `∀ (K : Type) [NormedField K] [CompleteSpace K] (D : LocalData K), CharZero K → ‖(D.p : K)‖ < 1 → ‖((D.p ^ D.exponent : ℕ) : K)‖ < 1 → ∀ (X : Scheme.{0}) (f : X ⟶ FieldSpec K), Smooth f → IsProper f → ∀ (ℓ i : ℕ) [Fact ℓ.Prime], ℓ ≠ D.p → 3 ≤ i → (∀ ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0), HasPureMonodromy D ℓ i 0 ρ) → HasGeometricPureMonodromy D f ℓ i`

## Useful lemmas

The selected route uses `wp-weight-monodromy-conjecture.R1`, `wp-weight-monodromy-conjecture.R1.H2.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966/reductions/wp-weight-monodromy-conjecture.R1.lean#L478-L487) [#1061102]. [#1221412] [#1061103] [#2626646]

## Attempts and obstacles

Proposed approach, unverified. Unfold the geometric predicate and isolate the representation attached to the chosen cohomological degree. Check the zero-dimensional representation hypothesis separately before attempting the comparison in positive dimension. [#1061101] [#2626644] [#2626645]

Reviewed 2026-12-15 UTC at wiki index `dc2e194ec4ad3019d7bb6dc7f2a52583dbaa4966`. The cited source files agree with upstream main `605f92bf6dc965ed8a2f0fc4bd5198c080e74d6d`. Checked `proofs/wp-weight-monodromy-conjecture.lean`, `proofs/wp-weight-monodromy-conjecture.R1.H1.lean`, `proofs/wp-weight-monodromy-conjecture.R1.H2.R1.H1.lean`, `proofs/wp-weight-monodromy-conjecture.R1.H2.R1.H2.lean`. Source review only, without local Lean execution.

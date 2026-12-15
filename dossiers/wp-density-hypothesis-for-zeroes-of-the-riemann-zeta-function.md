# wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function

**Left to Solve ID** `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function)

## Summary

Bound the zero count with multiplicity uniformly in the real-part threshold and height. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/statements/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.lean#L34-L38) [#1220123]

## Reduction tree

The reduction splits the strip at 25/32. Subsidiary arguments use rational thresholds or separate local multiplicity from a packing estimate for separated heights. [wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.lean#L678-L771) [#1059523] derives its target conditionally from `H1 → H2`. [wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L61-L111) [#1059473] derives its target conditionally from `H1 → H2 → OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1.H1`. [wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.lean#L63-L111) [#2603340] derives its target conditionally from `H1 → H2 → OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H1_R1.H1`. [wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L101-L135) [#1059479] derives its target conditionally from `H1 → H2 → OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1.H2`.

## Open hypotheses

- [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.lean#L15-L19) [#2603337]

  `∃ A : ℝ, 0 < A ∧ ∀ T : ℝ, 2 ≤ T → ∀ (t : ℝ) (S : Finset ℂ), (∀ z ∈ S, 1 / 2 ≤ z.re ∧ z.re ≤ 1 ∧ 0 < z.im ∧ z.im ≤ T ∧ |z.im - t| < 1) → (∑ z ∈ S, (analyticOrderNatAt riemannZeta z : ℝ)) ≤ A * Real.log T`
- [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.lean#L22-L28) [#2603338]

  `∀ q δ : ℚ, (1 / 2 : ℚ) < q → q ≤ 3 / 4 → 0 < δ → δ ≤ 2 * q - 1 → ∃ B : ℝ, 0 < B ∧ ∀ T : ℝ, 2 ≤ T → ∀ P : Finset ℂ, (∀ z ∈ P, (q : ℝ) ≤ z.re ∧ z.re ≤ 1 ∧ 0 < z.im ∧ z.im ≤ T ∧ riemannZeta z = 0) → (∀ x ∈ P, ∀ y ∈ P, x ≠ y → 1 ≤ |x.im - y.im|) → (P.card : ℝ) ≤ B * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))`
- [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L55-L59) [#1059472]

  `∀ q δ : ℚ, (3 / 4 : ℚ) < q → q ≤ 25 / 32 → 0 < δ → δ ≤ 2 * q - 1 → ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T}, analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))`
- [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L88-L92) [#1059477]

  `∀ q δ : ℚ, (25 / 32 : ℚ) < q → q < 5 / 6 → 0 < δ → δ ≤ 2 * q - 1 → ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T}, analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))`
- [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L95-L99) [#1059478]

  `∀ q δ : ℚ, (5 / 6 : ℚ) ≤ q → q < 1 → 0 < δ → δ ≤ 2 * q - 1 → ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T → ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T}, analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))`

## Useful lemmas

The selected route uses `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.lean#L666-L669) [#1059521], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.lean#L673-L676) [#1059522], [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/b685455f3de84776c1fc04cdcbd19151351a4030/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L48-L52) [#1059471]. [#1220123] [#1059523] [#1059473] [#2603340] [#1059479]

## Attempts and obstacles

Proposed approach, unverified. Choose a finite grid with mesh smaller than a quarter of the allowed exponent loss. Round the threshold down so the counted set can only grow. Spend half the loss on the grid displacement and take the maximum of the finitely many constants. Near the half line use a separate total-count bound. The sharp pointwise estimates are still required. [#2603337] [#2603338] [#1059472] [#1059477] [#1059478]

Reviewed 2026-12-15 UTC at wiki index `b685455f3de84776c1fc04cdcbd19151351a4030`. The source inventory and Git blobs agree with upstream main `1025069b9fd8922c0fd0dcbdf26ab656bee4cfbd`. Checked `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.H1.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.H2.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.lean`. No pending match for these paths at 2026-12-15T05:24:44.418Z. Source review only, without local Lean execution.

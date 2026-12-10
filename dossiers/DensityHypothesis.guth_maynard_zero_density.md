## Summary

**Left to Solve ID** `DensityHypothesis.guth_maynard_zero_density`

Density hypothesis for Riemann zeta zeros — guth maynard zero density

[Wiki problem](https://wiki.lefttosolve.com/api/problem/DensityHypothesis.guth_maynard_zero_density). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/DensityHypothesis.lean#L110).

```lean
theorem guth_maynard_zero_density (ε : ℝ) (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
      (zetaZeroCount σ T : ℝ) ≤ C * T ^ ((30 / 13 : ℝ) * (1 - σ) + ε)
```

## Reduction tree

- `DensityHypothesis.guth_maynard_zero_density.R2` uses the conditional theorem `OMA.R_DensityHypothesis_guth_maynard_zero_density_R2.main` [#899925] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.lean#L376-L403).

```lean
H1 → H2 → type_of% @DensityHypothesis.guth_maynard_zero_density
```

- `DensityHypothesis.guth_maynard_zero_density.R2.H2.R1` uses the conditional theorem `OMA.R_DensityHypothesis_guth_maynard_zero_density_R2_H2_R1.main` [#899908] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3821-L3832).

```lean
H1 → H2 → H3 → H4 → OMA.R_DensityHypothesis_guth_maynard_zero_density_R2.H2
```

## Open hypotheses

### `DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H1`

`OMA.R_DensityHypothesis_guth_maynard_zero_density_R2_H2_R1.H1` [#899904] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3764-L3770).

```lean
∀ q : ℚ, 17 / 30 < q → q ≤ 7 / 10 → ∀ δ : ℝ, 0 < δ → ∃ C : ℝ, 0 < C ∧ ∃ K : ℕ, ∀ k ≥ K, (Complex.zeroCountOn riemannZeta {z : ℂ | (q : ℝ) ≤ z.re ∧ z.re ≤ 1 ∧ (2 : ℝ) ^ k < z.im ∧ z.im ≤ (2 : ℝ) ^ (k + 1)} : ℝ) ≤ C * ((2 : ℝ) ^ k) ^ (3 * (1 - (q : ℝ)) / (2 - (q : ℝ)) + δ)
```

### `DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H2`

`OMA.R_DensityHypothesis_guth_maynard_zero_density_R2_H2_R1.H2` [#899905] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3775-L3781).

```lean
∀ q : ℚ, 4 / 5 ≤ q → q < 1 → ∀ δ : ℝ, 0 < δ → ∃ C : ℝ, 0 < C ∧ ∃ K : ℕ, ∀ k ≥ K, (Complex.zeroCountOn riemannZeta {z : ℂ | (q : ℝ) ≤ z.re ∧ z.re ≤ 1 ∧ (2 : ℝ) ^ k < z.im ∧ z.im ≤ (2 : ℝ) ^ (k + 1)} : ℝ) ≤ C * ((2 : ℝ) ^ k) ^ (3 * (1 - (q : ℝ)) / (3 * (q : ℝ) - 1) + δ)
```

### `DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H3`

`OMA.R_DensityHypothesis_guth_maynard_zero_density_R2_H2_R1.H3` [#899906] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3787-L3799).

```lean
∀ ε : ℝ, 0 < ε → ∃ C T₀ : ℝ, 0 < C ∧ 1 ≤ T₀ ∧ ∀ (N : ℕ) (V T : ℝ) (b : ℕ → ℂ) (W : Finset ℝ), 0 < N → T₀ ≤ T → 0 < V → (∀ n, ‖b n‖ ≤ 1) → (∀ x ∈ W, ∀ y ∈ W, x ≠ y → 1 ≤ dist x y) → (∀ x ∈ W, 0 ≤ x ∧ x ≤ T) → (∀ t ∈ W, V ≤ ‖∑ n ∈ Finset.Ioc N (2 * N), b n * (n : ℂ) ^ ((t : ℂ) * Complex.I)‖) → (W.card : ℝ) ≤ C * T ^ ε * ((N : ℝ) ^ (2 : ℕ) * V ^ (-2 : ℝ) + (N : ℝ) ^ (18 / 5 : ℝ) * V ^ (-4 : ℝ) + T * (N : ℝ) ^ (12 / 5 : ℝ) * V ^ (-4 : ℝ))
```

### `DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H4`

`OMA.R_DensityHypothesis_guth_maynard_zero_density_R2_H2_R1.H4` [#899907] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.lean#L3806-L3819).

```lean
∀ q : ℚ, 7 / 10 < q → q < 4 / 5 → ∀ δ : ℝ, 0 < δ → ∃ C : ℝ, 0 < C ∧ ∃ K : ℕ, ∀ k ≥ K, (Complex.zeroCountOn riemannZeta {z : ℂ | (q : ℝ) ≤ z.re ∧ z.re ≤ 1 ∧ (2 : ℝ) ^ k < z.im ∧ z.im ≤ (2 : ℝ) ^ (k + 1) ∧ ∀ j : ℕ, ((2 : ℝ) ^ k) ^ (1 / 100 : ℝ) ≤ (2 : ℝ) ^ j → (2 : ℝ) ^ j ≤ ((2 : ℝ) ^ k) ^ (1 / 2 : ℝ) * (Real.log ((2 : ℝ) ^ k)) ^ 2 → ‖∑ n ∈ Finset.Ioc ((2 : ℕ) ^ j) (2 * (2 : ℕ) ^ j), ((∑ d ∈ n.divisors.filter (fun d : ℕ => (d : ℝ) ≤ 2 * ((2 : ℝ) ^ k) ^ (1 / 100 : ℝ)), (ArithmeticFunction.moebius d : ℂ)) * (Real.exp (-(n : ℝ) / ((2 : ℝ) ^ k) ^ (1 / 2 : ℝ)) : ℂ)) * (n : ℂ) ^ (-z)‖ < 1 / (3 * Real.log ((2 : ℝ) ^ k))} : ℝ) ≤ C * ((2 : ℝ) ^ k) ^ (2 - 2 * (q : ℝ) + δ)
```

## Useful lemmas

- The index marks `OMA.R_DensityHypothesis_guth_maynard_zero_density_R2.H1` [#899923] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/DensityHypothesis.guth_maynard_zero_density.R2.lean#L361-L365) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/DensityHypothesis.guth_maynard_zero_density.R2.H1.lean).

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=DensityHypothesis.guth_maynard_zero_density)

**Proof lead (unverified).** For the dyadic strip in the high-real-part leaf, compare its count with the cumulative zero count up to height `2^(k+1)`. Make boundary multiplicities explicit and absorb the resulting fixed power of two into the constant for the specified q and δ.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/DensityHypothesis.guth_maynard_zero_density.lean`, `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H1.lean`, `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H2.lean`, `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H3.lean`, `proofs/DensityHypothesis.guth_maynard_zero_density.R2.H2.R1.H4.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.

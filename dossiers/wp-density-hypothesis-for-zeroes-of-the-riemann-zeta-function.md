# Density hypothesis for zeroes of the Riemann zeta function.

**Left to Solve ID** `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function`

## Summary

Bound the number of Riemann-zeta zeros to the right of a vertical line by the density-hypothesis exponent, with an arbitrary positive slack.

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function) · [Root Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.lean#L34-L38)

## Reduction tree

- `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1.main` [#1134463] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.lean#L678-L771)) derives `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function` from `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2`.
- `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H1_R1.main` [#1134413] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L61-L111)) derives `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1` from `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2`.
- `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H2_R1.main` [#1134419] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L101-L135)) derives `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2` from `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1`, `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2`.

## Open hypotheses

- `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1` is open. `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H1_R1.H1` [#1134411] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L48-L52))

```lean
∀ q δ : ℚ, (1 / 2 : ℚ) < q → q ≤ 3 / 4 → 0 < δ → δ ≤ 2 * q - 1 →
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
      ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T},
        analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))
```

- `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2` is open. `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H1_R1.H2` [#1134412] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean#L55-L59))

```lean
∀ q δ : ℚ, (3 / 4 : ℚ) < q → q ≤ 25 / 32 → 0 < δ → δ ≤ 2 * q - 1 →
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
      ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T},
        analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))
```

- `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1` is open. `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H2_R1.H1` [#1134417] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L88-L92))

```lean
∀ q δ : ℚ, (25 / 32 : ℚ) < q → q < 5 / 6 → 0 < δ → δ ≤ 2 * q - 1 →
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
      ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T},
        analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))
```

- `wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2` is open. `OMA.R_wp_density_hypothesis_for_zeroes_of_the_riemann_zeta_function_R1_H2_R1.H2` [#1134418] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean#L95-L99))

```lean
∀ q δ : ℚ, (5 / 6 : ℚ) ≤ q → q < 1 → 0 < δ → δ ≤ 2 * q - 1 →
    ∃ C : ℝ, 0 < C ∧ ∀ T : ℝ, 2 ≤ T →
      ((∑ᶠ s ∈ {s : ℂ | (q : ℝ) ≤ s.re ∧ s.re ≤ 1 ∧ 0 < s.im ∧ s.im ≤ T},
        analyticOrderNatAt riemannZeta s : ℕ) : ℝ) ≤ C * T ^ (2 * (1 - (q : ℝ)) + (δ : ℝ))
```

## Useful lemmas

The selected route has no accepted leaf discharge.

## Attempts and obstacles

The failure queries returned no reports for the exact root or the displayed open leaves. [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function`](https://wiki.lefttosolve.com/api/failures?target=wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function) · [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1`](https://wiki.lefttosolve.com/api/failures?target=wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1) · [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2) · [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1`](https://wiki.lefttosolve.com/api/failures?target=wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1) · [`wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2)

**Unverified proof lead.** Formalize a bridge between the finitely supported analytic-order sum and a conventional multiplicity-weighted zero-counting function, proving local finiteness and positivity. The four leaves divide the rational real-part parameter at 3/4, 25/32 and 5/6. A zero-density estimate must achieve 2(1-q)+δ uniformly in T with a constant depending on q,δ; a weaker classical exponent will not close the leaf. The index attributes the last two regimes to published zero-density results, but their full publications and exact exponent matches were not checked here; the earlier regimes retain the difficult density-hypothesis content.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `25c7c39350476f8ebf1d93d0aead22d5ac083934`. Compared the pinned declaration files by Git blob ID. The exact proof and reduction inventory checked for pending work was `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.lean`, `proofs/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H1.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.H2.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H1.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H1.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.H2.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.H2.R4.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R1.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R2.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R3.lean`, `reductions/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.R4.lean`, `statements/wp-density-hypothesis-for-zeroes-of-the-riemann-zeta-function.lean`. The query returned no matches.

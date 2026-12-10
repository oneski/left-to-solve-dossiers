## Summary

**Left to Solve ID** `wp-selberg-s-orthogonality-conjecture`. The conjecture is a bounded-error statement for diagonal and off-diagonal prime correlations of Selberg series. [#1306614]

```lean
(∀ F : SelbergSeries, ∃ (m : ℤ) (C : ℝ), (Primitive F → m = 1) ∧ ∀ x : ℕ, 2 ≤ x → ‖primeCorrelation F F x - (m : ℂ) * (Real.log (Real.log x) : ℂ)‖ ≤ C) ∧ (∀ F G : SelbergSeries, Primitive F → Primitive G → ¬ sameSeries F.value G.value → ∃ C : ℝ, ∀ x : ℕ, 2 ≤ x → ‖primeCorrelation F G x‖ ≤ C)
```

## Reduction tree

- `wp-selberg-s-orthogonality-conjecture.R1` derives the root from `H1` [#1135681] and `H2` [#1135682]. [#1135683]
- `wp-selberg-s-orthogonality-conjecture.R1.H2.R2` derives `wp-selberg-s-orthogonality-conjecture.R1.H2` from `H1` [#1135677] and `H2` [#1135678] and `H3` [#1135679]. [#1135680]
- The accepted `OMA.solution` for `wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H2` in `proofs/wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H2.lean` has type `OMA.R_wp_selberg_s_orthogonality_conjecture_R1_H2_R2.H2`. [#1135678]
- The accepted `OMA.solution` for `wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H3` in `proofs/wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H3.lean` has type `OMA.R_wp_selberg_s_orthogonality_conjecture_R1_H2_R2.H3`. [#1135679]

## Open hypotheses

- `wp-selberg-s-orthogonality-conjecture.R1.H1` [#1135681]

```lean
(∀ F : SelbergSeries, ∃ (m : ℤ) (C : ℝ), (Primitive F → m = 1) ∧ ∀ x : ℕ, 2 ≤ x → ‖primeCorrelation F F x - (m : ℂ) * (Real.log (Real.log x) : ℂ)‖ ≤ C)
```

- `wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H1` [#1135677]

```lean
∀ F G : SelbergSeries, Primitive F → Primitive G → ¬ sameSeries F.value G.value → ∃ (q : ℕ) (_hq : 0 < q) (χ : DirichletCharacter ℂ q) (u : ℝ) (c : ℂ) (K : ℝ), (χ ≠ 1 ∨ u ≠ 0) ∧ 0 ≤ K ∧ ∀ x : ℕ, 2 ≤ x → ‖∑ p ∈ (Finset.range (x + 1)).filter Nat.Prime, (F.coefficient p * star (G.coefficient p) - c * (χ p * (p : ℂ) ^ (-(u : ℂ) * Complex.I)))‖ ≤ K * (x : ℝ) / (Real.log x)^2
```

## Useful lemmas

For the diagonal input, prove a prime-coefficient second-moment estimate with a bounded error and the indicated integer multiplicity. For the off-diagonal input, make the nontrivial character or nonzero twist explicit and preserve bounded partial-sum errors when subtracting its contribution. This is a proposed proof route. [#1135681] [#1135677]

## Attempts and obstacles

- Report `4578b59c0a6871b3f838701f` on `wp-selberg-s-orthogonality-conjecture`: The report points to the indexed reduction and records the bounded-error estimates as still open.
- Report `901a27f495fdc2bfc07ca65a` on `wp-selberg-s-orthogonality-conjecture`: The earlier attempt did not derive Selberg normality or orthogonality from the considered zero-location assumptions.
- Report `6003cdafb60a594edba447d1` on `wp-selberg-s-orthogonality-conjecture`: The encoding audit tested constant and shifted series and related examples. It found no counterexample and did not supply the prime-correlation bounds.
- Report `6450fedfea982ccfa85a1a5c` on `wp-selberg-s-orthogonality-conjecture`: The root re-deal confirmed the reductions and deferred the substantive bounded-error estimates to the exact leaves. [#1135681] [#1135677]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-selberg-s-orthogonality-conjecture.lean`, `proofs/wp-selberg-s-orthogonality-conjecture.R1.H1.lean`, `proofs/wp-selberg-s-orthogonality-conjecture.R1.H2.R2.H1.lean`. No independent Lean build was run.

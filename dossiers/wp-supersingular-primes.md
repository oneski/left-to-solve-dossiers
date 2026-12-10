## Summary

**Left to Solve ID** `wp-supersingular-primes`. The conjecture asks for a two-sided bound of order √N/log N for counts of supersingular primes of a non-CM elliptic curve. [#1306699]

```lean
∀ A B : ℤ, 4 * A ^ 3 + 27 * B ^ 2 ≠ 0 → jInv A B ∉ cmJ → ∃ c₁ c₂ : ℝ, 0 < c₁ ∧ ∀ᶠ X in atTop, c₁ * Real.sqrt X / Real.log X ≤ piSS A B X ∧ (piSS A B X : ℝ) ≤ c₂ * Real.sqrt X / Real.log X
```

## Reduction tree

- `wp-supersingular-primes.R1` derives the root from `H1` [#1135817] and `H2` [#1135818]. [#1135819]
- The accepted `OMA.solution` for `wp-supersingular-primes.R1.H1` in `proofs/wp-supersingular-primes.R1.H1.lean` has type `OMA.R_wp_supersingular_primes_R1.H1`. [#1135817] [#883806]

## Open hypotheses

- `wp-supersingular-primes.R1.H2` [#1135818]

```lean
∀ A B : ℤ, A ≠ 0 → B ≠ 0 → 4 * A ^ 3 + 27 * B ^ 2 ≠ 0 → jInv A B ∉ cmJ → (∀ q : ℕ, q.Prime → ¬ ((q : ℤ) ^ 4 ∣ A ∧ (q : ℤ) ^ 6 ∣ B)) → ∃ c₁ c₂ : ℝ, 0 < c₁ ∧ ∀ᶠ N : ℕ in Filter.atTop, c₁ * Real.sqrt (N : ℝ) / Real.log (N : ℝ) ≤ piSS A B (N : ℝ) ∧ (piSS A B (N : ℝ) : ℝ) ≤ c₂ * Real.sqrt (N : ℝ) / Real.log (N : ℝ)
```

## Useful lemmas

First match piSS for the minimal model to supersingular primes of good reduction, separating finitely many bad primes. Then state a quantitative estimate giving both a positive lower constant and an upper constant with the exact rate. An infinitude result alone gives no lower constant of that order. This is a proposed proof route. [#1135818]

## Attempts and obstacles

- Report `27b47c75b7e9bf52857b10d7` on `wp-supersingular-primes`: The first handoff points to the accepted reduction without a quantitative estimate.
- Report `c5e12fd4c26e5df11c99db8e` on `wp-supersingular-primes`: The attempted bridge from known infinitude and general upper bounds could not supply either side at the exact square-root-over-log rate.
- Report `f4672d76a29d38aeb45dac6e` on `wp-supersingular-primes`: The root triage found no exact pending root proof in the inspected batch and did not obtain a model-uniform quantitative estimate. [#1135818]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-supersingular-primes.lean`, `proofs/wp-supersingular-primes.R1.H2.lean`. No independent Lean build was run. Open PR #233991 was checked by exact path and declaration. The proposed reduction derives R2.H2 from two new inputs. The wiki selected R1.H2 and its two-sided bound is still open.

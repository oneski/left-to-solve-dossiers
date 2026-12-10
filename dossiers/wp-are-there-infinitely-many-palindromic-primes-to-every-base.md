## Summary

**Left to Solve ID** `wp-are-there-infinitely-many-palindromic-primes-to-every-base`. The root asks for infinitely many palindromic primes in every integer base b≥2. [#1305283]

```lean
∀ b : ℕ, 2 ≤ b → {p : ℕ | IsPalindromicPrimeInBase b p}.Infinite
```

## Reduction tree

- `wp-are-there-infinitely-many-palindromic-primes-to-every-base.R1` derives the root from `H1` [#1134039] and `H2` [#1134040]. [#1134042]
- The accepted `OMA.solution` for `wp-are-there-infinitely-many-palindromic-primes-to-every-base.R1.H2` in `proofs/wp-are-there-infinitely-many-palindromic-primes-to-every-base.R1.H2.lean` has type `OMA.R_wp_are_there_infinitely_many_palindromic_primes_to_every_base_R1.H2`. [#1134040] [#880379]

## Open hypotheses

- `wp-are-there-infinitely-many-palindromic-primes-to-every-base.R1.H1` [#1134039]

```lean
∀ b : ℕ, 2 ≤ b → ∀ B : ℕ, ∃ t ≥ B, (3 * t + 1) * 2 ^ t + B < ((Finset.range (2 ^ (3 * t))).filter fun n => IsPrimePow n ∧ (Nat.digits b n).reverse = Nat.digits b n).card
```

## Useful lemmas

The current leaf needs a lower bound for palindromic prime powers below 2^(3t) that exceeds both the explicit proper-prime-power allowance and an arbitrary B. Seek a lower-bound argument for sparse digit-reversal constraints and keep the scale t independent of the numeral base b. This is a proposed proof route. [#1134039]

## Attempts and obstacles

- Report `b6b06f5efeaf5820a7ae53a3` on `wp-are-there-infinitely-many-palindromic-primes-to-every-base`: The direct root review pointed to upper bounds on palindromic proper powers. It did not establish the strict lower bound on palindromic prime powers needed by the reduction. [#1134039]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-are-there-infinitely-many-palindromic-primes-to-every-base.lean`, `proofs/wp-are-there-infinitely-many-palindromic-primes-to-every-base.R1.H1.lean`. No independent Lean build was run.

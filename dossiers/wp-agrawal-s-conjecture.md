## Summary

**Left to Solve ID** `wp-agrawal-s-conjecture`. The statement concerns a polynomial divisibility test implying primality or the displayed integer congruence. [#1305209]

```lean
∀ n r : ℕ, 0 < n → 0 < r → Nat.Coprime n r → ((X : (ZMod n)[X]) ^ r - 1) ∣ (X - 1) ^ n - (X ^ n - 1) → n.Prime ∨ n ^ 2 ≡ 1 [MOD r]
```

## Reduction tree

- `wp-agrawal-s-conjecture.R3` derives the root from `H1` [#1134001] and `H2` [#1134002]. [#1134003]

## Open hypotheses

- `wp-agrawal-s-conjecture.R3.H1` [#1134001]

```lean
∀ n r : ℕ, 0 < n → 0 < r → n.Coprime r → ((X : (ZMod n)[X]) ^ r - 1) ∣ (X - 1) ^ n - (X ^ n - 1) → Odd n → ¬ n.Prime → ¬ r ∣ 24 → IsPrimePow n → n ^ 2 ≡ 1 [MOD r]
```

- `wp-agrawal-s-conjecture.R3.H2` [#1134002]

```lean
∀ n r : ℕ, 0 < n → 0 < r → n.Coprime r → ((X : (ZMod n)[X]) ^ r - 1) ∣ (X - 1) ^ n - (X ^ n - 1) → Odd n → ¬ n.Prime → ¬ r ∣ 24 → ¬ IsPrimePow n → n ^ 2 ≡ 1 [MOD r]
```

## Useful lemmas

For prime-power n, reduce the coefficient identities to the prime residue field and identify the extra valuation or order bound needed to force n²≡1 modulo r. For non-prime-power n, work with the quotient by X^r−1 over each prime divisor of n and seek compatible order constraints that combine over the composite modulus. This is a proposed proof route. [#1134001] [#1134002]

## Attempts and obstacles

- Report `5a755e50d1e583c3326d698b` on `wp-agrawal-s-conjecture`: The triage identified separate challenges in the prime-power and mixed-factor cases: a higher valuation restriction and multiplicative order bounds. A heuristic prediction did not provide a counterexample.
- Report `49227613aaaed180685d771a` on `wp-agrawal-s-conjecture`: The root re-deal confirmed the indexed reductions and did not discharge either composite branch.
- Report `6b764c8ca1f7515ff5bb7708` on `wp-agrawal-s-conjecture.R3.H1`: The prime-power approach normalizes coefficients by one factor of p and reduces to a divisor of a truncated logarithm over the residue field. The remaining lemma would turn that divisibility into an order constraint modulo r. [#1134001] [#1134002]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-agrawal-s-conjecture.lean`, `proofs/wp-agrawal-s-conjecture.R3.H1.lean`, `proofs/wp-agrawal-s-conjecture.R3.H2.lean`. No independent Lean build was run. Open PR #246511 was checked by exact path and declaration. The proposed reduction targets R1.H3.R3.H1 on the alternate R1 branch. Both selected R3 inputs remain open.

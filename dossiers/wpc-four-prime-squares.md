## Summary

**Left to Solve ID** `wpc-four-prime-squares`. The Waring–Goldbach conjecture here asks for four prime squares representing every sufficiently large integer congruent to 4 modulo 24. [#1307091]

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n → n % 24 = 4 → ∃ p q r s : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ s.Prime ∧ n = p ^ 2 + q ^ 2 + r ^ 2 + s ^ 2
```

## Reduction tree

- `wpc-four-prime-squares.R1` derives the root from `H1` [#1136553] and `H2` [#1136554]. [#1136555]

## Open hypotheses

- `wpc-four-prime-squares.R1.H1` [#1136553]

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n → n % 48 = 4 → ∃ p q r s : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ s.Prime ∧ n = p ^ 2 + q ^ 2 + r ^ 2 + s ^ 2
```

- `wpc-four-prime-squares.R1.H2` [#1136554]

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n → n % 48 = 28 → ∃ p q r s : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ s.Prime ∧ n = p ^ 2 + q ^ 2 + r ^ 2 + s ^ 2
```

## Useful lemmas

Develop a uniform positive lower bound on the four-prime-square representation count for n in the two separate classes 4 and 28 modulo 48. A circle-method formalization needs explicit major-arc positivity and a pointwise error small enough to preserve it; an exceptional-set cardinality bound leaves the universal target open. This is a proposed proof route. [#1136553] [#1136554]

## Attempts and obstacles

- Report `848142df5005e3b6eaae1f70` on `wpc-four-prime-squares`: The earlier analytic triage found a bound on the exceptional set and a five-square analogue. Neither excludes every sufficiently large exception for four squares.
- Report `32207bfd7c2b1902e6200ee7` on `wpc-four-prime-squares`: The direct uniform-threshold approach stopped at the possibility that the exceptional set is infinite.
- Report `8c5211d83d5e5dc2cf1bccd4` on `wpc-four-prime-squares`: Root triage deferred to the residue-class split and found no uniform lower bound for all large values. [#1136553] [#1136554]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wpc-four-prime-squares.lean`, `proofs/wpc-four-prime-squares.R1.H1.lean`, `proofs/wpc-four-prime-squares.R1.H2.lean`. No independent Lean build was run.

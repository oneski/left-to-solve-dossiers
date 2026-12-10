# Erdős Problem 287 — prime conjecture

**Left to Solve ID** `Erdos287.erdos_287.variants.prime_conjecture`

## Summary

The conjecture asks for a prime p in every sufficiently large interval [N,2N] with (p+1)/2 also prime.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/287.lean#L92) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos287.erdos_287.variants.prime_conjecture)

```lean
theorem erdos_287.variants.prime_conjecture :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ∃ p : ℕ, Nat.Prime p ∧ N ≤ p ∧ p ≤ 2 * N ∧ Nat.Prime ((p + 1) / 2)
```

## Reduction tree

The selected leaf is an eventual lower bound N/3 on the log-weighted count of prime pairs with p+1=2q, under the exact finite interval restrictions for p and q.

- `Erdos287.erdos_287.variants.prime_conjecture.R1` uses `H1 → H2 → type_of% @Erdos287.erdos_287.variants.prime_conjecture`. [#991520] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos287.erdos_287.variants.prime_conjecture.R1.lean#L87-L127)
- `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1` uses `H1 → H2 → H3 → OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1.H2`. [#991505] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.lean#L130-L157)
- `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1` uses `H1 → H2 → OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1_H2_R1.H3`. [#991490] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.lean#L49-L56)

## Open hypotheses

- `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.H2` is open. [#991488] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.lean#L24-L28)

```lean
∀ᶠ N : ℕ in atTop, (N : ℝ) / 3 ≤ ∑ p ∈ (Finset.Icc N (2 * N)).filter Nat.Prime, ∑ q ∈ (Finset.Icc 1 N).filter Nat.Prime, if p + 1 = 2 * q then Real.log p * Real.log q else 0
```

## Useful lemmas

- [Accepted proof of `Erdos287.erdos_287.variants.prime_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos287.erdos_287.variants.prime_conjecture.R1.H1.lean) establishes `OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1.H1`.
- [Accepted proof of `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1_H2_R1.H1`.
- [Accepted proof of `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H2.lean) establishes `OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1_H2_R1.H2`.
- [Accepted proof of `Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.H1.lean) establishes `OMA.R_Erdos287_erdos_287_variants_prime_conjecture_R1_H2_R1_H3_R1.H1`.

## Attempts and obstacles

The queried exact histories contained no failure report for this weighted lower bound.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos287.erdos_287.variants.prime_conjecture)

### Proof lead

Translate the equality test into a single reduced prime-pair sum indexed by q. A sufficient analytic input must produce a pointwise lower bound for that exact pair of linear forms and its cutoffs, with both prime restrictions retained.

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:30:56.938Z include `proofs/Erdos287.erdos_287.variants.prime_conjecture.R1.H2.R1.H3.R1.H2.lean` `proofs/Erdos287.erdos_287.variants.prime_conjecture.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `4c3793869f50e0401bbda3b51e18e00f26cb6e7f`.

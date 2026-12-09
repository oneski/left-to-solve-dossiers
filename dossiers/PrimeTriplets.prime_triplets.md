# Prime Triplet Conjecture

**Left to Solve ID** `PrimeTriplets.prime_triplets`

## Summary

Are there infinitely many primes p for which p+6 is prime and at least one of p+2 and p+4 is prime?

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PrimeTriplets.lean#L34) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PrimeTriplets.prime_triplets)

```lean
theorem prime_triplets :
    {p : ℕ | Prime p ∧ (Prime (p + 2) ∨ Prime (p + 4)) ∧ Prime (p + 6)}.Infinite
```

## Reduction tree

- `PrimeTriplets.prime_triplets.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PrimeTriplets.prime_triplets.R1.lean#L23-L74) [#1287268] `PrimeTriplets.prime_triplets` from `H1`, `H2`.

## Open hypotheses

- `PrimeTriplets.prime_triplets.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PrimeTriplets.prime_triplets.R1.lean#L9-L14) [#1287266]

```lean
∃ c : ℝ, 0 < c ∧ ∀ᶠ N : ℕ in Filter.atTop,
    c * (N : ℝ) ≤ ∑ n ∈ Finset.range N,
      ArithmeticFunction.vonMangoldt n *
      ArithmeticFunction.vonMangoldt (n + 2) *
      ArithmeticFunction.vonMangoldt (n + 6)
```

- `PrimeTriplets.prime_triplets.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PrimeTriplets.prime_triplets.R1.lean#L16-L21) [#1287267]

```lean
∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in Filter.atTop,
    ∑ n ∈ (Finset.range N).filter (fun n : ℕ => ¬ (Nat.Prime n ∧ Nat.Prime (n + 2) ∧ Nat.Prime (n + 6))),
      ArithmeticFunction.vonMangoldt n *
      ArithmeticFunction.vonMangoldt (n + 2) *
      ArithmeticFunction.vonMangoldt (n + 6) ≤ ε * (N : ℝ)
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`PrimeTriplets.prime_triplets.R1.H2`. Prove that n, n+2 and n+6 which contribute positively but fail the prime-triplet predicate force at least one proper prime power. Bound the exceptional triple sum by the count of such powers up to N+6 times a cubic logarithmic weight, then show it is o(N).

### Source checks

Verified 2026-12-09 against wiki index `c985be9ea169f4d23fe7d3dca52f46515f7f3e44` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/5e76f118c5f710bc6975b7fa95fb9c6c8157e19e/proofs), revision `5e76f118c5f710bc6975b7fa95fb9c6c8157e19e`. Exact proof paths checked: `proofs/PrimeTriplets.prime_triplets.R1.H1.lean`, `proofs/PrimeTriplets.prime_triplets.R1.H2.lean`, `proofs/PrimeTriplets.prime_triplets.lean`.

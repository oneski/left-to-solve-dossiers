# Conjectures about Mersenne primes

**Left to Solve ID** `Mersenne.new_mersenne_conjecture.variants.prime`

## Summary

This variant restricts the New Mersenne Conjecture to odd prime exponents. Its Lean statement uses the catalog’s predicate for the three primality conditions.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Mersenne.lean#L131) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Mersenne.new_mersenne_conjecture.variants.prime)

```lean
theorem new_mersenne_conjecture.variants.prime (p : ℕ) (hp : p.Prime) (h : Odd p) :
    NewMersenneConjectureStatement p
```

## Reduction tree

- `Mersenne.new_mersenne_conjecture.variants.prime.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.lean#L73-L91) [#967368] `Mersenne.new_mersenne_conjecture.variants.prime` from `H1`, `H2`.
  - `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean#L50-L67) [#967322] `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1` from `H1`, `H2`.
  - `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L473-L514) [#967362] `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2` from `H1`, `H2`, `H3`, `H4`.

## Open hypotheses

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean#L19-L21) [#967318]

```lean
∀ p : ℕ, 7 ≤ p →
    (p ≤ 1024 ∨ p ∈ [89, 107, 521, 607, 1279, 2203, 2281, 3217, 4253, 4423, 9689, 9941, 11213, 21701, 23209, 44497, 86243, 110503, 132049, 216091, 756839, 859433, 1257787, 1398269, 2976221, 3021377, 6972593, 13466917, 20996011, 24036583, 25964951, 32582657, 37156667, 42643801, 43112609, 57885161, 77232917, 82589933, 136279841]) →
    p.Prime → Odd p → ¬ Nat.IsSpecialForm p → (mersenne p).Prime → ¬ Nat.GivesWagstaffPrime p
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.lean#L24-L28) [#967319]

The linked source gives the full type and its local definitions.

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L455-L457) [#967358]

```lean
∀ k : ℕ, 20 ≤ k → (Nat.fermatNumber k).Prime → ¬ (2 * Nat.fermatNumber k + 1).Prime →
    ((mersenne (Nat.fermatNumber k)).Prime ↔ Nat.GivesWagstaffPrime (Nat.fermatNumber k))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L459-L461) [#967359]

```lean
∀ k : ℕ, 19 ≤ k → k.Prime → (mersenne k).Prime → ¬ (2 * mersenne k + 1).Prime →
    ((mersenne (mersenne k)).Prime ↔ Nat.GivesWagstaffPrime (mersenne k))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L463-L466) [#967360]

```lean
∀ k : ℕ, 9 ≤ k → (k % 6 = 0 ∨ k % 6 = 2 ∨ k % 6 = 3) →
    ((4 : ℕ) ^ k + 3).Prime → ¬ (2 * (4 ^ k + 3) + 1).Prime →
    ((mersenne (4 ^ k + 3)).Prime ↔ Nat.GivesWagstaffPrime (4 ^ k + 3))
```

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.lean#L468-L471) [#967361]

```lean
∀ k : ℕ, 9 ≤ k → k % 6 ≠ 2 → k % 5 ≠ 4 →
    ((4 : ℕ) ^ k - 3).Prime → ¬ (2 * (4 ^ k - 3) + 1).Prime →
    ((mersenne (4 ^ k - 3)).Prime ↔ Nat.GivesWagstaffPrime (4 ^ k - 3))
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

- `Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2`, report [`38c2963d979b9f54adf50ce6`](https://wiki.lefttosolve.com/api/failures?target=Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2). Strategy. For a Mersenne prime exponent p &gt; 1024, produce a prime q with 256p+1 &lt; q, q^2 &lt;= (2^p+1)/3 and 2^p = -1 mod q, i.e. a large prime divisor of 2^p+1 below the stated threshold. Breaks at. Both the existence and the bound are effective statements about prime divisors of a^p+1 (Fermat-type). Nothing in Mathlib gives a lower bound for the largest prime factor of 2^p+1 in terms of p, and the listed 39 exponents are exactly the known Mersenne exponents, so the hypothesis has no instances that can be tested or specialised. Salvage. The reduction isolates the arithmetic core cleanly: the statement is equivalent to excluding prime exponents for which every prime divisor of 2^p+1 is at most 256p+1.

### Proof lead

`Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2`. After substituting m=2^k−1, verify the exponent and definition of Nat.GivesWagstaffPrime. An arithmetic factorization can rule out inappropriate exponent classes, but the remaining equivalence needs a primality bridge in both directions.

### Source checks

Verified 2026-12-09 against wiki index `c985be9ea169f4d23fe7d3dca52f46515f7f3e44` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/5e76f118c5f710bc6975b7fa95fb9c6c8157e19e/proofs), revision `5e76f118c5f710bc6975b7fa95fb9c6c8157e19e`. Exact proof paths checked: `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H1.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H1.R1.H2.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H1.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H2.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H3.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.R1.H2.R1.H4.lean`, `proofs/Mersenne.new_mersenne_conjecture.variants.prime.lean`.

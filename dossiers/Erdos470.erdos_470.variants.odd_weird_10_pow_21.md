# Erdős Problem 470 — odd weird 10 pow 21

**Left to Solve ID** `Erdos470.erdos_470.variants.odd_weird_10_pow_21`

## Summary

Fang [Fa22](https://arxiv.org/abs/2207.12906) has shown there are no odd weird numbers below $10^{21}$.

Root statement:

```lean
theorem erdos_470.variants.odd_weird_10_pow_21 : ∀ n < 10 ^ 21, Odd n → ¬n.Weird
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/Erdos470.erdos_470.variants.odd_weird_10_pow_21.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos470.erdos_470.variants.odd_weird_10_pow_21)
Frontier: openNeeded=17, ready=0, reduced=True, settled=False, progress={'open': 1337, 'solved': 65, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.lean`. Signature: `H1 → H2 → type_of% @Erdos470.erdos_470.variants.odd_weird_10_pow_21`. [#942482]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1.H1`. [#941864]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1.H1`. [#941819]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1.H2`. [#941815]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H1_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1.H1`. [#941800]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1.H2`. [#941805]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H3_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1.H3`. [#941810]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1.H2`. [#941848]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1.H2`. [#941840]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1.H2`. [#941837]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H2_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1.H2`. [#941824]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H3_R2.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1.H3`. [#941832]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H3_R2_H1_R1.main` status `proved` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H3_R2.H1`. [#1242807]
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1` is on the frontier route. No single proved `*.main` theorem for `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.lean` was in the fetched declaration pages.
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1` is on the frontier route. No single proved `*.main` theorem for `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.lean` was in the fetched declaration pages.
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1` is on the frontier route. No single proved `*.main` theorem for `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.lean` was in the fetched declaration pages.
- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1` is on the frontier route. No single proved `*.main` theorem for `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.lean` was in the fetched declaration pages.

## Open hypotheses

Open leaves on the cheapest frontier path (17). `ready` is the wiki reuse flag, not a checked proof.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H1_R1.H1` · [#941796] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L11-L31)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 ≤ 1 → 5 ∣ b → b.factorization 5 ≤ 1 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H1_R1.H2` · [#941797] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L34-L54)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 ≤ 1 → 5 ∣ b → b.factorization 5 = 2 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H1_R1.H3` · [#941798] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L57-L77)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 ≤ 1 → 5 ∣ b → 3 ≤ b.factorization 5 → b.factorization 5 < 16 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.ca…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H2_R1.H1` · [#941801] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L11-L31)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 = 2 → 5 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x : ℕ, 0 < u ∧ 0 …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H2_R1.H2` · [#941802] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L34-L54)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 = 2 → ¬ 5 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x : ℕ, 0 < u ∧ …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H2_R1.H3` · [#941803] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L57-L77)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 ≤ 1 → ¬ 5 ∣ b → 7 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x : ℕ, …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H2_R1.H4` · [#941804] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L80-L100)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, b.factorization 3 ≤ 1 → ¬ 5 ∣ b → ¬ 7 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x : ℕ…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H3_R1.H1` · [#941806] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L11-L31)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, 3 ≤ b.factorization 3 → b.factorization 3 < 5 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H3_R1.H2` · [#941807] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L34-L54)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, 5 ≤ b.factorization 3 → b.factorization 3 < 9 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w x…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H1_R1_H2_R1_H3_R1.H3` · [#941808] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L57-L77)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q : ℕ, 9 ≤ b.factorization 3 → b.factorization 3 < 24 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → (¬ (n.primeFactors.card ≤ 4 ∨ (1000000 ≤ q ∧ ∃ u v w …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1.H1` · [#941833] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean#L11-L32)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q j : ℕ, b.factorization 3 ≤ 1 → 5 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → 5 < n.primeFactors.card → let E : ℤ := (sigma 1 n : ℤ) - 2*(n …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H2_R1.H1` · [#941820] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L11-L32)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q j : ℕ, b.factorization 3 ≤ 1 → ¬ 5 ∣ b → 7 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → 5 < n.primeFactors.card → let E : ℤ := (sigma 1 n : …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H2_R1.H2` · [#941821] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L35-L56)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q j : ℕ, b.factorization 3 = 2 → 5 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → 5 < n.primeFactors.card → let E : ℤ := (sigma 1 n : ℤ) - 2*(n …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H2_R1.H3` · [#941822] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L59-L81)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q j : ℕ, (b.factorization 3 = 2 ∨ (b.factorization 3 ≤ 1 ∧ ¬ 5 ∣ b)) → ¬ 5 ∣ b → ((b.factorization 3 = 2 ∧ 7 ∣ b) ∨ (¬ 7 ∣ b ∧ 11 ∣ b)) → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.prop…`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H2_R1.H4` · [#941823] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L84-L105)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ b q j : ℕ, b.factorization 3 ≤ 2 → ¬ 5 ∣ b → ¬ 7 ∣ b → ¬ 11 ∣ b → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → 5 < n.primeFactors.card → let E : ℤ := …`

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H3_R2_H1_R1.H1` · [#1242805] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.lean#L778-L778)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
Prop
```

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2` · `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R1_H2_R1_H2_R1_H2_R1_H3_R2.H2` · [#941826] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.lean#L54-L62)
  File `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ b q j : ℕ, 17 ≤ b.factorization 3 → b.factorization 3 < 20 → 1 < b → q.Prime → 3 ≤ q → b.Coprime q → (∀ p ∈ b.primeFactors, p < q) → let n := b*q^(j+2) n < 10^21 → Odd n → n.Abundant → (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n → 5 < n.primeFactors.card → n = 588559703517797997645 ∨ n = 746118080608592159775
```

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1.pp_of_dvd` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.lean` status `proved`. `{d n : ℕ} (hdn : d ∣ n) (hn : 0 < n) (hd : d.Pseudoperfect) : n.Pseudoperfect` [#942480]
- `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1.all_pp` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.lean` status `proved`. `(h1 : H1) (h2 : H2) : ∀ n : ℕ, n < 10 ^ 21 → Odd n → n.Abundant → n.Pseudoperfect` [#942481]
- `OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H1_R2_H3_R1_H1_R1_H2_R1.Seven.covered_mul_prime_pow` in `reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R2.H3.R1.H1.R1.H2.R1.lean` status `proved`. `{D : Finset ℕ} {m p e C S : ℕ} (hp : p.Prime) (hpm : ¬ p ∣ m) (he : 1 ≤ e) (hC : 1 ≤ C) (hD_dvd : ∀ d ∈ D, d ∣ m ∧ d < m) (hS : ∑ d ∈ D, d = S) (hcov : Covered D C (S - C)) (hstep : (p + 2) * C ≤ S +…` [#941888]

## Attempts and obstacles

The failure index for target `Erdos470.erdos_470.variants.odd_weird_10_pow_21` returned no reports.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1` has ready=false. No reuse proof was compared.
`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1`, `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2` exactly as stated, including the quantifiers and bounds in the displayed signatures. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Cached upstream proof-tree sha `0aeb40eb020c95aa9f98486094e2c11fe18b1011` was used only as a prefilter; the live problem file list is the root-proof check. Root proof path `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.lean` was not fully checked because the indexed file list was partial in the indexed file list. Leaf proof paths checked: proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1.lean, proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2.lean; present: the indexed file list was partial, so absence of a proof path was not concluded from it. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked. No local Lean run and no `oma.sh check` were performed. Declaration pagination stopped at the 400-item cap.

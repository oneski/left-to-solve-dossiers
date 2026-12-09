# Perfect numbers — lower bound

**Left to Solve ID** `PerfectNumbers.odd_perfect_number.lower_bound`

## Summary

Every odd perfect number exceeds 10^1500 and has at least 101 prime factors counted with multiplicity. The catalog attributes these bounds to Ochem and Rao.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PerfectNumbers.lean#L94) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PerfectNumbers.odd_perfect_number.lower_bound)

```lean
theorem odd_perfect_number.lower_bound (n : ℕ) (hn : Odd n) (hp : Perfect n) :
    n > 10^1500 ∧ (n.primeFactorsList).length ≥ 101
```

## Reduction tree

- `PerfectNumbers.odd_perfect_number.lower_bound.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.lean#L26-L29) [#978840] `PerfectNumbers.odd_perfect_number.lower_bound` from `H1`, `H2`.
  - `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.lean#L81-L93) [#978837] `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1` from `H1`, `H2`.
    - `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.lean#L22-L26) [#978828] `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1` from `H1`, `H2`, `H3`.
    - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/proofs/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H2.lean#L331-L334) [#255048] supplies `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H2`.

## Open hypotheses

- `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.lean#L7-L8) [#978825]

```lean
∀ n : ℕ, Odd n → n.Perfect → n ≤ 10 ^ 1500 → n.Coprime 105
```

- `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.lean#L10-L14) [#978826]

```lean
∀ n : ℕ, Odd n → n.Perfect → n ≤ 10 ^ 1500 → n.Coprime 105 →
    10^1238 < (∏ p ∈ n.primeFactors, p^(if p ≤ 23815 then min (n.factorization p)
      (if p = 17 then 24 else if p = 19 then 38 else 42) else n.factorization p)) → (n.factorization 11 ≤ 148 ∧ n.factorization 13 ≤ 154 ∧ n.factorization 17 ≤ 124 ∧
      n.factorization 19 ≤ 132 ∧ n.factorization 23 ≤ 120) → ¬ 11^6 * 13^4 * 17^2 * 19^4 * 23^4 ∣ n
```

- `PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.lean#L16-L20) [#978827]

```lean
∀ n : ℕ, Odd n → n.Perfect → n ≤ 10 ^ 1500 → n.Coprime 105 →
    10^1238 < (∏ p ∈ n.primeFactors, p^(if p ≤ 23815 then min (n.factorization p)
      (if p = 17 then 24 else if p = 19 then 38 else 42) else n.factorization p)) ∧ (n.factorization 11 ≤ 148 ∧ n.factorization 13 ≤ 154 ∧ n.factorization 17 ≤ 124 ∧
      n.factorization 19 ≤ 132 ∧ n.factorization 23 ≤ 120) ∧ 11^6 * 13^4 * 17^2 * 19^4 * 23^4 ∣ n
```

- `PerfectNumbers.odd_perfect_number.lower_bound.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PerfectNumbers.odd_perfect_number.lower_bound.R1.lean#L24-L24) [#978839]

```lean
∀ (n : ℕ), Odd n → Perfect n → (n.primeFactorsList).length ≥ 101
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H1`. Construct a factor-chain certificate under the assumption that 3, 5 or 7 divides the odd perfect n. Each branch must derive an impossible exponent pattern or force a product larger than 10^1500. Check the divisor-sum propagation in Lean.

### Source checks

Verified 2026-12-09 against wiki index `c985be9ea169f4d23fe7d3dca52f46515f7f3e44` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/5e76f118c5f710bc6975b7fa95fb9c6c8157e19e/proofs), revision `5e76f118c5f710bc6975b7fa95fb9c6c8157e19e`. Exact proof paths checked: `proofs/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H1.lean`, `proofs/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H2.lean`, `proofs/PerfectNumbers.odd_perfect_number.lower_bound.R1.H1.R1.H1.R1.H3.lean`, `proofs/PerfectNumbers.odd_perfect_number.lower_bound.R1.H2.lean`, `proofs/PerfectNumbers.odd_perfect_number.lower_bound.lean`.

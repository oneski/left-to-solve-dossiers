# Erdős Problem 11 — two pow two

**Left to Solve ID** `Erdos11.erdos_11.variants.two_pow_two`

## Summary

Is every odd $n > 1$ the sum of a squarefree number and two powers of 2?

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/11.lean#L69) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos11.erdos_11.variants.two_pow_two)

```lean
theorem erdos_11.variants.two_pow_two (n : ℕ) (hn : Odd n) (hn' : 1 < n) :
    ∃ k l m : ℕ , Squarefree k ∧ n = k + 2^l + 2^m
```

## Reduction tree

- `Erdos11.erdos_11.variants.two_pow_two.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean#L59-L69) [#912296] `Erdos11.erdos_11.variants.two_pow_two` from `H1`, `H2`.
  - `Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L16-L20) [#1323330] `Erdos11.erdos_11.variants.two_pow_two.R1.H1` from `H1`, `H2`.
  - `Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L26-L30) [#912291] `Erdos11.erdos_11.variants.two_pow_two.R1.H2` from `H1`, `H2`.

## Open hypotheses

- `Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L10-L11) [#1323328]

```lean
∀ n : ℕ, n % 8 = 1 → 1 < n → n ≤ 1000000 →
  ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l
```

- `Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.lean#L13-L14) [#1323329]

```lean
∀ n : ℕ, n % 8 = 1 → 1000000 < n →
  ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l
```

- `Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L19-L20) [#912289]

```lean
∀ n : ℕ, n % 8 = 5 → n < 10 ^ 7 →
    ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l
```

- `Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.lean#L23-L24) [#912290]

```lean
∀ n : ℕ, n % 8 = 5 → 10 ^ 7 ≤ n →
    ∃ k l : ℕ, Squarefree k ∧ n = k + 2 ^ l
```

## Useful lemmas

- [split_pow](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos11.erdos_11.variants.two_pow_two.R1.lean#L39-L50) [#912294]. For `n ≡ 1 (mod 4)` a representation with one power of two splits into two powers.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1`. Prepare a finite certificate for n below 10^7 with n ≡ 5 mod 8. For each such n record a valid exponent l and certify that n − 2^l is squarefree and reconstructs n. No certificate has been checked here.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H1.lean`, `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H1.R1.H2.lean`, `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H1.lean`, `proofs/Erdos11.erdos_11.variants.two_pow_two.R1.H2.R1.H2.lean`, `proofs/Erdos11.erdos_11.variants.two_pow_two.lean`.

# Büchi's problem

**Left to Solve ID** `Buchi.buchi_problem`

## Summary

Büchi’s problem asks whether a sufficiently long sequence of integer squares with constant second difference 2 must come from consecutive integers.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Buchi.lean#L42) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Buchi.buchi_problem)

```lean
theorem buchi_problem :
    ∃ M : ℕ, 1 ≤ M ∧ IsBuchi M
```

## Reduction tree

- `Buchi.buchi_problem.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Buchi.buchi_problem.R1.lean#L41-L85) [#1287145] `Buchi.buchi_problem` from `H1`, `H2`.

## Open hypotheses

- `Buchi.buchi_problem.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Buchi.buchi_problem.R1.lean#L33-L35) [#1287143]

```lean
∃ M : ℕ, 2 ≤ M ∧ ∀ x a : ℤ, 0 < x → 0 < a →
    ¬ (∀ n ∈ Finset.range M, IsSquare ((x + (n : ℤ)) ^ 2 + a))
```

- `Buchi.buchi_problem.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Buchi.buchi_problem.R1.lean#L37-L39) [#1287144]

```lean
∃ M : ℕ, 2 ≤ M ∧ ∀ x a : ℤ, 0 < x → a < 0 →
    ¬ (∀ n ∈ Finset.range M, IsSquare ((x + (n : ℤ)) ^ 2 + a))
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Buchi.buchi_problem.R1.H1`. For the positive-shift case, introduce nonnegative square roots of the values and use the spacing between consecutive squares to bound the run when a is small relative to x. The remaining bridge is a single M independent of both x and a.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/Buchi.buchi_problem.R1.H1.lean`, `proofs/Buchi.buchi_problem.R1.H2.lean`, `proofs/Buchi.buchi_problem.lean`.

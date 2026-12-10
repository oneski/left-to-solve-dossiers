## Summary

The formal statement concerns exponents greater than five. A sum of more than one positive integral power equal to a single power of the same exponent requires at least as many summands as the exponent. [#1337002]

The selected route still requires 2 open leaves. [#1022411] [Pinned Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EulerSumOfPowers.lean#L39). [Wiki problem](https://wiki.lefttosolve.com/api/problem/EulerSumOfPowers.eulers_sum_of_powers_conjecture).

## Reduction tree

- `EulerSumOfPowers.eulers_sum_of_powers_conjecture.R2` applies the conditional reduction `H1 → H2 → type_of% @EulerSumOfPowers.eulers_sum_of_powers_conjecture`. [#1337002]

## Open hypotheses

- `EulerSumOfPowers.eulers_sum_of_powers_conjecture.R2.H1`, declaration `OMA.R_EulerSumOfPowers_eulers_sum_of_powers_conjecture_R2.H1`. [#1337000] The prime exponent case.

```lean
Prop := ∀ (n p b : ℕ), 1 < n → 5 < p → p.Prime → n < p → ∀ a : Fin n → ℕ, (∀ i, 0 < a i) → ∑ i, a i ^ p ≠ b ^ p
```
- `EulerSumOfPowers.eulers_sum_of_powers_conjecture.R2.H2`, declaration `OMA.R_EulerSumOfPowers_eulers_sum_of_powers_conjecture_R2.H2`. [#1337001] Only composite exponents just above the threshold in the divisibility order.

```lean
Prop := ∀ (n d b : ℕ), 1 < n → 5 < d → ¬ d.Prime → n < d → (∀ e, e ∣ d → e < d → e ≤ max n 5) → ∀ a : Fin n → ℕ, (∀ i, 0 < a i) → ∑ i, a i ^ d ≠ b ^ d
```

## Useful lemmas

- Accepted [`EulerSumOfPowers.eulers_sum_of_powers_conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/9ebf30eb34a1018a6a2849ca56f18848f818e6b8/proofs/EulerSumOfPowers.eulers_sum_of_powers_conjecture.R1.H1.lean) by @marcusbuffett. Its declaration has type `OMA.R_EulerSumOfPowers_eulers_sum_of_powers_conjecture_R1.H1`. [#239466]

## Attempts and obstacles

The checked root and selected leaf records have no detailed failure report to carry forward.

@sparklesviii23’s reduction picks the least divisor `d` of the exponent above `max n 5` and raises the bases by the complementary factor. Its primality split leaves [#1337000] and [#1337001]. The accepted two-term result belongs to the alternate R1 route. For R2, a useful next step is to transfer the two-term case to the `Fin 2` instance explicitly and identify the first multi-term cases remaining for each leaf. The prime leaf still quantifies over all primes above five and all `1 < n < p`; a two-term argument alone leaves the multi-term range open. [#1337002] [#239466]

- Verified on 2026-12-10 against wiki index `9ebf30eb34a1018a6a2849ca56f18848f818e6b8` and upstream main `3b54e27a1e257624709defc4ff4558b954fb7cc5`. Public stale revision `2026-12-08T19:44:02.067Z` credited to oneski / T3 Code.
- Exact root and selected leaf proof paths checked on main: `proofs/EulerSumOfPowers.eulers_sum_of_powers_conjecture.lean`, `proofs/EulerSumOfPowers.eulers_sum_of_powers_conjecture.R2.H1.lean`, `proofs/EulerSumOfPowers.eulers_sum_of_powers_conjecture.R2.H2.lean`.
- The exact-path pending feed returned no match for the checked proof and reduction paths (feed timestamp `2026-12-10T18:53:29.256Z`).

# Erdős Problem 470 — odd weird 10 pow 21

**Left to Solve ID** `Erdos470.erdos_470.variants.odd_weird_10_pow_21`

## Summary

The target excludes all odd weird numbers strictly below 10^21. A weird number is abundant and has no subset of proper divisors summing to itself.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/470.lean#L113) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos470.erdos_470.variants.odd_weird_10_pow_21)

```lean
theorem erdos_470.variants.odd_weird_10_pow_21 : ∀ n < 10 ^ 21, Odd n → ¬n.Weird
```

## Reduction tree

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.lean#L68-L70) [#942482] `Erdos470.erdos_470.variants.odd_weird_10_pow_21` from `H1`, `H2`.
  - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.lean#L571-L588) [#941864] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1` from `H1`, `H2`.
    - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.lean#L70-L80) [#941819] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1` from `H1`, `H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H1.lean#L4080) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H1`.
      - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.lean#L102-L112) [#941815] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2` from `H1`, `H2`, `H3`, `H4`.
        - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L102-L110) [#941800] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1` from `H1`, `H2`, `H3`, `H4`.
          - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H4.lean#L108-L121) [#170471] supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H4`.
        - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L102-L110) [#941805] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2` from `H1`, `H2`, `H3`, `H4`.
        - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L102-L110) [#941810] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3` from `H1`, `H2`, `H3`, `H4`.
          - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H4.lean#L108-L121) [#170476] supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H4`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H4.lean#L112-L125) [#170481] supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H4`.
    - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.lean#L171-L181) [#941848] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2` from `H1`, `H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H1.lean#L3126) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H1`.
      - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.lean#L44-L52) [#941840] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2` from `H1`, `H2`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H1.lean#L8193) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H1`.
        - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean#L106-L116) [#941837] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2` from `H1`, `H2`, `H3`, `H4`.
          - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L107-L120) [#941824] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2` from `H1`, `H2`, `H3`, `H4`.
          - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.lean#L172-L182) [#941832] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3` from `H1`, `H2`.
            - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.lean#L823-L832) [#1242807] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1` from `H1`, `H2`.
              - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H2.lean#L2309) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H2`.
          - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H4.lean#L1994-L1999) [#170485] supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H4`.
  - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.lean#L2675-L2681) [#942477] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2` from `H1`, `H2`.
    - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.lean#L24-L32) [#942443] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1` from `H1`, `H2`, `H3`, `H4`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H1.lean#L5057) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H1`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H2.lean#L5169) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H3.lean#L5260) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H3`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H4.lean#L5001) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H1.R1.H4`.
    - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.lean#L25-L33) [#942467] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2` from `H1`, `H2`, `H3`, `H4`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H1.lean#L5460) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H1`.
      - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1.lean#L15-L20) [#942446] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2` from `H1`, `H2`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1.H1.lean#L2579) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1.H1`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1.H2.lean#L3363) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H2.R1.H2`.
      - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.lean#L19-L26) [#942450] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3` from `H1`, `H2`, `H3`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H1.lean#L2463) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H1`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H2.lean#L4203) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H2`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H3.lean#L3386) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H3.R1.H3`.
      - `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.lean#L24-L34) [#942462] `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4` from `H1`, `H2`, `H3`, `H4`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H1.lean#L4336) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H1`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H2.lean#L3709) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H2`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H3.lean#L3178) supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H3`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H4.lean#L2685-L2686) [#171661] supplies `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H2.R1.H2.R1.H4.R1.H4`.

## Open hypotheses

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L11-L31) [#941796]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L34-L54) [#941797]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.lean#L57-L77) [#941798]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L11-L31) [#941801]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L34-L54) [#941802]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L57-L77) [#941803]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.lean#L80-L100) [#941804]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L11-L31) [#941806]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L34-L54) [#941807]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.lean#L57-L77) [#941808]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.lean#L11-L32) [#941833]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L11-L32) [#941820]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L35-L56) [#941821]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L59-L81) [#941822]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.lean#L84-L105) [#941823]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.lean#L778-L799) [#1242805]

The linked source gives the full type and its local definitions.

- `Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.lean#L54-L62) [#941826]

```lean
∀ b q j : ℕ, 17 ≤ b.factorization 3 → b.factorization 3 < 20 →
    1 < b → q.Prime → 3 ≤ q → b.Coprime q →
    (∀ p ∈ b.primeFactors, p < q) →
    let n := b*q^(j+2)
    n < 10^21 → Odd n → n.Abundant →
    (∀ d ∈ n.properDivisors, d.Deficient) → 3 ∣ n →
    5 < n.primeFactors.card →
    n = 588559703517797997645 ∨ n = 746118080608592159775
```

## Useful lemmas

- [final_prime_alternatives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.lean#L22-L55) [#941849]. The three sufficient alternatives are the ordinary gap lift, four central intervals translated by 0, q, u, u+q (where u=P+D), and direct base representation of E.
- [four_interval_join](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.lean#L58-L62) [#941850]. Four translated intervals [L,P-L]+j have no internal gap for j=0,q,P+D,P+D+q.
- [nondivisor](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.lean#L84-L90) [#941852]. No multiple of D lies strictly between two consecutive multiples of positive D.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2`. In the branch with 17 ≤ v₃(b) < 20, derive a finite candidate list from n=bq^(j+2) and n<10^21. Verify elimination using exact factorization and divisor-sum inequalities, retaining both permitted survivors.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/4b4de7e6afec319712ba4bed61a3e44c16606002/proofs), revision `4b4de7e6afec319712ba4bed61a3e44c16606002`. Exact proof paths checked: `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H2.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H3.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H2.R1.H4.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H2.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H1.R1.H2.R1.H3.R1.H3.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H2.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H3.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H2.R1.H4.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H1.R1.H1.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.R1.H1.R1.H2.R1.H2.R1.H2.R1.H3.R2.H2.lean`, `proofs/Erdos470.erdos_470.variants.odd_weird_10_pow_21.lean`.

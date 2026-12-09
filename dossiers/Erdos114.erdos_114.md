# Erdős Problem 114

**Left to Solve ID** `Erdos114.erdos_114`

## Summary

If $p(z) \in \mathbb{C}[z]$ is a monic polynomial of degree $n$, is the length of the curve
$\{z \in \mathbb{C} : \lvert p(z)\rvert = 1\}$ maximised when $p(z) = z^n - 1$?

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/114.lean#L53) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos114.erdos_114)

```lean
theorem erdos_114 :
    ∀ n : ℕ, 1 ≤ n → ∀ p : ℂ[X], p.Monic → p.natDegree = n →
      lemniscateLength p ≤ lemniscateLength (X ^ n - 1)
```

## Reduction tree

- `Erdos114.erdos_114.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.lean#L141-L155) [#913215] `Erdos114.erdos_114` from `H1`, `H2`.
  - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H1.lean#L6160) supplies `Erdos114.erdos_114.R1.H1`.
  - `Erdos114.erdos_114.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.lean#L107-L115) [#913207] `Erdos114.erdos_114.R1.H2` from `H1`, `H2`, `H3`, `H4`.
    - `Erdos114.erdos_114.R1.H2.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H1.R1.lean#L944-L1129) [#1242552] `Erdos114.erdos_114.R1.H2.R1.H1` from `H1`, `H2`, `H3`.
    - `Erdos114.erdos_114.R1.H2.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H2.R1.lean#L877-L1000) [#913167] `Erdos114.erdos_114.R1.H2.R1.H2` from `H1`, `H2`, `H3`, `H4`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H2.R1.H1.lean#L6129-L6229) [#1240280] supplies `Erdos114.erdos_114.R1.H2.R1.H2.R1.H1`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H2.R1.H2.lean#L1699-L1721) [#109190] supplies `Erdos114.erdos_114.R1.H2.R1.H2.R1.H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H2.R1.H3.lean#L827-L828) [#109212] supplies `Erdos114.erdos_114.R1.H2.R1.H2.R1.H3`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H2.R1.H4.lean#L4002-L4236) [#109260] supplies `Erdos114.erdos_114.R1.H2.R1.H2.R1.H4`.
    - `Erdos114.erdos_114.R1.H2.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.lean#L976-L1049) [#913200] `Erdos114.erdos_114.R1.H2.R1.H3` from `H1`, `H2`, `H3`, `H4`.
      - `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.lean#L132-L183) [#913173] `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1` from `H1`, `H2`, `H3`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H1.lean#L38-L90) [#109262] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H1`.
        - `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.lean#L76-L89) [#1249017] `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2` from `H1`, `H2`, `H3`.
          - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H1.lean#L897-L1108) [#1250979] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H1`.
          - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H2.lean#L323-L363) [#1251004] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H2`.
          - `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.lean#L80-L95) [#1254472] `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3` from `H1`, `H2`, `H3`.
            - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H1.lean#L2524-L2525) [#1320820] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H1`.
            - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H2.lean#L458-L570) [#1263306] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H2`.
            - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H3.lean#L2446-L2447) [#1263357] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3.R1.H3`.
        - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H3.lean#L2767) supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.H3`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H2.lean#L4293-L4410) [#109339] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H2`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H3.lean#L825-L1126) [#109356] supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H3`.
      - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/proofs/Erdos114.erdos_114.R1.H2.R1.H3.R1.H4.lean#L2417) supplies `Erdos114.erdos_114.R1.H2.R1.H3.R1.H4`.

## Open hypotheses

- `Erdos114.erdos_114.R1.H2.R1.H1.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H1.R1.lean#L885-L904) [#1242549]

The linked source gives the full type and its local definitions.

- `Erdos114.erdos_114.R1.H2.R1.H1.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H1.R1.lean#L909-L934) [#1242550]

The linked source gives the full type and its local definitions.

- `Erdos114.erdos_114.R1.H2.R1.H1.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H1.R1.lean#L938-L942) [#1242551]

```lean
∀ n : ℕ, 2 ≤ n →
    ENNReal.ofReal (2 * Real.pi - 2 * Real.pi * Real.Gamma (-(n : ℝ)⁻¹) /
        (Real.Gamma ((1 - (n : ℝ)⁻¹) / 2)) ^ 2) ≤
      Erdos114.lemniscateLength (X ^ n - 1) + ENNReal.ofReal (2 * Real.pi - 8 * Real.log 2)
```

- `Erdos114.erdos_114.R1.H2.R1.H4` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.lean#L100-L105) [#913206]

```lean
∀ n : ℕ, 3 ≤ n → n ≤ 27 →
    ∀ q : ℂ[X], q.Monic → q.natDegree = n →
      (∀ x : ℂ, q.derivative.IsRoot x → ‖q.eval x‖ = 1) →
      (∃ x y : ℂ, q.derivative.IsRoot x ∧ q.derivative.IsRoot y ∧ q.eval x ≠ q.eval y) →
      Erdos114.lemniscateLength q ≤ Erdos114.lemniscateLength (X ^ n - 1)
```

## Useful lemmas

- [pow_chord_bound](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.lean#L38-L65) [#913168]. Chord bound for `y ↦ y ^ (p + 1)`: it lies below its linear interpolation on `[0, D]` and on `[D, A]`.
- [moment_sum](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.H2.R1.H3.R1.H1.R1.lean#L68-L86) [#913169]. Moment bound from the total-mass bound and the excess bound above the level `D`.
- [fiber_roots](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/Erdos114.erdos_114.R1.lean#L46-L58) [#913210]. A root of multiplicity m contributes one distinct root and m−1 derivative roots.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`Erdos114.erdos_114.R1.H2.R1.H1.R1.H3`. Rewrite the Gamma value at −1/n using the recurrence with positive argument 1−1/n. Keep the resulting sign throughout the division, then prove the real inequality before applying ENNReal.ofReal. The comparison with the pinned lemniscate length remains to be established.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/Erdos114.erdos_114.R1.H2.R1.H1.R1.H1.lean`, `proofs/Erdos114.erdos_114.R1.H2.R1.H1.R1.H2.lean`, `proofs/Erdos114.erdos_114.R1.H2.R1.H1.R1.H3.lean`, `proofs/Erdos114.erdos_114.R1.H2.R1.H4.lean`, `proofs/Erdos114.erdos_114.lean`.

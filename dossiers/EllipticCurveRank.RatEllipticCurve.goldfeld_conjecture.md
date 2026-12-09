# Goldfeld's conjecture — goldfeld conjecture

**Left to Solve ID** `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture`

## Summary

**Goldfeld's conjecture** ([Goldfeld1979], Conjecture B), in the form stated in the
introduction of [Smith2025]: when the quadratic twists $E^d$ of an elliptic curve $E$ over
$\mathbb{Q}$ are ordered by $|d|$, 50% of them have rank $0$ and 50% have rank $1$. See
`goldfeld_conjecture.variants.two_le` for the remaining case $2 \leq r$.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EllipticCurveRank.lean#L193) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture)

```lean
theorem goldfeld_conjecture (E : RatEllipticCurve) (r : ℕ) (hr : r = 0 ∨ r = 1) :
    atTop.Tendsto
      (fun H ↦ ({d ∈ twistIndexLE H | E.twistRank d = r}.ncard / (twistIndexLE H).ncard : ℝ))
      (𝓝 (1 / 2))
```

## Reduction tree

- `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L86-L127) [#843011] `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture` from `H1`, `H2`, `H3`.

## Open hypotheses

- `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H1` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L20-L25) [#843005]

```lean
∀ E : EllipticCurveRank.RatEllipticCurve,
    Filter.Tendsto
      (fun H : ℕ ↦ ({d ∈ EllipticCurveRank.RatEllipticCurve.twistIndexLE H | 2 ≤ E.twistRank d}.ncard /
        (EllipticCurveRank.RatEllipticCurve.twistIndexLE H).ncard : ℝ))
      Filter.atTop (nhds 0)
```

- `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L27-L31) [#843006]

```lean
∀ (E : EllipticCurveRank.RatEllipticCurve) (d : ℤ), d ≠ 0 →
    ∃ (L : ℂ → ℂ) (a : ℕ),
      (Meromorphic L ∧ ∀ s : ℂ, 3 / 2 < s.re → L s = (E.quadraticTwist d).LSeries s) ∧
      meromorphicOrderAt L 1 = a ∧ a % 2 = E.twistRank d % 2
```

- `EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H3` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L33-L41) [#843007]

```lean
∀ (E : EllipticCurveRank.RatEllipticCurve) (b : ℕ), b < 2 →
    Filter.Tendsto
      (fun H : ℕ ↦ ({d ∈ EllipticCurveRank.RatEllipticCurve.twistIndexLE H |
          ∀ L : ℂ → ℂ,
            (Meromorphic L ∧ ∀ s : ℂ, 3 / 2 < s.re → L s = (E.quadraticTwist d).LSeries s) →
            ∃ k : ℕ, meromorphicOrderAt L 1 = ((2 * k + b : ℕ) : WithTop ℤ)}.ncard /
        (EllipticCurveRank.RatEllipticCurve.twistIndexLE H).ncard : ℝ))
      Filter.atTop (nhds (1 / 2))
```

## Useful lemmas

- [ncard_parity_le](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L49-L67) [#843009]. Parity (H2) puts the order-parity-`b` twists inside `{rank = b} ∪ {rank ≥ 2}`.
- [ncard_rank_zero_add_one_le](https://github.com/lefttosolve2/open-math-agents/blob/9681a5ebe2166ef749bd06d97a618c3c0bc37ab1/reductions/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.lean#L70-L84) [#843010]. The rank-0 and rank-1 twists are disjoint subsets of the index set.

## Attempts and obstacles

The wiki failure index returned no reports for the root or the listed open hypotheses.

### Proof lead

`EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H2`. Separate meromorphic continuation of the quadratic-twist Dirichlet series from parity of its order at 1. The Lean bridge must match the exact twist model for every nonzero integer d and identify the order parity with twistRank in this namespace.

### Source checks

Verified 2026-12-09 against wiki index `9681a5ebe2166ef749bd06d97a618c3c0bc37ab1` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/adc09a23e6642f3916e3e81aecd289b2463d0dcc/proofs), revision `adc09a23e6642f3916e3e81aecd289b2463d0dcc`. Exact proof paths checked: `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H1.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H2.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.R1.H3.lean`, `proofs/EllipticCurveRank.RatEllipticCurve.goldfeld_conjecture.lean`.

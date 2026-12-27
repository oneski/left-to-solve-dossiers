## Summary

Finitely many weighted equal products of consecutive blocks

**Left to Solve ID** `Erdos388.erdos_388.variants.general`

Erdős problem 388 asks about equal products of consecutive integers. This general variant says that for fixed positive a and b, the equation a ∏_{i=1}^{k₁} (m₁+i) = b ∏_{j=1}^{k₂} (m₂+j) has only finitely many solutions with k₁, k₂ > 2 and the first block lying entirely below the second.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos388.erdos_388.variants.general) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/Erdos388.erdos_388.variants.general) · [Catalog statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/388.lean)

```lean
theorem erdos_388.variants.general (a b : ℕ) (ha : 0 < a) (hb : 0 < b) :
  {(m₁, k₁, m₂, k₂) : ℕ × ℕ × ℕ × ℕ | 2 < k₁ ∧ 2 < k₂ ∧ m₁ + k₁ ≤ m₂ ∧
    a * ∏ i ∈ Finset.Icc 1 k₁, (m₁ + i) = b * ∏ j ∈ Finset.Icc 1 k₂, (m₂ + j)}.Finite
```

Current route · [`Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.lean#L22-L27) [#3470966]

## Reduction tree

[`R1`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos388.erdos_388.variants.general.R1.lean#L31-L46) [#932855] first records size constraints on any solution [#932853]. A longer upper block is impossible once a ≤ m₂ [#932850]. A valuation obstruction for a factorial dividing a scaled binomial coefficient is solved [#3470965].

The remaining leaf bounds the upper start when the lower block is at least as long as the upper one and the length difference is at most a logarithmic error.

## Open hypotheses

**`Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.H2`** · [#3470966] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.lean#L22-L27)

For fixed positive a, b there is B such that every solution with 2 < l ≤ k, m+k ≤ n, a ≤ n, l < n, and k bounded by l plus a logarithmic term in n, and with every prime factor of the upper product at most n, must satisfy n ≤ B.

## Useful lemmas

Proposed steps for [`Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.lean#L22-L27) [#3470966] (unverified)

The equation rearranges as a ratio of binomial coefficients, up to the fixed multipliers a and b. The solved valuation obstruction already rules out a large length gap. The remaining case is when the two lengths are nearly equal.

A concrete next step is to compare the two products termwise: if k = l, the lower block is strictly smaller than the upper block once the blocks are disjoint and large, so equality with fixed a, b can hold for only finitely many starts. These leads are unverified.

## Attempts and obstacles

The remaining obligations on this route are [`Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/reductions/Erdos388.erdos_388.variants.general.R1.H2.R1.H2.R1.lean#L22-L27) [#3470966]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313` using the brief, frontier and pinned declaration records.

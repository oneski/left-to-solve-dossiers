# MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices

**Left to Solve ID** `MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices)

## Summary

Determine the asymptotic size of prime gaps along record indices. The root is imported. See the [wiki brief](https://wiki.lefttosolve.com/api/brief/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices) and the pinned reduction target below.

`MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices`

## Reduction tree

The record identity at the starting prime plus one and unboundedness of record indices are proved. The selected route still needs the full maximal-gap asymptotic. [MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.lean#L77-L134) [#966369] derives its target conditionally from `H1 → H2`. [MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.lean#L75-L100) [#2518528] derives its target conditionally from `H1 → H2 → H3`. [Accepted proof of MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H2](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H2.lean#L3-L4) [#2518523] [Accepted proof of MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H3](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H3.lean#L51-L51) [#2518524]

## Open hypotheses

- [`MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.lean#L11-L12) [#2518522]

  `(fun x : ℝ => (sup_primeGap x : ℝ)) ~[atTop] (fun x : ℝ => (Real.log x) ^ 2)`

## Useful lemmas

The selected route uses `MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.lean#L18-L20) [#966363], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R1.lean#L23-L28) [#966364], [H2 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.lean#L15-L17) [#2518523], [H3 (solved)](https://github.com/lefttosolve2/open-math-agents/blob/eab84902afcd866070d019049921c006aa2230c9/reductions/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.lean#L20-L21) [#2518524]. [#966369] [#2518528]

## Attempts and obstacles

Proposed approach, unverified. For the upper estimate split off finitely many early gaps before applying a uniform tail bound. For the lower estimate seek a gap beginning between x raised to θ and x, costing a factor θ squared on logarithms. Choose θ near one before taking x large and respect the strict endpoint in the supremum. [#2518522]

Reviewed 2026-12-15 UTC at wiki index `eab84902afcd866070d019049921c006aa2230c9`. The source inventory and Git blobs agree with upstream main `bdee646fa8e3d15064c5dd28c6c7da758473ae0b`. Checked `proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.lean`, `proofs/MaximalPrimeGap.shanks_maximal_prime_gap_conjecture.variants.record_indices.R2.H1.lean`. No pending match for these paths at 2026-12-15T05:08:55.678Z. Source review only, without local Lean execution.

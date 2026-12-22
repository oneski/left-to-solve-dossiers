## Summary

Write h = ⌊n^(4/9)⌋ and let τ count positive divisors. For all sufficiently large n, τ((n+h)!) ≥ 2τ(n!). The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos420.erdos_420.variants.pow_four_ninths.lean) [#2907173] establishes the four-ninths consequence of [Erdős, Graham, Ivić and Pomerance, Corollary 3](https://doi.org/10.1007/978-1-4612-4086-0_19).

## Reduction tree

The root assembly [#2907036] uses R1 [#940126]. Bound the logarithmic contribution of primes through n^(4/9) [#940119] and of the next range through n^(5/9+1/10000) [#940120]. Choose the small-prime error below the saving in the second range. This leaves a positive fraction of the mass above the larger cutoff. Such a prime exceeds h, so it divides at most one window entry.

The intermediate estimate has two routes. One [#940118] sums 48 band bounds [#940109] and controls the extra contribution from repeated prime powers [#940110]. The finer reduction [#940108] combines local log-interval counts with band-specific rates [#940106] and a uniform rate bound [#940107]. The alternative [#940103] starts with a large-prime count [#940096] and a bound on log binom(n+h,h) [#940097].

## Open hypotheses

All eight inputs are solved. The eventual conclusion [#2907173] supplies no explicit first n. A shorter window would require new estimates, particularly for the large-prime count in [#940096].

## Useful lemmas

For a finite check put aₚ = vₚ(n!) and bₚ = vₚ((n+h)!)−aₚ. The ratio F is the product of 1+bₚ/(aₚ+1). Keep the product R for p > y exact. For integer y ≥ 2 put V = Σ_{p≤y}(p−1)bₚ and Q = (y−1)(1+⌊log₂ n⌋). Then for n > Q,

V/(n+h+y−1) ≤ log(F/R) ≤ V/(n−Q).

Indeed (p−1)(vₚ(m!)+1) = m−sₚ(m)+p−1, where sₚ is digit sum. Apply x/(1+x) ≤ log(1+x) ≤ x with x = bₚ/(aₚ+1), using m = n+h on the left and m = n on the right.

## Attempts and obstacles

At y = ⌊√(n+h)⌋ ≥ 2 each large factor is exactly (⌊(n+h)/p⌋+1)/(⌊n/p⌋+1). For h = o(n), Q = O(√n log n), so the small correction is squeezed between multiples of V/n tending to one. If the bounds straddle log 2 after adding log R, retain more factors exactly. This arithmetic test is supplementary and was not compiled in Lean here.

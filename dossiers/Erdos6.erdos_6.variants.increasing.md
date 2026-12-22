## Summary

For every m there are infinitely many starts n with dₙ < dₙ₊₁ < ⋯ < dₙ₊ₘ, where d denotes the gap between successive primes. The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos6.erdos_6.variants.increasing.lean) proves m strict increases among m+1 gaps [#2218588]. [Banks–Freiberg–Turnage-Butterbaugh, Corollary 1](https://arxiv.org/abs/1311.7003) gives the stronger property that each new gap exceeds the sum of the preceding gaps.

## Reduction tree

R1 [#944372] supplies the averaged prime-distribution estimate [#944370] to the conditional tuple theorem [#944371]. The root uses `inc_core` with a prime cluster [#2218588]. The construction arranges for off-template positions to be composite, so successive selected primes are consecutive in the full prime sequence.

The distribution reduction [#944361] joins a principal-term estimate [#944356], a primitive character average [#944357] and the transfer to progressions [#944358]. The character average follows via [#944355] from a bound uniform over partial sums [#944351] and a large-sieve estimate [#944352].

## Open hypotheses

No required leaf remains. An alternative reduction [#944324] combines a dyadic estimate [#944323] with `Erdos6.erdos_6.variants.increasing.R1.H1.R1.H2.R1.H1` [#944322], still indexed open. This asks for exponential decay in √log x with the decay constant independent of the conductor cutoff exponent. Its own reduction [#944318] has solved inputs for the explicit formula [#944313] and the exceptional real zero bound [#944314].

## Useful lemmas

For k admissible offsets requiring z−y > y−x for every triple x < y < z, translate the first offset to zero. Admissibility modulo 2 forces even offsets, so xᵢ₊₁ ≥ 2xᵢ+2. The minimum diameter is 2^k−2, attained uniquely after normalization by 0,2,6,14,… . These offsets omit −2 modulo every odd prime. This is a bound on a uniform template, independent of the span of actual prime runs.

## Attempts and obstacles

For t a positive power of two, requiring z−y > t(y−x) gives xᵢ₊₁ ≥ (t+1)xᵢ+2. Equality gives xᵢ = 2((t+1)^(i−1)−1)/t starting at i=1. Odd primes dividing t+1 see at most two residues. Other odd primes miss −2/t. Thus the template remains admissible, and any selected subsequence inherits the multiplier inequality. The prior dossier reports exhaustive checks through k = 6, 5, 4 for t = 1, 2, 4 respectively. These supplementary deductions were not rebuilt in Lean. Reflection reverses the template for decreasing gaps, but gives no arbitrary mixed pattern.

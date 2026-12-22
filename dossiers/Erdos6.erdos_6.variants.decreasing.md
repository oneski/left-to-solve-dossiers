## Summary

For every m there are infinitely many n with dₙ > dₙ₊₁ > ⋯ > dₙ₊ₘ, where d denotes the gap between successive primes. Thus m comparisons involve m+1 gaps. The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos6.erdos_6.variants.decreasing.lean) [#2233509] proves the decreasing case of [Banks–Freiberg–Turnage-Butterbaugh, Corollary 1](https://doi.org/10.4064/aa167-3-4).

## Reduction tree

The root feeds a distribution estimate into the prime cluster theorem and applies `dec_core` [#2233509]. R1 [#944312] pairs the Bombieri–Vinogradov average weighted by log p [#944310] with the conditional tuple theorem [#944311]. The average follows via [#944296] from the principal term [#944291], a primitive character average [#944292] and a conductor-to-progression estimate [#944293].

The proof of the character average uses [#944290], with an inverse-log saving uniform over partial sums [#944286] and a large-sieve bound [#944287]. An alternative [#944259] combines a stronger small-conductor estimate [#944257] with a dyadic bound [#944258].

## Open hypotheses

The required frontier is empty. The alternate node `Erdos6.erdos_6.variants.decreasing.R1.H1.R1.H2.R1.H1` [#944257] remains indexed open. It asks for a bound C x exp(−c√log x) for nonprincipal primitive characters of conductor q ≤ (log x)^D. The exact reduction [#944253] has solved inputs for the explicit formula with a possible exceptional zero [#944248] and Siegel's bound on that zero [#944249].

## Useful lemmas

Choose c before D in [#944257]. For fixed D > 0 the cutoff exp(√log x/2) eventually covers (log x)^D. Taking ε = 1/(4D) in [#944249] gives x^β ≤ x exp(−b(log x)^(3/4)). The extra quarter power absorbs the dependence of b on D for sufficiently large x. Enlarge C on the bounded initial interval. Taking ε = 1/(2D) would lose this margin.

## Attempts and obstacles

To recover [#944286] uniformly in y ≤ x, use y log x for y ≤ √x. Otherwise log y ≥ (log x)/2 and (log x)^B ≤ (log y)^(B+1) eventually, so apply the stronger estimate at y. The reverse implication needs more information. For example exp(−(log x)^(1/3)) beats every fixed inverse logarithmic power without giving the required square-root exponential decay. This comparison is an informal reuse argument.

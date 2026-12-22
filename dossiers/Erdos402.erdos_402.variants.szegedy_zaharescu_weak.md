## Summary

For a set A of n positive integers let R(A) be the largest a/gcd(a,b) over ordered pairs in A. For all sufficiently large n, R(A) ≥ n, with equality exactly for positive integer multiples of {1,…,n} or of {L/i : 1 ≤ i ≤ n}, L = lcm(1,…,n). The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos402.erdos_402.variants.szegedy_zaharescu_weak.lean) [#2866850] includes both assertions.

## Reduction tree

R1 [#939677] divides out the common gcd. The normalized lower bound [#939667] and the fact that a normalized extremizer contains 1 or its lcm [#939668] force the two patterns. If 1 belongs, all members are at most n. Otherwise reciprocate using the set's lcm to reach the first case.

One lower-bound route [#939623] uses a prime p with n < p < 2n and (2n−p)⁴ < n³ [#939615] together with a cardinality obstruction for paired multiples [#939616]. Parent results also occur in the lower-bound and obstruction files [#165937] [#2865586].

The other lower-bound reduction [#939643] and the rigidity reduction [#939666] each compare a supply of primes in (p/2,n] [#939641] [#939664] with an upper bound on the combined sizes of compatible families [#939642] [#939665]. Their prime-count reductions [#939628] [#939648] use a lower bound on the increase of ψ over a window of length t¹⁷ [#939626] [#939646] and an upper bound separating primes from higher powers [#939627] [#939647].

## Open hypotheses

All twelve inputs are solved. The eventual qualifier matters. The exceptional set {2,3,4,6} has R = 4 and neither form, as in the [all-size treatment by Balasubramanian and Soundararajan](https://doi.org/10.4064/aa-75-1-1-38).

## Useful lemmas

Scaling preserves R, and reciprocation reverses the directional quotients. If gcd(A) = 1 and R ≤ n, each member divides L. For each prime power exactly dividing a, choose b in A avoiding its prime. That entire power divides a/gcd(a,b), so is at most n [#939668].

## Attempts and obstacles

I divided by the largest member and enumerated reduced fractions r/s with 1 ≤ r < s ≤ n alongside 1. Join x < y when the reduced numerator of y/x is at most n. The denominator is smaller, so an n-clique containing 1 realizes both directional bounds. Clearing denominators recovers an integer example.

Exact Python enumeration by recursive common-neighbor intersection found one candidate at n=1,2, three at n=4 and two at every other n through 24. The extra clique is {1/3,1/2,2/3,1}. This checks small sizes independently of the Lean proof and supplies no eventual threshold.

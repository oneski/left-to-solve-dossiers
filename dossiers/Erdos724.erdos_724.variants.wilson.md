## Summary

For some c > 0 and all sufficiently large n, there are at least c·n^(1/17) mutually orthogonal Latin squares of order n. The [Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos724.erdos_724.variants.wilson.lean) [#2872201] settles the [Wilson variant](https://lefttosolve.com/p/Erdos724.erdos_724.variants.wilson). [Wilson's 1974 paper](https://doi.org/10.1016/0012-365X(74)90148-4) gives the eventual lower bound n^(1/17)−2, which yields c = 1/2 once n ≥ 4^17 and the paper's threshold is met.

## Reduction tree

Write N(a) for maxMOLS(a). The four-input reduction [#952363] also appears in the root proof [#2872197]. Prime powers supply N(pᵏ) ≥ pᵏ−1 for k ≥ 1 [#952357]. Products preserve the smaller of the two available counts [#952358]. Applying this repeatedly gives a lower bound controlled by the smallest prime-power factor in a chosen factorization.

The truncation step [#952359] gives N(mt+u) ≥ s for positive m and 1 ≤ u ≤ t when N(m), N(m+1), N(u) are each at least s and N(t) ≥ s+1. The paired sieve [#952360] selects an odd x in [X,X+L) with both x and ax+b free of odd prime divisors up to z.

## Open hypotheses

All four inputs are solved. The exponent 1/17 does not give the separate square-root bound. The case u = 1 below concerns reuse of the construction and is unnecessary for closure [#2872201].

## Useful lemmas

In [#952360] a single C ≥ 3 works for z ≥ C and L ≥ Cz⁵. Every odd prime p ≤ z must avoid dividing a. This makes the affine constraint exclude one residue modulo p in addition to the possible exclusion of zero. Choosing an arbitrary simultaneous residue class would give no guarantee of hitting the prescribed short interval.

## Attempts and obstacles

The finset definition counts distinct Latin squares, so N(1) = 1. A transversal design TD(k,1) still exists with one block for every k. This distinction prevents substituting u = 1 and s > 1 directly in [#952359].

For a separate singleton construction, remove the all-new block from each local TD(k,m+1) through the distinguished point. Insert that block just once globally. Mixed pairs retain their unique local occurrence and pairs of new points occur only in the global block. This is an informal gluing argument, separate from the checked truncation lemma.

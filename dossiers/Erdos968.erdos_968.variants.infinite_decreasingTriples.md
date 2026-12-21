## Summary
The [decreasing-triples solution](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos968.erdos_968.variants.infinite_decreasingTriples.lean) [#216136] gives infinitely many n with u(n) > u(n+1) > u(n+2). With one-based primes pⱼ, Lean's zero-based u(n) is pₙ₊₁/(n+1). The primes must be consecutive.

## Reduction tree
R1 [#956893] finds a fixed B and arbitrarily late closed intervals [m,m+B] containing at least three primes [#956888]. The first three in such an interval are consecutive globally. The prime-count estimate π(x) < δx eventually for each δ > 0 [#956889] forces pⱼ/j to tend to infinity. Start late enough that both successive thresholds exceed B.

R2 [#956901] uses a stronger cluster statement [#956894]. For any requested count r, sufficiently many shifts of Mx+b with M positive and no local prime obstruction give at least r prime values for arbitrarily large x. The second input [#956895] gives the same prime-count estimate.

## Open hypotheses
All four inputs are solved. Neither argument supplies positive density of decreasing triples.

## Useful lemmas
Cross multiplication gives pⱼ/j > pⱼ₊₁/(j+1) exactly when j(pⱼ₊₁−pⱼ) < pⱼ. Thus [Maynard's bounded clusters](https://arxiv.org/abs/1311.4600) give the same informal argument for every fixed run length. For increasing runs one would need consecutive gaps above the threshold instead, as in the [large-gap approach](https://arxiv.org/abs/1511.04468).

## Attempts and obstacles
I reproduced the earlier finite check by sieving below 16,000,000, taking the first million primes through 15,485,863 and testing the integer inequality above. Counting overlapping starts gave 342,990 decreasing triples and nine length-20 blocks. The longest run had length 20 in this prefix only. This Python check was separate from Lean. No failures were listed and no independent Lean build was run.

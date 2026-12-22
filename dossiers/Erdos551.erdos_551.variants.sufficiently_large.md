## Summary

For all sufficiently large n, simultaneously for every k ≥ n, R(Cₖ,Kₙ) = (k−1)(n−1)+1. The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos551.erdos_551.variants.sufficiently_large.lean) [#2559549] has one threshold for n independent of k. The [Keevash–Long–Skokan result](https://arxiv.org/abs/1807.06376) gives the relevant eventual range since C log n/log log n = o(n).

## Reduction tree

R1 [#943372] splits the upper bound into k > n²−2 [#943366], 4n+2 ≤ k ≤ n²−2 [#943367], and n ≤ k < 4n+2 [#943368]. The first two statements start at n ≥ 3. The last has an eventual quantifier. The middle proof file also includes an ancestor statement of the full eventual result [#2780718].

R2 [#943375] joins separate lower [#943373] and upper [#943374] bounds. For the lower bound take n−1 red cliques of order k−1 with all edges between parts blue. Every red cycle lies in one part and a blue clique meets each part at most once.

## Open hypotheses

All five inputs are solved. The [indexed variant](https://lefttosolve.com/p/Erdos551.erdos_551.variants.sufficiently_large) has no required open leaf [#2559549]. The previous dossier also points to a broader claim in release family 189, covering k ≥ n ≥ 3 except (3,3). That distinct statement was not independently replayed here.

## Useful lemmas

The lower construction [#943373] is forced up to relabelling if all red components have order at most k−1 on (k−1)(n−1) vertices and there is no blue Kₙ. One vertex per component forms a blue clique, so there are at most n−1 components. Equality in the size bound forces exactly n−1 full parts. Any internal blue edge, together with one vertex from every other part, would complete a blue Kₙ.

## Attempts and obstacles

A red tree can be arbitrarily large without containing Cₖ. Thus the component-size assumption in the rigidity argument needs separate justification before any use for the upper bound [#943374]. Small parameters matter too. A red pentagon and its blue complement on five vertices avoid both triangles, contradicting the value five obtained by substituting k = n = 3 into the eventual formula.

## Summary
For coprime p > q ≥ 2 other than (3,2), [Erdős 1110](https://www.erdosproblems.com/1110) asks for infinitely many pairwise coprime integers that cannot be written as a sum of mutually nondividing terms pᵃqᵇ. The [direct proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos1110.erdos_1110.lean) [#2973138] supplies such a set.

## Reduction tree
R1 [#911793] takes a nonrepresentable witness coprime to each prescribed positive M [#911792] and iterates with the product of previous choices [#911791]. R2 [#911797] separates existence [#911794], extension of every admissible finite family [#911795], and infinite assembly [#911796]. Extension already works from the empty family. The two witness files contain parent proofs [#2470655] [#2336898], so these routes share the root result.

## Open hypotheses
All five inputs are solved. Exact densities of representable integers are separate from the infinite-set conclusion.

## Useful lemmas
Coprimality makes divisibility coordinatewise. Sorting by increasing a forces b strictly decreasing. For sums ≤ X put A = 1+⌊logₚ X⌋ and B = 1+⌊log_q X⌋. Choosing j exponents from each side fixes their opposite pairing, giving Σⱼ binom(A,j)binom(B,j) = binom(A+B,A) candidates including overshoots and collisions. For u = 1/log p and v = 1/log q, Stirling gives O(X^H/√log X) with H = (u+v)log(u+v)−u log u−v log v. If H ≤ 1 this implies density zero, so each positive-density class 1 modulo M contains a missing sum. H > 1 gives no converse.

For a represented unit modulo p, exactly one term has a = 0. Thus its residue is a power of q. A missed unit class can be combined by CRT with residue 1 modulo q and the previous product, keeping all choices coprime to pq. Examples are 3 modulo 7 for (7,2) and, exchanging roles, 2 modulo 3 for (4,3).

## Attempts and obstacles
I reproduced the earlier counts by recursively increasing a and decreasing b, marking distinct positive sums through 1,000,000. For (3,2), (5,2), (7,2), (9,2), (4,3), (5,3), (7,3), (11,2), (5,4) the counts were respectively 1000000, 787048, 222025, 114404, 165465, 87671, 27295, 64918, 23795. Independent paired combinations agreed on every sum through 500. These Python checks establish no limiting density. No failed attempts were listed and no Lean build was run here.

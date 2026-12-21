## Summary
[Erdős 112](https://www.erdosproblems.com/112) asks to determine k(n,m), the least order forcing an independent n-set or a transitive m-tournament in every digraph. The [Lean root](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/statements/erdos-112.lean) [#1075313] establishes existence and upper bounds. A transitive copy requires all forward arcs in an injective ordering and permits extra arcs.

## Reduction tree
R1 [#2633824] joins three claims. For positive n,m the infimum itself forces the alternative [#2633821]. For n ≥ 2 and m ≥ 1 the Erdős–Rado bound is (2n−3)k(n,m) ≤ 2^(m−1)(n−1)^m + n−2 [#2633822]. For n ≥ 1 Larson–Mitchell gives k(n,3) ≤ n² [#2633823]. The three leaf proofs project the corresponding conjuncts of vend_root_main [#2781253] [#2781267] [#2781281].

## Open hypotheses
None in R1. The direct solution [#2966097] exports OMA.E112.final. This leaves the exact general function beyond the formal target.

## Useful lemmas
For m = 3, discard one arc from each opposite pair. Independence is unchanged and deletion cannot create a transitive copy. For a triangle a < b < c, let x denote the indicator of an increasing arc. Avoidance requires x_ab = x_bc = 1−x_ac simultaneously on all triangles. On ℤ/8 take steps +2 and +3. No two steps sum to an allowed step, and the nonedge differences ±1 and 4 form a triangle-free complement. Together with [#2633823] this gives k(3,3) = 9 informally.

## Attempts and obstacles
An alternative upper check uses the complement on nine vertices. It is triangle-free and has no independent four-set since every tournament on four vertices has a transitive triple. Each neighborhood is independent, so degrees are at most three. A vertex of degree at most two has six nonneighbors, among which R(3,3) = 6 gives an independent triple that extends with the vertex. Thus all degrees would be three, impossible by parity. These small-case arguments were not Lean-checked here. The failure query returned no entries.

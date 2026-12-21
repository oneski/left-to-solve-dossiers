## Summary
The Raz–Sharir variant of [Erdős 1086](https://www.erdosproblems.com/1086) bounds the maximum number g(n) of unit-area triangles determined by n planar points. The [direct solution](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos1086.erdos_1086.variants.raz_sharir.lean) [#2861259] gives g(n) = O(n^(20/9)) as n tends to infinity, with both sides cast to real values.

## Reduction tree
R1 [#911239] filters three-element subsets of P by absolute area one. The first class [#911233] has at least one pair of distinct vertices spanning a line containing at least |P|^(5/9) points of P. The complementary class [#911234] has no such pair. The second proof uses a bounded projective partition. Each estimate has a nonnegative constant independent of P, so their sum works for the full count.

## Open hypotheses
Both geometric leaves and both arithmetic leaves are solved. R2 [#911242] supplies a natural constant C with g(n)^9 ≤ C n^20 for every natural n [#911241], including zero, then converts this to the asymptotic statement [#911240].

## Useful lemmas
For a line L through distinct u and v, replace their affine span by L before counting [#911233]. The entire line contributes, even points beyond the segment. For the arithmetic conversion, cast the inequality to nonnegative reals and use monotonicity of the ninth root. This produces C^(1/9)n^(20/9), including the root on the constant [#911240].

## Attempts and obstacles
Counting qualifying sides may count one triangle several times. The exact partition uses the existential predicate and its negation on the same family of triples [#911233] [#911234]. Equality at the occupancy threshold belongs to the first class. The failure query returned no entries and no independent Lean build was run.

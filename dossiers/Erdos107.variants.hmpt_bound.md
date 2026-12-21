## Summary
The [HMPT solution](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/Erdos107.variants.hmpt_bound.lean) [#2970453] gives a function r(n) = O(√(n log n)) with f(n) ≤ 2^(n+r(n)) for every n ≥ 3. Here f is the planar general-position threshold for finding n points in convex position. This is the bound of Holmsen, Mojarrad, Pach and Tardos in *Two extensions of the Erdős–Szekeres problem*.

## Reduction tree
R1 [#910844] first uses a cluster theorem [#910839]. For k ≥ 1 and |X| ≥ 2^(Ak), it finds k subsets each of size at least |X|/2^(Ak). Every choice of one representative per cluster is injective and in convex position. The selection lemma [#910840] chooses k depending on n and finds n points in the union when the clusters are sufficiently large.

## Open hypotheses
All four inputs are solved. The threshold on cluster size in the selection lemma is strict, and the selection result itself is eventual. The root permits adjusting r at finitely many small indices.

## Useful lemmas
The [nested reduction](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/reductions/Erdos107.variants.hmpt_bound.R1.H1.R1.lean) [#910838] uses positivity of the determinant on increasing triples for k ≥ 3 to prove injectivity and exclusion of every point from the convex hull of the others [#910836]. The construction for k ≥ 4 allows either uniform sign for a given choice [#910837]. Reverse the order when negative. Swapping the outer entries changes the sign and preserves the image.

## Attempts and obstacles
Put L = √(n log n). Choose k ≤ CL from [#910840] before clustering. Starting with |X| > 2^(n+(A+1)CL) leaves each cluster strictly above 2^(n+CL) after division by 2^(Ak). Equality could lose the needed margin. General position must also cover triples with repeated cluster indices, since only the points need be distinct. No failed attempts were listed and no independent Lean build was run.

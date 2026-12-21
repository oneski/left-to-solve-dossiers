## Summary
For every 2-regular graph H on t vertices, a nonempty finite simple graph G with average degree at least 4t/3 − 2 contains H as a minor [#1219017]. The [formal statement](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/statements/opg-forcing-a-2-regular-minor.lean) measures average degree as twice the edge count divided by the vertex count over the reals.

## Reduction tree
R1 [#1056859] separates connected targets. Such a target is a cycle with t ≥ 3, so 4t/3 − 2 ≥ t − 1. The long-cycle bound [#1056856] gives a host cycle of length at least t, and [#1056857] contracts it to H. The disconnected case [#1056858] invokes the full ancestor theorem [#818621] in its proof file.

## Open hypotheses
None. The [root proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/opg-forcing-a-2-regular-minor.lean) [#818643] uses densitySplit to supply the splitting condition in wholeRootOfSplit. Determining optimal thresholds for particular component lengths is a separate question.

## Useful lemmas
A model of disjoint cycles yields disjoint host cycles of at least the prescribed lengths by connecting the two attachment points inside each branch set. Conversely contract surplus edges as in [#1056857]. In a host formed by joining a clique to an independent set, a cycle of length L needs at least ⌈L/2⌉ clique vertices because independent vertices cannot be consecutive.

## Attempts and obstacles
If H has o odd cycles, use a clique of size (t+o)/2 − 1. The preceding count rules out H even after allowing longer host cycles. As the independent set grows, average degree approaches t+o−2, giving the coefficient in [#1219017] for all triangles. For a connected target, many copies of K_{t−1} sharing one vertex approach average degree t−1 while every cycle stays in one copy. These are informal sharpness examples. The failure query returned no entries and no independent Lean build was run.

## Summary

For every Hofstadter sequence a and every ε > 0, a(n) = O(n^(688/413 + ε)) as n tends to infinity. This is the [proved upper bound](https://github.com/lefttosolve2/open-math-agents/blob/d15c0e31c36277801bb3b2f81789095bf05a198d/proofs/Erdos423.erdos_423.variants.upper_bound.lean) [#168111] for [Erdős 423](https://lefttosolve.com/p/Erdos423.erdos_423.variants.upper_bound). Convexity enters through prefix sums. It is not an extra assumption on a.

## Reduction tree

R1 [#940200] separates the count of distinct admissible consecutive sums [#940198] from the greedy-sequence argument [#940199]. The latter turns a lower growth exponent c > 1, allowing every positive loss η, into an upper exponent 1/(c−1) + ε. The root assembly [#168051] uses c = 8/5 + 1/3440 = 1101/688, giving 688/413 before the ε loss.

For the count, take every second prefix sum. Its successive increments are sums of adjacent pairs and increase strictly. Each positive difference spans at least two terms, so no forbidden singleton enters. The inner reduction [#940197] applies the convex positive-difference estimate [#940195] and transfers the bound from ⌊m/2⌋ to m at the same power [#940196].

## Open hypotheses

All four inputs are solved [#168111]. The conjectural a(n) = n + o(n), density of the values and infinite omission are separate questions. The upper bound alone settles none of them.

## Useful lemmas

The root file contains the difference multiplicity estimate `convex_level_bound` and the energy argument `double_cs_energy_bound`. A sumset estimate for A+A cannot replace the positive-difference estimate [#940195]. A sharper count specific to the greedy sequence could instead enter directly at [#940199]. For context see [Tang, Theorem 1.5 and §6.2](https://arxiv.org/html/2603.09939v2) on the earlier 4175/2506 exponent and the Sothanaphan improvement using [Cushman's estimate](https://arxiv.org/abs/2512.13849).

## Attempts and obstacles

The previous dossier reports two streaming enumerations agreeing through a(1,000,000) = 1,001,292 and a separate closure check of 6,081,781 blocks of length at least two up to that sum, allowing for the two seeds. It reports 448, 637 and 1,292 holes at indices 30,000, 100,000 and 1,000,000 respectively. These historical computations were not rerun or Lean-checked here. They give no uniform control of the error as n grows [#168111].

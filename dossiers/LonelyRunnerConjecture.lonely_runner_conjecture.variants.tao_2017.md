## Summary

For some fixed c > 0 and all sufficiently large n, deltaGap(n) ≥ 1/(2n) + c log n / (n²(log log n)²). The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/LonelyRunnerConjecture.lonely_runner_conjecture.variants.tao_2017.lean) proves the [Tao 2017 variant](https://arxiv.org/abs/1701.02048) [#2813673]. Its final assembly uses an arithmetic overlap estimate and an inequality controlling how the relevant volumes change when the radius increases [#2813672].

## Reduction tree

For distinct positive integer speeds vᵢ, let Aᵢ consist of circle times t for which vᵢt lies within distance 1/(2n) of zero. R1 [#965775] counts pairs i < j with max(vᵢ,vⱼ) ≤ 64n gcd(vᵢ,vⱼ). If there are M such pairs, the dense case covers 64M ≥ n² [#965773] and the sparse case covers 64M < n² [#965774]. Each bounds the sum of the measures of Aᵢ intersected with the union of the other sets below by a positive constant.

In the dense branch [#965767], a subset U of size at least θn has speeds ξa/b with positive rational ξ, 1 ≤ a ≤ A, 1 ≤ b ≤ B and AB ≤ C|U| [#965765]. The extraction [#965766] gives at least η|U| disjoint pairs with max speed at most D times the gcd for fixed D.

## Open hypotheses

All six inputs are solved. No required leaf remains [#2813673]. The rational-box extraction addresses one step of the dense case.

## Useful lemmas

The extraction reduction [#965763] chooses P so the proportion of integers coprime to P in a long initial interval is at most ε [#965761]. For fixed P, all but an ε fraction can be written s·r with s uniformly bounded and r coprime to P [#965762]. The bound on s can depend on P and ε.

## Attempts and obstacles

For a matched pair divide its speeds by their gcd. Multiplication by the gcd preserves circle measure, and both reduced speeds are at most D. The interval of radius 1/(2nD) around zero therefore gives overlap at least 1/(nD). With m disjoint pairs, the 2m distinct endpoints contribute at least 2m/(nD) [#965773]. Time intervals may overlap. Reusing the same endpoint risks counting its union multiple times, and taking D = 64n would lose the uniform lower bound even with linearly many pairs.

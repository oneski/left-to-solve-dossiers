## Summary
Let h₃(k) be the least number of vertices in a triangle-free graph of chromatic number exactly k. The [accepted upper variant](https://github.com/lefttosolve2/open-math-agents/blob/d15c0e31c36277801bb3b2f81789095bf05a198d/proofs/Erdos1013.erdos_1013.variants.upper.lean) [#2820190] gives h₃(k) ≤ (2+ε)k² log k eventually for each ε > 0. The coefficient two comes from inverting the scale of the maximum triangle-free chromatic number F(n).

## Reduction tree
R1 [#850871] uses F(n) ≥ (1−δ)√(n/log n) eventually [#850868], the exact transfer F(n) ≥ k ⇒ h₃(k) ≤ n for k ≥ 1 [#850869], and the rounded inverse n = ⌊(2+ε)k² log k⌋ [#850870]. The last lemma chooses a positive δ leaving enough slack to reach k and any prescribed order threshold.

The [nested reduction](https://github.com/lefttosolve2/open-math-agents/blob/d15c0e31c36277801bb3b2f81789095bf05a198d/reductions/Erdos1013.erdos_1013.variants.upper.R1.H1.R1.lean) [#850867] chooses an independence cutoff r [#850866]. When n log r ≤ (1/2−δ)r², the Ramsey input [#850864] gives a triangle-free graph without an independent r-set for sufficiently large r. Each color class is independent, so c colors give n ≤ cr [#850865].

## Open hypotheses
All six inputs are solved. This upper estimate alone determines neither the sharp asymptotic constant nor the limiting ratio of successive h₃ values.

## Useful lemmas
Deleting one vertex lowers ordinary chromatic number by at most one and preserves triangle-freeness. Thus an extremizer above k can be trimmed to exactly k. Adding an isolated vertex also shows F is nondecreasing. For comparing scales see [Hefty et al.](https://arxiv.org/abs/2510.19718) and [Davies–Illingworth](https://arxiv.org/abs/2107.12288).

## Attempts and obstacles
At order n ∼ A k² log k, log n ∼ 2 log k, hence √(n/log n) ∼ √(A/2)k. A coefficient b on this last scale corresponds to 2/b² on inversion, reversing upper and lower comparisons at plateau endpoints. A unit coefficient therefore gives two. Iterating Mycielski's construction grows exponentially, and fractional coloring would require a different transfer. No failures were listed and no independent Lean build was run.

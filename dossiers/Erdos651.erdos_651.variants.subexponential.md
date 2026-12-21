## Summary
For fixed k ≥ 3, let fₖ(n) be the number of points in strong affine general position in ℝᵏ sufficient to force n in convex position. The [accepted solution](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/proofs/Erdos651.erdos_651.variants.subexponential.lean) [#2875273] gives fₖ(n) ≤ (1+c)^n eventually for every real c > 0. This is the subexponential consequence of [Pohoata–Zakharov](https://arxiv.org/abs/2208.04878).

## Reduction tree
R1 [#946937] uses the three-dimensional bound 2^(εn) [#946935] with ε = log₂(1+c). Dimension transfer [#946936] gives fₖ₊₁(n) ≤ fₖ(n). Under an injective projection preserving general position, any convex dependence upstairs would project to one downstairs.

The [three-dimensional reduction](https://github.com/lefttosolve2/open-math-agents/blob/7b6fb0b28edfefc2ee2b6315f2a2a1498effc9eb/reductions/Erdos651.erdos_651.variants.subexponential.R1.H1.R1.lean) [#946934] extracts disjoint clusters Yᵢ with |Yᵢ|⁴ ≥ |X|. Each has an affine orthant Pᵢ containing every other cluster and avoiding the lines through its own pairs [#946932]. With the prescribed coordinate projections in general position and |Yᵢ| > binom(n+a,a)³, [#946933] gives n convex points or a points each outside the hull of the others together with Pᵢ. The latter condition allows combining selections across clusters.

## Open hypotheses
All four inputs are solved. The threshold can depend on c and the dimension.

## Useful lemmas
To project from dimension D, avoid the finitely many proper difference spans of subsets of size at most D. Enclose each in a hyperplane. Substituting (1,t,…,t^(D−1)) in each defining linear form excludes at most D−1 integer parameters. This gives a finite choice of direction for [#946936].

## Attempts and obstacles
An informal small check is f_d(d+2)=d+3 for d ≥ 2. A simplex with one interior point gives the lower bound. Among d+3 points, either there are already d+2 extreme points or the hull is a simplex with two interior points. Their barycentric coordinate ratios are distinct by general position. Omit a vertex at an intermediate ratio. The smaller and larger ratios prevent either interior point from lying in the hull of the other and the retained vertices. This does not imply linear growth. No failures were listed and no independent Lean build was run.

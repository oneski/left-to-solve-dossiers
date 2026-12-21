## Summary
For [Erdős 1190](https://www.erdosproblems.com/1190), eps(m) takes a supremum of reciprocal sums over finite families of distinct moduli with pairwise incompatible residue classes. Write L(m) = exp(√(log m log log m)). The [upper-bound proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos1190.erdos_1190.variants.upper_bound.lean) [#2820200] gives eps(m) < L(m)^(−√3/2+ε) for every ε > 0 and all sufficiently large m depending on ε.

## Reduction tree
The outer assembly [#914710] combines a count of admissible moduli up to N [#914708] with uniform control of finite dyadic sums [#914709]. The [counting reduction](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/reductions/Erdos1190.erdos_1190.variants.upper_bound.R1.H1.R1.lean) [#914706] extracts a structured subset [#914704] and bounds its cardinality [#914705].

## Open hypotheses
All four inputs are solved. The root file uses its own R1.main [#2820199]. The identically named assembly in the counting file [#117639] also concludes the root, whereas the exported counting proof uses R2.main on the two extraction and counting lemmas.

## Useful lemmas
When |S| ≥ N/L(N), extraction with 0 < η ≤ 1/4 retains at least |S|L(N)^(−η) elements. The retained moduli are at least N/L(N)², have distinct radicals and a common number K of prime factors, and their products of prime exponents are at most exp(√log N) [#914704]. Pairwise incompatibility is hereditary. Recovering |S| from the bound on |T| costs another η in the exponent [#914705].

## Attempts and obstacles
Set δ = min(ε,1/2) and count with slack δ/2. For a block with upper endpoint N = 2^(k+1)m each reciprocal is at most 2/N, explaining the factor two in [#914709]. One B strictly below L(m)^(−√3/2+δ) bounds every truncation. Separate strict inequalities without a common margin could become equality at the supremum [#914710]. No failures were listed and no independent Lean build was run.

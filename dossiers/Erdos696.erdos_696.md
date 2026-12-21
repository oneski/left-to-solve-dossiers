## Summary
For [Erdős 696](https://www.erdosproblems.com/696), h and H measure increasing chains of prime divisors and positive divisors respectively, each successor congruent to one modulo its predecessor. The [direct proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos696.erdos_696.lean) [#192717] refutes the assertion that for every real M the set where h > 0 and H/h > M has density one. It uses M = 4 and partial densities at most 58/100 at arbitrarily large cutoffs.

## Reduction tree
R1 [#948595] asks for positive density of a bounded-ratio set [#948593]. Its [first proof](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Erdos696.erdos_696.R1.H1.lean) actually supplies M = 5 and density 1. The disjoint-set lemma [#948594] excludes density one for the strict upper tail. R2 [#948599] instead bounds that tail at M = 8 on a cofinal set of cutoffs.

## Open hypotheses
All four inputs are solved. These statements do not identify an exact normal-order ratio such as 2.

## Useful lemmas
Write L for the iterated logarithm. Eventually the partial density of H > 2L is at most 1/8 [#948597]. At arbitrarily large cutoffs the partial density of 4h < L is at most 3/4 [#948598]. Outside their union H ≤ 2L ≤ 8h. Thus the strict tail with h > 0 has partial density at most 7/8 along those common cutoffs. This avoids dividing by L or assuming h positive everywhere, which fails at n = 1.

## Attempts and obstacles
The second cutoff estimate need not hold eventually. A subsequence suffices to contradict convergence to one. Conversely, exceptional large ratios are easy to construct informally. For n = lcm(1,…,B), the chain 1,…,B gives H ≥ B. All prime divisors are at most B, and after the first odd prime each successor is at least twice its predecessor plus one, giving h = O(log B). Such examples alone give no density estimate. No failed attempts were listed and no independent Lean build was run.

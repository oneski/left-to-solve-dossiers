## Summary
The [accepted logarithmic variant](https://github.com/lefttosolve2/open-math-agents/blob/d15c0e31c36277801bb3b2f81789095bf05a198d/proofs/Erdos375.erdos_375.variants.log.lean) [#2874180] gives an absolute c > 0. For all n,k with k < c(log n/log log n)³, if every n+i+1 for 0 ≤ i < k is nonprime, the positions admit distinct prime divisors. This is the restricted range associated with Ramachandra, Shorey and Tijdeman's 1975 work on Grimm's problem.

## Reduction tree
The proof assembly [#2874173] follows R1 [#932610]. A Hall-deficient subset whose primes are below k produces positive rationals u,v and an integer m with 0 < |m log u − log v| < n^(−1/2) [#932606]. The lower estimate [#932607] contradicts this after choosing the parameter z in [0,1] using [#932608]. That choice bounds (log log S)^(4−4z) while retaining the required allowance for |log v|.

## Open hypotheses
All six inputs are solved. The unrestricted Grimm conjecture is outside this range. Shrinking c handles finitely many small n in the transition from eventual estimates to the universal statement.

## Useful lemmas
The [inner reduction](https://github.com/lefttosolve2/open-math-agents/blob/d15c0e31c36277801bb3b2f81789095bf05a198d/reductions/Erdos375.erdos_375.variants.log.R1.H1.R1.lean) [#932605] extracts terms uᵢpᵢ^eᵢ with distinct distinguished primes on a retained subset B and product of cofactors at most k! [#932602]. The small-obstruction argument [#932603] either produces the desired form or forces enough positions for the large-set argument [#932604].

## Attempts and obstacles
Counting distinct primes of the whole product alone misses Hall's condition on every subset. A minimal deficient subset has deficit one and no private prime, since removing its sole incident term would preserve a deficit. Any prime at least k is private because distinct positions differ by less than k. Smaller primes still need a recurrence check. No failures were listed and no independent Lean build was run.

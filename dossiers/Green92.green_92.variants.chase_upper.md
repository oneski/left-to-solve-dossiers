## Summary
For independent traces of a length-n binary word with deletion probability 1/2, one decoder succeeds with probability at least 9/10 for every input using at most ⌈exp(C n^(1/5) (log n)^5)⌉ traces for all sufficiently large n and some C > 0. The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/cb2942d5740e87773c52e473760056bed58a3350/proofs/Green92.green_92.variants.chase_upper.lean) [#2820571] specializes [Chase's theorem](https://doi.org/10.1145/3406325.3451118). It bounds the sample size without asserting a time bound or matching lower bound.

## Reduction tree
The proof assembly [#2820570] follows R1 [#962335]. Pairwise tests cannot declare both x over y and y over x on the same observations. Under x each comparison fails with probability at most 1/(10·2^n) [#962333]. If x beats every competitor, antisymmetry makes it the unique such winner. A union bound over 2^n−1 competitors gives the uniform decoder guarantee [#962334].

## Open hypotheses
All six inputs are solved. The nested proof [#962332] chooses a statistic F in [0,1] separately for each pair, with expectation gap at least a = exp(−C n^(1/5)(log n)^5) [#962330]. Concentration bounds each error by exp(−ma²/8) on m independent traces [#962331].

## Useful lemmas
R2 [#962338] uses affinity ρ(P,Q) = Σ_w √(P(w)Q(w)) of two single-trace laws. Where the competing product likelihood is at least the true one, their geometric mean dominates the true likelihood. Summing gives an error bound ρ(P,Q)^m even with ties. The sum over rivals is at most 1/10 [#962336], enough for the likelihood decoder [#962337].

## Attempts and obstacles
Equal weights apply to masks. Identical traces can arise from many masks, whose probabilities must be added. The decoder sees only the resulting strings. Changing the deletion probability requires revisiting the separation estimate as well as the mask weights. The failure query returned no entries and no independent Lean build was run.

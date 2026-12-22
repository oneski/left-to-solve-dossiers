## Summary

For fixed k ≥ 2, let f(N,k) be the least size forcing a subset A of {1,…,N} to contain k distinct elements whose sums in distinct pairs all belong to A. The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos865.erdos_865.variants.sos.lean) [#206032] gives f(N,k) ∼ αₖN, where αₖ = (1/2)Σ_{r=0}^{k−2}4^(−r). Neither summands outside A nor repeated summands are allowed.

## Reduction tree

R1 [#954259] [#206027] separates the [5/8 constant-error bound](https://arxiv.org/abs/2606.29361) for k = 3 [#954250] from the asymptotic upper bound for k ≥ 4 [#954251]. The latter follows by induction [#954249] from k = 4 [#954247] and the successor step [#954248]. The step splits [#954246] into a positive density of doubling pairs [#954244] and the complementary structural argument [#954245].

R2 [#954262] converts integer bounds with relative tolerance 1/j [#954261] into asymptotic equivalence [#954260]. R3 [#2242936] separates abundant doubling pairs [#2242919] from a doubling-free estimate on [1,4n] [#2242920]. A pair x,2x is structural evidence even though x+x is excluded from the target.

## Open hypotheses

All ten inputs are solved. The root file packages the all-k argument [#206028] [#206029] [#206030] [#206031]. Related copies occur in the large-k proof [#206015] [#206016] [#206017] [#206018] [#206019], the successor proof [#206009] [#206010] [#206011] [#206012] [#206013], the integer bounds [#206021] [#206022] [#206023] [#206024] [#206025] [#206026] and the doubling-free proof [#2337738] [#2337739] [#2337740] [#2337741] [#2337742]. The limit gives no uniform error for growing k.

## Useful lemmas

For k = 2 the threshold is ⌊N/2⌋+2 for positive N. Pair numbers below the largest member b as i,b−i. At most one from each distinct pair can occur if no pair sums to b. An even midpoint may stay. The interval [⌈N/2⌉,N] attains the avoiding size.

## Attempts and obstacles

For a lower bound use k−1 descending closed bands [aᵢ,bᵢ] with bᵢ ≤ 2aᵢ and 2bᵢ₊₁ ≤ aᵢ. Two distinct members of one band sum above it and below the next higher band. At N = 24, [12,24] and [3,6] give 17 points, hence f(24,3) ≥ 18. When 2·4^(k−2) divides N, taking bᵢ = N/4ⁱ from i = 0 and aᵢ = bᵢ/2 gives f(N,k) ≥ αₖN+k.

Within this family the best size with L bands obeys G_L(N) = ⌊N/2⌋+1+G_{L−1}(⌊(N+1)/4⌋), with zero at zero cap or zero layers. Raising the top lower endpoint loses a point and gains at most one below, since deleting the largest point handles a one-unit cap decrease. The prior dossier reported 1,350 finite shape checks. This restricted optimization does not determine the unrestricted finite threshold.

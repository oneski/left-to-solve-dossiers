## Summary

Fix k > 2. For all sufficiently large n, two n-element sets of complex numbers with equal multisets of k-subset sums are equal. The [Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/0abfa557f6d9ec96e768edd2a1901bc84f4b287c/proofs/Erdos494.erdos_494.variants.gordon_fraenkel_straus.lean) [#2962928] of the [Gordon–Fraenkel–Straus variant](https://lefttosolve.com/p/Erdos494.erdos_494.variants.gordon_fraenkel_straus) allows repeated sums even though the input sets have distinct elements.

## Reduction tree

For n > k > 2, failure of reconstruction forces a vanishing Moser coefficient at some moment r ≥ 1 [#941840]. R1 [#941851] localizes possible zeros and uses a Ridout-type finiteness theorem [#941841]. For fixed k and ε > 0, only finitely many distinct positive k-smooth pairs (x,y) satisfy |y−x| < y^(1−ε), where k-smooth means all prime divisors are at most k.

The nested reduction [#941839] divides by the gcd to reach the coprime case [#941836]. For each resulting pair (a,b), only finitely many multipliers d work [#941837], since d|b−a| grows faster than (db)^(1−ε).

## Open hypotheses

The frontier is closed [#2962928]. The threshold can depend on k. The theorem gives neither a numerical cutoff nor the case k = 2.

## Useful lemmas

For k = 3 the coefficient in [#941840] becomes choose(n,2) − n·2^(r−1) + 3^(r−1). A zero forces n(1 + 2^r − n) = 2·3^(r−1). The two positive factors have opposite parity, so they are 2·3^i and 3^j in some order with i+j = r−1. For a fixed n > 3, bound the search by stopping once (3/2)^(r−1) > n. From then on the positive last term alone dominates the negative term.

## Attempts and obstacles

This finite screen can certify uniqueness when no zero survives. A zero by itself only blocks recovery of that moment by the coefficient argument [#941840]. Proving an exception still requires distinct input sets with identical sum multiplicities. The screen is an algebraic suggestion, with no numerical run claimed here.

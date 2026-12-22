## Summary

Let fm(n) count inclusion-maximal sum-free subsets of {1,…,n}, allowing x = y in the forbidden equation x+y=z. The [accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9bf8f472f9c6deff5071375bafd4b51a29df747c/proofs/Erdos877.erdos_877.variants.balogh_liu_sharifzadeh_treglown.lean) gives log₂(fm(n))/n → 1/4 [#2816292]. This logarithmic form of the [Balogh–Liu–Sharifzadeh–Treglown result](https://arxiv.org/abs/1502.07605) leaves multiplicative constants undetermined.

## Reduction tree

R1 [#954452] squeezes the normalized logarithm between 1/4 and 1/4+ε using the eventual strict lower bound fm(n) > 2^(n/4) [#954450] and, for each ε > 0, the eventual upper bound 2^((1/4+ε)n) [#954451].

The nested upper reduction [#954449] splits at 64|A| = n. For the small side even the entire family of subsets satisfying 64|A| ≤ n has size at most 2^(n/4) [#954447]. The large side uses maximal sum-free sets and allows any positive exponent loss δ [#954448]. Choosing δ below ε leaves room to absorb the factor two from adding the bounds.

## Open hypotheses

All four inputs are solved. The frontier has no required leaf [#2816292]. Maximality must be tested against every missing element. Maximality among extensions by odd numbers alone gives a different count.

## Useful lemmas

For a test family with one even element e, link odd x,y if |x−y| = e or x+y = e. Exclude the looped midpoint e/2 when odd. Difference edges make paths in residue classes modulo e, and sum edges join the low ends of opposite classes. Count maximal independent sets by multiplying the component counts. For a path of length m in vertices, choosing its first vertex or its second gives the recurrence P(m) = P(m−2)+P(m−3) for m ≥ 3.

## Attempts and obstacles

For even n take e = n. Choosing one odd from each distinct complementary pair gives 2^⌊n/4⌋ candidates maximal against odd additions. This alone cannot prove the strict bound [#954450]. To test whether an extra even number can be added, select blocking witnesses using disjoint complementary pairs. With independent fair choices, r such witnesses each requiring two specified choices give failure probability at most (3/4)^r. Using this estimate globally requires enough disjoint witnesses for each possible addition and control of duplicates when extending sets.

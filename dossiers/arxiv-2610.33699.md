## Summary

The [Stirling remainder question](https://arxiv.org/abs/2610.33699) asks whether the fractional excess over the integer baseline 2n+m−2, multiplied by 2n−1, converges for each fixed derivative order m. The direct proof supplies the same limit for every m, namely 2π² divided by the integral of (1−cos w)/w from 0 to 2π. [#1074506] [#2883366]

## Reduction tree

H1 identifies the excess with a supremum of kernel positivity thresholds for n ≥ 2. H2 states the Cauchy property for the scaled thresholds. Completeness gives a limit, then eventual equality transfers it back to the excess. The H2 proof uses the full root result and the threshold identity, so it is a convenient interface rather than an independent derivation of convergence. [#992033] [#992034] [#992035] [#2863845]

## Open hypotheses

None. The Lean root asks for existence of a limit. The direct proof names it limitConst. Neither formulation computes each finite excess or selects a maximizing derivative order. [#1074506] [#2883366]

## Useful lemmas

The Laplace representation connects positivity of the density to complete monotonicity. For the converse, concentration detects a continuous negative patch under the transform bounds. The two estimates have different burdens. Above the candidate threshold one negative test suffices, while below it the density must stay nonnegative globally. An expansion near the first oscillation alone does not give that global control. [#992033] [#2883366]

## Attempts and obstacles

The earlier dossier highlights a scale change. The density argument uses 2n+m, while the target uses 2n−1. Their ratio tends to one for fixed m or m=o(n), but that step is not uniform over all m. For the supremum use arxiv_2610_33699_uniform in the direct proof file, which accounts separately for an exponentially small upper error at large orders. [#2883366] [#1074506]

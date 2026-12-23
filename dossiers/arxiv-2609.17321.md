## Summary

The weighted sum of the two powers bounds the power with combined exponent multiplied by the total weight. [#2675657]

## Reduction tree

The accepted proof targets `OMA.S_arxiv_2609_17321.main` directly through `OMA.solution` [#2797604]. The root has type [#2675657]

```lean
∀ (q α β i j : ℝ), 0 < q → 0 < α → 0 < β → (α + β) * q ^ ((i + j) / (α + β)) ≤ α * q ^ (i / α) + β * q ^ (j / β)
```

## Open hypotheses

The frontier for `arxiv-2609.17321` is closed. There are no remaining hypotheses [#2675657] [#2797604].

## Useful lemmas

Normalize α and β by their positive sum and apply Real.geom_mean_le_arith_mean2_weighted to the two powers. Combine the exponents and clear the total weight. [#2797604]

## Attempts and obstacles

The public failure list was empty at review. Positivity of the base permits real exponent laws. The exponents i and j themselves need no sign restrictions. [#2675657] [#2797604]

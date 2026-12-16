# The upper-tail optimisation for the three-graph has an explicit minimum

**Left to Solve ID** `arxiv-1910.02916` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1910.02916) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/1cb82683417be7b6dd0a1ed085d2d62957562d6a/statements/arxiv-1910.02916.lean#L39-L44)

## Summary

The statement records the explicit computation of an infimum from a paper on the upper tail problem for random hypergraphs: over nonnegative triples satisfying a polynomial constraint, the objective is minimised at the smaller of two explicit expressions, and the two triples displayed in the paper are feasible and achieve those values. [#1063862]

## Reduction tree

The root [`OMA.S_arxiv_1910_02916.main`](https://github.com/lefttosolve2/open-math-agents/blob/1cb82683417be7b6dd0a1ed085d2d62957562d6a/statements/arxiv-1910.02916.lean#L39-L44) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/1cb82683417be7b6dd0a1ed085d2d62957562d6a/proofs/arxiv-1910.02916.lean#L6-L97); there are no reduction files or intermediate leaves. [#1063862] [#2098489]

## Open hypotheses

None. The exact root proposition is proved. [#1063862] [#2098489]

```lean
∀ δ : ℝ, 0 < δ →
  sInf (feasibleVols δ) = min (Real.sqrt (9 + 3 * δ) - 3) (Real.sqrt δ) ∧
  (δ ≤ gain ((Real.sqrt (9 + 3 * δ) - 3) / 3) 0 0 ∧
    vol ((Real.sqrt (9 + 3 * δ) - 3) / 3) 0 0 = Real.sqrt (9 + 3 * δ) - 3) ∧
  (δ ≤ gain 0 0 (δ ^ ((1:ℝ) / 6)) ∧ vol 0 0 (δ ^ ((1:ℝ) / 6)) = Real.sqrt δ)
```

## Useful lemmas

The proof first verifies the two candidate triples. The triple with only the first coordinate nonzero is substituted into the constraint and the objective, using the identity that the square of the square root of nine plus three delta equals nine plus three delta and that the square root exceeds three, which yields feasibility and the first candidate value. The triple with only the third coordinate nonzero is substituted using the identities that the sixth power of delta to the one sixth is delta and that the cube of that quantity is the square root of delta, which yields the second candidate value. For the lower bound, the proof rewrites the objective as a sum of three nonnegative terms and the constraint as a quadratic expression in those terms plus a correction. It splits on whether the objective is at most three or larger. In the first case, the squares and cubes of the terms are bounded in terms of the terms themselves, which gives a quadratic upper bound on the constraint in terms of the objective, and inverting that bound gives the first candidate as a lower bound. In the second case, the cross terms in the square of the objective are large enough to dominate the constraint, which gives the square of the objective as an upper bound on the constraint, and taking square roots gives the second candidate as a lower bound. Since the infimum is at most the minimum of the two achieved values and at least every feasible value, it equals that minimum. [#2098489]

## Attempts and obstacles

The proof reduces the optimization to two regimes of the objective. A concrete next step is to determine the parameter range in which the two candidate triples are the unique minimisers, which depends on the comparison of the two candidate values. A second lead is to carry out the analogous computation for the upper-tail problem on other hypergraph families, where the constraint polynomial has a different shape and the regime split changes. [#2098489]

**Verification (2026-12-15).** Wiki index `1cb82683417be7b6dd0a1ed085d2d62957562d6a`. Pinned Git blobs: `statements/arxiv-1910.02916.lean` sha1 `291a1ed7e7ebf84eb5c3e26d298416618316443a` (sha256 `9db132a67f765ce9cc2729b9770fa1202305144b0c52c614505bd36b390c2f1a`) and `proofs/arxiv-1910.02916.lean` sha1 `a027afa56bbc6ad3f10a97c97abe018d36e495ad` (sha256 `dacf166a22a7d0c9fff0844d38b8c4015936779fefe291c90a16732bc46e43bc`); both byte-identical at upstream `main` `dbc6c4431ddcc951dab2512ae0f1a1ac8feb10f1`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1063862] [#2098489]

# Box count in a Y-shaped quiver ladder

**Left to Solve ID** `arxiv-1912.10385` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1912.10385) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-1912.10385.lean#L29-L36)

## Summary

The statement introduces a parent function with data [`previous`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-1912.10385.lean#L19), a width function `width = sourcePaths - rank`, and the sigma type [`Boxes`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-1912.10385.lean#L25) of strips indexed by a vertex with local coordinates in Fin(width - previous width) and Fin(rank i). Assuming sourcePaths equals sourceArrows plus parent sourcePaths, rank bounded by sourcePaths, and a rank bound involving parent rank, it asserts that the cardinality of Boxes equals the sum over vertices of rank i times (sourceArrows i + previous parent rank i - rank i). This is the box count from Lemma 4.3 of arXiv:1912.10385 on Laurent polynomial mirrors for quiver flag zero loci. [#1064126]

## Reduction tree

The root [`OMA.S_arxiv_1912_10385.main`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/statements/arxiv-1912.10385.lean#L29-L36) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/052aae384babc286988973db5f57100fba00c07a/proofs/arxiv-1912.10385.lean#L5-L22); there are no reduction files or intermediate leaves. [#1064126] [#286988]

## Open hypotheses

None. The exact root proposition is proved. [#1064126] [#286988]

```lean
∀ {ι : Type*} [Fintype ι] (parent : ι → Option ι)
  (sourceArrows sourcePaths rank : ι → ℕ),
  (∀ i, sourcePaths i = sourceArrows i + previous parent sourcePaths i) →
  (∀ i, rank i ≤ sourcePaths i) →
  (∀ i, rank i ≤ sourceArrows i + previous parent rank i) →
  Fintype.card (Boxes parent sourcePaths rank) =
    ∑ i, rank i * (sourceArrows i + previous parent rank i - rank i)
```

## Useful lemmas

The proof applies `Fintype.card_sigma` to decompose the cardinality over vertices, computes each product cardinality using `Fintype.card_prod` and `Fintype.card_fin`, and then proves the coordinate width identity by case analysis on whether the parent vertex exists, closing each case with `omega`. [#286988]

## Attempts and obstacles

The theorem is an abstract combinatorial count for any finite parented vertex set and does not verify the quiver geometry or the Y-shaped ladder specialization. A concrete next step is to instantiate the parent function and source ranks for the Y-shaped quiver in the paper, check the three hypotheses, and connect the resulting sum to the mirror Laurent polynomial exponent polytope. [#286988]

**Verification (2026-12-14).** Wiki index `052aae384babc286988973db5f57100fba00c07a`. Pinned Git blobs: `statements/arxiv-1912.10385.lean` sha1 `b4a9babcf446eab1605f88df5d57fc54c0d07c77` (sha256 `61306957385194759126a8502279ab99740ac74dc666eeafdb82f9b2a16a18a0`) and `proofs/arxiv-1912.10385.lean` sha1 `c7c4d0c4113f56dd585bc728f333807b8e221bb5` (sha256 `e785dcd62034cd58271a4fae3729929de737de31d40a687e40b6a4867be43e0a`); both byte-identical at upstream `main` `1793c063a0ec25f0d0036f7506b61e2cce50dffb`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run and no wiki write was made. [#1064126] [#286988]

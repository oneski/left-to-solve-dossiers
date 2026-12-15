# Symmetry of the moving-interface coefficient matrix

**Left to Solve ID** `arxiv-2302.03344` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2302.03344) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/f1c780fe0d8f9d6df1fcd27728d6f3bf4156c874/statements/arxiv-2302.03344.lean#L30-L39)

## Summary

For positive density functions satisfying a ratio condition and a normalization at the origin, the matrix obtained by multiplying the density difference by the exchange matrix and the right density is symmetric on the interval and vanishes at the origin. Its entries are the two off-diagonal products in the paper. [#1067610]

## Reduction tree

The root [`OMA.S_arxiv_2302_03344.main`](https://github.com/lefttosolve2/open-math-agents/blob/f1c780fe0d8f9d6df1fcd27728d6f3bf4156c874/statements/arxiv-2302.03344.lean#L30-L39) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/f1c780fe0d8f9d6df1fcd27728d6f3bf4156c874/proofs/arxiv-2302.03344.lean#L5-L5); there are no reduction files or intermediate leaves. [#1067610] [#293727]

## Open hypotheses

None. The exact root proposition is proved. [#1067610] [#293727]

```lean
∀ (a b : ℝ) (ha : a < 0) (hb : 0 < b) (uL vL uR vR : ℝ → ℝ)
  (hu : ∀ z ∈ Set.Icc a b, 0 < uL z) (hv : ∀ z ∈ Set.Icc a b, 0 < vL z)
  (hratio : ∀ z ∈ Set.Icc a b, uR z / uL z = vR z / vL z)
  (horigin : uR 0 / uL 0 = 1),
  (∀ z ∈ Set.Icc a b,
    coefficient uL vL uR vR z =
      -!![0, vR z * (uL z - uR z); uR z * (vL z - vR z), 0] ∧
    (coefficient uL vL uR vR z).IsSymm) ∧
  coefficient uL vL uR vR 0 = 0
```

## Useful lemmas

The proof computes the matrix product entry by entry and uses the ratio condition to replace the cross products. Symmetry follows by comparing the two off-diagonal entries, and the vanishing at the origin follows from the normalization. [#293727]

## Attempts and obstacles

The paper uses the matrix in its port-Hamiltonian formulation. The next step is the corresponding computation for the full three-dimensional interface, where the exchange matrix is larger and the ratio condition must hold componentwise. That computation is not formalized. [#293727]

**Verification (2026-12-15).** Wiki index `f1c780fe0d8f9d6df1fcd27728d6f3bf4156c874`. Pinned Git blobs: `statements/arxiv-2302.03344.lean` sha1 `3011dee3aadba101ec8457d6faf2646f00fb2c4d` (sha256 `8febb7c94f9232eae8853c05a0267f805053e1316e7e6c01ac4795640b3afbd5`) and `proofs/arxiv-2302.03344.lean` sha1 `b6800127d616d3dcdaf8bb2a1590c76b2d39f84d` (sha256 `1c6a04268790d53e42d404b6c9d87c883bbf5adb497f357934b8035e7dc98a0a`); both byte-identical at upstream `main` `66409c5c29f2e36244499da6889d72dce434b507`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. No independent Lean build or desk check was run. [#1067610] [#293727]

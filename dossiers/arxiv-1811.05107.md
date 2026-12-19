# Uniqueness of the constant solution of a cut-and-join equation

**Left to Solve ID** `arxiv-1811.05107` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1811.05107)

## Summary

Do and Karev, Proposition 8, in the coordinates of its proof. Y is a power series over power series in X whose constant coefficient is P, the transformed Euler derivative of the genus-zero one-point free energy. If Y satisfies the denominator-cleared cut-and-join equation over a field of characteristic zero, then Y equals the constant series C P. [#1062889] [#2818034]

## Reduction tree

The statement [`OMA.S_arxiv_1811_05107.main`](https://github.com/lefttosolve2/open-math-agents/blob/e49b76d17ca1900ff0516b471f4ae384717cba3d/statements/arxiv-1811.05107.lean#L17-L24) [#1062889] is proved directly by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/e49b76d17ca1900ff0516b471f4ae384717cba3d/proofs/arxiv-1811.05107.lean#L3-L35) [#2818034]. The indexed tree has no intermediate reduction.

## Open hypotheses

No open leaves remain. The accepted theorem targets `type_of% @OMA.S_arxiv_1811_05107.main`. [#2818034]

## Useful lemmas

The proof shows by strong induction on n that the coefficient of Y at n + 1 vanishes. Taking the coefficient of the equation at n, the term C(X·P′)·(X·Y′) contributes zero because the induction hypothesis kills the shifted coefficient. Every summand of the antidiagonal expansion of the right side contains a coefficient of Y − C P of lower index, which vanishes by hypothesis at index zero and by induction above it. What remains is the nth coefficient of the derivative of Y, which equals (n + 1) times the coefficient at n + 1, and characteristic zero cancels that factor. A final coefficientwise comparison, `ext1`, gives Y = C P. [#2818034]

## Attempts and obstacles

The argument uses CharZero only to cancel the factor n + 1 and uses no property of the derivation beyond its coefficient formula, so the same induction should adapt to similar triangular recurrences (not checked here). It gives uniqueness of the solution with constant coefficient P and does not construct Y or prove anything about the generating series of the paper. The proof file is 35 lines and a source scan found no sorry or axiom in it. [#1062889] [#2818034]

Reviewed 2026-12-19 at wiki index `e49b76d17ca1900ff0516b471f4ae384717cba3d`. The blobs for `statements/arxiv-1811.05107.lean` and `proofs/arxiv-1811.05107.lean` agree with upstream main `e4437932473f5f04a53213bb5c0d51b567dde292`. Source review only, without a local Lean run.

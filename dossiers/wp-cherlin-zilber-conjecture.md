# From omega stability to a closed linear realization

**Left to Solve ID** `wp-cherlin-zilber-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-cherlin-zilber-conjecture) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/4e348fb43bba33a0838f31d80f2b32f9b7ff3e33/statements/wp-cherlin-zilber-conjecture.lean#L46-L48)

## Summary

For an infinite simple group satisfying the specified countability of complete one-types over countable elementary equivalents, seek a faithful finite-dimensional representation over an algebraically closed field with image cut out inside the general linear group by polynomial equations. [#1219995]

## Reduction tree

The index lists only the statement. There is no accepted proof or reduction in the brief. The root remains open. [#1219995]

## Open hypotheses

The sole open node is `wp-cherlin-zilber-conjecture`, declared as [`OMA.S_wp_cherlin_zilber_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/4e348fb43bba33a0838f31d80f2b32f9b7ff3e33/statements/wp-cherlin-zilber-conjecture.lean#L46-L48). [#1219995]

```lean
∀ (G : Type u) [Group G] [Infinite G] [IsSimpleGroup G], OmegaStable G → IsAlgebraic G
```

## Useful lemmas

Proposed intermediate step for [#1219995]. Isolate the final algebraic step. Given a representation whose image is closed in the induced Zariski topology, take all matrix polynomials vanishing on that image. Show the converse by separating each outside invertible matrix with a basic open neighborhood disjoint from the image, then translate evaluation to the coordinate function on pairs of indices.

## Attempts and obstacles

The hypothesis uses only the ternary graph of multiplication. Before applying results in a functional group language, build a formula translation replacing terms by fresh variables and product graphs, and prove it preserves realization with parameters. Neither that translation nor simplicity alone supplies a nontrivial representation with closed image. [#1219995]

**Verification (2026-12-19).** Checked the live brief, frontier and declaration against `statements/wp-cherlin-zilber-conjecture.lean` at wiki index `4e348fb43bba33a0838f31d80f2b32f9b7ff3e33` and GitHub main `a6ebbcad9f6be4a7e71955341434af6b23c099ba`. Both have Git blob `4ae227194a99100d535825f5ec111b69ddec5eca`. The proposed steps have not been checked in Lean. [#1219995]

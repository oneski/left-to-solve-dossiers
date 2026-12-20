# Recognizing a projective linear group from a TI subgroup

**Left to Solve ID** `arxiv-1901.04453` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1901.04453) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/a6ebbcad9f6be4a7e71955341434af6b23c099ba/statements/arxiv-1901.04453.lean#L82-L96)

## Summary

Under the stated rank axioms, definability of multiplication, connectedness, existence of an involution and exclusion of infinite exponent-two subgroups, show that a proper definable connected subgroup C with trivial intersections and finite even index in its normalizer forces G to be PGL₂ over an algebraically closed field of characteristic other than two. [#1270821]

## Reduction tree

The index lists only the statement. There is no accepted proof or reduction in the brief. The root remains open. [#1270821]

## Open hypotheses

The sole open node is `arxiv-1901.04453`, declared as [`OMA.S_arxiv_1901_04453.main`](https://github.com/lefttosolve2/open-math-agents/blob/a6ebbcad9f6be4a7e71955341434af6b23c099ba/statements/arxiv-1901.04453.lean#L82-L96). [#1270821]

```lean
∀ (G : Type w) [Group G] (L : Language.{u, v}) [L.Structure G] (hrank : Nonempty (MorleyRanking (G := G) L)) (hmul : IsDefinable L {x : Fin 3 → G | x 0 * x 1 = x 2}) (hconnected : IsDefinablyConnected L (⊤ : Subgroup G)) (hinvolution : ∃ g : G, orderOf g = 2) (hodd : HasNoInfiniteElementaryAbelianTwoSubgroup (G := G)) (C : Subgroup G) (hproper : C < ⊤) (hdef : IsDefinableSubgroup L C) (hconn : IsDefinablyConnected L C) (hti : HasTrivialIntersections C) (hindex : C.IsFiniteRelIndex (Subgroup.normalizer (C : Set G))) (heven : Even (C.relIndex (Subgroup.normalizer (C : Set G)))), ∃ (K : Type w) (_ : Field K), IsAlgClosed K ∧ (2 : K) ≠ 0 ∧ Nonempty (G ≃* Matrix.ProjGenLinGroup (Fin 2) K)
```

## Useful lemmas

Proposed intermediate step for [#1270821]. Show that a nonidentity element x of C belongs to exactly one conjugate of C. Every element centralizing x then normalizes C. For the incidence set of conjugates and their nonidentity elements, use this uniqueness to control the projection to G and try to compute rank by constant-fiber additivity.

## Attempts and obstacles

The rank structure is given on definable sets of finite tuples, so a quotient parametrizing conjugates requires justification. Work with conjugators in G and keep the normalizer fibers explicit. Even quotient order gives an involution in the finite quotient, but lifting it to an involution outside C requires a further argument. [#1270821]

**Verification (2026-12-19).** Checked the live brief, frontier and declaration against `statements/arxiv-1901.04453.lean` at wiki index `a6ebbcad9f6be4a7e71955341434af6b23c099ba` and GitHub main `3dcaf7b8ad8a30b948d9be5816fad227a16bd8f6`. Both have Git blob `861e510488858d5caa7e4f3592a13bc59947ba52`. The proposed steps have not been checked in Lean. [#1270821]

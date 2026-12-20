# Weak semiampleness and infinite fundamental group

**Left to Solve ID** `arxiv-2406.04139` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2406.04139) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/a6ebbcad9f6be4a7e71955341434af6b23c099ba/statements/arxiv-2406.04139.lean#L84-L90)

## Summary

For a compact connected complex manifold outside the stated general-type condition, does one positive symmetric degree separating all nonzero tangent directions imply an infinite fundamental group at each basepoint? [#2118886]

## Reduction tree

The index lists only the statement. There is no accepted proof or reduction in the brief. The root remains open. [#2118886]

## Open hypotheses

The sole open node is `arxiv-2406.04139`, declared as [`OMA.S_arxiv_2406_04139.main`](https://github.com/lefttosolve2/open-math-agents/blob/a6ebbcad9f6be4a7e71955341434af6b23c099ba/statements/arxiv-2406.04139.lean#L84-L90). [#2118886]

```lean
∀ (n : ℕ) (X : Type u) [TopologicalSpace X] [T2Space X] [SecondCountableTopology X] [CompactSpace X] [ConnectedSpace X] [ChartedSpace (Coordinates n) X] [IsManifold (ComplexModel n) ω X], ¬ IsOfGeneralType X n → HasWeaklySemiampleCotangent X n → ∀ x : X, Infinite (FundamentalGroup X x)
```

## Useful lemmas

Proposed intermediate step for [#2118886]. Check dimension zero first. Use degree one and constant denominator one. Every transition derivative on the zero-dimensional space has determinant one, the numerator family is empty and the derivative into the zero space is surjective. Choosing a chart at the given point contradicts failure of general type.

## Attempts and obstacles

For positive dimension, try extracting finitely many separating symmetric differentials by compactness of projectivized tangent directions. Evaluation is homogeneous, so nonvanishing descends to a direction. This produces sections on the projectivized bundle, but the target requires pluricanonical ratios with full rank on the base. A finite fundamental group assumption still has to bridge that gap. [#2118886]

**Verification (2026-12-19).** Checked the live brief, frontier and declaration against `statements/arxiv-2406.04139.lean` at wiki index `a6ebbcad9f6be4a7e71955341434af6b23c099ba` and GitHub main `37054c14193f3ae9f287b699d70bad1771752ee2`. Both have Git blob `57f0655e473b3f502487f01e238022abcc87c97d`. The proposed steps have not been checked in Lean. [#2118886]

## Summary

The question concerns resolution for integral schemes over perfect fields in dimensions at most three. [#2938191]

## Reduction tree

The reduction separates the dimensions. The accepted H1 and H2 handle zero and one, with CurveResolution.hasResolution_of_dim_one providing the curve case. Surfaces and threefolds remain separate obligations. [#2938191] [#2938186] [#2938187]

## Open hypotheses

**AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H3** [#2938188]

```lean
∀ (k : Type) [Field k] [PerfectField k] {X : Scheme.{0}} (sX : X ⟶ Spec (.of k)) [IsIntegral X] [LocallyOfFiniteType sX] [QuasiCompact sX] [IsSeparated sX], topologicalKrullDim X = 2 → Scheme.HasResolution sX
```

**AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H4** [#2938189]

```lean
∀ (k : Type) [Field k] [PerfectField k] {X : Scheme.{0}} (sX : X ⟶ Spec (.of k)) [IsIntegral X] [LocallyOfFiniteType sX] [QuasiCompact sX] [IsSeparated sX], topologicalKrullDim X = 3 → Scheme.HasResolution sX
```

## Useful lemmas

Accepted proof files for [AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H1.lean), [AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/ce786d3d73e2f20428188798c27a3e85df8d53b6/proofs/AlgebraicGeometry.resolution_of_singularities_of_topologicalKrullDim_le_three.R1.H2.lean). [#2938186] [#2938187]

## Attempts and obstacles

The public failure list was empty at review. A proposed first step for surfaces is a lemma composing proper birational modifications while preserving the required map to the base. This would support an induction on a resolution invariant, but the invariant and its decrease still need proof. [#2938188] [#2938189]

# Curvature of locally homogeneous Hermitian metrics with Bismut parallel torsion

**Left to Solve ID** `arxiv-2310.14002` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2310.14002) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2310.14002.lean#L148-L160)

## Summary

The root states a curvature characterisation for compact complex manifolds with a Hermitian metric whose Bismut connection has parallel torsion: the metric is locally homogeneous and the curvature splits off the Kähler de Rham factor. This is Conjectures 1.6 and 6.8 of Podestà and Zheng, arXiv:2310.14002. [#2171310]

## Reduction tree

The problem is a single open Lean statement. The pinned path set is exactly `statements/arxiv-2310.14002.lean` (files: statements 1, proofs 0, reductions 0), so there is no proof or reduction file. The live frontier reports the exact open leaf node `arxiv-2310.14002` with declaration id `2171310` and declaration [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2310.14002.lean#L148-L160) [#2171310], `openNeeded=1`, `ready=0`, `reduced=false`, `settled=false`, `disproved=false` and `progress = {open: 1, solved: 0, closed: false}`.

## Open hypotheses

The only open hypothesis is [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2310.14002.lean#L148-L160) [#2171310], status `open`: it is the exact proposition still to prove and not an established result. It is the frontier leaf node `arxiv-2310.14002` (declaration id `2171310`). Its pinned type is:

> `∀ (n : ℕ) (M : Type u) [TopologicalSpace M] [T2Space M] [SecondCountableTopology M] [ConnectedSpace M] [CompactSpace M] [ChartedSpace (Coordinates n) M] [IsManifold (ComplexModel n) ω M], ∀ (g : MetricData n M), IsHermitianMetric g → IsBTP g → ∀ (U : Type v) [TopologicalSpace U] [T2Space U] [SecondCountableTopology U] [SimplyConnectedSpace U] [ChartedSpace (Coordinates n) U] [IsManifold (ComplexModel n) ω U], ∀ (h : MetricData n U) (p : U → M), IsHermitianMetric h → IsCoveringMap p → Function.Surjective p → IsHolomorphicLocalIsometry p h g → IsHomogeneou …`

## Useful lemmas

The file defines the coordinates, the complex model, the bilinear forms, connections and metric data, and the predicates `IsHermitianMetric`, `IsBTP` and the curvature decomposition. The statement is a classification result for a geometric structure, so a proof needs the Ambrose-Singer theorem for the Bismut connection.

## Attempts and obstacles

No proof is pinned, and the conjectures are the paper's own. A solver should treat the pinned statement as the target: the route is to show the Bismut connection with parallel torsion gives a reductive homogeneous structure, then classify the possible curvature tensors. That requires an Ambrose-Singer development not present in the pinned file.

**Verification (2026-12-15).** Wiki index at selection `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, live index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, declaration served index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`. Pinned Git blobs: `statements/arxiv-2310.14002.lean` sha1 `20f18fee35d0f2122b0c35b0e39b92289adb0aae`. File sha256: `statements/arxiv-2310.14002.lean` sha256 `72583e8fac1ba4edebca1a22c93a54be684ce2a3104f6942e2e6477cc4d2a648`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.

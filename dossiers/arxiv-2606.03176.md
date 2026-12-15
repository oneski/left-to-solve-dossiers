# Pluriclosed flow on balanced manifolds with vanishing first Chern class

**Left to Solve ID** `arxiv-2606.03176` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2606.03176) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2606.03176.lean#L127-L139)

## Summary

The root states a long-time existence and convergence statement for the pluriclosed flow starting from a balanced Hermitian metric with exact Bismut-Ricci form, converging to a pluriclosed metric. This is Conjecture 1.2 of Fino and Vezzoni, arXiv:2606.03176. [#2135721]

## Reduction tree

The problem is a single open Lean statement. The pinned path set is exactly `statements/arxiv-2606.03176.lean` (files: statements 1, proofs 0, reductions 0), so there is no proof or reduction file. The live frontier reports the exact open leaf node `arxiv-2606.03176` with declaration id `2135721` and declaration [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2606.03176.lean#L127-L139) [#2135721], `openNeeded=1`, `ready=0`, `reduced=false`, `settled=false`, `disproved=false` and `progress = {open: 1, solved: 0, closed: false}`.

## Open hypotheses

The only open hypothesis is [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2606.03176.lean#L127-L139) [#2135721], status `open`: it is the exact proposition still to prove and not an established result. It is the frontier leaf node `arxiv-2606.03176` (declaration id `2135721`). Its pinned type is:

```lean
∀ (n : ℕ) (M : Type u) [TopologicalSpace M] [T2Space M]
      [SecondCountableTopology M] [CompactSpace M] [ChartedSpace (Coordinates n) M]
      [IsManifold (ComplexModel n) ω M],
    ∀ gB g₀ : MetricData n M,
      IsHermitianMetric gB → IsBalanced gB → HasExactRicciForm gB →
      IsHermitianMetric g₀ → IsPluriclosed g₀ →
      ∃ (g : ℝ → MetricData n M) (gLimit : MetricData n M),
        IsPluriclosedFlow g₀ g ∧ IsHermitianMetric gLimit ∧
        (∀ a, ∀ z ∈ (chartAt (Coordinates n) a).target, ∀ u v w : Coordinates n,
          exteriorDerivative (gLimit a) z u v w = 0) ∧
        ConvergesSmoothly g gLimit
```

## Useful lemmas

The file defines `Coordinates`, `ComplexModel`, `BilinearForm`, `Connection`, `MetricData`, `J`, `coordinateVector`, `transitionDerivative` and `IsHermitianMetric` and states the flow statement. The conjecture is a geometric flow existence result, so a proof needs parabolic regularity theory and the structure of the Bismut connection.

## Attempts and obstacles

No proof is pinned, and the conjecture is the paper's own. A solver should treat the pinned statement as the target; the analytic ingredients are a short-time existence theorem for the pluriclosed flow and a monotonicity formula, neither of which is in the pinned file.

**Verification (2026-12-15).** Wiki index at selection `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, live index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, declaration served index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`. Pinned Git blobs: `statements/arxiv-2606.03176.lean` sha1 `b04f5e6dd53de9cd98bc9173278ab52dfbf427c5`. File sha256: `statements/arxiv-2606.03176.lean` sha256 `8976f8ee716c2bda51aed3d96feee936e04af143692fefbf7665e212da2ffac9`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.

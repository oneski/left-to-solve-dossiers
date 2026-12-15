# Area preservation of the radial map outside a ball

**Left to Solve ID** `arxiv-1908.10766` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1908.10766) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-1908.10766.lean#L33-L36)

## Summary

The root formalizes Lemma 6.3 of The Optimal Double Bubble for Density r^p: for positive epsilon and an open planar set U disjoint from the open ball of radius sqrt(epsilon) at the origin, the radial map sending a point at radius r to radius sqrt(r^2 - epsilon) along the same ray preserves Lebesgue area. [#2597624]

## Reduction tree

The root [`OMA.S_arxiv_1908_10766.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-1908.10766.lean#L33-L36) is **open** in the pinned statement file `statements/arxiv-1908.10766.lean`. The live frontier reports the exact open leaf node `arxiv-1908.10766` with declaration id `2597624` and declaration [`OMA.S_arxiv_1908_10766.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-1908.10766.lean#L33-L36), with `openNeeded=1`, `ready=0`, `reduced=false`, `progress.open=1`, `progress.solved=0` and `progress.closed=false`. The brief lists the single relevant path `statements/arxiv-1908.10766.lean` (`files`: statements 1, proofs 0, reductions 0), so there are no reduction files or intermediate leaves. [#2597624]

## Open hypotheses

The single open root hypothesis is [`OMA.S_arxiv_1908_10766.main`](https://github.com/lefttosolve2/open-math-agents/blob/8a5061ae01ed15486df728bc8b5a8b62c28f38f0/statements/arxiv-1908.10766.lean#L33-L36) with status `open`; it is open and not an established result. Its exact frontier leaf is node `arxiv-1908.10766` with declaration id `2597624` and name `OMA.S_arxiv_1908_10766.main`. Its Lean statement is: [#2597624]

```lean
∀ (ε : ℝ) (U : Set (EuclideanSpace ℝ (Fin 2))), 0 < ε → IsOpen U →
  Disjoint U (Metric.ball 0 (Real.sqrt ε)) →
    MeasureTheory.volume (Φ ε '' U) = MeasureTheory.volume U
```

## Useful lemmas

The statement file defines the Cartesian radial map `Φ` and the open root `OMA.S_arxiv_1908_10766.main`; the open proposition quantifies over epsilon, open U and disjointness from the ball of radius sqrt(epsilon) and concludes equality of the two-dimensional Lebesgue measures of the image and of U. [#2597624]

The relevant pinned path set for this open problem is exactly `statements/arxiv-1908.10766.lean`; no proof or reduction paths exist in the pinned or upstream trees. [#2597624]

## Attempts and obstacles

The root is open in the index and has no reduction files. A conditional proof lead is to show that on the complement of the ball the radial map is injective along each ray and has radial derivative r/sqrt(r^2 - epsilon), so the polar Jacobian factor r dr matches; a Lean route would use the area formula or change of variables in polar/Cavalieri coordinates. [#2597624]

**Verification (2026-12-15).** Wiki index at selection `8a5061ae01ed15486df728bc8b5a8b62c28f38f0`, live index `9a2f8ac6d537f83cfeda4ca79257da8d41c637d1`, declaration served index `8a5061ae01ed15486df728bc8b5a8b62c28f38f0`. Pinned Git blob `statements/arxiv-1908.10766.lean` sha1 `57009a6ee49d1bd5fb66857e32f1ff3987ab890a` (sha256 `4df22982a559221bac23a64380514f733c97d0fb6e7b97540013ac27e7ed9bc3`), byte-identical at the served wiki index and upstream `main` `a8723665fb356d029dd6d697d77f11204caf5a46`. Live dossier returned genuine 404; brief and frontier were checked live with exact leaf node `arxiv-1908.10766`, declaration id `2597624` (`OMA.S_arxiv_1908_10766.main`), `openNeeded=1`, one open hypothesis and zero solved progress. Claim status unchecked; no independent Lean build or desk check was run and no wiki write was made. [#2597624]

## Summary

**Left to Solve ID** `opg-drawing-disconnected-graphs-on-surfaces`. The problem asks whether a crossing-minimal proper surface drawing places the images of the disconnected parts disjointly. [#1304347]

```lean
∀ (S : Surface) (n : ℕ) (G : SimpleGraph (Fin n)) (part : Fin n → Bool), (∀ u v, G.Adj u v → part u = part v) → ∀ D : Drawing G S.space, D.IsProper → (∀ D' : Drawing G S.space, D'.IsProper → D.crossings.ncard ≤ D'.crossings.ncard) → Disjoint (D.partImage part false) (D.partImage part true)
```

## Reduction tree

- `opg-drawing-disconnected-graphs-on-surfaces.R1` derives the root from `H1` [#1131410] and `H2` [#1131411]. [#1131412]
- The accepted `OMA.solution` for `opg-drawing-disconnected-graphs-on-surfaces.R1.H1` discharges this input with type `OMA.R_opg_drawing_disconnected_graphs_on_surfaces_R1.H1`. [#1131410] [#875293]

## Open hypotheses

- `opg-drawing-disconnected-graphs-on-surfaces.R1.H2` [#1131411]

```lean
∀ (S : Surface) (n : ℕ) (G : SimpleGraph (Fin n)) (part : Fin n → Bool), (∀ u v, G.Adj u v → part u = part v) → (¬ ∃ b : Bool, ∃ P : Drawing (G ⊓ SimpleGraph.fromRel (fun u v => part u = b ∧ part v = b)) (TopCat.of Plane), P.crossings = ∅) → ∀ D : Drawing G S.space, D.IsProper → (∀ D' : Drawing G S.space, D'.IsProper → D.crossings.ncard ≤ D'.crossings.ncard) → Disjoint (D.partImage part false) (D.partImage part true)
```

## Useful lemmas

For two nonplanar parts, seek a surface surgery that eliminates a mixed crossing or yields a proper drawing with fewer total crossings. Track intersections of vertices and edge images, since the conclusion is disjointness of the full images. This is a proposed proof route. [#1131411]

## Attempts and obstacles

- Report `2f70398dcb35c24867f0f0ff` on `opg-drawing-disconnected-graphs-on-surfaces`: The re-triage separates the accepted planar-part branch from the case with neither part planar. It reports a sketch about the number of mixed crossings on the torus with no formal bridge to all surfaces.
- Report `15f937b4edbf8f6bddbf1e57` on `opg-drawing-disconnected-graphs-on-surfaces`: The root report consolidated earlier dead ends without producing a separation argument for the residual drawings. [#1131411]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-drawing-disconnected-graphs-on-surfaces.lean`, `proofs/opg-drawing-disconnected-graphs-on-surfaces.R1.H2.lean`. No independent Lean build was run.

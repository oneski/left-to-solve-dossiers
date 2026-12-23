## Summary

The theorem treats minor closure for planar and apex graphs and verifies the complete graph on six vertices as a minor-minimal nonapex example. [#2701157]

## Reduction tree

The accepted proof targets `OMA.S_arxiv_1808_05940.main` directly through `OMA.solution` [#2837338]. The root has type [#2701157]

```lean
(∀ H G : FinGraph, IsMinor H G → IsPlanar G → IsPlanar H) ∧ (∀ H G : FinGraph, IsMinor H G → IsApex G → IsApex H) ∧ (∀ H G : FinGraph, IsMinor H G → H.n ≤ G.n) ∧ (∀ H G : FinGraph, IsMinor H G → H.n = G.n → twiceEdgeCount H ≤ twiceEdgeCount G) ∧ IsMinorMinimalNonApex (completeGraph 6) ∧ (∀ G₁ G₂ : FinGraph, ¬ IsPlanar G₁ → ¬ IsPlanar G₂ → ¬ IsApex (disjointUnion G₁ G₂)) ∧ (∀ (G : FinGraph) (x y : Fin G.n) (sideA : Fin G.n → Bool), IsTwoSeparation G x y sideA → ¬ IsPlanar (inducedSubgraph G (side1MinusX x y sideA)) → ¬ IsPlanar (inducedSubgraph G (side2MinusY x y sideA)) → ¬ IsApex G) ∧ (∀ (G : FinGraph) (x y u : Fin G.n) (sideA : Fin G.n → Bool), IsMinorMinimalNonApex G → IsTwoSeparation G x y sideA → u ≠ x → u ≠ y → sideA u = true → G.adj x u = true → ¬ (¬ IsPlanar (inducedSubgraph G (side1MinusX x y sideA)) ∧ ¬ IsPlanar (inducedSubgraph G (side2MinusY x y sideA))))
```

## Open hypotheses

The frontier for `arxiv-1808.05940` is closed. There are no remaining hypotheses [#2701157] [#2837338].

## Useful lemmas

Apply planar_of_minor and apex_minor for closure, then minor_n_le and tec_mono for size control. K6_mm gives the example and part6 handles disjoint nonplanar pieces. [#2837338]

## Attempts and obstacles

The public failure list was empty at review. The twice-edge-count comparison assumes equal vertex counts. The later separation statements carry additional hypotheses on the chosen vertices. [#2701157] [#2837338]

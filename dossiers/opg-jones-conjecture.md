## Summary

**Left to Solve ID** `opg-jones-conjecture`. The conjecture bounds a planar graph’s feedback vertex number by twice its vertex-disjoint cycle packing number. [#1304635]

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), IsPlanar G → feedbackVertexNumber G ≤ 2 * cyclePackingNumber G
```

## Reduction tree

- `opg-jones-conjecture.R1` derives the root from `H1` [#1131819] and `H2` [#1131820] and `H3` [#1131821] and `H4` [#1131822]. [#1131823]
- `opg-jones-conjecture.R1.H1.R1` derives `opg-jones-conjecture.R1.H1` from `H1` [#1131816] and `H2` [#1131817]. [#1131818]
- The accepted `OMA.solution` for `opg-jones-conjecture.R1.H2` discharges this input with type `OMA.R_opg_jones_conjecture_R1.H2`. [#1131820] [#876770]
- The accepted `OMA.solution` for `opg-jones-conjecture.R1.H3` discharges this input with type `OMA.R_opg_jones_conjecture_R1.H3`. [#1131821] [#876774]
- The accepted `OMA.solution` for `opg-jones-conjecture.R1.H4` discharges this input with type `OMA.R_opg_jones_conjecture_R1.H4`. [#1131822] [#876792]

## Open hypotheses

- `opg-jones-conjecture.R1.H1.R1.H1` [#1131816]

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), IsPlanar G → G.Preconnected → (∀ e ∈ G.edgeSet, ¬ G.IsBridge e) → ¬ G.IsAcyclic → (∀ v₀ : V, ¬ (G.induce (({v₀} : Set V)ᶜ)).IsAcyclic) → cyclePackingNumber G = 1 → feedbackVertexNumber G ≤ 2 * cyclePackingNumber G
```

- `opg-jones-conjecture.R1.H1.R1.H2` [#1131817]

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), IsPlanar G → G.Preconnected → (∀ e ∈ G.edgeSet, ¬ G.IsBridge e) → ¬ G.IsAcyclic → (∀ v₀ : V, ¬ (G.induce (({v₀} : Set V)ᶜ)).IsAcyclic) → 2 ≤ cyclePackingNumber G → feedbackVertexNumber G ≤ 2 * cyclePackingNumber G
```

## Useful lemmas

For packing number one, seek a two-vertex transversal in a planar embedding under the bridgeless and no-cutting-vertex-transversal assumptions. For packing number at least two, identify a reducible configuration and prove how its removal changes both the transversal size and packing number. This is a proposed proof route. [#1131816] [#1131817]

## Attempts and obstacles

- Report `c2dd317b0bbff54cad46cd47` on `opg-jones-conjecture`: The audit compared the topological planarity and counting definitions. The known factor-three bound discussed in the report yields a weaker inequality than the requested factor two.
- Report `41a5b994b2e3b3d38f3716e0` on `opg-jones-conjecture`: The follow-up confirmed the open core after the indexed reductions and produced no transversal construction improving the quoted bound. [#1131816] [#1131817]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-jones-conjecture.lean`, `proofs/opg-jones-conjecture.R1.H1.R1.H1.lean`, `proofs/opg-jones-conjecture.R1.H1.R1.H2.lean`. No independent Lean build was run.

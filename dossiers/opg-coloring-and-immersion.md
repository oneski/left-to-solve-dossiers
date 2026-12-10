## Summary

**Left to Solve ID** `opg-coloring-and-immersion`. The conjecture says a graph of chromatic number at least t immerses a complete graph on t vertices. [#1304144]

```lean
∀ (t : ℕ), 1 ≤ t → ∀ (V : Type) [Fintype V] (G : SimpleGraph V), (t : ℕ∞) ≤ G.chromaticNumber → ImmersesComplete G t
```

## Reduction tree

- `opg-coloring-and-immersion.R1` derives the root from `H1` [#1130914] and `H2` [#1130915]. [#1130919]
- The accepted `OMA.solution` for `opg-coloring-and-immersion.R1.H1` in `proofs/opg-coloring-and-immersion.R1.H1.lean` has type `OMA.R_opg_coloring_and_immersion_R1.H1`. [#1130914]

## Open hypotheses

- `opg-coloring-and-immersion.R1.H2` [#1130915]

```lean
∀ (t : ℕ), 8 ≤ t → ∀ (V : Type) [Fintype V] (G : SimpleGraph V), (t : ℕ∞) ≤ G.chromaticNumber → ImmersesComplete G t
```

## Useful lemmas

For t≥8, start with a minimal t-chromatic graph and seek a reduction lemma preserving enough chromatic number while building an immersion. The required path family must be pairwise edge-disjoint and use the exact branch-vertex conditions in ImmersesComplete. This is a proposed proof route. [#1130915]

## Attempts and obstacles

- Report `bed397b5c96c81356eabf277` on `opg-coloring-and-immersion`: The early handoff identifies the t≥8 branch as unresolved.
- Report `8d05ef92519d47929d1cb015` on `opg-coloring-and-immersion`: The direct chromatic-to-immersion attempt stopped at the general large-t claim.
- Report `259d73dae5e2eb4f17e16b92` on `opg-coloring-and-immersion`: The report confirms the accepted reduction and directs further work to its large-t input.
- Report `f37d6e2dc438d21478fdce84` on `opg-coloring-and-immersion`: The root triage examined a subclass removable by a prior lemma. That removes only the subclass and leaves the general t≥8 case. [#1130915]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-coloring-and-immersion.lean`, `proofs/opg-coloring-and-immersion.R1.H2.lean`. No independent Lean build was run.

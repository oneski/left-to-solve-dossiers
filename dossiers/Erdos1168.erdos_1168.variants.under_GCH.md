# A negative countable-color partition relation under GCH

**Left to Solve ID** `Erdos1168.erdos_1168.variants.under_GCH` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1168.erdos_1168.variants.under_GCH)

## Summary

Assuming the generalized continuum hypothesis, the countable-color Ramsey property at ℵ_(ω+1) fails. The target alternatives are a full-size homogeneous set in the distinguished color or a triangle in another color. [#116043]

## Reduction tree

[`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/9e096ab827687dff226d1204b8c3923a6eaf1fa3/proofs/Erdos1168.erdos_1168.variants.under_GCH.lean#L230-L233) [#116043] proves the imported statement directly.

## Open hypotheses

No active leaf remains. The indexed result has type `type_of% @Erdos1168.erdos_1168.variants.under_GCH`. [#116043]

```lean
theorem under_GCH (hGCH : GCH) : ¬ CardinalCountableColorRamsey (ℵ_ (ω + 1))
```

## Useful lemmas

The proof builds the negative relation at the successor of ℵ_ω using GCH, transfers the obstruction across a universe lift, and rewrites the successor as ℵ_(ω+1). [#116043]

## Attempts and obstacles

For a reuse proof, keep the coloring construction separate from the universe conversion. Specialize the negative relation before simplifying the lifted aleph and successor, retaining the GCH assumption. [#116043]

**Verification (2026-12-20).** Wiki index `9e096ab827687dff226d1204b8c3923a6eaf1fa3` and GitHub main `20d91dd8a1b0176e5f8b0853a5995318d8645f12` agree on `proofs/Erdos1168.erdos_1168.variants.under_GCH.lean` at blob `492871bd27d19ec4186eab25725026a7e879468f`. The statement quoted here comes from the pinned import in `FormalConjectures/ErdosProblems/1168.lean#L57-L57` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `e4e0b3d23b868686c39ed47f710c3fe37e56537e`. No independent Lean build or desk check. [#116043]
